"""Validate one sealed E1.0 case without contacting GitHub or the Git remote."""
from hashlib import sha256
import json

from experiments.stage5b_validate import EXCLUSIONS, require
from nir_devprofiles.github_api import API_VERSION, SHA, positive_id, query_bounds, utc_instant
from nir_devprofiles.volume import window_provenance

from .acquire import metadata
from .config import (
    ATTEMPTS, CASES, CASE_LIMIT, FAILED_CAPTURE, PAGE_LIMIT, PAGE_SIZE, REQUEST_LIMIT, WINDOWS,
    private_path, read, verify,
)
from .history import tip_record
from .transport import GIT_CA_SHA256


def check_recovery(root, run):
    """Reconcile the cumulative request IDs as well as each new case's local counts."""
    ledger = run["recovery"]
    prior = private_path(FAILED_CAPTURE)
    require(not run["synthetic"] and ledger == read(root / "recovery.json")
            and ledger["amendment"] == "E1.0-R1" and ledger["prior_requests"] == len(CASES)
            and ledger["prior_run_sha256"] == sha256((prior / "run.json").read_bytes()).hexdigest()
            == (prior / "run.sha256").read_text("ascii")
            and ledger["profile"] == "git-windows" and ledger["ca_sha256"] == GIT_CA_SHA256
            and len(CASES) + run["requests"] <= REQUEST_LIMIT, "Invalid recovery ledger")
    total = len(CASES)
    for case in CASES:
        folder = root / case.name
        status = read(folder / "status.json")
        counts = status["attempts"]
        require(counts["eligibility"] == 1 and status["requests"] < CASE_LIMIT,
                "Recovery case budget exceeded")
        before = total
        for kind in ("eligibility", *WINDOWS):
            n = counts.get(kind, 0)
            require(0 <= n <= ATTEMPTS, "Invalid recovery attempt count")
            for attempt in range(1, n + 1):
                receipt = read(folder / f"{kind}-{attempt}" / "attempt.json")
                for event in receipt["events"]:
                    total += 1
                    require(event["request"] == total, "Recovery request sequence differs")
        require(total - before == status["requests"], "Recovery request count differs")
    require(total == len(CASES) + run["requests"], "Recovery total differs")


def checked_run(root, source, synthetic):
    content = (root / "run.json").read_bytes()
    require(sha256(content).hexdigest() == (root / "run.sha256").read_text("ascii"),
            "Capture receipt checksum mismatch")
    run = json.loads(content)
    require(run["synthetic"] is synthetic and set(run["cases"]) == {c.repo for c in CASES},
            "Unexpected study or cases")
    for field in ("protocol", "reviewed_revision", "protocol_sha256", "source_sha256", "dependencies"):
        require(run["source"][field] == source[field], "Protocol, code or package mismatch")
    require(utc_instant(run["start"]) <= utc_instant(run["end"])
            and 0 <= run["requests"] <= REQUEST_LIMIT, "Invalid run totals")
    require(("recovery" in run) == (root / "recovery.json").exists(), "Missing recovery receipt")
    if "recovery" in run:
        check_recovery(root, run)
    return run


def check_attempts(folder, kind, n, pin, start, end):
    require(type(n) is int and 1 <= n <= ATTEMPTS, "Attempt budget exceeded")
    count = 0
    retry_after = None
    for attempt in range(1, n + 1):
        path = folder / f"{kind}-{attempt}"
        receipt = read(path / "attempt.json")
        events = receipt["events"]
        require(receipt["kind"] == kind and receipt["attempt"] == attempt and receipt["pin"] == pin
                and start <= utc_instant(receipt["start"]) <= utc_instant(receipt["end"]) <= end
                and receipt["exit_code"] == int(bool(receipt["error"])), "Invalid attempt receipt")
        require(len(events) <= (1 if kind == "eligibility" else PAGE_LIMIT + 1),
                "Request budget exceeded")
        count += len(events)
        if retry_after is not None and events:
            require(events[0]["time"] >= retry_after, "Premature retry")
        if attempt < n:
            require(receipt["error"] and events and events[-1]["retryable"], "Unpermitted retry")
            retry_after = events[-1]["not_before"]
            require(retry_after >= events[-1]["time"] + 60, "Insufficient retry delay")
            start = utc_instant(receipt["end"])
        if not receipt["error"]:
            require(events and all(e.get("status") == 200 and not e["retryable"] for e in events),
                    "Missing successful requests")
    return path, receipt, count


