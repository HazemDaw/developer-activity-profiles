# Stage 6B.4 · Numerical tables

[Scientific report](README.md) · [Aggregate JSON](results.json) · [Input coverage](../stage6b3b/README.md)

All matrices list row 0 / row 1 and columns 0, 1. Counts are exact. ARIs and standardized quantities are shown to six decimal places. Differences use unrounded scores. A dash denotes an unavailable value. “Filtered” means that multi-parent commits were removed before feature extraction and fitting. For the other three projects every filtered value reproduced its primary counterpart exactly.

## Populations and fits

Each window summary uses all eligible accounts for that repository and window. Only the returner subset enters temporal evaluation. “At t” counts all accounts at the frozen volume threshold.

| Case | Window | Retained | Accounts | Single | Repeat | Multi-parent | At t | Median C, D, C/D, M |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Django | W1 | 171 | 54 | 33 | 21 | 0 | 33 | 1, 1, 1, 0 |
| Django | W2 | 133 | 48 | 29 | 19 | 0 | 29 | 1, 1, 1, 0 |
| pandas | W1 | 377 | 62 | 48 | 14 | 0 | 48 | 1, 1, 1, 0 |
| pandas | W2 | 547 | 73 | 53 | 20 | 0 | 53 | 1, 1, 1, 0 |
| NumPy | W1 | 349 | 63 | 29 | 34 | 76 | 29 | 2, 2, 1, 0 |
| NumPy | W2 | 486 | 54 | 26 | 28 | 80 | 26 | 2, 1, 1, 0 |
| scikit-learn | W1 | 169 | 52 | 31 | 21 | 0 | 31 | 1, 1, 1, 0 |
| scikit-learn | W2 | 142 | 43 | 25 | 18 | 0 | 25 | 1, 1, 1, 0 |
| NumPy filtered | W1 | 273 | 61 | 28 | 33 | 0 | 28 | 2, 2, 1, 0 |
| NumPy filtered | W2 | 406 | 53 | 26 | 27 | 0 | 26 | 2, 1, 1, 0 |

| Case | W1 only | W2 only | Returning | Of W1 | Of W2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Django | 37 | 31 | 17 | 31.48% | 35.42% |
| pandas | 49 | 60 | 13 | 20.97% | 17.81% |
| NumPy | 42 | 33 | 21 | 33.33% | 38.89% |
| scikit-learn | 33 | 24 | 19 | 36.54% | 44.19% |
| NumPy filtered | 42 | 34 | 19 | 31.15% | 35.85% |

Each vector is ordered as ln(D), ln(C/D). Means and population SDs precede standardization. Centroids use standardized coordinates. All W1 columns varied. No W2 observation contributed to the fitted parameters.

| Case | t | W1 mean | W1 population SD | Centroid 0 | Centroid 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Django | 1 | 0.385782, 0.133814 | 0.731791, 0.285403 | -0.243357, -0.468860 | 0.851749, 1.641010 |
| pandas | 1 | 0.292979, 0.083165 | 0.726419, 0.274749 | private | private |
| NumPy | 1 | 0.683607, 0.145413 | 0.882694, 0.284193 | -0.352639, -0.511671 | 1.035878, 1.503033 |
| scikit-learn | 1 | 0.560860, 0.083559 | 0.830496, 0.202131 | -0.457690, -0.413391 | 1.373069, 1.240174 |
| NumPy filtered | 1 | 0.640051, 0.133800 | 0.800009, 0.285145 | -0.202045, -0.376418 | 1.167374, 2.174857 |

The pandas W1 K-Means group of one has a private median vector. Its standardized center represents one account and the complementary center would recover it through the weighted mean of zero. Both centers remain in the private replay. All other reported parameters and all scores are unchanged.

## Groups and cross-tabulations

Each group cell gives **size (median C, D, C/D, M)**. The median of C/D uses individual ratios. Volume 0 is C ≤ t. K-Means labels follow W1 centroid order. The final matrix uses volume rows and K-Means columns over all eligible accounts in that window.

