"""Isolated Git transport for fresh reconstruction only. The CLI has one fixed fixture."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from experiments.replication.config import Case
from experiments.replication.history import inspect_history
from experiments.replication.transport import GIT_CA, TrustConfigurationError, verified_context
from nir_devprofiles.github_api import REPO, SHA

FIXTURE = Case("octocat/Spoon-Knife", 1300192, "technical fixture")
PIN = "d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9"
GRAPH = "587f7b249846fa9fa853f01d036c2844200c2cc5871103db8a2e3e005800df03"

# Fixed vocabulary only. Never copy a substring of stderr into a receipt or exception.
OPERATIONS = {"prepare", "init", "fetch", "shallow_check", "rev_list", "graph_check", "cleanup"}
DETAILS = {
    "schannel": "Schannel AcquireCredentialsHandle SEC_E_NO_CREDENTIALS (0x8009030E)",
    "trust": "Certificate trust configuration unavailable or invalid",
    "certificate": "TLS certificate verification failed",
    "tls": "TLS handshake or backend failure",
    "permission": "Access denied",
    "dns": "Host resolution failed",
    "network": "Connection failure",
    "pin": "Invalid or unavailable remote or revision",
    "filter": "Server did not honor the object filter",
    "executable": "Git executable unavailable",
    "timeout": "Git operation timed out",
    "storage": "Temporary filesystem operation failed",
    "shallow": "Complete non-shallow history required",
    "graph": "Invalid pinned parent graph",
    "mismatch": "Git commit mismatch",
    "unknown": "Unclassified failure",
}


class HistoryError(ValueError):
    def __init__(self, operation, category, code=None):
        operation = operation if operation in OPERATIONS else "unknown"
        category = category if category in DETAILS else "unknown"
        self.report = {"operation": operation, "category": category,
                       "exit_code": code if type(code) is int else None,
                       "diagnostic": DETAILS[category]}
        super().__init__(f"{operation}: {DETAILS[category]}")


def classify(stderr):
    text = stderr.lower()
    if (b"schannel" in text and b"acquirecredentialshandle" in text and
            (b"sec_e_no_credentials" in text or b"0x8009030e" in text)):
        return "schannel"
    for label, fragments in (
        ("trust", (b"error setting certificate", b"error loading ca")),
        ("certificate", (b"certificate verify failed", b"ssl certificate problem",
                         b"certificate verification failed", b"certificate subject name")),
        ("tls", (b"ssl", b"schannel", b"tls handshake")),
        ("dns", (b"could not resolve host", b"name resolution")),
        ("network", (b"failed to connect", b"connection reset", b"early eof")),
        ("permission", (b"permission denied", b"access is denied")),
        ("pin", (b"not our ref", b"couldn't find remote ref", b"repository not found")),
    ):
        if any(fragment in text for fragment in fragments):
            return label
    return "unknown"


def git_settings(windows):
    if windows:
        # Same digest and CA-count check as the reviewed REST transport.
        try:
            verified_context("git-windows")
        except TrustConfigurationError:
            raise HistoryError("prepare", "trust") from None
        executable = GIT_CA.parents[4] / "cmd/git.exe"
        trust = ["-c", "http.sslBackend=openssl", "-c", f"http.sslCAInfo={GIT_CA}"]
    else:
        executable = Path(shutil.which("git") or "")
        trust = []
    if not executable.is_absolute() or not executable.is_file():
        raise HistoryError("prepare", "executable")
    return [str(executable), "--no-replace-objects", "-c", "http.sslVerify=true",
            "-c", "http.followRedirects=false", "-c", "credential.helper=", *trust]


def environment(folder):
    # No inherited tokens, askpass, trace, proxy, CA or Git configuration overrides.
    env = {k: os.environ[k] for k in ("SYSTEMROOT", "WINDIR", "COMSPEC") if k in os.environ}
    if os.name == "nt" and "SYSTEMROOT" not in env:
        raise HistoryError("prepare", "executable")
    search = str(Path(env["SYSTEMROOT"]) / "System32") if os.name == "nt" else os.defpath
    env.update(PATH=search, LC_ALL="C", HOME=folder, USERPROFILE=folder, XDG_CONFIG_HOME=folder,
               TMP=folder, TEMP=folder, TMPDIR=folder, GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0", GIT_NO_LAZY_FETCH="1",
               GIT_ALLOW_PROTOCOL="https")
    return env


def run_git(operation, command, folder):
    try:
        result = subprocess.run(command, cwd=folder, env=environment(folder), timeout=900,
                                stdin=subprocess.DEVNULL, capture_output=True)
    except subprocess.TimeoutExpired:
        raise HistoryError(operation, "timeout") from None
    except PermissionError:
        raise HistoryError(operation, "permission") from None
    except FileNotFoundError:
        raise HistoryError(operation, "executable") from None
    except OSError:
        raise HistoryError(operation, "unknown") from None
    if result.returncode:
        raise HistoryError(operation, classify(result.stderr), result.returncode)
    if operation == "fetch" and b"filtering not recognized" in result.stderr.lower():
        raise HistoryError(operation, "filter", 0)
    return result.stdout


def fetch_history(case, pin):
    """One tree-filtered pinned fetch. No fallback, alternate URL, HEAD lookup or retry."""
    if (not SHA.fullmatch(pin) or not REPO.fullmatch(case.repo)
            or any(part in (".", "..") for part in case.repo.split("/"))
            or case.remote != f"https://github.com/{case.repo}.git"):
        raise HistoryError("prepare", "pin")
    command = git_settings(os.name == "nt")
    try:
        tmp = tempfile.TemporaryDirectory()
    except PermissionError:
        raise HistoryError("prepare", "permission") from None
    except OSError:
        raise HistoryError("prepare", "storage") from None
    folder = tmp.name
    failure = None
    try:
        bare = str(Path(folder) / "history.git")
        run_git("init", [*command, "init", "--bare", "--quiet", "--template=", bare], folder)
        args = [*command, "--git-dir", bare]
        run_git("fetch", [*args, "fetch", "--no-tags", "--filter=tree:0", case.remote, pin], folder)
        shallow = run_git("shallow_check", [*args, "rev-parse", "--is-shallow-repository"], folder)
        if shallow.strip() != b"false":
            raise HistoryError("shallow_check", "shallow", 0)
        data = run_git("rev_list", [*args, "rev-list", "--topo-order", "--timestamp",
                                    "--parents", pin], folder)
        try:
            return data.decode("ascii").splitlines()
        except UnicodeDecodeError:
            raise HistoryError("rev_list", "graph", 0) from None
    except HistoryError as exc:
        failure = exc
        raise
    finally:
        try:
            tmp.cleanup()
            if Path(folder).exists():
                raise OSError
        except OSError:
            if failure is None:
                raise HistoryError("cleanup", "storage") from None
            failure.report["cleanup_failed"] = True


def check_graph(lines, pin, included):
    """Retain the original closed-graph, parent, time and membership checks."""
    try:
        return inspect_history(lines, pin, included)
    except (ValueError, KeyError, TypeError, OverflowError) as exc:
        reason = "mismatch" if str(exc) == "Git commit mismatch" else "graph"
        raise HistoryError("graph_check", reason) from None


def verify_fixture():
    lines = fetch_history(FIXTURE, PIN)
    proof = check_graph(lines, PIN, {})
    digest = sha256(("\n".join(sorted(lines)) + "\n").encode("ascii")).hexdigest()
    if proof["reachable"] != 3 or digest != GRAPH:
        raise HistoryError("graph_check", "graph")
    return {"fixture": FIXTURE.repo, "pin": PIN, "reachable": proof["reachable"],
            "graph_sha256": digest, "shallow": False, "cleanup": "passed"}


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--check-fixture", action="store_true", required=True,
                        help="Fetch only the published Spoon-Knife fixture pin once")
    parser.parse_args()
    try:
        print(json.dumps(verify_fixture(), sort_keys=True))
    except HistoryError as exc:
        print(json.dumps(exc.report, sort_keys=True))
        raise SystemExit(1) from None


if __name__ == "__main__":
    main()
