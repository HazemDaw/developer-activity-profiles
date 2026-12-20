# Stage 6B.3 · Replication collection and coverage audit

**20 December 2026 · [Protocol E1.0](../../docs/extended_empirical_study_design.md) · [Aggregate record](coverage.json) · [Research log](../../docs/research_log.md)**

**No replication window could be observed.** The collector recorded a terminal TLS failure on each of the four repository eligibility requests. It received no HTTP status for any of them. The cases remain inconclusive for coverage. Sample feasibility is unknown in every case.

## What was observed

The [acquisition revision](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/28096083cbd2d0d521ed5c1b8267e64b526b9638) included the student's collection authorization. One capture started at 16:20:29 UTC and ended at 16:20:30 UTC with exit code 1. Its ledger contains four requests, all for eligibility, zero retries and zero commit-page requests. No study HEAD advertisements or Git history transfers occurred. The separate preflight quota check returned HTTP 200. The server-side quota cost of the failed attempts is unknown.

The [transport](../replication/transport.py) distinguishes retryable interruptions from other TLS errors. All four events recorded `TLS failure` with `retryable=false`. The [E1.0 stopping rules](../../docs/extended_empirical_study_design.md#proposed-collection-budget) preclude a new attempt when the cause cannot be established. The driver preserved the failures. No credential swap, verification override, new capture or case replacement followed. A later certificate-verified handshake to the API host succeeded without sending an HTTP request. This cannot identify the original cause. The receipts do not distinguish a certificate error from other terminal TLS errors.

## Window accounting

W1 covers `[2026-06-01T00:00:00Z, 2026-07-27T00:00:00Z)` and W2 covers `[2026-07-27T00:00:00Z, 2026-09-21T00:00:00Z)`. E1.0 allows 100 rows per page and 100 pages per window. Zeros below count pages or records actually received by the collector. Dashes denote unobserved quantities. No inference about repository activity follows from the zeros.

| Repository | Window | Coverage | Pages | Received | Exclusions | Retained | Eligible | Single | Repeat | Multi-parent |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| django/django | W1 | Not attempted | 0 | 0 | — | — | — | — | — | — |
| django/django | W2 | Not attempted | 0 | 0 | — | — | — | — | — | — |
| pandas-dev/pandas | W1 | Not attempted | 0 | 0 | — | — | — | — | — | — |
| pandas-dev/pandas | W2 | Not attempted | 0 | 0 | — | — | — | — | — | — |
| numpy/numpy | W1 | Not attempted | 0 | 0 | — | — | — | — | — | — |
| numpy/numpy | W2 | Not attempted | 0 | 0 | — | — | — | — | — | — |
| scikit-learn/scikit-learn | W1 | Not attempted | 0 | 0 | — | — | — | — | — | — |
| scikit-learn/scikit-learn | W2 | Not attempted | 0 | 0 | — | — | — | — | — | — |

All seven exclusion counts are unavailable for every window. These cover missing SHA, duplicate, invalid committer date, out of window, unlinked author, bot and malformed record. No window manifests or retained snapshots exist. Earlier eligibility metadata cannot establish an immutable observation tip.

| Repository | W1 only | W2 only | Returning | Returning / W1 | Returning / W2 | Minimum of ten |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| django/django | — | — | — | — | — | Unknown |
| pandas-dev/pandas | — | — | — | — | — | Unknown |
| numpy/numpy | — | — | — | — | — | Unknown |
| scikit-learn/scikit-learn | — | — | — | — | — | Unknown |

There was no evidence for independent parent traversal, pre-exclusion SHA reconciliation, timestamp and parent-count validation, page arithmetic or cross-window SHA disjointness. Zero of eight windows are verified. No sample can proceed to Stage 6B.4.

## Reproduce the failure audit offline

Use the original private directory under ignored `data/extended-e1/e1-stage6b3-20261220/` and the [pinned packages](../../pyproject.toml) in this checkout. Keep all private receipts and checksums outside Git. The archive has 14 files totaling 5,790 bytes. The run receipt covers four case inventories. Those cover eight individual attempt and status records. The remaining file is the top-level checksum. The 13 successful checks establish integrity of the failure records only.

From the project root run the following Python with assertions enabled. It reads the sealed archive and checks the published accounting. It makes no network calls, fits no models and writes nothing. Do not invoke capture or empirical replay to reproduce this report.

```python
from hashlib import sha256
import json
from pathlib import Path
from experiments.replication.config import CASES, WINDOWS, private_path, provenance, read, verify
from experiments.replication.verify import checked_run, validate_case

root = private_path("e1-stage6b3-20261220")
source = provenance(["Stage 6B.3 offline validation"])
run = checked_run(root, source, synthetic=False)
assert not run["source"]["dirty"] and run["exit_code"] == 1
assert run["source"]["code_revision"] == "28096083cbd2d0d521ed5c1b8267e64b526b9638"
result = {"protocol": "E1.0", "source_revision": run["source"]["code_revision"],
          "start_utc": run["start"], "end_utc": run["end"],
          "acquisition_requests": run["requests"], "cases": {}}
request_ids = []
checks = 1  # checked_run verified the top-level receipt.
for case in CASES:
    folder, digest = root / case.name, run["cases"][case.repo]
    windows, audits, reasons = validate_case(folder, case, digest)
    assert not windows and not audits and reasons == ["Eligibility check failed"]
    status = read(folder / "status.json")
    assert status["attempts"] == {"eligibility": 1} and status["requests"] == 1
    assert status["exit_code"] == 1
    index = read(folder / "checksums.json")
    assert set(index) == {"eligibility-1/attempt.json", "status.json"}
    for name, expected in index.items():
        assert sha256((folder / name).read_bytes()).hexdigest() == expected
    checks += len(index) + 1
    receipt = read(folder / "eligibility-1/attempt.json")
    event, = receipt["events"]
    assert receipt["pin"] is None and receipt["exit_code"] == 1
    assert receipt["error"] == event["error"] == "TLS failure"
    assert event["retryable"] is False and "status" not in event
    request_ids.append(event["request"])
    result["cases"][case.repo] = {
        "eligibility": receipt["error"], "requests": status["requests"], "retries": 0,
        "windows": {w: {"coverage": "not_attempted", "pages": 0, "received": 0,
                        "verified": False, "exclusions": None, "retained": None,
                        "accounts": None, "single": None, "repeat": None, "multi_parent": None}
                    for w in WINDOWS},
        "sha_overlap": None, "w1_only": None, "w2_only": None, "returning": None,
        "returning_percent_w1": None, "returning_percent_w2": None,
        "sample_feasibility": "unknown"
    }
    verify(folder, digest)
assert sorted(request_ids) == list(range(1, run["requests"] + 1))
assert checked_run(root, source, synthetic=False) == run
files = [p for p in root.rglob("*") if p.is_file()]
assert len(files) == checks + 1
result["archive"] = {"files": len(files), "bytes": sum(p.stat().st_size for p in files),
                     "checksums_verified": checks}
published = json.loads(Path("experiments/stage6b3/coverage.json").read_bytes())
assert result == published
print("Coverage report matches the private receipts.", result["archive"])
```

## Decision for review

Preserve the current archive. Review the terminal TLS diagnostics and any proposed recovery under E1.0 before considering more study access. A subsequent run would require a separately authorized decision with prior attempts and any protocol amendment documented. No empirical model, ARI or sensitivity result was produced for these cases.
