# Research questions and comparison rationale

**Approved scope.** «Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики». The [Individual Assignment](research_plan.md) defines seven stages totalling 36 days. The university artifact deadline is 11 January 2027 at 23:59. The announcement supplied to the student leaves the time zone unspecified.

The student approved [study protocol v1.0](empirical_study_design.md) on 2026-12-15. It governs the empirical component of this Research Project. Supervisor confirmation of the narrowed scope remains pending.

## Primary research question

Among linked GitHub accounts with recorded commits in two selected public Python repositories, how stable are activity profiles based on the number of recorded dates and commits per recorded date across two consecutive eight-week windows, compared with grouping accounts by commit count alone?

This exploratory study of observable activity uses one account in one repository during one window as its unit. The outcome is agreement between groupings of returning accounts. A separate Stage 5 question concerns the evidence needed to interpret a pattern as a professional role, level of expertise or subjective characteristic. The [literature review](literature_review.md) documents the evidence previous studies used. A literature-based treatment of that question requires confirmation from Sergey.

## Measures and comparison

| Measure | Definition for an eligible account, repository and window | Use |
| --- | --- | --- |
| Commit count, C | Distinct eligible commit SHAs attributed to the linked author | Volume comparator and descriptive reference |
| Recorded dates, D | Number of distinct UTC calendar dates of the eligible commits, using the committer clock defined in the protocol | Number of dates represented |
| Commits per recorded date, C/D | Mean number of commits per UTC date with at least one record | Concentration on observed dates |
| Merge count, M | Eligible SHAs with more than one parent | Workflow context and sensitivity check |

For example, eight commits on one UTC date give D = 1 and C/D = 8. One commit on each of eight dates gives D = 8 and C/D = 1. The second pair of values is identical whether the eight dates are consecutive or a week apart. These features discard calendar spacing. Hours worked and regularity of work are unobserved, and a rebase can change the committer dates.

- **Descriptive reference.** Tabulate accounts with one commit and with repeated commits (C ≥ 2) in each window. Their relative sizes reveal how common one-off records are.
- **Primary volume comparator.** Using all eligible W1 accounts in each repository, consider every distinct observed count except the largest as a cutoff t. Choose the t that minimizes the absolute difference in group sizes for C ≤ t and C > t. Choose the smaller cutoff if several give the same minimum. Equal counts always stay together, even when this leaves groups imbalanced. Freeze t for W2. Report t, the number of accounts equal to t and both group sizes in each window. A single distinct W1 count leaves the comparator unavailable.
- **Candidate.** Fit two-cluster k-means on all eligible W1 accounts in each repository. Use ln(D) and ln(C/D), standardize by the W1 means and population standard deviations, and drop constant columns. Use Euclidean distance, k-means++ initialization, 20 starts and seed 42. Freeze the transformation and centroids for nearest-centroid assignment in W2. The [pinned implementation](../pyproject.toml) uses lexicographic W1 centroid order in both windows. Exact distance ties go to the first centroid.
- **Hypothesis.** Accounts with equal volume may receive different candidate labels because their commits occupy different numbers of dates. The methods may also produce similar partitions because D × (C/D) equals C for every row. Cross-tabulate their labels in each window to show the extent of agreement.

## Evaluation contract

1. **Coverage and profiles.** Report W1-only, W2-only and returning account counts per repository. Give the returning count as a fraction of each window's eligible accounts. For each method and window show group sizes and group medians of C, D, C/D and M in original units, using all eligible accounts. An account absent from a window has no observed profile in it.
2. **Feasibility rule.** For a temporal ARI, require two complete windows, a fitted method, at least 10 returning accounts and at least two returners in **each of the two groups in each window**. A transition cell may be zero. Skip the candidate fit if fewer than two distinct W1 feature vectors survive scaling. If a rule fails, a partition collapses or a score is undefined, mark that method's temporal result **inconclusive**, give the reason and omit its ARI. Preserve available counts, medians and transitions. Keep the thresholds, cases and windows fixed after seeing results. These minimums exclude trivial partitions and carry no power guarantee.
3. **Primary comparison.** Align the same returning accounts by numeric ID in both windows. For each eligible method, report its adjusted Rand index (ARI) and a two-by-two transition table with paired group totals. ARI measures chance-adjusted agreement about which pairs of accounts belong together, independent of label names. Even a complete exchange of the two frozen assignments can yield ARI = 1. Show transitions to reveal those switches. Report the difference (candidate minus volume comparator) only when both pass the rule on the identical paired sample. A larger ARI describes greater partition agreement among those returners. Overall method quality, external validity, professional expertise and industrial usefulness each require other evidence.
4. **Sensitivity (prespecified, implementation pending).** Check initialization by refitting on all eligible W1 accounts with seeds 0–9. Compare each fit with the primary W1 partition on those same W1 accounts, reporting the ARI range and number of valid fits. Apply the same size thresholds to the accounts and groups in this within-W1 check. For merge sensitivity, exclude multi-parent commits, rebuild both windows and refit the cutoff, scaling and centroids on all eligible W1 accounts under that exclusion. Reapply the temporal rule on each run's returning set and on the common returning set. Report attrition and any inconclusive comparisons. Present each repository separately.

All W1 fits precede selection of the returning subset. W2 contributes only to assignment, coverage and evaluation. An account active in both repositories remains a separate case in each.

## Interpretation within the official topic

The theoretical question is what evidence would justify an interpretation in terms of expertise or subjective characteristics. The study has neither independent expertise labels nor subjective assessments. The [literature review](literature_review.md) and theoretical discussion will address those constructs, subject to Sergey's confirmation of sufficiency. Avoid inferring personal traits, competence or productivity from the groups.

The former Industrial Project proposal considered a maintainer handover and an industry review. This historical idea is outside the frozen study. The [current submission requirements](RESEARCH_CONTEXT.md) reflect the Research Project classification. No client evaluation is part of the primary or secondary analyses.
