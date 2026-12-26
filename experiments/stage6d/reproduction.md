# Reproducing and auditing Stage 6D

[Scientific report](README.md) · [Tables](tables.md) · [Aggregate JSON](results.json) · [S1.0 protocol](../../docs/supplementary_component_protocol.md)

## What can be checked with a clone?

From the project root, run the [aggregate verifier](../../scripts/verify_stage6d.py) with Python 3.11. It needs only the standard library and the tracked reports. It neither fits a model nor accesses private inputs.

```powershell
python -m scripts.verify_stage6d
```

The verifier reconstructs anonymous cell memberships from each available contingency table, counts pairs explicitly, applies the sample and margin gates and compares exact rational values with reported scores. It checks all contrasts against the unrounded scores, the three-way identity, B initialization statistics and historical A and C outcomes, including the common populations. It also checks group totals, attrition and singleton suppression. It cannot verify the original attribution, membership of cells or fit from the aggregates alone.

## Full offline procedure for an authorized custodian

The [design commit](https://github.com/HazemDaw/developer-activity-profiles/commit/3bd09a02630f50dd9d704e1698547901979a86ed) precedes the [execution revision](https://github.com/HazemDaw/developer-activity-profiles/commit/7b92f875315c665fb41f30e1b0ed7d8e09625529). The reporting revision adds the aggregate verifier, tests and documentation. Use the reporting revision for the complete instructions. The analysis files and dependency pins are identical to the execution revision.

Use the existing pinned environment at the project root. Both recorded processes used Windows, Python 3.11.5, NumPy 2.3.5, SciPy 1.16.3, scikit-learn 1.7.2, joblib 1.5.2 and threadpoolctl 3.6.0. No live API, GitHub token or remote checkout of study repositories is needed. The Git metadata of this project is required by the existing provenance routine.

The following directories must remain in ignored storage, with their original inventories and receipts.

| Relative directory | Required evidence |
| --- | --- |
| `data/stage5b-v1/` | Original 31 inventory entries and SHA256SUMS, including source records, pinned tips, manifests and verified windows |
| `data/extended-e1/e1-stage6b3-20261220/` | 14 files from the original failed campaign and ledger |
| `data/extended-e1/e1-stage6b3-r1/` | 51 recovery files including both windows for each additional case, history audits and receipts |

The [driver](../../scripts/stage6d.py) checks original checksums, published references, pinned coverage evidence and the existing [replication audit](../../scripts/verify_stage6b3b.py). It invokes the original provenance and validation functions. Source fingerprints cover the original package and experiment code. The supplementary implementation resides under `scripts/` so the original inventory remains unchanged. Only tracked source and published text allow CRLF to LF normalization. Archive checks use exact bytes.

Each process first reconstructs the original methods, their sensitivities and the public and unsuppressed E1.0 comparisons in memory. It requires the complete Stage 5C reports, Stage 6A comparison, Stage 6B.4 raw aggregate digest and disclosure-filtered results to agree. The [supplement](../../scripts/component_comparison.py) fits B on the W1 counts in the same tables, checks the measures independently and reconstructs the one-dimensional centers and predictions from scalar logs. Each method uses a shared set of numeric keys per comparison. The guards for the original methods remain active after adding B.

The driver repeats the archive audit even on analysis failure. A mismatch prevents output. Never rewrite a source receipt or fingerprint to pass this check. Use two new output names in a trusted checkout. Existing output paths are refused. The commands below assume an activated, pinned environment and two unused example filenames.

```powershell
$env:LOKY_MAX_CPU_COUNT = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
python -m pip check
if ($LASTEXITCODE) { throw 'Dependency check failed' }
python -m unittest discover -s tests -v
if ($LASTEXITCODE) { throw 'Offline tests failed' }
python -m scripts.stage6d --out data/stage6d/repeat-a.json
if ($LASTEXITCODE) { throw 'First replay failed' }
python -m scripts.stage6d --out data/stage6d/repeat-b.json
if ($LASTEXITCODE) { throw 'Second replay failed' }
python -c "from pathlib import Path as P; import hashlib; a,b=[P('data/stage6d/repeat-'+s+'.json').read_bytes() for s in 'ab']; ref=P('experiments/stage6d/results.json').read_bytes().replace(b'\r\n',b'\n'); print(hashlib.sha256(a).hexdigest()); raise SystemExit(0 if a==b==ref else 1)"
if ($LASTEXITCODE) { throw 'Aggregate bytes differ' }
python -m scripts.verify_stage6d
```

## Recorded results on 22 December 2026

| Check | Observed outcome |
| --- | --- |
| First process | 10:38:40–10:38:44 UTC, `s1-a.json`, exit 0 |
| Second process | 10:38:48–10:38:52 UTC, `s1-b.json`, exit 0 |
| Revision and evidence | Clean [`be204f7`](https://github.com/HazemDaw/developer-activity-profiles/commit/7b92f875315c665fb41f30e1b0ed7d8e09625529) for both. All three archive checks passed before and after each process. Original source checks, case audits, scores and prior results matched. |
| Deterministic output | 85,926 bytes in each aggregate, identical to each other and to the UTF-8 LF publication. SHA-256 `2e80b8fd39c7e2fa7d4aeea335f9e18df62d1ebc9688635997939ea894b767b1` |
| Temporal arithmetic | 47 eligible scores among 72 method entries across the four populations per case. A and B each contributed 17, C contributed 13. |
| Contrasts | 17 B − A, 13 C − B and 13 C − A. All 13 complete triples reconciled exactly as fractions. Maximum absolute floating-point residual 5.55 × 10⁻¹⁷, below 10⁻¹². |
| Initialization of B | 50 eligible comparisons among 60 planned. All 50 matched the reference. Flask accounted for the ten unavailable comparisons. |
| Local software validation | No broken dependencies. All 144 tests passed on the reporting revision, including 16 Stage 6D synthetic and guard tests. |

Scores were checked against exact contingency arithmetic during replay and by separate explicit pair enumeration on the released counts. The counts above include repeated observations and identical sensitivity populations. They do not represent independent replications.

The JSON omits account keys, rows, commit records and private receipts. Group sizes and paired transitions remain available even for failed gates. B parameter and group-median displays are suppressed where a method has a singleton in the relevant window. The pandas W1 suppression includes complementary values. No derived account-level dataset was released. The archive-dependent procedure still needs a separate authorized independent reviewer.
