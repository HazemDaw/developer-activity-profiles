# Stage 6A · Sensitivity analysis and empirical robustness

**20 December 2026** · [Frozen protocol v1.0](../../docs/empirical_study_design.md#prespecified-secondary-analyses) · [Stage 5C](../stage5c/README.md) · [Aggregate JSON](results.json)

**The pytest W1 partition was stable across the ten specified initializations. Temporal robustness to merge exclusion remains unresolved.** Removing multi-parent commits reduced the number of pytest returners from ten to nine. Both methods then fell below the prespecified minimum. Flask had only one eligible W1 account throughout.

The student authorized these secondary analyses of the four original snapshots. The primary models retain seed 42. There was no new collection, case replacement or protocol amendment.

## Temporal comparisons at a glance

Rows of each matrix are W1 groups 0 and 1. Columns are W2 groups 0 and 1 in frozen W1 order. The difference is K-Means ARI minus volume ARI, calculated before rounding. A dash means no eligible score or no available matrix. Each method requires complete windows, an available fit, at least ten paired accounts and at least two in each group in both paired partitions. A zero cell is permissible.

| Case and fitted rules | Paired population | n | Volume matrix | K-Means matrix | Volume ARI | K-Means ARI | Difference |
| --- | --- | ---: | --- | --- | ---: | ---: | ---: |
| Flask, primary and excluded | Own and common | 1 | — | — | — | — | — |
| pytest, Stage 5C primary | Own | 10 | `[[2,0],[5,3]]` | `[[5,0],[2,3]]` | −0.132931 | 0.294118 | +0.427048 |
| pytest, merges excluded | Own | 9 | `[[2,0],[4,3]]` | `[[5,0],[1,3]]` | — | — | — |
| pytest, primary | Common | 9 | `[[2,0],[4,3]]` | `[[4,0],[2,3]]` | — | — | — |
| pytest, merges excluded | Common | 9 | `[[2,0],[4,3]]` | `[[5,0],[1,3]]` | — | — | — |

For pytest the primary paired sizes were 2/8 → 7/3 for volume and 5/5 → 7/3 for K-Means. On the common nine the sizes were 2/7 → 6/3 for volume under both rules, 4/5 → 6/3 for primary K-Means and 5/4 → 6/3 for refitted K-Means. Every paired margin meets the group minimum. **Sample size alone** prevents scoring the nine. There is no estimate of the change in temporal ARI.

For Flask a single W1 count and vector preclude both fits. Its one returner also fails the sample rule. Neither window has assigned groups, group medians, within-window tables or transitions. All Flask temporal comparisons are inconclusive.

## A · Initialization on all eligible W1 accounts

Each refit used the primary W1 rows in numeric account order, the same natural-log transformation and W1 population scaling, two Euclidean clusters, k-means++, 20 starts, Lloyd iterations and a single native thread. Each ARI compares the refit with seed 42 on exactly the same W1 accounts. W2 membership plays no role.

| pytest seed | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| W1 ARI | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All **10/10** comparisons qualified on 32 pytest accounts. Minimum, maximum and mean were 1. Population SD over valid seeds was 0. Every reference-by-refit table was `[[27,0],[0,5]]`. This also rules out a label swap, which ARI alone would miss. No seed was selected from these results.

Flask had **0/10** valid comparisons. No refit was attempted because the one-account W1 has no seed-42 partition and fails the ten-account minimum. Range, mean and SD are undefined. The seed results measure repeatability on one fixed sample. Only the temporal tables measure agreement across windows.

## B · Excluding multi-parent commits

W1 was [1 June, 27 July 2026) and W2 was [27 July, 21 September 2026), at midnight UTC on the committer clock. For each repository and window, remove every commit with more than one parent before rebuilding features. An account with no remaining commits disappears. Fit each method on the remaining W1 accounts before matching anyone. Apply the new W1 cutoff, scaling and centroids unchanged in W2.

### Eligibility and coverage

Arrows run from primary to excluded. Single and repeat count accounts with exactly one and at least two retained commits, respectively.

| Case | Window | Retained | Removed | Eligible | Single | Repeat | Returning / eligible |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Flask | W1 | 1 → 1 | 0 | 1 → 1 | 1 → 1 | 0 → 0 | 100% → 100% |
| Flask | W2 | 17 → 12 | 5 | 3 → 3 | 1 → 1 | 2 → 2 | 33.33% → 33.33% |
| pytest | W1 | 143 → 107 | 36 | 32 → 31 | 19 → 18 | 13 → 13 | 31.25% → 29.03% |
| pytest | W2 | 177 → 121 | 56 | 30 → 28 | 19 → 17 | 11 → 11 | 33.33% → 32.14% |

| Case | W1 only | Returning | W2 only |
| --- | ---: | ---: | ---: |
| Flask | 0 → 0 | 1 → 1 | 2 → 2 |
| pytest | 22 → 22 | 10 → 9 | 20 → 19 |

Medians below are in **(C, D, C/D, M)** order. C counts retained commits, D distinct UTC committer dates, C/D commits per recorded date and M multi-parent commits. Each account contributes its own ratio. All-account medians were (1, 1, 1, 0) in both pytest windows and Flask W1 under both rules. Flask W2 changed from (2, 1, 2, 0) to (2, 1, 1.8, 0).

### pytest fits and groups

The volume cutoff remained 1. Group 0 contains C ≤ 1 and group 1 contains C > 1. The numbers at the cutoff were 19 → 18 in W1 and 19 → 17 in W2. Both K-Means columns varied in both fits. In (ln D, ln(C/D)) order the excluded W1 means were (0.356072, 0.225578), population SDs (0.608485, 0.447460) and standardized centers (−0.307357, −0.264889) and (2.074662, 1.787999). Rounding is for display. The [JSON](results.json) retains both fits and the exact aggregate medians.

| Window | Method | Group | Accounts | Primary medians | Excluded medians |
| --- | --- | ---: | ---: | --- | --- |
| W1 | Volume | 0 | 19 → 18 | (1, 1, 1, 0) | (1, 1, 1, 0) |
| W1 | Volume | 1 | 13 → 13 | (3, 2, 1.5, 0) | (3, 2, 1.5, 0) |
| W1 | K-Means | 0 | 27 → 27 | (1, 1, 1, 0) | (1, 1, 1, 0) |
| W1 | K-Means | 1 | 5 → 4 | (8, 4, 2.3333, 2) | (16.5, 4.5, 2.3333, 0) |
| W2 | Volume | 0 | 19 → 17 | (1, 1, 1, 0) | (1, 1, 1, 0) |
| W2 | Volume | 1 | 11 → 11 | (3, 2, 2, 0) | (3, 2, 2, 0) |
| W2 | K-Means | 0 | 26 → 24 | (1, 1, 1, 0) | (1, 1, 1, 0) |
| W2 | K-Means | 1 | 4 → 4 | (34.5, 11.5, 3.5227, 11) | (22, 6, 3.3846, 0) |

Volume-by-K-Means tables for **all** eligible accounts changed from `[[19,0],[8,5]]` to `[[18,0],[9,4]]` in W1 and from `[[19,0],[7,4]]` to `[[17,0],[7,4]]` in W2. Medians describe each fit's own members. The increase in one W1 group median can occur when the group changes even though filtering cannot increase any individual count.

## C · Holding the returning population fixed

Filtering can remove returners but cannot add them. The common set retained 1/1 Flask and 9/10 pytest primary returners. Attrition was 0% and 10% respectively. Both intersections retained 100% of the excluded run's returners. We selected previously assigned labels, without any refitting, and checked both methods separately under each rule.

- **Composition.** Restricting the primary pytest fit to the nine common accounts reduced the volume 1 → 0 transition count from five to four and the K-Means 0 → 0 count from five to four. No labels were recomputed in this step.
- **Assignments.** On those same nine accounts the two volume classifications matched in each window. One K-Means label changed from 1 to 0 in W1. All W2 K-Means labels matched. This comparison combines the effects of changed features and changed fitted parameters. It cannot isolate either effect.

| Method | W1 primary × excluded | W2 primary × excluded |
| --- | --- | --- |
| Volume | `[[2,0],[0,7]]` | `[[6,0],[0,3]]` |
| K-Means | `[[4,0],[1,4]]` | `[[6,0],[0,3]]` |

These are same-window comparisons. Group numbers follow the cutoff or each fit's lexicographic centroid order and carry no ranking of people.

## Interpretation for the paper and presentation

Report the primary difference alongside the ten-account denominator and the loss of eligibility under merge exclusion. The direction of the primary difference cannot be confirmed or reversed by the secondary temporal comparisons. The fixed-seed and varying-seed checks answer different questions. Neither establishes statistical significance or general superiority.

Only returners contribute to temporal scores. Public reachable commits omit work elsewhere, and committer dates depend on integration practices. Removing multi-parent commits cannot detect all squash or rebase workflows. C equals D × (C/D), so the groupings share information. The two purposively selected cases, small groups and short windows limit generalization. There are no independent measurements of professional expertise, productivity or subjective characteristics.

**Additional repositories would strengthen the evidence** if a prospectively specified replication included independent cases with varied integration practices and enough returners. They would allow a check of whether the result recurs elsewhere. Preserve these cases, including all inconclusive comparisons. Any expansion requires a separate student-approved design, transparent sampling before observing scores and separate reporting. No extra cases are needed to report v1.0 honestly. Discuss the scope and theoretical treatment with Sergey before expanding it.

## Offline reproduction

Use the [private archive layout](../README.md#private-archive-and-offline-replay) and [pinned packages](../../pyproject.toml). From the repository root, activate the prepared environment. The desktop runs used Python 3.11.5 on Windows, scikit-learn 1.7.2 and `LOKY_MAX_CPU_COUNT=1`. No token or network is needed. A clone alone supports the synthetic tests. Use fresh output filenames under ignored `data/stage6a/` each time.

```powershell
$env:LOKY_MAX_CPU_COUNT = "1"
python -m unittest discover -s tests -v
python -m experiments.stage6a --out data/stage6a/replay-1.json
python -m experiments.stage6a --out data/stage6a/replay-2.json
python -c "from pathlib import Path as P; a,b=[P(f'data/stage6a/replay-{i}.json').read_bytes() for i in (1,2)]; assert a==b==P('experiments/stage6a/results.json').read_bytes().replace(b'\r\n',b'\n')"
```

The [driver](__main__.py) verifies all 31 archived checksums before and after each run. It checks the source records, pinned tips, coverage audits, bounds and SHA disjointness. It checks the [Stage 5C report digests](../stage5c/README.md#implementation-limits-and-reproducibility) and requires the complete primary replay to match before accepting secondary results. Only tracked text is compared with LF line endings. Archive checks are byte-exact. No private inputs are rewritten.

The [analysis](sensitivity.py) checks eligible ARIs independently using [exact pair counting](../stage5c_verify.py). For the primary pytest results this gives −44/331, 5/17 and a difference of 2403/5627. The ten eligible seed comparisons each give 1. Scores are omitted whenever the gate fails. Both final offline runs matched the published UTF-8 LF JSON byte for byte, SHA-256 `6dd5ee84164e1b2c22bb8c1446451686435d39982c79cd459ae73d2b5d72b2bd`.
