"""Read-only reproduction of the Stage 6B.3b coverage release. No network or fits."""
from collections import Counter

from experiments.replication.config import (
    CASES, FAILED_CAPTURE, PROJECT, RECOVERY_CAPTURE, WINDOWS, private_path, provenance, read,
)
from experiments.replication.recovery import prior_ledger
from experiments.replication.verify import checked_run, validate_case
from experiments.stage5b_validate import require
from nir_devprofiles.github_api import utc_instant


CAPTURE_REVISION = "7e1c7dc5566a0b5402127bc60b292b4903baf69d"
REPORT = PROJECT / "experiments" / "stage6b3b" / "coverage.json"


def describe(windows):
    """Call only with the two verified windows of one case."""
    summaries, ids = {}, {}
    for w in WINDOWS:
        rows = windows[w]
        counts = Counter(row["author_id"] for row in rows)
        ids[w] = set(counts)
        singles = sum(n == 1 for n in counts.values())
        summaries[w] = {"accounts": len(counts), "single": singles, "repeat": len(counts) - singles,
                        "multi_parent": sum(row["parent_count"] > 1 for row in rows)}
    left, right = ids["w1"], ids["w2"]
    returning = len(left & right)
    return summaries, {
        "w1_only": len(left - right), "w2_only": len(right - left), "returning": returning,
        "returning_percent_w1": round(100 * returning / len(left), 2) if left else None,
        "returning_percent_w2": round(100 * returning / len(right), 2) if right else None,
        "minimum_ten_met": returning >= 10,
    }


def check_receipts(folder, status, expected_calls):
    """Check the observed no-retry campaign, including all metadata calls."""
    require(status["exit_code"] == 0 and status["attempts"] == dict.fromkeys(expected_calls, 1),
            "This release requires exactly one successful attempt for each operation")
    previous = utc_instant(status["start"])
    for kind, calls in expected_calls.items():
        attempt = read(folder / f"{kind}-1" / "attempt.json")
        start, end = utc_instant(attempt["start"]), utc_instant(attempt["end"])
        require(previous <= start <= end <= utc_instant(status["end"])
                and len(attempt["events"]) == calls, "Unexpected attempt order or traffic")
        require(all(start.timestamp() <= e["time"] <= end.timestamp() and e["status"] == 200
                    and e["retryable"] is False for e in attempt["events"]), "Unexpected event")
        previous = end
    require(sum(expected_calls.values()) == status["requests"], "Case traffic mismatch")


def audit():
    source = provenance(["Stage 6B.3b offline verification"])
    failed, root = private_path(FAILED_CAPTURE), private_path(RECOVERY_CAPTURE)
    ledger = prior_ledger(failed, source)
    run = checked_run(root, source, synthetic=False)
    require(run["recovery"] == ledger and run["exit_code"] == 0
            and run["source"]["code_revision"] == CAPTURE_REVISION and not run["source"]["dirty"]
            and run["source"]["command"] == ["python", "-m", "experiments.replication", "capture",
                                             RECOVERY_CAPTURE, "--collection-authorized",
                                             "--recovery-authorized"], "Unexpected R1 campaign")
    cases = {}
    previous = utc_instant(run["start"])
    for case in CASES:
        folder = root / case.name
        windows, audits, reasons = validate_case(folder, case, run["cases"][case.repo])
        require(not reasons and windows.keys() == WINDOWS.keys(), "Missing verified window")
        status = read(folder / "status.json")
        require(previous <= utc_instant(status["start"]) <= utc_instant(status["end"])
                <= utc_instant(run["end"]), "Unexpected case order")
        previous = utc_instant(status["end"])
        calls = {"eligibility": 1, **{w: audits[w]["pages_fetched"] + 1 for w in WINDOWS}}
        check_receipts(folder, status, calls)
        proof = read(folder / "history.json")
        summaries, paired = describe(windows)
        for w in WINDOWS:
            # validate_case compared count and SHA-256 against the independent pinned graph.
            summaries[w].update(audits[w], git_pre_exclusion=proof["windows"][w]["count"])
        overlap = len({r["sha"] for r in windows["w1"]} & {r["sha"] for r in windows["w2"]})
        require(overlap == 0, "Cross-window overlap")
        cases[case.repo] = {"new_requests": status["requests"], "reachable": proof["reachable"],
                            "retained_sha_overlap": overlap, "windows": summaries, **paired}
    require(checked_run(root, source, synthetic=False) == run and prior_ledger(failed, source) == ledger,
            "Receipt changed during audit")
    return {"protocol": "E1.0", "amendment": "E1.0-R1", "source_revision": CAPTURE_REVISION,
            "start_utc": run["start"], "end_utc": run["end"], "previous_requests": ledger["prior_requests"],
            "new_requests": run["requests"], "cumulative_requests": ledger["prior_requests"] + run["requests"],
            "cases": cases}


if __name__ == "__main__":
    require(audit() == read(REPORT), "Published coverage differs from sealed evidence")
    print("Both ledgers, all four cases and all eight verified windows match the published aggregates.")
