# Scientific discussion of temporal agreement

**ITMO Master's Research Project · Stage 6C · 22 December 2026**

«Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

**The relative stability of the groupings depends on which accounts return and how the methods divide them.** Volume preserved the distinction between one and repeated commits particularly well in Django and scikit-learn. In pytest, K-Means placed some repeat accounts with single-commit accounts before their commit counts fell. In NumPy the small K-Means advantage disappeared when the comparison was restricted to the common population. The other cases illustrate different limits on what can be estimated.

This interpretation uses published aggregates only. The supervisor's response, as reported by the student, provisionally supports an exploratory first investigation and requests a more detailed account of the results and a promising next question. Approval of the final scope, theoretical treatment and assessment readiness remains open. See [validity](threats_to_validity.md), [future directions](future_research.md) and [the 5A assessment](assessment_gap_analysis.md).

## Evidence and scope of inference

The observation is a linked author account within a repository and a 56-day window on the UTC committer clock. C denotes retained commits, D distinct dates, C/D the account's mean count per recorded date and M multi-parent commits. Both methods used all eligible W1 accounts for fitting. W2 used the frozen W1 parameters. Only returners entered temporal evaluation. The [original study](empirical_study_design.md) motivated the [extension](extended_empirical_study_design.md) after its results were known. Only the four extension cases enter the E1.0 tally. Three qualified for comparison, two favored volume and one favored K-Means. No exact tie occurred.

