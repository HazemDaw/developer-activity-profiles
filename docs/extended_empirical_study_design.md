# Extended Empirical Study Protocol E1.0

**Stage 6B.1 · 20 December 2026 · Proposed for review before new data access**

The student decided to extend the study. This prospective plan governs a retrospective replication in four additional repositories. Record the reviewed protocol revision, date and student authorization before observing branch tips or querying study windows. Collection and empirical analysis require separate authorization. Sergey's confirmation of the narrowed empirical scope and theoretical treatment of expertise and subjective characteristics remains pending.

The **Research Project** retains the [registered seven-stage Individual Assignment](research_plan.md) and official topic «Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики». The Research Paper Draft, Presentation and GitHub Repository are due **11 January 2027 at 23:59**.

## Question and prior knowledge

Across the four additional cases, how often can we evaluate both methods, and in which direction does temporal partition agreement differ between the activity profile and the commit-volume split among returning accounts?

The decision to extend was **post hoc**. The [original coverage](../experiments/stage5b_v1.json), [primary results](../experiments/stage5c/README.md) and [sensitivity results](../experiments/stage6a/README.md) were known. Flask lacked a W1 fit. On exactly ten pytest returners, volume ARI was −0.132931 and K-Means ARI was 0.294118 (difference +0.427048). All ten seed checks matched the W1 reference, but removing merges left nine returners and no eligible temporal comparison. Limited coverage motivated this replication. These observations cannot set new thresholds or tune the models.

Keep [Protocol v1.0](empirical_study_design.md), its inputs, published results and unsuccessful comparisons intact. E1.0 adds four cases, proposes a larger uniform collection cap for those cases and specifies a descriptive replication tally. The windows, eligibility, fits, measures, sensitivities and scoring gates remain unchanged.

## Case selection and access boundary

The student proposed four public, open-source Python development projects spanning different application domains. The choices support methodological replication across related tools. Selection is purposive and offers no random or representative sample. The four cases are fixed for reporting irrespective of eligibility, size or outcome.