def check_window(case, window, pin, manifest, content, proof, requests):
    m = manifest
    repo_id, sha, start, end = window_provenance(m)
    expected = {"repo": case.repo, "repository_endpoint": case.endpoint,
                "commits_endpoint": case.endpoint + "/commits", "default_branch_at_retrieval": "main",
                "api_version": API_VERSION, "page_limit": PAGE_LIMIT,
                "start_utc": WINDOWS[window][0], "end_utc": WINDOWS[window][1],
                "query": {"sha": pin, "per_page": PAGE_SIZE, **query_bounds(start, end)}}
    require((repo_id, sha) == (case.repo_id, pin) and all(m[k] == v for k, v in expected.items()),
            "Case, bounds or pin mismatch")
    require(requests == m["pages_fetched"] + 1, "Request count differs from page audit")
    require(sha256(content).hexdigest() == m["snapshot_sha256"], "Snapshot checksum mismatch")
    counts = m["counts"]
    require(set(counts) == {*EXCLUSIONS, "retained"}, "Unexpected exclusions")
    require(proof["pin"] == pin and proof["reachable"] > 0
            and proof["windows"][window] == m["before_exclusions"]
            and m["before_exclusions"]["count"] == counts["retained"] + counts["unlinked_author"]
            + counts["bot"], "Unverified Git coverage")
    records, seen = [], set()
    for line in content.splitlines():
        row = json.loads(line)
        require(set(row) == {"repo_id", "author_id", "sha", "committed_at", "authored_at",
                             "author_type", "parent_count"}, "Invalid row schema")
        require(positive_id(row["author_id"]) and positive_id(row["repo_id"])
                and row["repo_id"] == repo_id and row["author_type"] in ("Organization", "User", None)
                and type(row["parent_count"]) is int and row["parent_count"] >= 0
                and row["committed_at"].endswith("Z") and start <= utc_instant(row["committed_at"]) < end
                and SHA.fullmatch(row["sha"]) and row["sha"] == row["sha"].lower()
                and row["sha"] not in seen, "Invalid retained record")
        if row["authored_at"] is not None:
            utc_instant(row["authored_at"])
        seen.add(row["sha"])
        records.append(row)
    require(len(records) == counts["retained"]
            and sum(r["author_type"] is None for r in records) == m["retained_unknown_type"]
            and sum(r["authored_at"] is None for r in records) == m["retained_missing_author_date"],
            "Row audit mismatch")
    return records


def diagnostics(m):
    """Only allow known counts and fixed status strings in a public report."""
    counts = m["counts"]
    numeric = ("pages_fetched", "received", "retained_unknown_type", "retained_missing_author_date")
    require(all(type(m[k]) is int and m[k] >= 0 for k in numeric)
            and m["coverage"] in ("failed", "possibly_truncated", "complete")
            and set(counts) == {*EXCLUSIONS, "retained"}
            and all(type(n) is int and n >= 0 for n in counts.values())
            and sum(counts.values()) == m["received"], "Invalid exclusion audit")
    return {k: m[k] for k in ("coverage", "counts", *numeric)}


def validate_case(folder, case, checksum):
    verify(folder, checksum)
    status = read(folder / "status.json")
    require(status["repo"] == case.repo and status["repo_id"] == case.repo_id, "Wrong case")
    start, end = utc_instant(status["start"]), utc_instant(status["end"])
    attempts = status["attempts"]
    path, receipt, count = check_attempts(folder, "eligibility", attempts["eligibility"], None, start, end)
    if receipt["error"] or "w1" not in attempts:
        require(status["requests"] == count, "Request count differs")
        return {}, {}, ["Eligibility check failed" if receipt["error"] else "Default branch unavailable"]
    metadata(case, read(path / "metadata.json"))
    tip = read(folder / "tip.json")
    expected = tip_record(case, "\n".join(tip["advertisement"]))
    expected["observed_at"] = tip["observed_at"]
    observed = utc_instant(tip["observed_at"])
    require(expected == tip and utc_instant(receipt["end"]) <= observed <= end, "Invalid tip record")
    proof = read(folder / "history.json") if (folder / "history.json").exists() else None
    windows, audits, reasons = {}, {}, []
    for w in WINDOWS:
        path, receipt, calls = check_attempts(folder, w, attempts[w], tip["sha"], observed, end)
        count += calls
        m = read(path / "manifest.json")
        audits[w] = diagnostics(m)
        if receipt["error"]:
            reason = "Acquisition failed"
            if m["coverage"] == "possibly_truncated":
                reason = "Full final page"
            elif m["counts"]["invalid_record"]:
                reason = "Malformed records"
            elif receipt["events"] and receipt["events"][-1].get("status") in (403, 429):
                reason = "Access or rate-limit failure"
            reasons.append(f"{w}: {reason}")
        elif proof is None:
            reasons.append(f"{w}: pinned history unavailable")
        elif proof["windows"][w] != m["before_exclusions"]:
            reasons.append(f"{w}: Git and API pre-exclusion SHA sets disagree")
        else:
            require(utc_instant(receipt["start"]) <= utc_instant(m["retrieved_at"])
                    <= utc_instant(receipt["end"]), "Inconsistent query time")
            windows[w] = check_window(case, w, tip["sha"], m, (path / "records.jsonl").read_bytes(),
                                      proof, len(receipt["events"]))
        audits[w]["verified"] = w in windows
    require(count == status["requests"] <= CASE_LIMIT, "Case request count differs")
    if len(windows) == 2:
        require({r["sha"] for r in windows["w1"]}.isdisjoint(r["sha"] for r in windows["w2"]),
                "Window overlap")
    return windows, audits, reasons
