# Stage 5C · Primary empirical results

**18 December 2026 · [Protocol v1.0](../../docs/empirical_study_design.md) · [Frozen dataset](../stage5b_v1.json)**

Among the ten returning pytest accounts, the two-cluster grouping had higher temporal agreement than the commit-count split. The adjusted Rand index (ARI) was **0.2941 for K-Means and −0.1329 for volume**, a difference of **+0.4270**. Flask had one W1 account and yielded no valid comparison. The study therefore estimates agreement for one small returning sample. It cannot establish a general advantage for either method.

The primary analysis used the four original snapshots under the recorded authorization. The [Flask report](flask.json), [pytest report](pytest.json) and [coverage audit](coverage.json) contain aggregate results only. The first two files are the unedited outputs of the existing stability command. No protocol change, replacement sample or sensitivity analysis was used.

## Observed activity

W1 was `[2026-06-01T00:00:00Z, 2026-07-27T00:00:00Z)`. W2 was `[2026-07-27T00:00:00Z, 2026-09-21T00:00:00Z)`. Each window covers 56 days by UTC committer time. Each case was analyzed separately.

C counts retained commits, D counts distinct recorded UTC dates, C/D is the account's commits per recorded date and M counts multi-parent commits. Medians use all eligible accounts in each row. C/D is computed for each account before taking the median.

| Case | Window | Commits | Accounts | One commit | Repeat | Median C | Median D | Median C/D | Median M |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Flask | W1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |
| Flask | W2 | 17 | 3 | 1 | 2 | 2 | 1 | 2 | 0 |
| pytest | W1 | 143 | 32 | 19 | 13 | 1 | 1 | 1 | 0 |
| pytest | W2 | 177 | 30 | 19 | 11 | 1 | 1 | 1 | 0 |

| Case | W1 only | W2 only | Returning | Returning / W1 | Returning / W2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Flask | 0 | 2 | 1 | 1/1 (100%) | 1/3 (33.33%) |
| pytest | 22 | 20 | 10 | 10/32 (31.25%) | 10/30 (33.33%) |

### Flask · Inconclusive for both methods

Only one count and one feature vector were present in W1. The volume comparator needs two distinct counts. K-Means needs at least two accounts with distinct standardized vectors. Neither method could be fitted. There is no cutoff, fitted transformation, centroid, group assignment, group median, cross-tabulation, paired group total or transition matrix for either window. W2 cannot supply a missing W1 fit.

The single returner also falls below the minimum of ten. Both ARIs and their difference are omitted. The 100% W1 return rate describes a denominator of one.

### pytest · Both fits available

All 32 W1 accounts contributed to fitting, including the 22 absent from W2. The models were applied to all 30 W2 accounts. Only after assignment were returning accounts matched by numeric repository and author ID.

**Volume.** The most balanced tie-preserving cutoff was **t = 1**. There were 19 accounts at the cutoff in each window. Group 0 contains C ≤ 1 and group 1 contains C > 1. The fitted split coincides with the single versus repeat descriptive reference in this case.

**K-Means.** Both natural-log features varied in W1. The fit used scikit-learn 1.7.2, Lloyd iterations, Euclidean distance, k = 2, k-means++ initialization, 20 starts and seed 42. The W1 means, population standard deviations and standardized centroids below are rounded for display. The CLI used full precision. Centroids remain in W1 lexicographic order and exact distance ties go to group 0.

| W1 quantity | ln(D) | ln(C/D) |
| --- | ---: | ---: |
| Mean before standardization | 0.386480463597 | 0.222470761645 |
| Population SD | 0.676320125232 | 0.463143846941 |
| Standardized centroid 0 | −0.359449082333 | −0.281634276014 |
| Standardized centroid 1 | 1.941025044599 | 1.520825090474 |

#### Group sizes and medians in original units

