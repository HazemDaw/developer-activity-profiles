# Study data and offline checks

## Stage 6B.4 · Offline replication · 21 December 2026

The [scientific report](stage6b4/README.md) compares six cases in two distinct study groups. Three of the four replications qualified for both scores. The [tables](stage6b4/tables.md), [public aggregates](stage6b4/results.json) and [verification procedure](stage6b4/reproduction.md) preserve the pandas exclusions and the NumPy direction change. All four offline passes agreed byte for byte.

## Stage 6B.3b · Controlled acquisition recovery · 21 December 2026

The [coverage audit and offline instructions](stage6b3b/README.md) and [aggregate JSON](stage6b3b/coverage.json) record eight verified windows. The [four original failures](stage6b3/README.md) and [non-study diagnostics](stage6b3a/README.md) remain separate. The authorized acquisition is complete. Do not restart or run empirical replay without a new decision.

## Stage 6A · Sensitivity analyses · 20 December 2026

The [comparison and replay instructions](stage6a/README.md) and [aggregate results](stage6a/results.json) cover initialization, merge exclusion and the common returning population. All ten pytest W1 refits matched the primary partition. Nine pytest accounts returned after exclusion, below the temporal minimum. Flask remained inconclusive.

## Stage 5C · Primary experiment · 18 December 2026

The [scientific summary](stage5c/README.md) reports the independent history check, W1 fits, W2 assignments and paired comparisons. Flask was inconclusive. The ten pytest returners met both methods' gates. See the machine-readable [Flask](stage5c/flask.json), [pytest](stage5c/pytest.json) and [coverage](stage5c/coverage.json) reports. The [replay instructions](stage5c/README.md#implementation-limits-and-reproducibility) use the unchanged private Stage 5B inputs.

## Stage 5B · Dataset v1 · 18 December 2026

All four queries completed under [protocol v1.0](../docs/empirical_study_design.md). The [aggregate JSON](stage5b_v1.json) records the cases, pins, UTC retrieval times, padded API queries, exclusion counts and account coverage. The counts below describe linked GitHub accounts within each case. Stage 5B covered collection and validation only.

| Case | Window | Coverage | Pages | Received | Bot | Unlinked | Retained | Accounts | Multi-parent commits | One commit | Repeat |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Flask | W1 | Complete | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| Flask | W2 | Complete | 1 | 17 | 0 | 0 | 17 | 3 | 5 | 1 | 2 |
| pytest | W1 | Complete | 2 | 171 | 24 | 4 | 143 | 32 | 36 | 19 | 13 |
| pytest | W2 | Complete | 3 | 207 | 28 | 2 | 177 | 30 | 56 | 19 | 11 |

All other exclusion categories were zero in every window (missing SHA, duplicate, invalid date, out of window and invalid record). No retained rows had an unknown account type or missing author date. The last two columns count accounts with exactly one or at least two retained commits. Multi-parent commits remain in the primary data.

| Case | W1 only | W2 only | Returning | Returning / W1 | Returning / W2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Flask | 0 | 2 | 1 | 1/1 (100%) | 1/3 (33.33%) |
| pytest | 22 | 20 | 10 | 10/32 (31.25%) | 10/30 (33.33%) |

Flask W1 has one eligible account. This leaves too little variation for either W1 fit and too few returners for temporal scoring. Pytest reaches the minimum of ten returners exactly. The Stage 5B intersections were descriptive counts only. Stage 5C checked the group-size and partition conditions after fitting on all eligible W1 rows.

Complete coverage means the pinned query reached a short page within the cap. Public reachable commits omit other work. An account may be shared or one person may have multiple accounts. Recorded dates cannot establish actual working days or expertise. Small groups, especially Flask W1, can be identifiable by linking to public history. Avoid attaching individual examples or further breakdowns to the counts.

## Private archive and offline replay

The archive is local to the collection workspace in ignored `data/stage5b-v1/`. A Git clone or PR contains only the code and aggregates. Keep a private backup of this whole directory before moving, cleaning or replacing the workspace. A later API call can change account attribution even for an identical pin.

- Each of `flask/` and `pytest/` holds `tip.json`, `w1.jsonl`, `w2.jsonl`, their `.manifest.json` files and `.run.json` command records. The latter preserve start and end times, exit codes, verified source revision and source hashes.
- `replay-01/{flask,pytest}/` holds the first and repeat feature CSV and audit for each window. `SHA256SUMS` covers the 31 original archive files, including `replay-01/summary.json`. Keep this inventory private.
- The collection workspace lacked Git metadata, so the v2 manifests have a null `collector_revision`. The source files were checked against [merged main 6d8a89f](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/6d8a89f836932fc49ebdddcdb4a26ed764a0c08d) before collection. The separate command records preserve that provenance. The original manifests remain unchanged.

From the project root, check the archived inputs in Python 3.11 or 3.12. This reads no network data. Stop and investigate any missing file or digest mismatch before replay.

