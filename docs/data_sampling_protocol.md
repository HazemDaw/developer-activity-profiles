# Proposed GitHub sampling protocol

**Stage 2 proposal, 29 November 2026.** This is the sampling contract for the [proposed research question](research_questions.md). No case has been selected by the student and no research data have been retrieved. Stage 3 begins after the scope decision is recorded.

## Case selection and observation windows

Propose two named cases, `pallets/flask` and `pytest-dev/pytest`. They make a purposive comparison of public Python tool development in two domains, web applications and testing. This choice follows familiarity and comparable language, without inspecting study-window account counts or clusterability. At freeze time verify each canonical repository, public non-fork status, source-code purpose and default branch. Record any rename or eligibility failure. Exclude the НИР repository. A failed case stays documented. A replacement requires a dated amendment before examining its outcomes.

Use the same two completed 56-day windows in each case, with midnight UTC boundaries. An inclusive start and exclusive end give each window eight of every weekday.

| Window | Start included (UTC) | End excluded (UTC) | Role |
| --- | --- | --- | --- |
| W1 | 2026-06-01 00:00 | 2026-07-27 00:00 | Fit the volume cutoff, transformations and centroids on all eligible W1 accounts |
| W2 | 2026-07-27 00:00 | 2026-09-21 00:00 | Apply the frozen cutoff and candidate to all eligible W2 accounts |

Cover only commits reachable from a single recorded default-branch tip per repository, using the same immutable SHA for both queries. This reconstructs historical commit dates from the pinned snapshot. It cannot establish when an observer on GitHub first saw a commit. Unmerged branches, fork-only contributions, PRs, reviews, issues, private work and work on other platforms fall outside the frame.

## Collection and accounting

1. **Preflight the clock.** The starter saves `commit.author.date` and passes `since` and `until` to the endpoint. The proposal uses `commit.committer.date` for both inclusion and recorded UTC date, and the top-level linked **author** for attribution. In Stage 3, extend the collector to carry both dates and the numeric linked author ID and to pass the pinned SHA. With fixtures and a bounded comparison against known Git history, check a case where the two clocks fall on different dates, records at both boundaries and pagination. Confirm there are no missing expected SHAs under this clock before using the API filters. If the preflight fails, document the mismatch and revise retrieval before analysing any window. [GitHub list commits endpoint](https://docs.github.com/en/rest/commits/commits#list-commits)
2. **Bound each query.** Request 100 records per page and at most ten pages per repository-window (four queries, at most 4,000 returned rows). Pad both query endpoints by one second for boundary testing and apply the exact half-open UTC predicate locally. Record the retrieval instant, API version, repository ID and name, branch and tip, actual query bounds, analysis bounds, page size, cap, pages read, record counts, collector commit and completion status. Fix the tip on retry. A full final page at the cap means coverage is uncertain even when the returned count equals the budget. A failed request, rate limit with unfinished pages or suspected truncation disqualifies the window from profile comparisons. Preserve its coverage audit and report the gap.
3. **Account for each record.** Count responses, missing SHAs, duplicates by (repository ID, SHA), invalid or missing committer dates, out-of-window records, unlinked authors or missing numeric ID, and bots, in that exclusion order. Count duplicate responses within each query before the local time filter. Reconcile received rows to excluded plus retained rows per window. Treat account type `Bot` or login ending in `[bot]` as automated. Report unknown types and acknowledge unflagged automation. Use the numeric ID to withstand renames. Never join on name or email. A shared account or a person with several accounts remains unresolved.
4. **Aggregate and preserve coverage.** Within each eligible window retain every linked non-bot author with at least one retained SHA, including one-commit accounts. Count multi-parent commits as merges, include them in the primary run and flag them for sensitivity analysis. A squash merge may look like an ordinary commit. Identify returning accounts within a repository by numeric ID. Report unpaired accounts separately. Never fill a missing window with zero activity for that person.
5. **Make reruns auditable.** Keep the minimized JSONL, private account mapping if used, per-window manifest and checksum of the minimized snapshot under ignored `data/`. Retain no emails, messages, diffs, tokens or raw API response bodies. Keep logins out of exported summaries. Commit only the approved configuration, code, non-identifying aggregate counts and a manifest stripped of account-level fields. Check that repeating feature extraction on a frozen local snapshot yields the same counts and table checksum. Document API-side attribution changes if a later retrieval differs.

## Clock preflight on a known history · 29 November 2026

The public example `octocat/Spoon-Knife` has three reachable commits at the pinned tip below. The unfiltered listing supplied the fixture. Following parent links gives the chain from tip to root. The short IDs in the table are unique in this history. [Pinned commit](https://github.com/octocat/Spoon-Knife/commit/d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9)

| Commit | Author UTC | Committer UTC |
| --- | --- | --- |
| `a30c19e` (root) | 2014-02-04 22:38:24 | 2014-02-12 23:18:55 |
| `bb4cc8d` | 2014-02-04 22:38:36 | 2014-02-12 23:18:55 |
| `d0dd1f6` (tip) | 2014-02-12 23:20:44 | 2014-02-12 23:20:44 |

An offline check selected fixture rows satisfying `start <= committer_utc < end`. For the live check, request `GET /repos/octocat/Spoon-Knife/commits` with API version `2022-11-28`, `sha=d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9`, `since=start−1s`, `until=end+1s` and `per_page=1`. Read pages from 1 through the first empty page, apply the same UTC predicate locally and compare the SHA sets. All three sets matched the offline expectations.

| UTC window [start, end) | Pages including empty page | API rows before local filter | Expected and retained SHAs |
| --- | ---: | ---: | --- |
| 4 Feb 2014 00:00:00 to 5 Feb 2014 00:00:00 | 1 | 0 | None |
| 12 Feb 2014 23:18:55 to 23:20:44 | 4 | 3 | `a30c19e`, `bb4cc8d` |
| 12 Feb 2014 23:20:44 to 23:20:45 | 2 | 1 | `d0dd1f6` |

The first request returned neither commit authored on 4 February. The second returned both by committer date, including both records with the same timestamp across pages. The tip at the shared boundary entered only the third window after local filtering. This verifies the endpoint behavior on this fixture. Stage 3 still needs an end-to-end replay through the revised collector, including account and coverage audits.

## Bias, leakage and feasibility

The sample omits people who contribute exclusively through review, discussion or private channels. Choosing public Python tools leaves other languages, organizations and workflows unrepresented. Releases, squash policies and delayed integration can change the distribution of commit dates without a change in how a person works. Recorded UTC dates also differ from local calendar days. Report exclusions and feature summaries separately for each case and window.

Fit each repository independently on its full eligible W1 population before matching returning accounts by numeric ID. The paired subset favours returning contributors. Report its size even when small. Incomplete windows, empty samples and insufficient paired counts remain results about feasibility. Retain the original cases, periods and thresholds after outcomes are available. The [evaluation contract](research_questions.md) specifies when to report an inconclusive comparison.

**Next implementation increment.** Add pinned-ref collection, numeric author IDs, explicit committer-date windowing and reconciliation counters, with offline boundary and duplicate fixtures. The current extractor groups by login and author date. Verify the new path from the CLI before collecting a study window.