| Conclusion | Numerical evidence | Limit on interpretation | Relevant literature |
| --- | --- | --- | --- |
| Feasibility has distinct failure modes | Flask had one W1 account. pandas had 13 returners but a 12/1 W1 K-Means split among them. | Missing scores describe failed conditions, never zero agreement. | [Gates and Ahn](literature_review.md#8-the-impact-of-random-models-on-clustering-similarity) on partition sizes |
| pytest's positive difference depends on how pairs are compared | Both methods kept 14 pairs together. The expectations were 15.47 and 10.67. | Ten returners, falling to nine after exclusion. | [Hubert and Arabie](literature_review.md#7-comparing-partitions) on chance correction |
| Volume preserved a coarse distinction in two cases | Volume had two label changes in each case. K-Means had three in Django and four in scikit-learn. | A stable boundary need not be an informative role boundary. | [Joblin et al.](literature_review.md#2-classifying-developers-into-core-and-peripheral-an-empirical-study-on-count-and-network-metrics) on role measures |
| NumPy's direction was sensitive to the sample | Δ moved from +0.025790 to −0.058616 on 19 common returners and to −0.406053 after exclusion. | The second change combines altered features and refitting. | [Calefato et al.](literature_review.md#10-will-you-come-back-to-contribute-investigating-the-inactivity-of-oss-core-developers-in-github) on participation gaps |
| Repeated optimization and temporal persistence answer different questions | All ten seed ARIs were 1 in Django and scikit-learn. Their temporal K-Means ARIs were 0.381282 and 0.298605. | No independent time replication within either case. | [Bubeck et al.](literature_review.md#9-how-the-initialization-affects-the-stability-of-the-k-means-algorithm) on initialization |
| The profiles characterize traces only | Every fitted primary cutoff was one commit. No independent task or self-assessment outcome was collected. | Expertise and subjective characteristics remain unmeasured. | [Baltes and Diehl](literature_review.md#4-towards-a-theory-of-software-development-expertise) and [Bergersen et al.](literature_review.md#12-construction-and-validation-of-an-instrument-for-measuring-programming-skill) |

These publications inform interpretation. None attributes a cause to the specific repository results below.

## Reading the distributions

Source records are [Flask](../experiments/stage5c/flask.json), [pytest](../experiments/stage5c/pytest.json), [original sensitivities](../experiments/stage6a/results.json), [replication coverage](../experiments/stage6b3b/coverage.json) and [replication results](../experiments/stage6b4/results.json). The [parameter and median tables](../experiments/stage6b4/tables.md) retain the original disclosure restrictions.

| Repository | Accounts W1 / W2 | One commit W1 / W2 | K-Means W1 groups 0 + 1 | K-Means W2 groups 0 + 1 | W1 only / W2 only | Returning / W1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Flask | 1 / 3 | 1 / 1 | — | — | 0 / 2 | 100.00% |
| pytest | 32 / 30 | 19 / 19 | 27 + 5 | 26 + 4 | 22 / 20 | 31.25% |
| Django | 54 / 48 | 33 / 29 | 42 + 12 | 38 + 10 | 37 / 31 | 31.48% |
| pandas | 62 / 73 | 48 / 53 | 61 + 1 | 71 + 2 | 49 / 60 | 20.97% |
| NumPy | 63 / 54 | 29 / 26 | 47 + 16 | 36 + 18 | 42 / 33 | 33.33% |
| scikit-learn | 52 / 43 | 31 / 25 | 39 + 13 | 34 + 9 | 33 / 24 | 36.54% |

Among fitted cases the volume threshold separated C = 1 from C > 1. Its group sizes follow by subtracting singletons from the total. The within-window cross-tabulations show an additional regularity. **Every single-commit account was in K-Means group 0 in both windows in every fitted case.** Group 1 was therefore a subset of repeat accounts. K-Means imposes no such nesting constraint. It permits several deductions about the transition counts without disclosing any account or joining individuals across projects.

## Temporal evidence

Each matrix lists W1 row 0 / row 1 with W2 columns 0, 1. Δ is K-Means ARI minus volume ARI, calculated before rounding. A dash indicates a failed condition. The same returners enter both tables within a row.

| Study | Case | Paired n | Volume matrix | Volume ARI | K-Means matrix | K-Means ARI | Δ |
| --- | --- | ---: | --- | ---: | --- | ---: | ---: |
| v1.0 | Flask | 1 | — | — | — | — | — |
| v1.0 | pytest | 10 | 2, 0 / 5, 3 | −0.132931 | 5, 0 / 2, 3 | 0.294118 | 0.427048 |
| E1.0 | Django | 17 | 3, 1 / 1, 12 | 0.532967 | 8, 1 / 2, 6 | 0.381282 | −0.151685 |
| E1.0 | pandas | 13 | 3, 2 / 2, 6 | 0.076316 | 11, 1 / 0, 1 | — | — |
| E1.0 | NumPy | 21 | 3, 2 / 3, 13 | 0.211268 | 9, 3 / 2, 7 | 0.237057 | 0.025790 |
| E1.0 | scikit-learn | 19 | 4, 1 / 1, 13 | 0.588826 | 8, 0 / 4, 7 | 0.298605 | −0.290221 |

### Why the scores differ

For any eligible table let T be all unordered pairs of returners, A and B the numbers grouped together in W1 and W2 respectively, and J the number together in both. Each is a sum of combinations x(x−1)/2 over the total, row totals, column totals or cells respectively. Under the fixed-margin reference, E = AB/T and ARI = (J−E) / ((A+B)/2−E). The table expands the published ARIs arithmetically. It introduces no new model, outcome or significance test. Only eligible scores are decomposed. E and the final two columns are rounded after calculation.

| Case | Method | T | A | B | J | E | J−E | (A+B)/2−E |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| pytest | Volume | 45 | 29 | 24 | 14 | 15.47 | −1.47 | 11.03 |
| pytest | K-Means | 45 | 20 | 24 | 14 | 10.67 | 3.33 | 11.33 |
| Django | Volume | 136 | 84 | 84 | 69 | 51.88 | 17.12 | 32.12 |
| Django | K-Means | 136 | 64 | 66 | 44 | 31.06 | 12.94 | 33.94 |
| pandas | Volume | 78 | 38 | 38 | 20 | 18.51 | 1.49 | 19.49 |
| NumPy | Volume | 210 | 130 | 120 | 85 | 74.29 | 10.71 | 50.71 |
| NumPy | K-Means | 210 | 102 | 100 | 61 | 48.57 | 12.43 | 52.43 |
| scikit-learn | Volume | 171 | 101 | 101 | 84 | 59.65 | 24.35 | 41.35 |
| scikit-learn | K-Means | 171 | 83 | 87 | 55 | 42.23 | 12.77 | 42.77 |

The numerator measures how many more pairs remained together than expected under the reference. The denominator rescales this quantity using the two margins. Comparing raw label changes or J alone would miss this distinction. Pairs share accounts and cannot be treated as independent experimental observations.

## Original cases under v1.0

### Flask

**Observed.** The [verified history](../experiments/stage5c/coverage.json) yielded one W1 commit and one W1 account. W2 contained three eligible accounts, including two repeat accounts. A threshold needs distinct counts on both sides, and two clusters need distinct feature vectors. Neither W1 fit existed. One returner also failed the minimum of ten.

**Interpretation.** Complete coverage and sufficient variation are separate conditions. A return rate of 100% here has a denominator of one. Later observations cannot supply missing W1 variation without changing the research design. A quiet interval, work outside the reachable branch or activity in other channels could all produce sparse observations. The records do not distinguish these explanations.

### pytest

**Observed.** Of 13 W1 repeat accounts, eight were in K-Means group 0 and five in group 1. The W1 repeat group had median C = 3 and D = 2. K-Means group 1 had median C = 8 and D = 4. Among ten returners, volume margins changed from 2/8 to 7/3, while K-Means margins changed from 5/5 to 7/3.

**Deduction.** The methods classified the same three returners in group 1 in W2 because their sizes were equal and one group was nested inside the other. The volume table shows five repeat-to-singleton moves. Only two were K-Means 1→0 moves. The other three already belonged to K-Means group 0 in W1. Both tables preserved 14 co-grouped pairs, yet volume fell below its expectation and K-Means exceeded its lower expectation. This accounts for the opposite signs. A negative ARI does not imply that individual behavior systematically reversed.

**Uncertainty.** The W1 feature split may have absorbed modest changes in repeat participation. The aggregate medians cannot establish the trajectories or intentions behind those changes. Removing multi-parent commits left nine returners, excluding both filtered and common comparisons. Robustness to that choice remains unknown.

## Replication cases under E1.0

### Django

**Observed.** Volume kept 12 of 13 W1 repeat returners together in the repeat category and three of four singletons in the singleton category. The paired margins remained 4/13 despite one move each way. K-Means changed from 9/8 to 10/7. Its W1 group 1 had median C = 3.5, D = 2 and C/D = 2, compared with 3, 2 and 1.273 among all repeat accounts. These are separate medians.

**Deduction.** Two accounts moved from K-Means 1 to 0. At most one could have ceased being a repeat account, so at least one changed cluster while still making multiple commits. Volume preserved a larger excess of co-grouped pairs over chance (17.12 versus 12.94) with similar normalizing terms. The coarser boundary therefore yielded higher agreement in this case. Whether the additional movement reflects changes in date concentration, date count or both cannot be recovered from aggregate medians.

### pandas

**Observed.** In W1, 48 of 62 accounts had a single commit. Each maps to the identical log-feature point (0, 0) before standardization. Thirteen of the 14 repeat accounts also belonged to group 0. W1 therefore split 61/1, before any selection of returners. The W2 split was 71/2. All ten W1 refits reproduced the same division, yet every initialization comparison failed the minimum group size.

**Plausible mechanism.** K-Means minimizes within-group squared distances without requiring balanced sizes. A concentration of identical observations and a sufficiently distant point can make allocating one center to that point advantageous. The large concentration is observed. Its contribution to the fitted objective relative to other candidate partitions has not been measured. No conclusion about a particular contributor, professional role, automation or abnormal conduct follows. The private singleton vector and both reconstructible centers remain withheld.

**Consequence.** The paired W1 margin was already 12/1. Even a diagonal-looking transition table cannot overcome the missing second member. Volume met the gates, with 20 co-grouped pairs against 18.51 expected. It is the only reportable score here. There is no basis for ranking the methods in this case.

### NumPy

**Observed.** Both methods changed five labels among 21 returners. The volume margins were 5/16 and 6/15, whereas K-Means had 12/9 and 11/10. Volume preserved 85 co-grouped pairs against 74.29 expected. K-Means preserved 61 against 48.57. The larger adjusted excess under K-Means explains the small positive difference despite equal switch counts. In W1 the median D was 3 for repeat accounts and 4.5 in K-Means group 1. Seeds 5 and 9 moved five W1 assignments relative to the reference, with ARI 0.671762 each. The other eight refits agreed exactly. Seed 42 remained primary.

| NumPy population and rules | n | Volume W1 × W2 | K-Means W1 × W2 | Volume ARI | K-Means ARI | Δ |
| --- | ---: | --- | --- | ---: | ---: | ---: |
| Original, full | 21 | 3, 2 / 3, 13 | 9, 3 / 2, 7 | 0.211268 | 0.237057 | +0.025790 |
| Original, common | 19 | 2, 1 / 3, 13 | 7, 3 / 2, 7 | 0.237628 | 0.179012 | −0.058616 |
| Filtered, common and full | 19 | 4, 0 / 2, 13 | 10, 4 / 1, 4 | 0.591656 | 0.185603 | −0.406053 |

**Composition.** Restricting the original assignments to common returners removed two observations from the K-Means 0→0 cell. In the volume table one observation left 0→0 and one left 0→1. The sign changed before any reassignment on this subset.

**Changed measurements and fitted rules.** Removing 76 and 80 multi-parent commits in W1 and W2 reduced the eligible populations from 63 to 61 and 54 to 53. On the common 19, one volume assignment moved from 1 to 0 in each window. Under K-Means four moved that way in W1 and two in W2. The cutoff remained one. The larger negative difference arose mainly through increased volume agreement. The filtered models used all remaining W1 accounts. There was no fit on the intersection. This comparison cannot separate changes in each account's measurements from changes in W1 scaling and centers, or identify the purpose of multi-parent commits.

### scikit-learn

**Observed.** Volume preserved 13 of 14 repeat returners and four of five singletons. K-Means preserved seven of eleven group 1 returners, with four moving to group 0 and none moving the other way. Among all eligible accounts the W1 group 1 medians were C = 9 and D = 8, compared with 4 and 3 among all repeat accounts. The corresponding W2 group 1 medians were 6 and 5.

**Deduction.** At most one of the four K-Means 1→0 moves can coincide with a repeat-to-singleton move. At least three accounts therefore crossed the profile boundary while remaining repeat contributors. The volume excess over expected co-grouping was 24.35 pairs, compared with 12.77 under K-Means. The denominators were similar. A shift in the distribution of activity across dates is plausible. Changes in group medians also reflect membership turnover, so they cannot demonstrate within-person decline.

## Connection to the registered topic

Professional software behavior includes implementation, review, coordination, maintenance and judgment under task constraints. The repository records a subset of events. A profile in this study is a rule assigning an account-window to a region of activity space. Its meaning depends on the repository, attribution rules and observation interval. A group number has no common occupational meaning across projects.

| Construct | Available evidence | What a stronger interpretation would require |
| --- | --- | --- |
| Observable activity and objective characteristics | Event counts, UTC dates, parent counts and deterministic summaries under documented inclusion rules | Independent checks of attribution, integration conventions and coverage of other contribution channels. Objectivity concerns repeatability of measurement. |
| Professional behavior | Recorded author activity in a selected history | Task context and complementary evidence from reviews, issues and coordination. [Bacchelli and Bird](literature_review.md#11-expectations-outcomes-and-challenges-of-modern-code-review) describe outcomes that commit records omit. |
| Subjective characteristics | No perception, motivation, confidence or preference was measured | Voluntary, validated instruments with a named task, reference period and comparison group. Assess response bias and comparability across contexts. |
| Expertise | No independent criterion for quality of task performance | Define a domain such as diagnosing a regression. Use representative tasks, multiple observations, difficulty controls and assessors blinded to GitHub activity. Compare with independent outcomes on held-out tasks. |
| Expertise levels | Neither volume nor centroid order defines a level | Justify proficiency boundaries against external performance standards. Check agreement between assessors, reliability near boundaries and transfer across tasks. Allow uncertain classifications. |

Self-assessment concerns a person's judgment about their capability. Task performance, peer recognition, project responsibility and years of experience have distinct sources of error. Disagreement between these measures would itself require investigation. Validating labels derived from commit volume against those same counts would be circular. Even highly persistent assignments supply no evidence of competence, seniority, productivity or a subjective trait.

The defensible contribution is an account of **when a comparison can be made and why its direction can change** under a fixed design. The [next proposed study](future_research.md) asks whether that pattern persists across non-overlapping calendar intervals within the same projects. Shared contributors and practices may still induce dependence.

## Supplementary evidence after Stage 6C

The student subsequently authorized [S1.0](supplementary_component_protocol.md), a post-hoc component comparison. The [Stage 6D report](../experiments/stage6d/README.md) retains the original two methods and adds K-Means on standardized log commit volume. This intermediate rule helps distinguish a change in the count boundary from a change in feature representation.

On the original returners, the two-coordinate profile exceeded log-volume clustering by 0.443782 in Django and 0.094900 in NumPy. The two methods tied in pytest and the profile was lower by 0.701395 in scikit-learn. The NumPy representation contrast remained positive on the common sample under both inclusion rules, even as the earlier profile-versus-threshold contrast reversed. In pandas the log-volume method had a diagonal 7/6 paired table but the two-coordinate method still failed its W1 group minimum. Flask remained unavailable.

These contrasts qualify the interpretation of the original evidence without changing its results. The alternative rule can reproduce the pytest advantage over the threshold using volume alone. The comparison with the same clustering settings provides no consistent direction across the evaluable cases. A different distance geometry, estimated boundaries and selection into the returning population remain relevant. No inference about proficiency or a causal role for either coordinate follows.