```python
from pathlib import Path
import hashlib

root = Path("data/stage5b-v1")
inventory = (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
if len(inventory) != 31:
    raise ValueError("Incomplete inventory")
for line in inventory:
    expected, name = line.split("  ", 1)
    if hashlib.sha256((root / name).read_bytes()).hexdigest() != expected:
        raise ValueError(f"Digest mismatch for {name}")
```

With the private archive present, use a fresh output directory for each [offline validation](stage5b_validate.py). The original run used `replay-01`. Compare the regenerated JSON with the published aggregate. Both commands should exit with code zero. The comparison allows Git checkout line-ending conversion.

```text
python -m experiments.stage5b_validate --root data/stage5b-v1 --out data/stage5b-v1/replay-02
python -c "from pathlib import Path; import sys; sys.exit(Path('data/stage5b-v1/replay-02/summary.json').read_text() != Path('experiments/stage5b_v1.json').read_text())"
```

The validator checks the saved tip advertisement, v2 coverage, checksum, record counts, exact clock bounds, query settings, repository identity and within-case SHA disjointness. It runs `python -m nir_devprofiles features` through the existing CLI entry point twice per complete snapshot with distinct destinations. It checks both audit hashes, CSV bytes and agreement with retained accounts and commit totals. Only an entirely verified four-window replay produces the release summary. Any failed or possibly truncated window retains its own audit and is ineligible for temporal comparison.

## Collection record

On 18 December 2026 UTC, `GET /repos/{owner}/{repo}` confirmed each canonical name, numeric ID, Python project purpose, public visibility, non-fork status and default branch. The [tip procedure](../docs/data_sampling_protocol.md#record-the-default-branch-tip) returned the symbolic `refs/heads/main` and full HEAD SHA together for each case. Both observations preceded all four queries.

| Case | Repository ID | HEAD observation (UTC) | Fixed SHA |
| --- | ---: | --- | --- |
| `pallets/flask` | 596892 | 2026-12-18T17:48:11.127962Z | `49943b5a94413a530761350f04e896f76e8d620e` |
| `pytest-dev/pytest` | 37489525 | 2026-12-18T17:48:13.372354Z | `8b0f186316f578f82ccc844a5202e94817b1a5ae` |

These are the original commands for audit. Use the saved snapshots for offline work. Any separately authorized retrieval must use a fresh path, the same recorded SHA even if HEAD has moved, and the same bounds and page settings. Preserve every attempt and compare it with the original before interpreting differences.

```text
git ls-remote --symref https://github.com/pallets/flask.git HEAD
git ls-remote --symref https://github.com/pytest-dev/pytest.git HEAD
python -m nir_devprofiles collect --repo pallets/flask --sha 49943b5a94413a530761350f04e896f76e8d620e --since 2026-06-01T00:00:00Z --until 2026-07-27T00:00:00Z --per-page 100 --max-pages 10 --out data/stage5b-v1/flask/w1.jsonl
python -m nir_devprofiles collect --repo pallets/flask --sha 49943b5a94413a530761350f04e896f76e8d620e --since 2026-07-27T00:00:00Z --until 2026-09-21T00:00:00Z --per-page 100 --max-pages 10 --out data/stage5b-v1/flask/w2.jsonl
python -m nir_devprofiles collect --repo pytest-dev/pytest --sha 8b0f186316f578f82ccc844a5202e94817b1a5ae --since 2026-06-01T00:00:00Z --until 2026-07-27T00:00:00Z --per-page 100 --max-pages 10 --out data/stage5b-v1/pytest/w1.jsonl
python -m nir_devprofiles collect --repo pytest-dev/pytest --sha 8b0f186316f578f82ccc844a5202e94817b1a5ae --since 2026-07-27T00:00:00Z --until 2026-09-21T00:00:00Z --per-page 100 --max-pages 10 --out data/stage5b-v1/pytest/w2.jsonl
```

The v2 collector pads API bounds by one second and applies the exact half-open UTC committer interval locally. The first interval is 1 June to 27 July 2026, the second 27 July to 21 September 2026, all boundaries at midnight. Both cover 56 days. The account key is the repository ID and linked author ID. Cases remain separate.

## Synthetic checks

The student froze [study protocol v1.0](../docs/empirical_study_design.md) on 2026-12-15 for the Research Project. No study-window data were collected or inspected during the freeze. These examples test software with invented records.

| Offline check | Replay instructions | Expected aggregate |
| --- | --- | --- |
| Stage 4A volume cutoff | [Generate and compare](../README.md#replay-the-synthetic-stage-4a-volume-comparison) | [Synthetic volume report](stage4a_synthetic_report.json) |
| Stage 4B frozen assignment and ARI | [Generate and compare](../README.md#replay-synthetic-stage-4b-stability) | [Synthetic stability report](stage4b_synthetic_report.json) |

Run from the repository root with the pinned dependencies. Reuse each generated pair with a fresh output name for the second run. Compare the JSON bytes to each other and to the corresponding example. The full offline suite checks these replays. The synthetic seven-day windows are independent of the two 56-day study windows.

Keep generated snapshots, manifests and account-level tables under ignored `data/`. Publish only reviewed, non-identifying aggregates. No empirical analysis is implied by these synthetic checks.
