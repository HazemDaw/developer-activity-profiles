# Numerical tables for the supplementary comparison

[Scientific report](README.md) · [S1.0](../../docs/supplementary_component_protocol.md) · [Machine-readable results](results.json) · [Reproduction](reproduction.md)

Flask and pytest are the original v1.0 cases. The other four cases belong to E1.0. All rows describe S1.0 replay of those separate populations. A denotes the count threshold, B denotes log-count K-Means and C denotes the two-coordinate profile. In formulas C also denotes the commit count. A dash means that the estimate, fit or measurement is unavailable or withheld as explained below. It never substitutes a zero.

## Temporal scores and differences

“Full” uses the original inclusion rule and its own returners. “Filtered” excludes multi-parent commits in both windows and uses the resulting returners. “On common” uses each fit's original assignments on the intersection. No fit uses this intersection. All three methods use the same n within a row. Subtraction precedes display rounding.

### Full

| Repository | n | ARI A | ARI B | ARI C | B − A | C − B | C − A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Flask | 1 | — | — | — | — | — | — |
| pytest | 10 | −0.132931 | 0.294118 | 0.294118 | +0.427048 | 0.000000 | +0.427048 |
| Django | 17 | 0.532967 | −0.062500 | 0.381282 | −0.595467 | +0.443782 | −0.151685 |
| pandas | 13 | 0.076316 | 1.000000 | — | +0.923684 | — | — |
| NumPy | 21 | 0.211268 | 0.142157 | 0.237057 | −0.069111 | +0.094900 | +0.025790 |
| scikit-learn | 19 | 0.588826 | 1.000000 | 0.298605 | +0.411174 | −0.701395 | −0.290221 |

### Filtered

| Repository | n | ARI A | ARI B | ARI C | B − A | C − B | C − A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Flask | 1 | — | — | — | — | — | — |
| pytest | 9 | — | — | — | — | — | — |
| Django | 17 | 0.532967 | −0.062500 | 0.381282 | −0.595467 | +0.443782 | −0.151685 |
| pandas | 13 | 0.076316 | 1.000000 | — | +0.923684 | — | — |
| NumPy | 19 | 0.591656 | 0.086939 | 0.185603 | −0.504717 | +0.098665 | −0.406053 |
| scikit-learn | 19 | 0.588826 | 1.000000 | 0.298605 | +0.411174 | −0.701395 | −0.290221 |

### Full on common

| Repository | n | ARI A | ARI B | ARI C | B − A | C − B | C − A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Flask | 1 | — | — | — | — | — | — |
| pytest | 9 | — | — | — | — | — | — |
| Django | 17 | 0.532967 | −0.062500 | 0.381282 | −0.595467 | +0.443782 | −0.151685 |
| pandas | 13 | 0.076316 | 1.000000 | — | +0.923684 | — | — |
| NumPy | 19 | 0.237628 | 0.087438 | 0.179012 | −0.150190 | +0.091574 | −0.058616 |
| scikit-learn | 19 | 0.588826 | 1.000000 | 0.298605 | +0.411174 | −0.701395 | −0.290221 |

### Filtered on common

| Repository | n | ARI A | ARI B | ARI C | B − A | C − B | C − A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Flask | 1 | — | — | — | — | — | — |
| pytest | 9 | — | — | — | — | — | — |
| Django | 17 | 0.532967 | −0.062500 | 0.381282 | −0.595467 | +0.443782 | −0.151685 |
| pandas | 13 | 0.076316 | 1.000000 | — | +0.923684 | — | — |
| NumPy | 19 | 0.591656 | 0.086939 | 0.185603 | −0.504717 | +0.098665 | −0.406053 |
| scikit-learn | 19 | 0.588826 | 1.000000 | 0.298605 | +0.411174 | −0.701395 | −0.290221 |

### Reasons for unavailable comparisons

