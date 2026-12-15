# GitHub sampling procedure for protocol v1.0

This procedure implements the [student-approved study design](empirical_study_design.md) frozen on 2026-12-15. It retains the Stage 3 collector rules from the original Stage 2 proposal. The public technical fixture below is separate from the selected cases. No study-window access occurred at design freeze. The supervisor's response on the narrowed empirical scope is pending.

## Case selection and observation windows

Analyze two cases independently, `pallets/flask` and `pytest-dev/pytest`. They make a purposive comparison of public Python tool development in two domains, web applications and testing. This choice follows familiarity and comparable language, without inspecting study-window account counts or clusterability. At the start of authorized collection verify each canonical repository, public non-fork status, source-code purpose and default branch. Record any rename or eligibility failure. Exclude the НИР repository. A failed case stays documented. Never replace a case to obtain an evaluable result. Record any unavoidable [protocol amendment](empirical_study_design.md#amendments-and-data-access) separately.

Use the same two completed 56-day windows in each case, with midnight UTC boundaries. An inclusive start and exclusive end give each window eight of every weekday.

| Window | Start included (UTC) | End excluded (UTC) | Role |
| --- | --- | --- | --- |
| W1 | 2026-06-01 00:00 | 2026-07-27 00:00 | Fit the volume cutoff, transformations and centroids on all eligible W1 accounts |
| W2 | 2026-07-27 00:00 | 2026-09-21 00:00 | Apply the frozen cutoff and candidate to all eligible W2 accounts |

Cover only commits reachable from a single recorded default-branch tip per repository, using the same immutable SHA for both queries. This reconstructs historical commit dates from the pinned snapshot. This retrospective design cannot establish when an observer on GitHub first saw a commit or support claims of prospective prediction. Unmerged branches, fork-only contributions, PRs, reviews, issues, private work and work on other platforms fall outside the frame.

## Record the default-branch tip

In the separate collection task, create one dated tip record per repository under ignored `data/`. Record the canonical repository name and numeric ID from `GET /repos/{owner}/{repo}`, the credential-free remote URL, the UTC observation time, the command and its two output lines. For the technical fixture the command is:

```text
git ls-remote --symref https://github.com/octocat/Spoon-Knife.git HEAD
```

A successful observation returns a symbolic `HEAD` naming `refs/heads/<branch>` and a full commit SHA for `HEAD` in the same remote advertisement. Require both lines. If either is missing, leave the tip record incomplete. The fixture query on 1 December 2026 at 14:08 UTC returned `refs/heads/main` and `d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9`. This independently matched the SHA in the 30 November fixture manifest for repository ID `1300192`; it records the ref as observed on 1 December.

For W1, W2 and retries, read `--repo` and `--sha` from the same saved record. Before comparing windows, verify that **each** manifest's `repo_id` and `query.sha` equal the frozen ID and SHA. A mismatch makes those snapshots ineligible for comparison. If the remote branch moves later, the saved record still identifies the selected tip. The manifest's `default_branch_at_retrieval` describes a later lookup and by itself cannot establish provenance.

## Collection and accounting

1. **Preflight the clock.** The version 2 collector retains both clocks, uses `commit.committer.date` for inclusion and recorded UTC date, and attributes each eligible commit to the numeric ID of the top-level linked **author**. It passes the pinned SHA on every page. Compare exact SHA sets against known history across differing clocks, boundary commits and pagination. If a replay fails, document the mismatch and revise retrieval before analysing any window. [GitHub list commits endpoint](https://docs.github.com/en/rest/commits/commits#list-commits)
2. **Bound each query.** Set `--per-page 100 --max-pages 10` explicitly per repository-window. The CLI defaults to two pages for small tasks. The study allows four queries with up to 1,000 returned rows per query. Pad both query endpoints by one second for boundary testing and apply the exact half-open UTC predicate locally. Record the retrieval instant, API version, repository ID and name, branch and tip, actual query bounds, analysis bounds, page size, cap, pages read, record counts, collector commit and completion status. Use the same tip on retry. A full final page at the cap means coverage is uncertain even when the returned count equals the budget. A failed request, rate limit with unfinished pages or suspected truncation disqualifies the window from profile comparisons. Preserve its coverage audit and report the gap.
3. **Account for each record.** Count responses, missing SHAs, duplicates by (repository ID, SHA), invalid or missing committer dates, out-of-window records, unlinked authors or missing numeric ID, and bots, in that exclusion order. Count duplicate responses within each query before the local time filter. Reconcile received rows to excluded plus retained rows per window. Treat account type `Bot` or login ending in `[bot]` case-insensitively as automated. Account separately for malformed records and treat that window as failed. Report unknown types and acknowledge unflagged automation. Use the numeric ID to withstand renames. Never join on name or email. A shared account or a person with several accounts remains unresolved.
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

The first request returned neither commit authored on 4 February. The second returned both by committer date, including both records with the same timestamp across pages. The tip at the shared boundary entered only the third window after local filtering. On 30 November the version 2 Python CLI reproduced all three SHA sets and reconciled the coverage counts. The [research log](research_log.md) records the replay.

## Bias, leakage and feasibility

The sample omits people who contribute exclusively through review, discussion or private channels. Choosing public Python tools leaves other languages, organizations and workflows unrepresented. Releases, squash policies and delayed integration can change the distribution of commit dates without a change in how a person works. Recorded UTC dates also differ from local calendar days. Report exclusions and feature summaries separately for each case and window.

Fit each repository independently on its full eligible W1 population before matching returning accounts by numeric ID. The paired subset favours returning contributors. Report its size even when small. Incomplete windows, empty samples and insufficient paired counts remain results about feasibility. Retain the original cases, periods and thresholds after outcomes are available. The [frozen evaluation contract](empirical_study_design.md#primary-evaluation-and-reporting) specifies when to report an inconclusive comparison.

**Before analysis.** Compare the observed tip record and both manifests for each case. Check the exact UTC dates above, page size 100, page limit 10, saved checksums and verified coverage. The generic CLI checks matching provenance, completeness and adjacent equal durations. It also permits short synthetic fixtures, so passing the CLI checks alone cannot certify these specific study settings. Preserve the audit and document every deviation before using a snapshot.
