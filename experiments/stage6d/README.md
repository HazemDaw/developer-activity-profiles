# Stage 6D · Does separating recorded dates and intensity improve temporal agreement?

**Supplementary post-hoc study · 22 December 2026 · ITMO Master's Research Project**

[Design S1.0](../../docs/supplementary_component_protocol.md) · [Complete numerical tables](tables.md) · [Aggregate JSON](results.json) · [Reproduction and validation](reproduction.md)

**The two-coordinate profile showed higher temporal agreement than log-volume clustering in Django and NumPy, equal agreement in pytest and lower agreement in scikit-learn.** Two other cases could not support that comparison. Within these observed populations, decomposing commit volume did not consistently improve temporal agreement.

## Why add an intermediate rule?

The [original comparison](../../docs/scientific_discussion.md) changed the representation and the grouping rule together. Its empirical outcomes, including the sensitivity of NumPy and the failed comparisons, were known when the student authorized this supplement. [S1.0 was committed](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/1595315d0fc76d659d5f56c945d1522588878f2c) before the new empirical fits. The use of the same observations and the choice of question after the original findings limit the strength of the evidence. All results below are supplementary. The original conclusions and E1.0 tally stand.

Each repository supplied two adjacent 56-day windows, [2026-06-01, 2026-07-27) and [2026-07-27, 2026-09-21) UTC. Every eligible linked author account contributed to its window, including those with one retained commit. We used the original pinned histories, UTC committer dates and exclusion rules. We fitted each method independently to all eligible W1 accounts within the case, applied its frozen W1 parameters to W2, then evaluated the same returning accounts for all three methods.

| Method | Input and W1 rule | What the comparison addresses |
| --- | --- | --- |
| A | Count C of retained commits. Balance two groups without splitting equal counts. | Original interpretable threshold. |
| B | W1-standardized ln(C). Fit two K-Means centers. | B − A compares two ways to place a boundary on the same underlying count information. |
| C | Separately standardize ln(D) and ln(C/D) on W1. Fit two K-Means centers. D counts distinct recorded dates. | C − B compares representations while retaining the clustering settings. C − A reproduces the original contrast. |

For B and C we used k-means++, Lloyd iterations, k = 2, 20 starts and seed 42. The first chronological window determined population standard deviations and centroid order. The temporal adjusted Rand index (ARI) describes how consistently pairs share a group relative to the fixed-margin chance reference. Each method needs a valid fit, verified windows, ten or more returners and at least two returners per group in each paired window. Differences require both corresponding scores. Scores and contrasts were checked before rounding.

## Reference inclusion rule

| Repository | n | ARI A | ARI B | ARI C | B − A | C − B | C − A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Flask | 1 | — | — | — | — | — | — |
| pytest | 10 | −0.132931 | 0.294118 | 0.294118 | +0.427048 | 0.000000 | +0.427048 |
| Django | 17 | 0.532967 | −0.062500 | 0.381282 | −0.595467 | +0.443782 | −0.151685 |
| pandas | 13 | 0.076316 | 1.000000 | — | +0.923684 | — | — |
| NumPy | 21 | 0.211268 | 0.142157 | 0.237057 | −0.069111 | +0.094900 | +0.025790 |
| scikit-learn | 19 | 0.588826 | 1.000000 | 0.298605 | +0.411174 | −0.701395 | −0.290221 |