- Flask has one W1 account, one count value, no usable two-cluster fit and one returner under both inclusion rules. Neither full nor common populations yield a score.
- pytest drops below ten returners after filtering. Both common comparisons and the filtered comparison have nine accounts. All three method scores are therefore omitted in those rows.
- pandas has one paired W1 member in group 1 of C. This prevents C, C − B and C − A in all four comparisons. A and B remain eligible.

## Population and group sizes

Each group column gives the counts in groups 0 and 1 across **all** eligible accounts. Single denotes one retained commit. The A cutoff is one commit whenever available in either variant. [Original coverage](../stage5b_v1.json) and [extension coverage](../stage6b3b/coverage.json) document the starting populations and exclusions.

| Case | Variant | Window | Commits | Accounts | Single | A 0/1 | B 0/1 | C 0/1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Flask | Full | W1 | 1 | 1 | 1 | — | — | — |
| Flask | Full | W2 | 17 | 3 | 1 | — | — | — |
| Flask | Filtered | W1 | 1 | 1 | 1 | — | — | — |
| Flask | Filtered | W2 | 12 | 3 | 1 | — | — | — |
| pytest | Full | W1 | 143 | 32 | 19 | 19/13 | 27/5 | 27/5 |
| pytest | Full | W2 | 177 | 30 | 19 | 19/11 | 27/3 | 26/4 |
| pytest | Filtered | W1 | 107 | 31 | 18 | 18/13 | 27/4 | 27/4 |
| pytest | Filtered | W2 | 121 | 28 | 17 | 17/11 | 25/3 | 24/4 |
| Django | Full | W1 | 171 | 54 | 33 | 33/21 | 42/12 | 42/12 |
| Django | Full | W2 | 133 | 48 | 29 | 29/19 | 41/7 | 38/10 |
| Django | Filtered | W1 | 171 | 54 | 33 | 33/21 | 42/12 | 42/12 |
| Django | Filtered | W2 | 133 | 48 | 29 | 29/19 | 41/7 | 38/10 |
| pandas | Full | W1 | 377 | 62 | 48 | 48/14 | 54/8 | 61/1 |
| pandas | Full | W2 | 547 | 73 | 53 | 53/20 | 67/6 | 71/2 |
| pandas | Filtered | W1 | 377 | 62 | 48 | 48/14 | 54/8 | 61/1 |
| pandas | Filtered | W2 | 547 | 73 | 53 | 53/20 | 67/6 | 71/2 |
| NumPy | Full | W1 | 349 | 63 | 29 | 29/34 | 47/16 | 47/16 |
| NumPy | Full | W2 | 486 | 54 | 26 | 26/28 | 34/20 | 36/18 |
| NumPy | Filtered | W1 | 273 | 61 | 28 | 28/33 | 46/15 | 52/9 |
| NumPy | Filtered | W2 | 406 | 53 | 26 | 26/27 | 34/19 | 38/15 |
| scikit-learn | Full | W1 | 169 | 52 | 31 | 31/21 | 37/15 | 39/13 |
| scikit-learn | Full | W2 | 142 | 43 | 25 | 25/18 | 29/14 | 34/9 |
| scikit-learn | Filtered | W1 | 169 | 52 | 31 | 31/21 | 37/15 | 39/13 |
| scikit-learn | Filtered | W2 | 142 | 43 | 25 | 25/18 | 29/14 | 34/9 |

### Returning populations

| Case | Full n | Filtered n | Common n | Lost from full | Lost from filtered |
| --- | --- | --- | --- | --- | --- |
| Flask | 1 | 1 | 1 | 0 | 0 |
| pytest | 10 | 9 | 9 | 1 | 0 |
| Django | 17 | 17 | 17 | 0 | 0 |
| pandas | 13 | 13 | 13 | 0 | 0 |
| NumPy | 21 | 19 | 19 | 2 | 0 |
| scikit-learn | 19 | 19 | 19 | 0 | 0 |

## Temporal transitions

A matrix written a, b / c, d has W1 group 0 in the first row and group 1 in the second. Columns give W2 groups 0 and 1. Available matrices remain visible when their margins fail a scoring gate.

