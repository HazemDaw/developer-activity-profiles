# Threats to validity

**Scope.** The [scientific discussion](scientific_discussion.md) compares agreement between two partitions of the same returning accounts in each repository. The findings concern verified histories, specified windows and frozen rules. A reproducible number can still answer a narrower question than the one a reader has in mind.

## Construct validity

**What is recorded.** Eligibility requires a retained commit attributed to a linked GitHub author. The date comes from the committer clock. A maintainer can integrate another person's change later, and multiple changes can be combined or rewritten. D measures dates present in the record. It discards the spacing of events, elapsed work time and within-day timing. C/D can be identical for accounts with very different schedules. Reviews, designs, unsuccessful changes, issue discussions and private work can leave no eligible commit. The [literature on platform coverage and review](literature_review.md) explains why missing activity is ambiguous.

**Dependence between measures.** C = D × (C/D), hence ln C = ln D + ln(C/D) for every eligible account. The profile separates dimensions that volume combines. Both representations carry volume information. Standardization changes the weight of each coordinate in Euclidean distance. A change from balanced thresholding of counts to clustering two standardized log measures simultaneously changes the representation, weighting and splitting rule. Δ cannot identify the contribution of any one component.

**What a group means.** The volume rule favors balance subject to ties. K-Means minimizes within-group squared distance at fixed k = 2. Neither establishes that the population contains two natural classes. K-Means may isolate a distant observation or divide a continuous distribution. A stable partition can still be a poor representation of professional work. Group labels preserve W1 order for interpretation within a case. Assigning them a skill ranking would require external validation.

## Population and selection

The target of the temporal comparison is agreement **conditional on observation in both windows**. In the [replication counts](../experiments/stage6b3b/coverage.json), 20.97%–36.54% of W1 accounts returned. The paired accounts comprised 17.81%–44.19% of W2. The proportions use different denominators. A W1-only account might later return or continue in another channel. W2-only accounts need not be new to the project. Restricting the W1 fit to returners would let future presence influence the reference. W2-only accounts enter W2 descriptions and have no W1 measurement.

Single-commit accounts are eligible and share the same point D = C/D = 1. Their multiplicity affects the balanced cutoff, the W1 means and standard deviations and the weight placed on that point by K-Means. They can be common in a fit yet uncommon among returners. For example, Django has 33 W1 singletons among 54 eligible accounts, but only four among 17 returners. Removing singletons after observing this contrast would change both the study population and the question.

An account may be shared or a person may use several accounts. Bot and linkage rules can misclassify contributions. Applying the same numeric account key within a case reduces inconsistent matching without resolving person identity. No cross-project linkage was performed. Selection into public work, projects and observation windows prevents extrapolation to all software developers.

## Internal validity and robustness

| Threat | Existing safeguard | Remaining uncertainty |
| --- | --- | --- |
| Leakage from W2 | Fit the threshold, means and standard deviations of the log features, and centroids on all W1 accounts. Apply them unchanged in W2. Match returners after assignment. Independent W1 checks reproduced the fits. | Frozen parameters can become less representative as activity changes. The test measures persistence relative to the original boundary. |
| Initialization | Seeds 0–9 were compared separately with seed 42 on the same W1 accounts. The reference was never optimized. | Agreement across starts concerns local solutions. It does not test sampling variation, calendar effects or alternative k. NumPy varied across seeds. The pandas singleton precluded every seed score. |
| Multi-parent commits | Rebuild features and eligibility before refitting. Compare both runs on the same intersection without fitting on the subset. | Parent count cannot identify all integrations. Exclusion changes both inputs and fitted rules. Zero removals in Django, pandas and scikit-learn leave no variation to test. |
| Ascertainment | Both windows use one tip per case. Complete parent traversal and API reconciliation provide evidence for reachable history at that pin. | Later history can omit work that was rebased or removed. Reachability at retrieval cannot establish a contemporaneous view. The original and extended protocols used different page caps. |
| Interpretation after seeing outcomes | The original and extension protocols, outcomes and denominators remain separate. The [recovery amendment](replication_recovery_r1.md) concerns failed acquisition. | The extension was motivated by the original results. Stage 6C explanations are retrospective. They must not be presented as prespecified predictions. |

An apparent reversal has different interpretations depending on which observations change. For NumPy the sign already reverses on the common sample using the original assignments. For pytest, the common sample fails the size rule. An omitted filtered estimate cannot be interpreted as either a reversal or confirmation. See the [original](../experiments/stage6a/results.json) and [extended](../experiments/stage6b4/results.json) sensitivities.

## Statistical conclusion validity

- **Eligibility is a minimum condition.** Ten returners and two per paired group in each window exclude some trivial comparisons. They are neither a power calculation nor a precision guarantee. One account participates in many pairs. For example, in pytest each of ten accounts belongs to nine of the 45 unordered pairs. Treating those pairs as independent observations would exaggerate the available information.
- **Imbalance affects interpretation.** Small groups have few within-group pairs. A partition dominated by one group may have many unchanged labels even under weak separation. The pandas gate failure is informative about applicability. It cannot be counted as a defeat, a tie or an ARI of zero.
- **ARI has a specific reference model.** Its chance correction conditions on the paired group sizes. Different margins change expected co-grouping and normalization. A complete label exchange preserves pair membership and can give ARI = 1. A negative ARI indicates less co-grouping than the reference expectation. ARI measures neither distance from a centroid nor amount of behavioral change. Always read it with [the transitions and pair arithmetic](scientific_discussion.md#why-the-scores-differ). See [Hubert and Arabie](literature_review.md#7-comparing-partitions) and [Gates and Ahn](literature_review.md#8-the-impact-of-random-models-on-clustering-similarity).
- **The denominator is conditional.** Only cases passing both methods' gates contribute a direction. The design can exclude precisely the cases with sparse or concentrated activity. Report eligibility alongside directions. No pooled effect, significance test or population estimate follows from the count of directions.

## External validity, reproducibility and privacy

The projects were selected purposively and share a language ecosystem. They may also share developers, tooling and work cycles. Consecutive windows within one project and observations across projects cannot be presumed independent. The baseline and the candidate are compared against the same accounts within each case. This controls the immediate comparison population and leaves ecosystem selection unresolved.

Checksums, pinned software, synthetic tests and repeated byte agreement support computational repeatability on the archived inputs. They cannot establish that the instruments measure expertise or that another researcher can obtain the same evidence. The [assessment analysis](assessment_gap_analysis.md#independent-reproducibility-and-disclosure-risk) distinguishes an aggregate arithmetic check, reproduction of fits and independent verification of acquisition. The exact matched records and singleton measurements remain private. Any future disclosure decision must consider what the published aggregates and public histories reveal together.