Flask and pytest belong to v1.0. Django, pandas, NumPy and scikit-learn belong to E1.0. Each row is a separate comparison. A dash denotes an unavailable score or contrast. The [transition matrices and paired margins](tables.md#temporal-transitions) distinguish changes in assignments from agreement under label permutation.

### A versus B · choosing the count boundary

A separated single from repeat contributors in every fitted case. In one dimension the nearest-center rule for B also implies a count boundary. For W1 log mean μ, population SD σ and ordered standardized centers z₀ and z₁, the midpoint corresponds to exp(μ + σ(z₀ + z₁)/2) in count units. On the [published full fits](tables.md#w1-parameters-and-group-medians-for-b), the boundaries are approximately 4.182 in pytest, 2.674 in Django, 3.793 in NumPy and 2.814 in scikit-learn. The pandas parameter display is withheld under the singleton safeguard. These are algebraic descriptions of fitted rules. Predictions used full precision.

B therefore changes which count transitions cross a group boundary. It increases agreement relative to A in pytest, pandas and scikit-learn and decreases it in Django and NumPy. Its objective favors compactness on a logarithmic scale. A targets balanced membership subject to ties. Their difference cannot separate the effects of the logarithm, the objective and the estimated split. One-dimensional standardization alone is a positive affine rescaling of log counts.

### B versus C · representing activity in two coordinates

Since ln(C) = ln(D) + ln(C/D), B retains the sum. C can distinguish accounts with equal totals but different distributions over dates. Standardizing the two coordinates separately changes the distances and the relative weight of differences along each axis. The comparison addresses this representation **under the fitted algorithm**. It does not estimate the individual contribution of either coordinate or hold the resulting group sizes fixed.

- **Flask.** A single W1 account provides neither a count split nor two distinct vectors. Only one account returned. All methods remain inconclusive even after filtering.
- **pytest.** B and C both yielded 5, 0 / 2, 3 on ten returners, compared with 2, 0 / 5, 3 for A. The entire observed C − A difference is reproduced by B − A. Equal temporal tables need not identify the same accounts. Full W2 sizes were 27/3 for B and 26/4 for C. No incremental agreement from C is visible here.
- **Django.** B had eight off-diagonal entries, including seven 1→0 moves. Its paired margins changed from 6/11 to 12/5. C had three moves, A only two. The two-coordinate representation recovered 0.443782 relative to B while remaining below A. B and C had identical full W1 sizes of 42/12, yet different paired W1 margins. Full group counts alone conceal important differences among returners.
- **pandas.** B split all W1 accounts 54/8 and retained a diagonal 7/6 partition on 13 returners. A had four moves. The perfect B score describes the observed paired subset. W1 and W2 contained 62 and 73 accounts respectively. C split W1 61/1, leaving a 12/1 paired margin. This prevents a representation comparison even though B − A is estimable. Eligibility itself depends on the fitted representation.
- **NumPy.** B had six moves among 21 returners and C had five. C exceeded B by 0.094900. B was below A, leaving only a small positive C − A. This case distinguishes sensitivity of the original contrast from sensitivity of the representation contrast.
- **scikit-learn.** All 19 returners kept their B labels, with diagonal counts of 7 and 12. C had four 1→0 moves and A had two moves. C − B was −0.701395. The diagonal confirms that B's perfect ARI did not arise from exchanging labels. Full B group sizes changed from 37/15 to 29/14. Persistence of a paired classification does not establish constancy of counts, dates or participation across the full population.

## Sensitivities

**Initialization.** Every fitted B partition was reproduced with unchanged ordered W1 assignments for each seed from 0 to 9. Each of the five fitted cases had ten eligible ARIs of 1, with minimum, maximum and mean 1 and population SD 0. Flask lacked a reference fit. Django's temporal B score of −0.062500 illustrates why repeated convergence on W1 cannot establish temporal persistence. Seed 42 remained the reference throughout.

**Merge exclusion and common returners.** Filtering removed no commits in Django, pandas or scikit-learn. Their unchanged results are implementation checks and supply no evidence about the effect of removing merges. Flask lost five W2 commits with no change in feasibility. In pytest, filtering removed 36 W1 and 56 W2 commits and reduced the returning population from ten to nine. All filtered and common comparisons failed the sample requirement. The pytest equality could not be reassessed under exclusion.

| NumPy population | n | ARI A | ARI B | ARI C | B − A | C − B | C − A |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Full | 21 | 0.211268 | 0.142157 | 0.237057 | −0.069111 | +0.094900 | +0.025790 |
| Full on common | 19 | 0.237628 | 0.087438 | 0.179012 | −0.150190 | +0.091574 | −0.058616 |
| Filtered on common | 19 | 0.591656 | 0.086939 | 0.185603 | −0.504717 | +0.098665 | −0.406053 |

Removing 76 W1 and 80 W2 commits in NumPy left 19 returners, all common to both variants. Restricting the full assignments to these 19 removed two entries from B's 0→0 cell. Without refitting, C − A changed sign and C − B remained positive. With filtered measurements and refitted W1 rules, one B assignment changed from 1 to 0 in each window on this population. B's temporal score changed little, while A's rose from 0.237628 to 0.591656. C remained above B and below A. The contrast between the last two rows combines changed measurements and refitting. Parent count alone cannot identify the integration workflow responsible.

See the [full sensitivity tables](tables.md#temporal-scores-and-differences) for all failed gates, attrition, same-window assignment changes and exact ratios.

## Scope of the contribution

The intermediate method changes the interpretation of the original differences. In pytest a count-only rule can reproduce the observed agreement of the two-feature method. In Django the original comparison masks an improvement over the alternative log-count rule. In NumPy the two contrasts differ in their sensitivity to the population. In scikit-learn using the two coordinates coincides with a substantial reduction relative to log count. The exact reconciliation of differences is an arithmetic consistency check. It cannot allocate causal effects.

The evidence concerns one pair of periods in purposively selected projects and conditional populations of 10–21 returners where any comparison qualified. Repeated sensitivity rows reuse observations. Assignment stability can reflect threshold placement, coarse groups or selection into repeated participation. ARI does not evaluate the usefulness or validity of the profiles. No statistical significance, general ranking, professional expertise, productivity or subjective characteristics follow. Recorded dates measure a trace of activity and cannot establish hours worked, motivation or capability.

The most informative next scientific question remains [recurrence over multiple prespecified periods](../../docs/future_research.md). Independent reproduction of the empirical fits, analogue coverage and readiness for assessment remain separate [open issues](../../docs/assessment_gap_analysis.md).