| Repository metadata | Numeric ID | Source-code domain | Default branch |
| --- | ---: | --- | --- |
| [django/django](https://api.github.com/repos/django/django) | 4164482 | Web application framework | main |
| [pandas-dev/pandas](https://api.github.com/repos/pandas-dev/pandas) | 858127 | Tabular data manipulation and analysis | main |
| [numpy/numpy](https://api.github.com/repos/numpy/numpy) | 908607 | Numerical arrays and scientific computing | main |
| [scikit-learn/scikit-learn](https://api.github.com/repos/scikit-learn/scikit-learn) | 843222 | Machine learning library | main |

On 20 December 2026 repository metadata indicated public, non-fork, unarchived Python projects. GitHub identified BSD-3-Clause for Django, pandas and scikit-learn. NumPy's SPDX field was `NOASSERTION`, so its [published license](https://numpy.org/doc/stable/license.html) supplied the open-source check. Branch names are metadata only. No replication tips, histories, window counts, contributors or scores were inspected.

## Observation and collection after authorization

Use one linked GitHub account × repository × window as the unit. Treat repositories separately throughout. Each UTC interval includes its start and excludes its end.

| Window | UTC committer interval | Role |
| --- | --- | --- |
| W1 | `[2026-06-01T00:00:00Z, 2026-07-27T00:00:00Z)` | Fit on every eligible W1 account |
| W2 | `[2026-07-27T00:00:00Z, 2026-09-21T00:00:00Z)` | Apply each frozen W1 rule to every eligible W2 account |

1. Recheck canonical name, numeric ID, visibility, non-fork status, project purpose and default branch before collection. Record changes. Resolve any identity ambiguity before proceeding. If eligibility or provenance cannot be verified, keep the case with its reason and do not substitute another.
2. Follow the [tip procedure](data_sampling_protocol.md#record-the-default-branch-tip). Save the UTC observation, credential-free remote, command, symbolic HEAD and full SHA from the same advertisement. Match the branch to metadata. Use that single immutable SHA on every page, in both windows and on all retries. A later branch movement never triggers repinning.
3. Keep the v2 API version `2022-11-28`, one-second padding on both query bounds and exact local 56-day UTC committer filtering. Author time is diagnostic only. If the requested [API version](https://docs.github.com/en/rest/about-the-rest-api/api-versions) becomes unavailable, stop and document the issue for review.
4. Apply the [original collector](../nir_devprofiles/github_api.py) exclusion order. Count missing SHAs, deduplicate on numeric repository ID and normalized SHA per query before filtering, then exclude invalid committer timestamps, out-of-window rows, missing or invalid linked authors and bots. Use the positive numeric ID of the top-level linked author. Exclude type `Bot` or a login ending in `[bot]` case-insensitively. Audit malformed records, unknown retained types and missing author dates. Do not join by name, login or email.
5. Keep all accounts with at least one retained commit, including singletons. Include multi-parent commits in the primary run. An absent account has no row for that window.

### Proposed collection budget

Use [100 results per page](https://docs.github.com/en/rest/commits/commits#list-commits) and explicitly set `--per-page 100 --max-pages 100` for **every** E1.0 repository-window. The original cap was 10 pages. This tenfold increase allows more coverage without looking at case activity. Never extend the cap selectively, split an overflowing interval or shorten a window.

| Scope | Commit-page GETs | Repository metadata GETs | Total REST GETs | Maximum response rows before filtering |
| --- | ---: | ---: | ---: | ---: |
| One window attempt | 100 | 1 | 101 | 10,000 |
| One case, two windows plus one eligibility check | 200 | 3 | 203 | 20,000 |
| Four cases, eight windows plus four checks | 800 | 12 | 812 | 80,000 |
| Ceiling including one retry of each check and window | 1,600 | 24 | 1,624 | 160,000 |

These are upper bounds for future collection, counting the collector's own lookup on each attempt. Count each outbound REST request against the budget, including failures. Stop on unexpected redirects. Retried responses count toward traffic only. Never combine attempts into a dataset. Allow one Git HEAD advertisement and one independent pinned-history verification per case outside the REST budget. Their transfer sizes are unknown. No extra API replay is budgeted.

**Stopping rule.** Stop on the first short page, including an empty page. A full page 100 gives `possibly_truncated` even at exactly 10,000 returned rows. The largest short-page-complete response is 9,999 rows per window. Completeness also requires the checks below. A cap hit is terminal.

**Rate limits and retries.** Issue requests serially over verified HTTPS. Prefer authenticated access using a local environment secret. GitHub's [rate-limit guidance](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) lists 60 unauthenticated requests per hour and typically 5,000 for an authenticated user. Shared usage and secondary limits can still interrupt collection. Track remaining quota and reset time from response headers. Pause before exhaustion.

- Permit one retry per failed eligibility check or whole window for a transient timeout, network interruption, HTTP 5xx or confirmed rate limit. Preserve the first attempt. Restart a window from page 1 at the same pin and settings in a fresh directory. Accept only the first complete, verified attempt.
- Wait at least 60 seconds for transient errors or secondary throttling. On HTTP 429 or rate-limited 403, also honor `Retry-After` and wait past `X-RateLimit-Reset` if remaining quota is zero. Use the latest applicable time. If the cause or required wait cannot be established, stop. A repeated failure ends the attempt budget.
- Stop the affected attempt on permission, certificate, malformed response, provenance or integrity failures. Never disable TLS verification or change credentials to evade a limit. Keep the failure audit. An incomplete window makes the case's temporal comparison inconclusive. Evaluate other verified cases independently.

### Coverage, provenance and release

- Preserve separate attempts under ignored `data/extended-e1/`. Record the reviewed protocol and code revisions, source hashes, dependency versions, command without secrets, UTC start/end, exit status, tip record, API version, actual query and analysis bounds, page settings, pages read, response totals, exclusion audit and coverage state.
- Reconcile received rows to retained plus mutually exclusive exclusions. Check page arithmetic, IDs, SHA uniqueness, timestamps, parent counts, both pins and zero retained SHA overlap across windows. Require a short final page and no invalid records or unfinished requests. Preserve usable diagnostics for failed windows without treating partial counts as complete.
- As in the [Stage 5C coverage check](../experiments/stage5c/coverage.json), verify both pre-exclusion SHA sets against the complete parent graph reachable from each pinned tip, applying committer bounds locally without date-pruning history. To avoid a second API retrieval, propose a private digest of sorted, unique lowercase in-window SHAs before author and bot exclusions, one SHA per LF-terminated line. Compare count and digest with the Git reconstruction. Missing evidence or a mismatch leaves coverage unverified.
- Store minimized JSONL, manifests, per-file SHA-256 inventory, feature tables and assignment audits privately. Exclude tokens, emails, messages, diffs and raw response bodies. Verify checksums before and after replay. Repeat feature extraction and aggregate analysis twice offline using fresh output paths. Require identical bytes and independently verify eligible ARIs. Publish only reviewed, non-identifying aggregates. Retain all discrepancies for review.

## Analysis within each repository

Use the [original fit definitions](empirical_study_design.md#measures-and-w1-fits) and [pinned packages](../pyproject.toml). C counts distinct retained commits, D distinct UTC committer dates, C/D the account's commits per recorded date and M commits with more than one parent.

**Volume.** Consider each distinct W1 count except the largest. Choose the cutoff t minimizing the absolute size difference between C ≤ t and C > t, breaking ties toward the smaller t. Equal counts stay together. The comparator is unavailable with fewer than two distinct counts. Freeze t for W2.

**K-Means.** In numeric account order use (ln D, ln(C/D)). Drop W1-constant columns, center on W1 means and scale by W1 population SD. Use scikit-learn 1.7.2, Euclidean distance, Lloyd iterations, k-means++, k = 2, seed 42, n_init = 20 and one native thread. Order standardized W1 centers lexicographically. Predict at full precision with frozen scaling and centers, assigning exact distance ties to group 0. No varying column, fewer than two distinct vectors, invalid or coincident centers or degenerate W1 assignments prevent a fit. W2 collapse prevents temporal scoring.

**Evaluation.** Fit on all eligible W1 accounts before pairing. After W2 assignment, align the same returning accounts for both methods by numeric (repository ID, author ID). Apply the [original gates](empirical_study_design.md#primary-evaluation-and-reporting) separately to each method and population. Each temporal adjusted Rand index (ARI) needs two verified windows, a valid fit, at least **10 returners** and at least **two per group in each paired window**. Check row and column margins. Zero cells are allowed. For failures or undefined scores give reasons, retain available tables and omit the affected ARI. Compute Δ = ARI(K-Means) − ARI(volume) only when both qualify on the identical pairs.

### Prespecified sensitivities

1. **Initialization.** For a verified, eligible W1 compare each seed 0–9 with seed 42 on the same full W1 sample, holding all other settings fixed. Require at least ten accounts and two per group in both partitions. Report reference-by-seed tables, each eligible ARI, valid count out of ten, minimum, maximum, mean, population SD and failure reasons. Keep seed 42 primary.
2. **Merge exclusion.** Remove commits with more than one parent from both windows. Rebuild features and eligibility, refit both rules on all remaining W1 accounts, freeze for W2 and recompute returners. Report changes in counts, summaries, transitions and eligible ARIs and Δ.
3. **Common returners.** First evaluate each run on its own returners, then both on the intersection without refitting. Report attrition from each set and same-window assignment tables alongside temporal transitions. Reapply the gates for each method and comparison. Separate composition changes from reassignment.

## Six-case reporting plan

Use two labeled blocks in a fixed order. Reproduce the original Flask and pytest results from v1.0, followed by E1.0 Django, pandas, NumPy and scikit-learn. Retain a row with specific reasons for every unavailable case. Show negative, zero and inconclusive outcomes.

| Per-case panel | Required entries |
| --- | --- |
| Each window | Coverage status, response and exclusion counts by reason, retained commits, eligible accounts, singletons and repeat accounts, group sizes and medians of C, D, C/D and M in original units. Use the median of individual ratios. Empty groups have null medians. |
| Fits | Cutoff and count at cutoff per window, W1 scaling and centers, volume-by-K-Means tables when both fit. |
| Paired population | W1-only, W2-only and returning counts, returning / W1 and returning / W2 separately. A zero denominator is undefined. |
| Temporal agreement | W1-row × W2-column transition matrices with paired margins in frozen order, both eligible ARIs, Δ and reasons for omissions. |
| Sensitivities | Initialization results, merge-excluded results and common-returner comparisons, with their own denominators and gate outcomes. |

**Replication tally.** Use only the four E1.0 primary comparisons. Let E be the number with both eligible scores. Report E/4 and the counts with Δ positive (higher K-Means agreement), negative (higher volume agreement) and exactly zero (tie), classified before display rounding. The three counts must sum to E. Report 4 − E inconclusive cases separately. If E is zero, report no eligible comparisons and no directional proportions. Sensitivities never replace primary outcomes. Keep accounts, parameters and scores separate by repository. Exclude both original cases from the replication tally.

## Interpretation and limitations

- The post-hoc expansion, purposive Python sample and possible contributor overlap limit generalization. Treat cases as potentially dependent. Do not test significance, infer general superiority or identify shared accounts across projects.
- Returners overrepresent repeated participation. Small or uneven groups can change sharply with one account. The gates offer no statistical power guarantee. Public linked accounts omit unlinked, private and review-only work. An account need not map to one person.
- C = D × (C/D), so the groupings share information. Fixed k and Euclidean scaling impose a two-group representation. Agreement across seeds measures initialization stability on one W1 sample. Temporal ARI measures pair agreement over time and can conceal a complete label swap. Always show transitions.
- Merge, squash, rebase and release practices influence the committer clock. A later tip reconstructs reachable history retrospectively. Different observation times and the larger page cap can affect cross-study coverage.
- There are no independent expertise labels or subjective measurements. Never interpret groups as expertise, seniority, competence or productivity. Keep these questions in the [theoretical discussion](literature_review.md) pending supervisor feedback.

## Implementation review before collection

The [collector](../nir_devprofiles/github_api.py) and [generic window checks](../nir_devprofiles/volume.py) already accept 100 × 100. The [CLI](../nir_devprofiles/__main__.py) defaults to two pages. No pagination or default change is needed. Actual coverage and transfer cost remain unknown.

| Review item | Required preparation |
| --- | --- |
| Study validation | The [Stage 5B validator](../experiments/stage5b_validate.py) fixes the original cases, branch and ten-page cap. The [Stage 5C audit](../experiments/stage5c_verify.py) and [Stage 6A driver](../experiments/stage6a/__main__.py) depend on original paths, source records and reports. Add a separate E1.0 configuration and driver that validates each case independently. Leave the v1.0 checks intact. |
| Acquisition evidence | The current fetch function discards rate headers and has no retry policy. Review a bounded wrapper recording only safe status and timing fields, attempt accounting and pre-exclusion digests. Test failures, cap boundaries and pin consistency on synthetic fixtures before authorization. |
| Verification scale | The existing independent verifier materializes all account pairs. Validate an exact contingency-table ARI check against pair counting on synthetic fixtures before larger runs to avoid quadratic memory use. Preserve all scoring gates. |

This design introduces no executable changes. Record the accepted revision and any later amendments, rationale, prior data access and student decisions in the [research log](research_log.md). Preserve earlier versions. Never change selection, collection limits or scoring rules in response to observed results.
