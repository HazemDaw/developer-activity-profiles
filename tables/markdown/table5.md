# Table 5. Supplementary post-hoc component comparison

| Repository | n | ARI A | ARI B | ARI C | B - A | C - B | C - A |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Flask | 1 | NA | NA | NA | NA | NA | NA |
| pytest | 10 | -0.132931 | 0.294118 | 0.294118 | +0.427048 | 0.000000 | +0.427048 |
| Django | 17 | 0.532967 | -0.062500 | 0.381282 | -0.595467 | +0.443782 | -0.151685 |
| pandas | 13 | 0.076316 | 1.000000 | NA | +0.923684 | NA | NA |
| NumPy | 21 | 0.211268 | 0.142157 | 0.237057 | -0.069111 | +0.094900 | +0.025790 |
| scikit-learn | 19 | 0.588826 | 1.000000 | 0.298605 | +0.411174 | -0.701395 | -0.290221 |

A is the count threshold. B is supplementary log-count K-Means. C is two-feature K-Means. ARI denotes adjusted Rand index. Within each case all three use the same n returning accounts. NA indicates an inconclusive estimate. Flask lacks a fit. The pandas C group of one fails the paired minimum. Differences use unrounded scores.
