# Methodology, implementation and risks

The [frozen protocol v1.0](empirical_study_design.md) governs this exploratory retrospective Research Project. The [research questions](research_questions.md) explain the comparison. The [collection procedure](data_sampling_protocol.md) defines case-specific checks. Sergey's confirmation of the narrowed scope and literature-based treatment of expertise and subjective characteristics is pending.

## From observation to interpretation

- **Observed activity.** Count eligible commits, UTC committer dates, commits per recorded date and multi-parent commits. Recorded dates cannot establish actual working days. The account is the unit within one repository and window. Shared accounts and multiple identities limit attribution to people.
- **Expertise and subjective characteristics.** The design includes no independent measures of skill, motivation, teamwork or self-assessment. Avoid circular labels derived from the same activity measures. Discuss evidence and its limits through the [literature](literature_review.md) and theory.
- **Selection and workflow.** Two purposively selected repositories and contributors active in both windows may differ from other projects and accounts. Small groups, rebases, integration delays, squash merges and release cycles can change apparent stability. Missing private, review-only and non-GitHub work limits interpretation. No causal inference or population-wide generalization follows.
- **Geometry.** K-Means minimizes within-group squared distances and favours compact groups on the chosen standardized log scale. Two groups permit direct comparison with the volume split. Fixing k cannot demonstrate that two natural types exist.
- **Privacy.** Keep numeric IDs, commit SHAs, minimized snapshots and manifests under ignored `data/`. These fields can identify contributors. Publish only reviewed, non-identifying aggregates.

## Protocol and implementation

| Stage | Implemented behavior | Boundary |
| --- | --- | --- |
| [Collector](../nir_devprofiles/github_api.py) | Pinned v2 snapshots, UTC committer clock, linked author attribution, exclusions and coverage audit | Record the source of each tip separately. Use the exact study dates and explicit `--per-page 100 --max-pages 10`. |
| [Features](../nir_devprofiles/features.py) and [volume](../nir_devprofiles/volume.py) | Reconcile account measures, fit the W1 cutoff and preserve ties | Matching and descriptive summaries cannot recover missing activity. |
| [Stability](../nir_devprofiles/stability.py) | Fit K-Means before pairing, assign W2 and evaluate temporal ARIs on one intersection | The primary method has synthetic validation only. The [secondary analyses](empirical_study_design.md#prespecified-secondary-analyses) still require implementation. |

## Stage 4B synthetic stability check

The [offline replay](../README.md#replay-synthetic-stage-4b-stability) exercises the primary comparison implemented for [Issue #6](https://github.com/HazemDaw/developer-activity-profiles/commit/8b250db737da6b48ec8d4caa8a1910456e371573). Its seven-day windows and invented accounts are test inputs. The study fixed the cases and 56-day windows separately on 2026-12-15.

1. **Validate one repository.** Use two complete v2 snapshots with matching numeric repository ID, pinned SHA and data kind. Check checksums, reconciled pagination, distinct retained commits and adjacent windows of equal length. An invalid pair stops the CLI with an inconclusive diagnostic, nonzero exit and no output file. Preserve the collection audit. Matching pins alone cannot establish that the tip came from the default branch. The [dated freeze record](data_sampling_protocol.md#record-the-default-branch-tip) is still required for a study run.
2. **Fit before pairing.** Sort the full W1 table by numeric account ID. Fit the Stage 4A volume cutoff. Separately take the natural logs of D and C/D, drop columns constant in W1, subtract each W1 column mean and divide by its population SD. Fit scikit-learn 1.7.2 KMeans with two clusters, Lloyd iterations, k-means++ initialization, 20 starts and seed 42. Limit native thread pools to one during fitting. Fewer than two distinct standardized W1 vectors, coincident centers or a collapsed W1 fit leave the candidate unavailable. A single distinct count leaves the volume method unavailable even if D varies.
3. **Freeze and assign.** Order the two standardized W1 centroids lexicographically in retained feature order (D then C/D). Assign each account in both windows to the nearest by Euclidean distance using that same W1 transformation. An exact tie goes to the first center. The JSON shows the fitted quantities rounded to 12 decimal places. Assignment uses full precision. Rerun from the snapshots to reproduce the fit. A feature dropped in W1 stays dropped even if W2 varies.
4. **Describe and pair.** Report all-account summaries in original units, then match the numeric (repository ID, author ID) pairs once for both methods. An absent account has no imputed row. The same account can contribute separately to two repositories. Each case has its own fit and report.

### Reading the aggregate JSON

| Field | Population and order |
| --- | --- |
| `coverage` | Accounts unique to each window, intersection size and that size divided by each window's account total |
| `w1` and `w2` | All eligible accounts. `groups` uses volume group 0 for C ≤ cutoff and 1 for C > cutoff. `kmeans_groups` uses the W1 centroid order. Empty groups have null medians. |
| `volume_by_kmeans` | Within each window, volume rows × candidate columns. A null table means a fit is unavailable. |
| `temporal` | Returning accounts only. Each transition matrix uses W1 rows × W2 columns, with paired marginal totals. An unavailable fit has no transition table. |

Score each fitted method only with at least 10 returners and at least two in **each paired margin group in both windows**. A zero transition cell is allowed. Preserve tables for sparse or collapsed paired partitions. An unavailable method, failed threshold or undefined score produces `inconclusive` with reasons and no ARI. Emit `kmeans_minus_volume` only if both ARIs exist on that same intersection. The thresholds are feasibility rules with no power guarantee.

The adjusted Rand index measures chance-adjusted agreement in which pairs of returning accounts share a group. Swapping group names leaves it unchanged. Returners are selected for activity in both windows, and commit count equals D × (C/D). Agreement can therefore reflect selection or shared inputs. It cannot verify professional expertise, personality, quality of work or practical impact. Display transition matrices with ARI to reveal switches between frozen groups even under a complete label permutation.

## Timestamp semantics checked on the fixture

The version 2 collector retains both clocks and assigns a commit to a half-open window using its UTC committer timestamp. The linked author ID supplies attribution. Integration can occur after authorship, so the recorded date can differ from the date the author wrote the change. The [preflight instructions](../README.md#replay-the-stage-3-collector-preflight) and [research log](research_log.md) describe the known-history check. Its result applies to the technical fixture.