| Case | Population | n | A | B | C |
| --- | --- | --- | --- | --- | --- |
| Flask | Full | 1 | — | — | — |
| Flask | Filtered | 1 | — | — | — |
| Flask | Full on common | 1 | — | — | — |
| Flask | Filtered on common | 1 | — | — | — |
| pytest | Full | 10 | 2, 0 / 5, 3 | 5, 0 / 2, 3 | 5, 0 / 2, 3 |
| pytest | Filtered | 9 | 2, 0 / 4, 3 | 5, 0 / 1, 3 | 5, 0 / 1, 3 |
| pytest | Full on common | 9 | 2, 0 / 4, 3 | 4, 0 / 2, 3 | 4, 0 / 2, 3 |
| pytest | Filtered on common | 9 | 2, 0 / 4, 3 | 5, 0 / 1, 3 | 5, 0 / 1, 3 |
| Django | Full | 17 | 3, 1 / 1, 12 | 5, 1 / 7, 4 | 8, 1 / 2, 6 |
| Django | Filtered | 17 | 3, 1 / 1, 12 | 5, 1 / 7, 4 | 8, 1 / 2, 6 |
| Django | Full on common | 17 | 3, 1 / 1, 12 | 5, 1 / 7, 4 | 8, 1 / 2, 6 |
| Django | Filtered on common | 17 | 3, 1 / 1, 12 | 5, 1 / 7, 4 | 8, 1 / 2, 6 |
| pandas | Full | 13 | 3, 2 / 2, 6 | 7, 0 / 0, 6 | 11, 1 / 0, 1 |
| pandas | Filtered | 13 | 3, 2 / 2, 6 | 7, 0 / 0, 6 | 11, 1 / 0, 1 |
| pandas | Full on common | 13 | 3, 2 / 2, 6 | 7, 0 / 0, 6 | 11, 1 / 0, 1 |
| pandas | Filtered on common | 13 | 3, 2 / 2, 6 | 7, 0 / 0, 6 | 11, 1 / 0, 1 |
| NumPy | Full | 21 | 3, 2 / 3, 13 | 6, 3 / 3, 9 | 9, 3 / 2, 7 |
| NumPy | Filtered | 19 | 4, 0 / 2, 13 | 5, 3 / 3, 8 | 10, 4 / 1, 4 |
| NumPy | Full on common | 19 | 2, 1 / 3, 13 | 4, 3 / 3, 9 | 7, 3 / 2, 7 |
| NumPy | Filtered on common | 19 | 4, 0 / 2, 13 | 5, 3 / 3, 8 | 10, 4 / 1, 4 |
| scikit-learn | Full | 19 | 4, 1 / 1, 13 | 7, 0 / 0, 12 | 8, 0 / 4, 7 |
| scikit-learn | Filtered | 19 | 4, 1 / 1, 13 | 7, 0 / 0, 12 | 8, 0 / 4, 7 |
| scikit-learn | Full on common | 19 | 4, 1 / 1, 13 | 7, 0 / 0, 12 | 8, 0 / 4, 7 |
| scikit-learn | Filtered on common | 19 | 4, 1 / 1, 13 | 7, 0 / 0, 12 | 8, 0 / 4, 7 |

### Paired margins

Each cell gives W1 group 0/1 counts followed by W2 group 0/1 counts on the indicated paired sample.

