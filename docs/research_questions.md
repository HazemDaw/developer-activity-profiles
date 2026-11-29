# Research question and comparison for review

**Approved scope.** «Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики». The [Individual Assignment](research_plan.md) defines seven stages totalling 36 days. The university artifact deadline is 11 January 2027 at 23:59. The announcement supplied to the student leaves the time zone unspecified.

**Proposed empirical question.** Among linked accounts with recorded commits in two selected public Python repositories, how stable are activity profiles based on the number of recorded dates and commits per recorded date across two consecutive eight-week windows, compared with grouping accounts by commit count alone?

This exploratory study of observable activity uses one account in one repository during one window as its unit. The outcome is agreement between groupings of returning accounts. A separate Stage 5 question concerns the evidence needed to interpret a pattern as a professional role, level of expertise or subjective characteristic. The [literature review](literature_review.md) documents the evidence previous studies used. A literature-based treatment of that question requires confirmation from Sergey.

## Measures and proposed methods

| Measure | Definition for an eligible account, repository and window | Use |
| --- | --- | --- |
| Commit count, C | Distinct eligible commit SHAs attributed to the linked author | Volume comparator and descriptive reference |
| Recorded dates, D | Number of distinct UTC calendar dates of the eligible commits, using the committer clock defined in the protocol | Number of dates represented |
| Commits per recorded date, C/D | Mean number of commits per UTC date with at least one record | Concentration on observed dates |
| Merge count, M | Eligible SHAs with more than one parent | Workflow context and sensitivity check |

For example, eight commits on one UTC date give D = 1 and C/D = 8. One commit on each of eight dates gives D = 8 and C/D = 1. The second pair of values is identical whether the eight dates are consecutive or a week apart. These features discard calendar spacing. Hours worked and regularity of work are unobserved, and a rebase can change the committer dates.

- **Descriptive reference.** Tabulate accounts with one commit and with repeated commits (C ≥ 2) in each window. Their relative sizes reveal how common one-off records are.
- **Primary volume comparator.** Using all eligible W1 accounts in each repository, consider every distinct observed count except the largest as a cutoff t. Choose the t that minimizes the absolute difference in group sizes for C ≤ t and C > t. Choose the smaller cutoff if several give the same minimum. Equal counts always stay together, even when this leaves groups imbalanced. Freeze t for W2. Report t, the number of accounts equal to t and both group sizes in each window. A single distinct W1 count leaves the comparator unavailable.
- **Candidate.** Fit two-cluster k-means on all eligible W1 accounts in each repository. Use ln(D) and ln(C/D), standardize by the W1 means and population standard deviations, and drop constant columns. Use Euclidean distance, k-means++ initialization, 20 starts and seed 42. Freeze the transformation and centroids for nearest-centroid assignment in W2. Pin the implementation version at Stage 4. Identify clusters using their W1 centroids throughout the transition tables.
- **Hypothesis.** Accounts with equal volume may receive different candidate labels because their commits occupy different numbers of dates. Conversely, the two methods may produce very similar partitions: D × (C/D) equals C for every row. Cross-tabulate their labels in each window to show the extent of agreement.

## Evaluation contract to freeze before collection

1. **Coverage and profiles.** Report W1-only, W2-only and returning account counts per repository. Give the returning count as a fraction of each window's eligible accounts. For each method and window show group sizes and group medians of C, D and C/D in original units, using all eligible accounts. An account absent from a window has no observed profile in it.
2. **Feasibility rule.** Freeze these thresholds before collection. For a temporal ARI, require two complete windows, a fitted method, at least 10 returning accounts and at least two returners in **each of the two groups in each window**. A transition cell may be zero. Skip the candidate fit if fewer than two distinct W1 feature vectors survive scaling. If a rule fails, a partition collapses or a score is undefined, mark that method's temporal result **inconclusive**, give the reason and omit its ARI. Preserve available counts, medians and transitions. Keep the thresholds, cases and windows fixed after seeing results. These minimums exclude trivial partitions and carry no power guarantee.
3. **Primary comparison.** Align the same returning accounts by numeric ID in both windows. For each eligible method, report its adjusted Rand index (ARI) and a two-by-two transition table with paired group totals. ARI measures chance-adjusted agreement about which pairs of accounts belong together, independent of label names. Report the difference (candidate minus volume comparator) only when both pass the rule on the identical paired sample. A larger ARI describes greater partition agreement among those returners. Overall method quality, external validity, professional expertise and industrial usefulness each require other evidence.
4. **Sensitivity.** Check initialization by refitting on all eligible W1 accounts with seeds 0–9. Compare each fit with the primary W1 partition on those same W1 accounts, reporting the ARI range and number of valid fits. Apply the same size thresholds to the accounts and groups in this within-W1 check. For merge sensitivity, exclude multi-parent commits, rebuild both windows and refit the cutoff, scaling and centroids on all eligible W1 accounts under that exclusion. Reapply the temporal rule on each run's returning set and on the common returning set. Report attrition and any inconclusive comparisons. Present each repository separately.

All W1 fits precede selection of the returning subset. W2 contributes only to assignment, coverage and evaluation. An account active in both repositories remains a separate case in each.

## Industrial question and decisions

A candidate client is an open-source programme office or a library maintenance team. A maintainer preparing a handover might use an aggregate table to ask how many recorded dates a typical repeat contributor's commits occupied during a release interval. The intended user, workflow and reviewer are unconfirmed.

If the client confirms this task, compare a count-only table with a table that adds the date-based summaries on matched repository-window examples. Define the question, reference answer from the event records, and what counts as a correct answer before the demonstration. Record correctness and time per task, alternate display order across examples, and report the number of reviewers and tasks. A single review supports a case illustration only. The statistical baseline above and the client's actual existing process are separate comparisons.

| Decision owner | Decision needed before proceeding |
| --- | --- |
| Student | Approve or revise the empirical question, case repositories, windows, clock, baseline, clustering and sparse-sample rules. Record the dated decision. |
| Student with Sergey | Confirm the industrial client, intended user, use case, existing process and industry reviewer. Confirm whether a literature-based discussion of expertise levels and subjective characteristics fulfils Stage 5 given the absence of empirical labels. Any participant instrument needs separate scope and consent. |

**Proposed schedule.** Freeze the design and test the collector by 5 December. Use 6–15 December for bounded collection and features, then 16–22 December for comparison and sensitivity checks. Prepare the supervisor discussion by 25 December and reserve the remaining time for the report, review and submission. If coverage is poor, keep the descriptive comparison and explain the missing stability evidence. The [sampling protocol](data_sampling_protocol.md) defines this fallback. These dates are working targets.
