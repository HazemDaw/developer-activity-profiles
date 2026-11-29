# Research question and comparison for review

**Approved scope.** «Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики». The [Individual Assignment](research_plan.md) defines seven stages totalling 36 days. The university artifact deadline is 11 January 2027 at 23:59. The announcement supplied to the student leaves the time zone unspecified.

**Proposed empirical question.** Among linked accounts with recorded commits in two selected public Python repositories, how stable are activity profiles based on the number of recorded dates and commits per recorded date across two consecutive eight-week windows, compared with grouping accounts by commit count alone?

The empirical unit is one account in one repository during one window. The comparison asks about persistence of visible participation among returning accounts. A second, literature-based question addresses the rest of the topic: what evidence would justify interpreting these patterns as professional roles, expertise levels or subjective characteristics? The [literature review](literature_review.md) documents the evidence previous studies used. The student should agree with Sergey on whether this treatment meets the assignment before data collection.

## Measures and proposed methods

| Measure | Definition for an eligible account, repository and window | Use |
| --- | --- | --- |
| Commit count, C | Distinct eligible commit SHAs attributed to the linked author | Count-only baseline |
| Recorded dates, D | Distinct UTC calendar dates of the eligible commits, using the committer clock defined in the protocol | Spread across dates |
| Commits per recorded date, C/D | Mean number of commits per UTC date with at least one record | Concentration on observed dates |
| Merge count, M | Eligible SHAs with more than one parent | Workflow context and sensitivity check |

For example, eight commits can occupy one recorded date or eight. Both cases have the same baseline label. Their values of D and C/D differ. A rebase or a maintainer integrating patches together could also produce the first pattern. The dates belong to commits attributed to the account and need not correspond to days the author worked.

- **Baseline.** Label each observed account as having one commit or repeated commits (C ≥ 2). This rule needs no training and includes occasional contributors. Report the number in each group so an apparently stable majority is visible.
- **Candidate.** Fit k-means with two clusters separately for each repository on its first window (W1). Use the natural logarithms of D and C/D. Standardize each column using its W1 mean and population standard deviation, dropping any constant column. Assign second-window (W2) rows to their nearest frozen centroid. Use Euclidean distance, k-means++ initialization, 20 starts and seed 42. Pin the implementation version at Stage 4. Report group sizes and medians in original units. The two-cluster choice keeps the comparison small and gives both methods the same number of possible groups.
- **Hypothesis.** The timing features may produce a repeatable distinction within the baseline's repeat-commit group. They might simply recover the volume split. Show the cross-tabulation and medians of D and C/D under each method in each window to distinguish these outcomes. Professional ability, motives, teamwork quality and hours worked remain unverified.

## Evaluation contract to freeze before collection

1. **Coverage first.** For each repository, report W1-only, both-window and W2-only account counts. Give the paired count as a fraction of each window's accounts. Show all eligible accounts in the single-window descriptions. A missing account has no observed profile for that window.
2. **Primary comparison.** Within each repository, order the same returning accounts by stable ID in both windows. For each method calculate the adjusted Rand index (ARI) between its W1 and W2 partitions. ARI measures agreement in which pairs are grouped together, corrects for chance, and tolerates arbitrary cluster names. Report both ARIs, their difference (candidate minus baseline), the paired sample size and a two-by-two transition table per method. A larger ARI means greater persistence on those accounts. It establishes neither accuracy nor professional value.
3. **Stability checks.** Refit on W1 with seeds 0–9 using the same settings. Report the range of ARIs against the primary W1 partition. Then exclude merge commits, rebuild both windows and rerun both methods. Report how many accounts disappear and compare stability on the common paired subset as well as on each run's eligible pairs. Present the two repositories side by side. A difference between repositories is a case finding, with release schedules and integration workflows as possible explanations.
4. **When evidence is thin.** Proposed reporting rules are at least 10 paired accounts per repository and at least two paired accounts in each occupied group of each binary partition, with both groups represented. If a partition fails, show counts and transitions where available and mark its stability comparison insufficient. Skip the candidate fit if W1 lacks two distinct feature vectors after scaling. Keep the descriptive results even if neither repository supports the comparison. These cutoffs guard against trivial scores and have no statistical power guarantee.

These are retrospective within-repository comparisons. Recurrence of the same account is necessary for the paired question. Group membership in W2 never determines fitting, transformations or thresholds in W1. An account active in both repositories remains a separate case in each. These results cannot establish generalization to unseen people or organizations.

## Industrial question and decisions

A candidate client is an open-source programme office or a library maintenance team. A maintainer preparing a handover might use an aggregate table to see whether repeated contributions arrived on a few dates or were spread over the period. The same table could help a team decide which release interval deserves a closer look. The current workflow, intended decision and reviewer are unknown.

If the client confirms this task, compare a count-only table with a table that adds the date-based summaries on matched repository-window examples. Define the question, reference answer from the event records, and what counts as a correct answer before the demonstration. Record correctness and time per task, alternate display order across examples, and report the number of reviewers and tasks. A single review supports a case illustration only. The statistical baseline above and the client's actual existing process are separate comparisons.

| Decision owner | Decision needed before proceeding |
| --- | --- |
| Student | Approve or revise the empirical question, case repositories, windows, clock, baseline, clustering and sparse-sample rules. Record the dated decision. |
| Student with Sergey | Confirm the industrial client, use case, existing process and reviewer. Confirm how Stage 5 should address expertise and subjective characteristics in the absence of external labels. Any participant instrument needs separate scope and consent. |

**Proposed schedule.** Freeze the design and test the collector by 5 December. Use 6–15 December for bounded collection and features, then 16–22 December for comparison and sensitivity checks. Prepare the supervisor discussion by 25 December and reserve the remaining time for the report, review and submission. If coverage is poor, keep the descriptive comparison and explain the missing stability evidence. The [sampling protocol](data_sampling_protocol.md) defines this fallback. These dates are working targets.
