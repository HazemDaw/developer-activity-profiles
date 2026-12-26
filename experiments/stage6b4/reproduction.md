# Reproducing the offline E1.0 analysis

[Scientific report](README.md) · [Results and sensitivities](tables.md) · [Read-only verifier](../../scripts/verify_stage6b4.py)

## Inputs and software

The experiment used [authorization revision 2b4f059](https://github.com/HazemDaw/developer-activity-profiles/commit/4f5190ebad2a070851007d9b69e519ed02451c3b) on 21 December 2026 after [PR #18](https://github.com/HazemDaw/developer-activity-profiles/commit/b85756caaadee200ca156d7a007b9377931b50ae). Use the reporting revision for the additional verification scripts. All fingerprinted acquisition and analysis files are identical to the [acquisition revision](https://github.com/HazemDaw/developer-activity-profiles/commit/aa1bd0adfa2ea4881feb063f75e4cc017a14dafa). The reporting code lives under `scripts/` so the frozen source inventory stays intact.

Use the existing pinned environment at the project root. The observed environment was Python 3.11.5 on Windows, NumPy 2.3.5, SciPy 1.16.3, scikit-learn 1.7.2, joblib 1.5.2 and threadpoolctl 3.6.0. See [dependency pins](../../pyproject.toml). The reviewed [replay](../replication/replay.py) is offline. No GitHub token, remote Git access or live API request is needed.

Both sealed private directories are required under ignored `data/extended-e1/`. The original `e1-stage6b3-20261220` records four terminal eligibility failures. The recovery `e1-stage6b3-r1` has 41 new requests, 45 cumulative. They remain distinct archives. The prior checksums, four case inventories, source and protocol fingerprints, original recovery linkage, numbered request events and all eight verified windows must match the [published input audit](../stage6b3b/README.md). Never regenerate missing receipts, change fingerprints or recapture data to make an audit pass.

## Two fresh invocations

The commands below are for an authorized local custodian with the sealed archives. Use two unused names for the outputs. The recorded run used `e1-6b4-20261221-a` and `e1-6b4-20261221-b`. The verifier takes these directory names as arguments and reads all four passes. No output directory can be reused.

```powershell
$env:LOKY_MAX_CPU_COUNT = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
python -m pip check
if ($LASTEXITCODE) { throw 'Dependency check failed' }
python -m scripts.verify_stage6b3b
if ($LASTEXITCODE) { throw 'Input check failed' }
python -m experiments.replication replay e1-stage6b3-r1 repeat-6b4-a
if ($LASTEXITCODE) { throw 'First replay failed' }
python -m experiments.replication replay e1-stage6b3-r1 repeat-6b4-b
if ($LASTEXITCODE) { throw 'Second replay failed' }
python -m scripts.verify_stage6b4 repeat-6b4-a repeat-6b4-b
if ($LASTEXITCODE) { throw 'Replication audit failed' }
python -m scripts.verify_stage6b3b
if ($LASTEXITCODE) { throw 'Input recheck failed' }
python -m unittest discover -s tests -v
```

A checkout without the archives can run all 128 synthetic and software tests, including the [separate audit tests](../../tests/test_stage6b4.py). A public checkout cannot reproduce the empirical measurements by itself. GitHub CI only runs offline software checks.

## Observed verification results

| Check | Result |
| --- | --- |
| Original and recovery evidence | All 14 and 51 files matched their respective private backup inventories before and after the experiment. Both ledgers and the published eight-window coverage were reproduced. |
| First invocation | 13:49:50–13:49:52 UTC, exit 0, two passes, no invalid cases |
| Second invocation | 13:49:54–13:49:55 UTC, exit 0, two passes, no invalid cases |
| Determinism | All four aggregate outputs were byte-identical. All four repository-specific private feature and label files matched their counterparts byte for byte across passes. Operational receipts include different output names and times. |
| Raw aggregate SHA-256 | `681caed4faafaf609196d9f5af662699ccfecf3e510a89d8158727d06a40e7eb` |
| [Public JSON](results.json) SHA-256, UTF-8 with LF | `573a5e2d6a0dd53b8c964133a4650428b6ba813773cea7273cf010bebb333b47` |
| Arithmetic | 28 eligible temporal ARIs across 32 method entries, and 30 eligible initialization ARIs across 40 entries, all reproduced. The four temporal and ten initialization omissions were required by the pandas margins. These counts include deliberately repeated comparisons. |

The full aggregate output stays private because one W1 K-Means group contains a single account. Publishing its group medians or centroid would disclose its measurements. The other center is also withheld because standardized W1 centers have weighted mean zero. The public JSON marks those fields as withheld in both pandas runs. The verifier applies the same disclosure rule only after validating the complete original. The private tables and aggregate files are available locally in the restricted archive. Raw snapshots, assignment files, account IDs and private receipts must never be staged.

## Independent checks

1. **Inputs and leakage.** The [frozen fitting path](../stage6a/sensitivity.py) calculates the W1 cutoff and fits K-Means before constructing W2 measures. In a separate W1-only check, the frozen `partial` routine received only the W1 records. It reproduced every W1 summary, model display and seed table. Repeating the frozen fits with just the saved unlabeled W1 measures for both variants reproduced all eight fitted rules and the resulting W1 and W2 labels. No fitting took place on paired intersections.
2. **Features and assignments.** The [verification script](../../scripts/verify_stage6b4.py) independently counts commits and distinct UTC dates from validated private rows and rebuilds the filtered population. It derives the tie-preserving cutoff, log means and population SDs, and recovers centers from the W1 partition. It checks the rounded parameter display within an absolute tolerance of 10⁻¹⁰, using independently reconstructed unrounded values to verify nearest-center assignments. All assignments, counts, medians, within-window tables, paired transitions, margins, attrition and same-window changes agreed exactly.
3. **Exact ARI.** The [frozen verifier](../replication/analysis.py) uses unordered pairs and exact fractions. A second implementation uses ordered pairs. For a table of n accounts define T = n(n−1). Sum x(x−1) over row totals, column totals and cell counts to get A, B and J respectively. For eligible tables, ARI = 2(TJ − AB) / (T(A + B) − 2AB). Integer arithmetic and rational division matched every reported score after conversion to binary float. The separate audit classified directions using exact rational differences and reproduced the tally. Exact fractions are shown in the [temporal tables](tables.md#temporal-transitions).
4. **Sensitivity checks.** For seeds 0–9 the verifier checked reference margins, reference-by-refit tables, feasibility and summary statistics. For common returners it reselected the already assigned rows in each run, checking every transition and same-window reassignment. For three zero-merge repositories it required exact agreement between original and filtered private rows and full aggregate reports.

The primary tally excludes the original v1.0 cases. The six-case table reads those cases from the existing [Flask](../stage5c/flask.json) and [pytest](../stage5c/pytest.json) results. Their original study inputs were left untouched.
