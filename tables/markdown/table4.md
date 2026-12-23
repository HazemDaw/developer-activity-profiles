# Table 4. Primary temporal agreement on returning accounts

| Repository | Study | n | ARI A | ARI C | C - A |
| --- | --- | ---: | ---: | ---: | ---: |
| Flask | Original | 1 | NA | NA | NA |
| pytest | Original | 10 | -0.132931 | 0.294118 | +0.427048 |
| Django | Replication | 17 | 0.532967 | 0.381282 | -0.151685 |
| pandas | Replication | 13 | 0.076316 | NA | NA |
| NumPy | Replication | 21 | 0.211268 | 0.237057 | +0.025790 |
| scikit-learn | Replication | 19 | 0.588826 | 0.298605 | -0.290221 |

A is the volume threshold. C is two-feature K-Means. n counts paired accounts. ARI denotes adjusted Rand index. NA indicates an inconclusive estimate. Flask lacks a fit. The pandas C group of one fails the paired minimum. Differences use unrounded scores.
