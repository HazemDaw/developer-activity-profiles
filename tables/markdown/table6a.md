# Table 6a. Sensitivity to multi-parent commits and returning populations

| Repository | Population | n | ARI A | ARI B | ARI C | C - A |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Flask | Full | 1 | NA | NA | NA | NA |
| Flask | Filtered | 1 | NA | NA | NA | NA |
| Flask | Full/common | 1 | NA | NA | NA | NA |
| Flask | Filtered/common | 1 | NA | NA | NA | NA |
| pytest | Full | 10 | -0.132931 | 0.294118 | 0.294118 | +0.427048 |
| pytest | Filtered | 9 | NA | NA | NA | NA |
| pytest | Full/common | 9 | NA | NA | NA | NA |
| pytest | Filtered/common | 9 | NA | NA | NA | NA |
| Django | Full | 17 | 0.532967 | -0.062500 | 0.381282 | -0.151685 |
| Django | Filtered | 17 | 0.532967 | -0.062500 | 0.381282 | -0.151685 |
| Django | Full/common | 17 | 0.532967 | -0.062500 | 0.381282 | -0.151685 |
| Django | Filtered/common | 17 | 0.532967 | -0.062500 | 0.381282 | -0.151685 |
| pandas | Full | 13 | 0.076316 | 1.000000 | NA | NA |
| pandas | Filtered | 13 | 0.076316 | 1.000000 | NA | NA |
| pandas | Full/common | 13 | 0.076316 | 1.000000 | NA | NA |
| pandas | Filtered/common | 13 | 0.076316 | 1.000000 | NA | NA |
| NumPy | Full | 21 | 0.211268 | 0.142157 | 0.237057 | +0.025790 |
| NumPy | Filtered | 19 | 0.591656 | 0.086939 | 0.185603 | -0.406053 |
| NumPy | Full/common | 19 | 0.237628 | 0.087438 | 0.179012 | -0.058616 |
| NumPy | Filtered/common | 19 | 0.591656 | 0.086939 | 0.185603 | -0.406053 |
| scikit-learn | Full | 19 | 0.588826 | 1.000000 | 0.298605 | -0.290221 |
| scikit-learn | Filtered | 19 | 0.588826 | 1.000000 | 0.298605 | -0.290221 |
| scikit-learn | Full/common | 19 | 0.588826 | 1.000000 | 0.298605 | -0.290221 |
| scikit-learn | Filtered/common | 19 | 0.588826 | 1.000000 | 0.298605 | -0.290221 |

A is the count threshold. B is supplementary log-count K-Means. C is two-feature K-Means. ARI denotes adjusted Rand index. Full includes multi-parent commits. Filtered excludes them. The common rows restrict each rule to shared returners without further fitting. n counts paired accounts. The nine-account pytest samples fail the minimum of ten. NA indicates an inconclusive estimate. Flask lacks a fit. The pandas C group of one fails the paired minimum. Differences use unrounded scores.