| Window | Method | Group | Accounts | C | D | C/D | M |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| W1 | Volume | 0 | 19 | 1 | 1 | 1 | 0 |
| W1 | Volume | 1 | 13 | 3 | 2 | 1.5 | 0 |
| W1 | K-Means | 0 | 27 | 1 | 1 | 1 | 0 |
| W1 | K-Means | 1 | 5 | 8 | 4 | 2.3333 | 2 |
| W2 | Volume | 0 | 19 | 1 | 1 | 1 | 0 |
| W2 | Volume | 1 | 11 | 3 | 2 | 2 | 0 |
| W2 | K-Means | 0 | 26 | 1 | 1 | 1 | 0 |
| W2 | K-Means | 1 | 4 | 34.5 | 11.5 | 3.5227 | 11 |

#### Within-window cross-tabulations

| Window | Volume group | K-Means 0 | K-Means 1 | Total |
| --- | --- | ---: | ---: | ---: |
| W1 | 0 | 19 | 0 | 19 |
| W1 | 1 | 8 | 5 | 13 |
| W2 | 0 | 19 | 0 | 19 |
| W2 | 1 | 7 | 4 | 11 |

All single-commit accounts were assigned to K-Means group 0. Repeat accounts were split between the two clusters in both windows. The cross-tabs alone cannot show whether two accounts with the same exact C received different labels.

## Temporal evaluation · pytest

The same ten returning accounts enter both matrices. Rows are frozen W1 assignments and columns are frozen W2 assignments. The last row of each matrix gives paired W2 totals.

| Volume | W2 group 0 | W2 group 1 | W1 total |
| --- | ---: | ---: | ---: |
| W1 group 0 | 2 | 0 | 2 |
| W1 group 1 | 5 | 3 | 8 |
| **W2 total** | **7** | **3** | **10** |

| K-Means | W2 group 0 | W2 group 1 | W1 total |
| --- | ---: | ---: | ---: |
| W1 group 0 | 5 | 0 | 5 |
| W1 group 1 | 2 | 3 | 5 |
| **W2 total** | **7** | **3** | **10** |

Both windows were complete and both fits were available. Each paired margin has at least two accounts, with the smaller W1 volume group exactly at that minimum. Empty transition cells are allowed. Five accounts changed volume group and two changed K-Means group. ARI is invariant to relabeling, so these changes must be read from the tables.

| Comparison | Exact independent check | ARI or difference |
| --- | ---: | ---: |
| Volume W1 vs W2 | −44/331 | −0.132931 |
| K-Means W1 vs W2 | 5/17 | 0.294118 |
| K-Means minus volume | 2403/5627 | +0.427048 |

**Why the ARIs differ.** Ten accounts form 45 unordered pairs. For each method, 14 pairs shared a group in both windows. In W1 the number of pairs sharing a group was 29 for volume and 20 for K-Means. In W2 it was 24 for each. Under the fixed-margin chance model the expected overlap is therefore 29 × 24 / 45 ≈ 15.47 for volume and 20 × 24 / 45 ≈ 10.67 for K-Means. The observed 14 lies below the first expectation and above the second. These margins explain why the same overlap produces scores of opposite sign. The difference uses unrounded scores.

## Independent coverage verification

