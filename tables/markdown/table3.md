# Table 3. Experimental configuration and comparison rules

| Step | Specification |
| --- | --- |
| Design | Six separate repository histories. Original cases use v1.0, replications E1.0. S1.0 adds B after observing the primary outcomes. |
| Windows | W1 [2026-06-01, 2026-07-27) and W2 [2026-07-27, 2026-09-21). Each spans 56 days. Boundaries are midnight UTC with the end excluded. |
| Selection | One fixed tip per case. Deduplicate commits, verify coverage, exclude invalid records, unlinked authors and detected bots. Retain accounts with at least one commit. |
| Fitting | Use all eligible W1 accounts. Apply frozen rules in W2 before matching within repository. |
| A | Choose the W1 count cutoff below the maximum minimizing group size imbalance. Keep equal counts together and choose the smaller cutoff on ties. |
| B and C | B uses ln(C). C uses ln(D) and ln(C/D). Drop constant W1 columns. Standardize with W1 means and population standard deviations. |
| K-Means | scikit-learn 1.7.2, two groups, Euclidean distance, Lloyd iterations, k-means++, 20 initializations, seed 42, one thread. Use the nearest frozen center. |
| Evaluation | Adjusted Rand index (ARI) on matched accounts. Require verified windows, a valid fit, at least ten returners and at least two per paired group in each window. |
| Sensitivity | Exclude multi-parent commits in both windows and refit on filtered W1. Compare both sets of assignments on common returners without further fitting. Separately compare W1 seeds 0 to 9 with seed 42. |

The original comparison is A versus C. B and its contrasts are supplementary.
