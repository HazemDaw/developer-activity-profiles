"""E1.0 capture with isolated attempts. No network calls at import time."""
from hashlib import sha256
import subprocess

from experiments.stage5b_validate import require
from nir_devprofiles.github_api import (
    GitHubAPIError, classify_commit, collect_commit_records, utc_instant,
)
from .config import (
    ATTEMPTS, CASES, CASE_LIMIT, PAGE_LIMIT, PAGE_SIZE, RECOVERY_CAPTURE, WINDOWS,
    encode, private_path, read, save, seal, utc_now,
)
from .history import inspect_history, sha_digest, tip_record


def metadata(case, body):
    """Stop for review on a change from the eligibility record, including purpose."""
    if not (isinstance(body, dict) and body.get("full_name") == case.repo
            and body.get("id") == case.repo_id and type(body["id"]) is int
            and body.get("private") is False and body.get("visibility") == "public"
            and body.get("archived") is False and body.get("fork") is False):
        raise GitHubAPIError("Repository identity or visibility changed")
    if body.get("default_branch") != "main":
        raise GitHubAPIError("Default branch changed")
    if not (body.get("language") == "Python" and isinstance(body.get("description"), str)
            and case.purpose in body["description"].casefold()):
        raise GitHubAPIError("Project purpose needs review")
    if not (isinstance(body.get("license"), dict) and body["license"].get("spdx_id") == case.license_id):
        raise GitHubAPIError("Project license needs review")
    return {"full_name": case.repo, "id": case.repo_id, "visibility": "public", "private": False,
            "fork": False, "archived": False, "default_branch": "main", "language": "Python",
            "license": {"spdx_id": case.license_id}, "description": case.purpose}


def collect_window(case, window, pin, client, events, folder):
    start, end = WINDOWS[window]
    first, last = utc_instant(start), utc_instant(end)
    seen, included = set(), set()

    def fetch(url):
        response = client.request(url, events, PAGE_LIMIT + 1)
        if url == case.endpoint:
            return metadata(case, response)
        if isinstance(response, list):
            # Include bots and unlinked authors in this digest. Deduplicate before time filtering.
            for item in response:
                category, _ = classify_commit(item, case.repo_id, seen, first, last)
                if category in ("bot", "unlinked_author", "retained"):
                    included.add(item["sha"].lower())
        return response

    records, manifest = collect_commit_records(
        case.repo, start, end, pinned_sha=pin, fetch=fetch, per_page=PAGE_SIZE, max_pages=PAGE_LIMIT)
    content = b"".join(encode(r) for r in records)
    manifest.update(snapshot_sha256=sha256(content).hexdigest(), before_exclusions=sha_digest(included))
    save(folder / "records.jsonl", content)
    save(folder / "manifest.json", manifest)
    error = manifest.get("error")
    if manifest["coverage"] != "complete":
        error = error or manifest["coverage"]
    return records, error


def attempts(case, client, folder, kind, pin=None, *, prior=0):
    """A fresh v2 collector call resets page, seen SHAs, audit counts and retained rows."""
    require(0 <= prior < ATTEMPTS, "Invalid prior attempt count")
    for attempt in range(1, ATTEMPTS + 1 - prior):
        path = folder / f"{kind}-{attempt}"
        path.mkdir()
        events = []
        start = utc_now()
        try:
            if kind == "eligibility":
                result = metadata(case, client.request(case.endpoint, events, 1))
                save(path / "metadata.json", result)
                error = None
            else:
                result, error = collect_window(case, kind, pin, client, events, path)
        except GitHubAPIError as exc:
            result, error = None, str(exc)
        receipt = {"start": start, "end": utc_now(), "exit_code": int(bool(error)), "error": error,
                   "events": events, "kind": kind, "attempt": attempt, "pin": pin}
        save(path / "attempt.json", receipt)
        if not error:
            return attempt, result
        if not events or not events[-1]["retryable"]:
            break
    return attempt, None


def capture_case(case, client, folder, observe, history, *, prior_eligibility=0):
    folder.mkdir()
    status = {"repo": case.repo, "repo_id": case.repo_id, "attempts": {}, "start": utc_now()}
    before = client.total
    n, eligible = attempts(case, client, folder, "eligibility", prior=prior_eligibility)
    status["attempts"]["eligibility"] = n
    if eligible is None:
        status["error"] = "Eligibility failed"
    else:
        try:
            tip = tip_record(case, observe(case))
            save(folder / "tip.json", tip)
        except (ValueError, OSError, subprocess.SubprocessError):
            status["error"] = "Default branch observation failed"
        else:
            retained = {}
            for window in WINDOWS:
                n, records = attempts(case, client, folder, window, tip["sha"])
                status["attempts"][window] = n
                if records is not None:
                    retained[window] = {r["sha"]: r for r in records}
            if retained:
                try:
                    proof = inspect_history(history(case, tip["sha"]), tip["sha"], retained)
                    save(folder / "history.json", proof)
                    for w in retained:
                        attempt = folder / f"{w}-{status['attempts'][w]}"
                        if read(attempt / "manifest.json")["before_exclusions"] != proof["windows"][w]:
                            status["error"] = "Pre-exclusion digest mismatch"
                except (ValueError, OSError, subprocess.SubprocessError):
                    status["error"] = "Pinned Git history verification failed"
            if len(retained) < len(WINDOWS):
                status.setdefault("error", "Incomplete window acquisition")
    status.update(requests=client.total - before, end=utc_now(), exit_code=int("error" in status))
    require(prior_eligibility + status["requests"] <= CASE_LIMIT, "Case budget exceeded")
    save(folder / "status.json", status)
    return seal(folder)


def capture(root, client, observe, history, source, *, synthetic, recovery=None):
    """Write all four cases once. Archive independent evidence even on partial failure."""
    require(client.total == 0, "Start with a fresh request ledger")
    if synthetic:
        require(recovery is None, "Synthetic capture cannot use a recovery ledger")
    else:
        require(root == private_path(RECOVERY_CAPTURE) and recovery is not None
                and recovery["amendment"] == "E1.0-R1" and recovery["prior_requests"] == len(CASES),
                "Real capture requires the fixed destination and recovery ledger")
    root.mkdir(parents=True, exist_ok=False)
    run = {"source": source, "synthetic": synthetic, "start": utc_now(), "cases": {}}
    if recovery is not None:
        # Reserve the original requests before sending. Keep the offset even on early exit.
        save(root / "recovery.json", recovery)
        run["recovery"] = recovery
        client.total = recovery["prior_requests"]
    prior = client.total
    for case in CASES:
        run["cases"][case.repo] = capture_case(
            case, client, root / case.name, observe, history, prior_eligibility=int(not synthetic))
    failed = any(read(root / c.name / "status.json")["exit_code"] for c in CASES)
    run.update(requests=client.total - prior, end=utc_now(), exit_code=int(failed))
    save(root / "run.json", run)
    save(root / "run.sha256", sha256(encode(run)).hexdigest().encode())
    return run
