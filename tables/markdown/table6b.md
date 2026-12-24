# Table 6b. Initialization agreement within the first window

| Repository | Method | W1 n | Valid | Min | Max | Mean | SD |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Flask | B | 1 | 0/10 | NA | NA | NA | NA |
| Flask | C | 1 | 0/10 | NA | NA | NA | NA |
| pytest | B | 32 | 10/10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |
| pytest | C | 32 | 10/10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |
| Django | B | 54 | 10/10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |
| Django | C | 54 | 10/10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |
| pandas | B | 62 | 10/10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |
| pandas | C | 62 | 0/10 | NA | NA | NA | NA |
| NumPy | B | 63 | 10/10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |
| NumPy | C | 63 | 10/10 | 0.671762 | 1.000000 | 0.934352 | 0.131295 |
| scikit-learn | B | 52 | 10/10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |
| scikit-learn | C | 52 | 10/10 | 1.000000 | 1.000000 | 1.000000 | 0.000000 |

B is post-hoc log-volume K-Means. C is two-feature K-Means. Compare W1 partitions for seeds 0 to 9 with seed 42. SD is the population standard deviation of eligible adjusted Rand indices. NA indicates no fit in Flask or a singleton group for pandas C.