| Case | Window | Volume 0 | Volume 1 | K-Means 0 | K-Means 1 | Volume × K-Means |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Django | W1 | 33 (1, 1, 1, 0) | 21 (3, 2, 1.27273, 0) | 42 (1, 1, 1, 0) | 12 (3.5, 2, 2, 0) | 33, 0 / 9, 12 |
| Django | W2 | 29 (1, 1, 1, 0) | 19 (2, 2, 1.25, 0) | 38 (1, 1, 1, 0) | 10 (4.5, 3.5, 1.86, 0) | 29, 0 / 9, 10 |
| pandas | W1 | 48 (1, 1, 1, 0) | 14 (4, 3.5, 1.25, 0) | 61 (1, 1, 1, 0) | 1 (private) | 48, 0 / 13, 1 |
| pandas | W2 | 53 (1, 1, 1, 0) | 20 (2.5, 2, 1, 0) | 71 (1, 1, 1, 0) | 2 (207.5, 37, 4.54108, 0) | 53, 0 / 18, 2 |
| NumPy | W1 | 29 (1, 1, 1, 0) | 34 (3, 3, 1, 0) | 47 (1, 1, 1, 0) | 16 (8, 4.5, 1.69333, 0) | 29, 0 / 18, 16 |
| NumPy | W2 | 26 (1, 1, 1, 0) | 28 (5.5, 4, 1.53571, 0) | 36 (1, 1, 1, 0) | 18 (9.5, 4.5, 2, 0) | 26, 0 / 10, 18 |
| scikit-learn | W1 | 31 (1, 1, 1, 0) | 21 (4, 3, 1.1, 0) | 39 (1, 1, 1, 0) | 13 (9, 8, 1.25, 0) | 31, 0 / 8, 13 |
| scikit-learn | W2 | 25 (1, 1, 1, 0) | 18 (3.5, 3.5, 1, 0) | 34 (1, 1, 1, 0) | 9 (6, 5, 1.45455, 0) | 25, 0 / 9, 9 |
| NumPy filtered | W1 | 28 (1, 1, 1, 0) | 33 (3, 2, 1, 0) | 52 (1, 1, 1, 0) | 9 (13, 6, 2.16667, 0) | 28, 0 / 24, 9 |
| NumPy filtered | W2 | 26 (1, 1, 1, 0) | 27 (5, 4, 1.5, 0) | 38 (1, 1, 1, 0) | 15 (9, 4, 2, 0) | 26, 0 / 12, 15 |

## Temporal transitions

Each matrix has W1 rows and W2 columns on the same returning accounts for both methods. Paired margins are in frozen group order. Δ is K-Means ARI minus volume ARI. The NumPy common rows reuse each original assignment without another fit. The common filtered row repeats the entire filtered comparison because both populations have the same 19 accounts.

| Case | Method | W1 × W2 | W1 totals | W2 totals | Exact ARI | ARI | Δ for pair |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Django | Volume | 3, 1 / 1, 12 | 4, 13 | 4, 13 | 97/182 | 0.532967 |  |
| Django | K-Means | 8, 1 / 2, 6 | 9, 8 | 10, 7 | 220/577 | 0.381282 | -0.151685 |
| pandas | Volume | 3, 2 / 2, 6 | 5, 8 | 5, 8 | 29/380 | 0.076316 |  |
| pandas | K-Means | 11, 1 / 0, 1 | 12, 1 | 11, 2 | — | — | — |
| NumPy | Volume | 3, 2 / 3, 13 | 5, 16 | 6, 15 | 15/71 | 0.211268 |  |
| NumPy | K-Means | 9, 3 / 2, 7 | 12, 9 | 11, 10 | 87/367 | 0.237057 | 0.025790 |
| scikit-learn | Volume | 4, 1 / 1, 13 | 5, 14 | 5, 14 | 4163/7070 | 0.588826 |  |
| scikit-learn | K-Means | 8, 0 / 4, 7 | 8, 11 | 12, 7 | 364/1219 | 0.298605 | -0.290221 |
| NumPy filtered | Volume | 4, 0 / 2, 13 | 4, 15 | 6, 13 | 468/791 | 0.591656 |  |
| NumPy filtered | K-Means | 10, 4 / 1, 4 | 14, 5 | 11, 8 | 1364/7349 | 0.185603 | -0.406053 |
| NumPy common, original | Volume | 2, 1 / 3, 13 | 3, 16 | 5, 14 | 533/2243 | 0.237628 |  |
| NumPy common, original | K-Means | 7, 3 / 2, 7 | 10, 9 | 9, 10 | 29/162 | 0.179012 | -0.058616 |
| NumPy common, filtered | Volume | 4, 0 / 2, 13 | 4, 15 | 6, 13 | 468/791 | 0.591656 |  |
| NumPy common, filtered | K-Means | 10, 4 / 1, 4 | 14, 5 | 11, 8 | 1364/7349 | 0.185603 | -0.406053 |

