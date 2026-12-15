# Empirical study design · Version 1.0

| Decision | Record |
| --- | --- |
| Status | Frozen by the student on **2026-12-15**, before collection or inspection of study-window data, following methodological review with ChatGPT |
| Study type | Exploratory retrospective empirical study |
| Sampling method | Purposive case selection |
| Supervisor confirmation | **Pending** for the narrowed empirical scope and the sufficiency of the literature-based treatment of expertise and subjective characteristics |
| Implementation at freeze | [Merged Stage 4B](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/ccda5e563e03b86254c3ff5159e04b549e1ec351) with synthetic validation only |

This document governs the primary and secondary analyses. The [sampling instructions](data_sampling_protocol.md) and [implementation notes](methodology.md) explain how to carry them out. Approval records design choices. No study-window results or case-specific branch tips are recorded here.

The student's **Research Project** retains the [registered Individual Assignment](research_plan.md) and the official topic «Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики». Sergey accepted GitHub activity analysis as a starting point. Approval of the seven stages does not imply supervisor approval of this protocol.

## Primary research question

Among linked GitHub accounts with recorded commits in two selected public Python repositories, how stable are activity profiles based on the number of recorded dates and commits per recorded date across two consecutive eight-week windows, compared with grouping accounts by commit count alone?

The comparison concerns agreement among returning accounts. The unit is a linked GitHub account × repository × observation window. Fit, evaluate and report **each repository independently**. Never pool contributors, transformations, cutoffs, centroids or scores across cases.

## Cases and time

The two cases are `pallets/flask` and `pytest-dev/pytest`. They represent familiar public Python tools in different domains. Case selection preceded inspection of the study windows. Each case uses the same half-open UTC intervals, with the start included and the end excluded.

| Window | Interval | Duration | Use |
| --- | --- | --- | --- |
| W1 | `[2026-06-01T00:00:00Z, 2026-07-27T00:00:00Z)` | 56 days | Fit both methods on all eligible accounts |
| W2 | `[2026-07-27T00:00:00Z, 2026-09-21T00:00:00Z)` | 56 days | Assign all eligible accounts using both frozen W1 fits |