Both Git histories were checked **before** the offline experiment. The pinned tips were [Flask](https://github.com/pallets/flask/commit/49943b5a94413a530761350f04e896f76e8d620e) and [pytest](https://github.com/pytest-dev/pytest/commit/8b0f186316f578f82ccc844a5202e94817b1a5ae). Each temporary bare clone contained the complete reachable commit ancestry. The Git object filter omitted file trees and blobs. No history depth or date restriction was applied to traversal.

| Case | Reachable commits | Window | Git before exclusions | API before exclusions | Bots | Unlinked | Retained | SHA set differences |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Flask | 5,566 | W1 | 1 | 1 | 0 | 0 | 1 | 0 |
| Flask | 5,566 | W2 | 17 | 17 | 0 | 0 | 17 | 0 |
| pytest | 18,027 | W1 | 171 | 171 | 24 | 4 | 143 | 0 |
| pytest | 18,027 | W2 | 207 | 207 | 28 | 2 | 177 | 0 |

Using Git 2.56.0.windows.4, the check ran `git clone --bare --filter=tree:0 --no-tags --revision=<pin> <public-remote> <temporary-directory>`. It verified HEAD, rejected shallow histories, and read `git --no-replace-objects rev-list --timestamp --parents <pin>` inside each clone with lazy fetching disabled. Every parent was present. Counts matched a separate `rev-list --count`. Local filtering compared the committer epoch to the half-open UTC intervals. Retained timestamps matched exactly.

Flask's original audit had no exclusions, so its original retained SHA sets directly establish the pre-exclusion sets. The single W1 commit is confirmed. For pytest, the original private snapshots omit the identities of excluded commits. The verification replayed only the same two and three pinned pages in memory with the saved bounds and page size. Both pre-exclusion SHA sets matched Git exactly. Reapplying identity exclusions reproduced the archived retained sets, linked account IDs, parent counts and exclusion totals. All other exclusions were zero. No replay data entered the experiment.

## Scientific limitations

- Agreement applies to returners in one purposively selected case. Only 10 of 32 W1 pytest accounts returned. The thresholds are feasibility checks with no power guarantee. Small changes in membership could materially change the estimates.
- C equals D × (C/D), so the groupings share information. The fixed two-cluster Euclidean model does not establish natural developer types. The difference is descriptive and supports no causal, predictive or population-wide claim.
- UTC committer dates reflect integration workflows. Commits reachable from a later tip omit private work, review-only contributions and work elsewhere. Accounts can be shared or aliases. The study contains no independent expertise, productivity or subjective-trait measures.

## Implementation limits and reproducibility

- The private [Stage 5B archive](../README.md#private-archive-and-offline-replay) is required for account-level replay. A clone alone supplies the published aggregates and synthetic tests. The original workspace lacked Git metadata. Four private run records and all six source digests per run were checked against [the collection revision](https://github.com/HazemDaw/developer-activity-profiles/commit/6b53de60805282f1aae1ccfb8a4748465ef048fd). The 31-file archive inventory matched. The verifier checks the original Python source bytes, so use LF line endings.
- The pytest pre-exclusion comparison uses a pinned API replay because the original audit stored exclusion counts only. Later GitHub attribution can change. Coverage is confined to the pinned histories.
- Repeating the same seed checks determinism in this environment. It provides no evidence about initialization or merge sensitivity. [Stage 6A](../stage6a/README.md) evaluated both sensitivities separately. The independent assignment check uses the rounded published centers and flags ambiguous distances. No assignment was ambiguous here.

Run from the project root using the [pinned packages](../../pyproject.toml). The original runs used Python 3.12.14 on Windows with `LOKY_MAX_CPU_COUNT=1`. Verify the archive inventory first. Use fresh output names under ignored `data/` on every replay. The following commands show the original invocations.

```text
python -m nir_devprofiles stability --w1 data/stage5b-v1/flask/w1.jsonl --w2 data/stage5b-v1/flask/w2.jsonl --out data/stage5c-v1/flask-1.json
python -m nir_devprofiles stability --w1 data/stage5b-v1/flask/w1.jsonl --w2 data/stage5b-v1/flask/w2.jsonl --out data/stage5c-v1/flask-2.json
python -m nir_devprofiles stability --w1 data/stage5b-v1/pytest/w1.jsonl --w2 data/stage5b-v1/pytest/w2.jsonl --out data/stage5c-v1/pytest-1.json
python -m nir_devprofiles stability --w1 data/stage5b-v1/pytest/w1.jsonl --w2 data/stage5b-v1/pytest/w2.jsonl --out data/stage5c-v1/pytest-2.json
python -m experiments.stage5c_verify
```

Compare both fresh JSON files for each repository with each other and with the corresponding published report. SHA-256 values refer to UTF-8 bytes with LF endings.

| Report | Both independent CLI executions |
| --- | --- |
| Flask | `29490913744299049671f361a6e3d15f2d73751e3b1050a5c080c4bb098f3881` |
| pytest | `1343730d55374faf9c00630b4db2cd52746b6db48a48efee4fa8a7b011747e10` |

The [independent verifier](../stage5c_verify.py) checks the published reports against the original snapshots. It reconstructs features, the tie-preserving cutoff, scaling, nearest-center assignments, medians, cross-tabs and transitions. It checks each centroid against the mean of the standardized W1 rows assigned to it. It counts unordered account pairs only after checking eligibility and uses exact rational arithmetic for ARI. It does not refit K-Means.
