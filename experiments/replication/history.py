"""Independent pinned Git check, using committer seconds and the complete parent graph."""
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import tempfile

from experiments.stage5b_validate import require
from nir_devprofiles.github_api import SHA, utc_instant
from .config import WINDOWS, utc_now


def sha_digest(shas):
    unique = sorted({s.lower() for s in shas})
    require(all(SHA.fullmatch(s) for s in unique), "Invalid SHA")
    return {"count": len(unique),
            "sha256": sha256("".join(s + "\n" for s in unique).encode("ascii")).hexdigest()}


def tip_record(case, advertisement):
    lines = advertisement.splitlines()
    require(len(lines) == 2 and lines[0] == "ref: refs/heads/main\tHEAD", "Unexpected HEAD")
    sha, sep, ref = lines[1].partition("\t")
    require(sep and ref == "HEAD" and SHA.fullmatch(sha), "Invalid pin")
    return {"repo": case.repo, "repo_id": case.repo_id, "default_branch": "main",
            "remote": case.remote, "command": f"git ls-remote --symref {case.remote} HEAD",
            "advertisement": lines, "observed_at": utc_now(), "sha": sha.lower()}


def git(*args, stdin=None):
    # Disable URL rewriting, replacement objects, insecure TLS overrides and prompts.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0",
               GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="https")
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-c", "http.sslVerify=true", "-c",
         "http.followRedirects=false", *args], env=env, stderr=subprocess.DEVNULL,
        input=stdin, timeout=900).decode("utf-8")


def observe_head(case):
    return git("ls-remote", "--symref", case.remote, "HEAD")


def local_history(path, pin):
    require(SHA.fullmatch(pin), "Invalid history pin")
    prefix = ("--git-dir", str(path))
    require(git(*prefix, "rev-parse", "--is-shallow-repository").strip() == "false",
            "Shallow history")
    return git(*prefix, "rev-list", "--topo-order", "--timestamp", "--parents", pin).splitlines()


def fetch_history(case, pin):
    """One temporary bare, tree-filtered fetch for both windows. No API replay."""
    require(SHA.fullmatch(pin), "Invalid history pin")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "history.git"
        git("init", "--bare", "--quiet", str(path))
        git("--git-dir", str(path), "fetch", "--no-tags", "--filter=tree:0", case.remote, pin)
        return local_history(path, pin)


def inspect_history(lines, pin, retained):
    """Require a single closed traversal, children before parents. No date pruning."""
    bounds = {w: tuple(utc_instant(t).timestamp() for t in times) for w, times in WINDOWS.items()}
    inside = {w: set() for w in WINDOWS}
    expected = {pin}
    seen = set()
    for line in lines:
        stamp, sha, *parents = line.split()
        require(sha in expected and sha not in seen and SHA.fullmatch(sha)
                and all(SHA.fullmatch(p) for p in parents), "Broken parent graph")
        seen.add(sha)
        expected.remove(sha)
        expected.update(parents)
        instant = int(stamp)
        for w, (start, end) in bounds.items():
            if start <= instant < end:
                inside[w].add(sha)
                if sha in retained.get(w, {}):
                    row = retained[w][sha]
                    require(utc_instant(row["committed_at"]).timestamp() == instant
                            and row["parent_count"] == len(parents), "Git commit mismatch")
    require(not expected, "Incomplete parent graph")
    for w in retained:
        require(retained[w].keys() <= inside[w], "Retained SHA absent from Git window")
    return {"pin": pin, "reachable": len(seen),
            "windows": {w: sha_digest(shas) for w, shas in inside.items()}}