| Case | Population | A paired | B paired | C paired |
| --- | --- | --- | --- | --- |
| Flask | Full | — | — | — |
| Flask | Filtered | — | — | — |
| Flask | Full on common | — | — | — |
| Flask | Filtered on common | — | — | — |
| pytest | Full | 2/8 → 7/3 | 5/5 → 7/3 | 5/5 → 7/3 |
| pytest | Filtered | 2/7 → 6/3 | 5/4 → 6/3 | 5/4 → 6/3 |
| pytest | Full on common | 2/7 → 6/3 | 4/5 → 6/3 | 4/5 → 6/3 |
| pytest | Filtered on common | 2/7 → 6/3 | 5/4 → 6/3 | 5/4 → 6/3 |
| Django | Full | 4/13 → 4/13 | 6/11 → 12/5 | 9/8 → 10/7 |
| Django | Filtered | 4/13 → 4/13 | 6/11 → 12/5 | 9/8 → 10/7 |
| Django | Full on common | 4/13 → 4/13 | 6/11 → 12/5 | 9/8 → 10/7 |
| Django | Filtered on common | 4/13 → 4/13 | 6/11 → 12/5 | 9/8 → 10/7 |
| pandas | Full | 5/8 → 5/8 | 7/6 → 7/6 | 12/1 → 11/2 |
| pandas | Filtered | 5/8 → 5/8 | 7/6 → 7/6 | 12/1 → 11/2 |
| pandas | Full on common | 5/8 → 5/8 | 7/6 → 7/6 | 12/1 → 11/2 |
| pandas | Filtered on common | 5/8 → 5/8 | 7/6 → 7/6 | 12/1 → 11/2 |
| NumPy | Full | 5/16 → 6/15 | 9/12 → 9/12 | 12/9 → 11/10 |
| NumPy | Filtered | 4/15 → 6/13 | 8/11 → 8/11 | 14/5 → 11/8 |
| NumPy | Full on common | 3/16 → 5/14 | 7/12 → 7/12 | 10/9 → 9/10 |
| NumPy | Filtered on common | 4/15 → 6/13 | 8/11 → 8/11 | 14/5 → 11/8 |
| scikit-learn | Full | 5/14 → 5/14 | 7/12 → 7/12 | 8/11 → 12/7 |
| scikit-learn | Filtered | 5/14 → 5/14 | 7/12 → 7/12 | 8/11 → 12/7 |
| scikit-learn | Full on common | 5/14 → 5/14 | 7/12 → 7/12 | 8/11 → 12/7 |
| scikit-learn | Filtered on common | 5/14 → 5/14 | 7/12 → 7/12 | 8/11 → 12/7 |

## Reassignment on common returners

These matrices compare the **same window** under the two inclusion rules. Rows give full assignments and columns give filtered assignments. Group labels follow each fit's ordering. A diagonal entry describes the same label under potentially different boundaries.

| Case | Window | Common n | A | B | C |
| --- | --- | --- | --- | --- | --- |
| Flask | W1 | 1 | — | — | — |
| Flask | W2 | 1 | — | — | — |
| pytest | W1 | 9 | 2, 0 / 0, 7 | 4, 0 / 1, 4 | 4, 0 / 1, 4 |
| pytest | W2 | 9 | 6, 0 / 0, 3 | 6, 0 / 0, 3 | 6, 0 / 0, 3 |
| Django | W1 | 17 | 4, 0 / 0, 13 | 6, 0 / 0, 11 | 9, 0 / 0, 8 |
| Django | W2 | 17 | 4, 0 / 0, 13 | 12, 0 / 0, 5 | 10, 0 / 0, 7 |
| pandas | W1 | 13 | 5, 0 / 0, 8 | 7, 0 / 0, 6 | 12, 0 / 0, 1 |
| pandas | W2 | 13 | 5, 0 / 0, 8 | 7, 0 / 0, 6 | 11, 0 / 0, 2 |
| NumPy | W1 | 19 | 3, 0 / 1, 15 | 7, 0 / 1, 11 | 10, 0 / 4, 5 |
| NumPy | W2 | 19 | 5, 0 / 1, 13 | 7, 0 / 1, 11 | 9, 0 / 2, 8 |
| scikit-learn | W1 | 19 | 5, 0 / 0, 14 | 7, 0 / 0, 12 | 8, 0 / 0, 11 |
| scikit-learn | W2 | 19 | 5, 0 / 0, 14 | 7, 0 / 0, 12 | 12, 0 / 0, 7 |

## Initialization sensitivity of B