**pandas** has only one W1 group 1 returner under K-Means. This fails the minimum of two. Its K-Means ARI and Δ are therefore absent in the primary, filtered and both common comparisons. Every other E1.0 temporal score met both gates.

## A · Initialization on W1 only

Each comparison uses the full W1 sample, with seed 42 on the rows and the alternative seed on the columns. Identical seed matrices are grouped below. The statistic is agreement with the reference partition, independent of W2.

| Case | W1 n | Valid / 10 | Min | Max | Mean | Population SD |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Django | 54 | 10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |
| pandas | 62 | 0 | — | — | — | — |
| NumPy | 63 | 10 | 0.671762 | 1.000000 | 0.934352 | 0.131295 |
| scikit-learn | 52 | 10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |

| Seed | Django | pandas | NumPy | scikit-learn |
| --- | ---: | ---: | ---: | ---: |
| 0 | 1.000000 | — | 1.000000 | 1.000000 |
| 1 | 1.000000 | — | 1.000000 | 1.000000 |
| 2 | 1.000000 | — | 1.000000 | 1.000000 |
| 3 | 1.000000 | — | 1.000000 | 1.000000 |
| 4 | 1.000000 | — | 1.000000 | 1.000000 |
| 5 | 1.000000 | — | 0.671762 | 1.000000 |
| 6 | 1.000000 | — | 1.000000 | 1.000000 |
| 7 | 1.000000 | — | 1.000000 | 1.000000 |
| 8 | 1.000000 | — | 1.000000 | 1.000000 |
| 9 | 1.000000 | — | 0.671762 | 1.000000 |

| Case | Seeds | Reference × refit |
| --- | ---: | ---: |
| Django | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 | 42, 0 / 0, 12 |
| pandas | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 | 61, 0 / 0, 1 |
| NumPy | 0, 1, 2, 3, 4, 6, 7, 8 | 47, 0 / 0, 16 |
| NumPy | 5, 9 | 47, 0 / 5, 11 |
| scikit-learn | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 | 39, 0 / 0, 13 |

For pandas, group 1 contains one W1 account under both the reference and every refit. Both margins fail the minimum of two. All ten seed ARIs and their summaries are unavailable, even though the observed cross-tabulations are diagonal. No seed replaced 42.

## B and C · Exclusion and common returners

Original and filtered counts refer to returners in each run. Losses are relative to each run. Same-window tables use primary rows and filtered columns on the intersection. They describe reassignment, independently of the temporal tables above.

| Case | Original | Filtered | Common | Lost from original | Lost from filtered |
| --- | ---: | ---: | ---: | ---: | ---: |
| Django | 17 | 17 | 17 | 0 | 0 |
| pandas | 13 | 13 | 13 | 0 | 0 |
| NumPy | 21 | 19 | 19 | 2 | 0 |
| scikit-learn | 19 | 19 | 19 | 0 | 0 |

| Case | Volume W1 | Volume W2 | K-Means W1 | K-Means W2 |
| --- | ---: | ---: | ---: | ---: |
| Django | 4, 0 / 0, 13 | 4, 0 / 0, 13 | 9, 0 / 0, 8 | 10, 0 / 0, 7 |
| pandas | 5, 0 / 0, 8 | 5, 0 / 0, 8 | 12, 0 / 0, 1 | 11, 0 / 0, 2 |
| NumPy | 3, 0 / 1, 15 | 5, 0 / 1, 13 | 10, 0 / 4, 5 | 9, 0 / 2, 8 |
| scikit-learn | 5, 0 / 0, 14 | 5, 0 / 0, 14 | 8, 0 / 0, 11 | 12, 0 / 0, 7 |

Django, pandas and scikit-learn lost no commits or accounts. Full fit summaries, group medians, within-window tables, assignments, transitions and available scores were identical. Their common-returner results therefore use the same numerical panels as their primary results. The pandas gate failure is preserved.