After authorization to collect, verify repository identity and public non-fork status. Record [one observed default-branch tip SHA per repository](data_sampling_protocol.md#record-the-default-branch-tip), the branch, numeric repository ID and UTC observation time. Use that immutable tip for both windows and all retries. Compare each manifest against the saved record. Reconstructing earlier dates from a later reachable history cannot establish what GitHub displayed at the time. This is a retrospective comparison, with no prospective prediction claim.

## Observation and eligibility

1. Query commits reachable from the recorded tip with **100 records per page and at most 10 pages per repository-window**. Pad the API bounds by one second on each side. Apply the exact interval locally using the UTC committer timestamp. Keep the author timestamp when available. It does not determine inclusion.
2. Follow the [v2 collector](../nir_devprofiles/github_api.py). Count missing SHAs and deduplicate by numeric repository ID and normalized SHA within each query before the time filter. Exclude invalid committer timestamps, out-of-window rows, missing or invalid linked author IDs, then bots. Attribute to the top-level linked **author** using a positive numeric ID. Exclude type `Bot` or a login ending in `[bot]` case-insensitively. Audit unknown retained types and missing author dates.
3. Include all accounts with at least one retained commit, including one-commit accounts. Include multi-parent commits in the primary analysis. Never join on login, name or email. An account absent from a window has no row for that window.
4. Save the minimized snapshots, manifests, checksums, retrieval settings, revision and coverage audits under ignored `data/`. Reconcile all responses to exclusions plus retained rows. Preserve failed attempts. A malformed record, unfinished request or full last page at the cap precludes verified coverage. A failed or possibly truncated window makes the temporal comparison **inconclusive**. Report the reason and coverage evidence, without extrapolating or switching cases.
5. Require two complete v2 windows from the same repository and tip. Verify query bounds, counts, checksums, timestamps, distinct retained commits and no shared SHA across windows. Check the exact study dates, page settings and tip provenance against this protocol separately from the generic CLI checks. Publish only non-identifying aggregates.

## Measures and W1 fits

| Measure | Definition within a single account, case and window |
| --- | --- |
| C | Eligible distinct commit count |
| D | Number of distinct UTC calendar dates of those commits on the committer clock |
| C/D | Mean commits per recorded date, computed per account |
| M | Count of retained commits with more than one parent |

A recorded date shows when a retained commit was dated. It does not establish a working day, hours worked or regularity. Report single-commit and repeat-commit counts as a descriptive reference.

**Fit before pairing.** Both methods use all eligible W1 accounts, including those absent in W2. W2 participation must never select training accounts. No W2 observation contributes to feature selection, scaling, cutoff or centroids.

### Volume baseline

Consider every distinct observed W1 count except the largest as a cutoff t. Minimize the absolute difference in sizes of C ≤ t (group 0) and C > t (group 1). Choose the smaller cutoff on ties. Keep equal counts together. Freeze t for W2. With fewer than two distinct W1 counts the comparator is unavailable. Report t, the number at t in each window and the resulting group sizes.

### K-Means candidate

1. In numeric account order, form **(ln D, ln(C/D))**. Drop W1-constant columns even if they vary in W2. Center each retained column on its W1 mean and divide by its W1 population standard deviation (divisor n).
2. Fit scikit-learn 1.7.2 K-Means with **k = 2**, Euclidean distance, Lloyd iterations, k-means++ initialization, 20 initializations and random seed 42. The [pinned environment](../pyproject.toml) and [implementation](../nir_devprofiles/stability.py) fix these settings. Limit native thread pools to one during fitting.
3. Sort standardized W1 centroids lexicographically in retained feature order. Use this same order for labels 0 and 1 in both windows. Apply the frozen transformation and nearest-centroid rule at full precision. An exact distance tie goes to group 0. Rounded report values are for display only.
4. Fewer than two distinct standardized W1 vectors, no varying feature, invalid or coincident centers, or a degenerate W1 assignment leave the candidate unavailable. Never force a split. A W2 collapse leaves the W1 fit intact and prevents temporal scoring.

## Primary evaluation and reporting

After both fits and assignments, align returning accounts once on numeric `(repo_id, author_id)`. Both methods use this identical intersection. Keep all eligible accounts for the window summaries.

| Population | Report separately per repository |
| --- | --- |
| Each window | Coverage audit, eligible accounts, single and repeat counts, group sizes and medians of C, D, C/D and M in original units. Take medians over account ratios. Empty groups have null medians. |
| Each window with both methods | 2 × 2 cross-tabulation with volume rows and K-Means columns |
| Both windows | W1-only, W2-only and returning counts. Divide the returning count by each window's eligible count separately. An empty denominator gives an undefined proportion. |
| Returners for each fitted method | 2 × 2 transition matrix with W1 rows, W2 columns and paired group totals in the frozen label order |
| Eligible comparisons | Temporal adjusted Rand index (ARI) for each eligible method and **ARI(K-Means) − ARI(volume)** only when both qualify on the same returners |

**Feasibility rule.** Each ARI requires two verified complete windows, an available fit, non-degenerate paired partitions, at least **10 returning accounts** and at least **two returners in each group in each window**. Check paired row and column totals. A zero transition cell is allowed. These thresholds exclude trivial partitions and provide no statistical power guarantee.

If a check fails or the score is undefined, report **inconclusive** for that method with specific reasons and omit its ARI and the difference. Keep available counts, medians and transitions. If the CLI refuses unverified windows, use the audit and diagnostic to explain the missing comparison. Never relax the rule after inspection.

ARI measures chance-adjusted agreement in which pairs share a group. It is invariant to label permutations. Even if every account switches frozen groups, swapping the two labels can give ARI = 1. Always show the transition matrices alongside ARI so the off-diagonal counts reveal reassignment. A positive difference means greater partition agreement for K-Means on these returners alone.

## Prespecified secondary analyses

These are frozen design decisions for a separate implementation task. Neither sensitivity analysis has been run.

1. **Initialization.** Refit K-Means on the full eligible W1 sample with seeds 0 through 9, holding the other settings fixed. Compare each W1 partition with the primary seed-42 W1 partition on those same W1 accounts. Apply the same minimums of 10 accounts and two per group in both partitions. Report the ARI range over valid fits, the number valid out of ten and reasons for inconclusive fits. Keep seed 42 for the primary analysis.
2. **Merge exclusion.** Remove multi-parent commits from both windows and rebuild all features and eligibility. Accounts losing all commits in a window disappear from it. Refit the volume cutoff, scaling and centroids on all remaining eligible W1 accounts using the primary settings. Freeze again for W2. Report changes in commit, account and returning counts.
3. **Common returners.** Evaluate the primary and merge-excluded runs first on their respective returning sets, then on the intersection of those sets without refitting. Use identical pairs for both methods within each comparison. Reapply all temporal gates to every evaluation. Report attrition, available transitions and inconclusive outcomes.

## Interpretation and limits

- An account can be shared and one developer can have several accounts. Unlinked contributions and undetected automation affect attribution. Returning accounts favour repeated participation and omit entrants and departures from the temporal score.
- Two purposively selected repositories and short windows may yield small or imbalanced groups. Results cannot establish causation or support population-wide generalization. Private work, review-only participation, non-GitHub work and commits outside the selected history are missing.
- Rebases, delayed integration, squash merges and release practices can shift dates or change counts. M cannot identify every integrated contribution.
- **C = D × (C/D)**. Both methods encode related information. K-Means favours compact groups under the chosen Euclidean scaling. Fixed k = 2 supports a two-group comparison and cannot establish the true number or existence of distinct profiles. ARI cannot establish group meaning, quality, future performance or practical value.
- There are no independent expertise labels or subjective-characteristic measurements. Do not construct labels from these features or name clusters by seniority, expertise or productivity. Address professional expertise and subjective characteristics through the [literature review](literature_review.md) and theoretical discussion, pending supervisor confirmation that this coverage is sufficient.

## Amendments and data access

Retain version 1.0 and its Git history. Do not change cases, windows, k, thresholds or other analysis choices in response to outcomes. For an unavoidable amendment, preserve the original, record a dated new version, rationale, affected analyses and what data or summaries were accessible or inspected when the decision was made. Obtain student approval for scope changes. Report amended analyses separately from the original primary analysis, including any infeasible original comparison. Record decisions and actual access in the [research log](research_log.md).

At freeze there were no amendments and no real study-window collection, inspection or analysis. The Stage 3 technical fixture and Stage 4 synthetic checks are separate from the study.