Each entry compares the indicated seed with seed 42 on the full unfiltered W1 population. All ten tables within each fitted case were identical. Flask lacked a reference fit, so all ten planned comparisons were unavailable.

| Case | Seed 0 | Seed 1 | Seed 2 | Seed 3 | Seed 4 | Seed 5 | Seed 6 | Seed 7 | Seed 8 | Seed 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Flask | — | — | — | — | — | — | — | — | — | — |
| pytest | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Django | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| pandas | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| NumPy | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| scikit-learn | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

| Case | All W1 | Valid / planned | Min | Max | Mean | Population SD | Reference × refit for each seed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Flask | 1 | 0 / 10 | — | — | — | — | — |
| pytest | 32 | 10 / 10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 | 27, 0 / 0, 5 |
| Django | 54 | 10 / 10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 | 42, 0 / 0, 12 |
| pandas | 62 | 10 / 10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 | 54, 0 / 0, 8 |
| NumPy | 63 | 10 / 10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 | 47, 0 / 0, 16 |
| scikit-learn | 52 | 10 / 10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 | 37, 0 / 0, 15 |

## W1 parameters and group medians for B

The centers are standardized coordinates. The engine used full precision. Scaling uses the W1 population standard deviation. Flask has no fit. In pandas an original method has a W1 singleton group, so B's W1 parameter and median displays are also withheld. The [Stage 6A](../stage6a/results.json) and [Stage 6B.4](../stage6b4/tables.md) reports retain the historical A and C summaries.

| Case | Variant | Mean ln(C) | SD ln(C) | Center 0 | Center 1 |
| --- | --- | --- | --- | --- | --- |
| Flask | Full | — | — | — | — |
| Flask | Filtered | — | — | — | — |
| pytest | Full | 0.608951 | 1.004316 | −0.371935 | 2.008448 |
| pytest | Filtered | 0.581650 | 0.908582 | −0.336293 | 2.269975 |
| Django | Full | 0.519596 | 0.839247 | −0.442140 | 1.547490 |
| Django | Filtered | 0.519596 | 0.839247 | −0.442140 | 1.547490 |
| pandas | Full | — | — | — | — |
| pandas | Filtered | — | — | — | — |
| NumPy | Full | 0.829020 | 1.060787 | −0.490603 | 1.441146 |
| NumPy | Filtered | 0.773851 | 0.971495 | −0.481075 | 1.475295 |
| scikit-learn | Full | 0.644419 | 0.919346 | −0.578690 | 1.427435 |
| scikit-learn | Filtered | 0.644419 | 0.919346 | −0.578690 | 1.427435 |

Medians refer to all assigned accounts in each group and window. Each tuple gives commit count, distinct dates, the account-level ratio C/D and multi-parent count M in that order. Values are rounded to at most four decimals. Marginal medians need not belong to one observation.

