"""Offline replay of four independent, sealed E1.0 cases."""
from hashlib import sha256

from experiments.stage5b_validate import require
from nir_devprofiles.github_api import GitHubAPIError

from .analysis import compare, partial, tally
from .config import CASES, encode, inventory, read, save, seal, utc_now, verify
from .verify import checked_run, validate_case


def replay_once(root, dest, run):
    dest.mkdir()
    reports = {}
    calls = 0
    invalid = []
    for case in CASES:
        folder = root / case.name
        checksum = run["cases"][case.repo]
        try:
            windows, audits, reasons = validate_case(folder, case, checksum)
            calls += read(folder / "status.json")["requests"]
        except (ValueError, KeyError, TypeError, AttributeError, OSError, OverflowError, GitHubAPIError):
            reports[case.repo] = {"status": "inconclusive", "reasons": ["Archive validation failed"]}
            invalid.append(case.repo)
            continue
        if reasons:
            report, private = partial(case, windows)
            report.update(status="inconclusive", reasons=reasons)
        else:
            report, private = compare(case, windows)
            scored = "kmeans_minus_volume" in report["primary"]["temporal"]
            report["status"] = "evaluated" if scored else "inconclusive"
        save(dest / f"{case.name}.private.json", private)
        verify(folder, checksum)
        reports[case.repo] = {**report, "audits": audits}
    require(invalid or calls == run["requests"], "Run request count differs")
    output = {"protocol": "E1.0", "synthetic": run["synthetic"], "cases": reports,
              "primary_tally": tally(reports)}
    save(dest / "aggregates.json", output)
    return invalid


def replay(root, out, source, *, synthetic):
    """No acquisition fallback. Compare both independent passes, including assignment audits."""
    run = checked_run(root, source, synthetic)
    out.mkdir(parents=True, exist_ok=False)
    start = utc_now()
    first, second = out / "first", out / "second"
    invalid = replay_once(root, first, run)
    require(replay_once(root, second, run) == invalid and inventory(first) == inventory(second),
            "Non-deterministic offline replay")
    require(checked_run(root, source, synthetic) == run, "Archive receipt changed")
    result = (first / "aggregates.json").read_bytes()
    receipt = {"source": source, "start": start, "end": utc_now(), "invalid_cases": invalid,
               "exit_code": int(bool(invalid or run["exit_code"])),
               "capture_sha256": sha256(encode(run)).hexdigest(),
               "aggregate_sha256": sha256(result).hexdigest()}
    save(out / "receipt.json", receipt)
    verify(out, seal(out))
    return receipt