| Case | Variant | Window | Group 0 medians | Group 1 medians |
| --- | --- | --- | --- | --- |
| Flask | Full | W1 | — | — |
| Flask | Full | W2 | — | — |
| Flask | Filtered | W1 | — | — |
| Flask | Filtered | W2 | — | — |
| pytest | Full | W1 | 1, 1, 1, 0 | 8, 4, 2.3333, 2 |
| pytest | Full | W2 | 1, 1, 1, 0 | 48, 13, 3.0455, 13 |
| pytest | Filtered | W1 | 1, 1, 1, 0 | 16.5, 4.5, 2.3333, 0 |
| pytest | Filtered | W2 | 1, 1, 1, 0 | 36, 8, 2.7692, 0 |
| Django | Full | W1 | 1, 1, 1, 0 | 4, 4, 1.303, 0 |
| Django | Full | W2 | 1, 1, 1, 0 | 6, 4, 1.4, 0 |
| Django | Filtered | W1 | 1, 1, 1, 0 | 4, 4, 1.303, 0 |
| Django | Filtered | W2 | 1, 1, 1, 0 | 6, 4, 1.4, 0 |
| pandas | Full | W1 | — | — |
| pandas | Full | W2 | 1, 1, 1, 0 | 16.5, 12.5, 1.3974, 0 |
| pandas | Filtered | W1 | — | — |
| pandas | Filtered | W2 | 1, 1, 1, 0 | 16.5, 12.5, 1.3974, 0 |
| NumPy | Full | W1 | 1, 1, 1, 0 | 8, 6, 1.5167, 0 |
| NumPy | Full | W2 | 1, 1, 1, 0 | 9, 4, 1.7961, 0 |
| NumPy | Filtered | W1 | 1, 1, 1, 0 | 6, 6, 1.3333, 0 |
| NumPy | Filtered | W2 | 1, 1, 1, 0 | 7, 4, 1.7222, 0 |
| scikit-learn | Full | W1 | 1, 1, 1, 0 | 8, 7, 1.2143, 0 |
| scikit-learn | Full | W2 | 1, 1, 1, 0 | 4.5, 4, 1.1, 0 |
| scikit-learn | Filtered | W1 | 1, 1, 1, 0 | 8, 7, 1.2143, 0 |
| scikit-learn | Filtered | W2 | 1, 1, 1, 0 | 4.5, 4, 1.1, 0 |

## Exact temporal results

The following ratios use integer pair counts. The identity (B − A) + (C − B) = C − A holds on every row with all three scores.

| Case | Population | A | B | C | B − A | C − B | C − A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Flask | Full | — | — | — | — | — | — |
| Flask | Filtered | — | — | — | — | — | — |
| Flask | Full on common | — | — | — | — | — | — |
| Flask | Filtered on common | — | — | — | — | — | — |
| pytest | Full | -44/331 | 5/17 | 5/17 | 2403/5627 | 0 | 2403/5627 |
| pytest | Filtered | — | — | — | — | — | — |
| pytest | Full on common | — | — | — | — | — | — |
| pytest | Filtered on common | — | — | — | — | — | — |
| Django | Full | 97/182 | -1/16 | 220/577 | -867/1456 | 4097/9232 | -15929/105014 |
| Django | Filtered | 97/182 | -1/16 | 220/577 | -867/1456 | 4097/9232 | -15929/105014 |
| Django | Full on common | 97/182 | -1/16 | 220/577 | -867/1456 | 4097/9232 | -15929/105014 |
| Django | Filtered on common | 97/182 | -1/16 | 220/577 | -867/1456 | 4097/9232 | -15929/105014 |
| pandas | Full | 29/380 | 1 | — | 351/380 | — | — |
| pandas | Filtered | 29/380 | 1 | — | 351/380 | — | — |
| pandas | Full on common | 29/380 | 1 | — | 351/380 | — | — |
| pandas | Filtered on common | 29/380 | 1 | — | 351/380 | — | — |
| NumPy | Full | 15/71 | 29/204 | 87/367 | -1001/14484 | 7105/74868 | 672/26057 |
| NumPy | Filtered | 468/791 | 635/7304 | 1364/7349 | -2915987/5777464 | 5296041/53677096 | -2360408/5813059 |
| NumPy | Full on common | 533/2243 | 71/812 | 29/162 | -273543/1821316 | 6023/65772 | -21299/363366 |
| NumPy | Filtered on common | 468/791 | 635/7304 | 1364/7349 | -2915987/5777464 | 5296041/53677096 | -2360408/5813059 |
| scikit-learn | Full | 4163/7070 | 1 | 364/1219 | 2907/7070 | -855/1219 | -2501217/8618330 |
| scikit-learn | Filtered | 4163/7070 | 1 | 364/1219 | 2907/7070 | -855/1219 | -2501217/8618330 |
| scikit-learn | Full on common | 4163/7070 | 1 | 364/1219 | 2907/7070 | -855/1219 | -2501217/8618330 |
| scikit-learn | Filtered on common | 4163/7070 | 1 | 364/1219 | 2907/7070 | -855/1219 | -2501217/8618330 |
