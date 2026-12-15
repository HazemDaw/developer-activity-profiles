# Methodology and risks (draft)

The [Stage 2 research question](research_questions.md) specifies the proposed baseline and stability tests. The [sampling protocol](data_sampling_protocol.md) defines the proposed clock, eligibility rules and handling of incomplete windows for student review.

## Objective vs subjective

- **Observed GitHub metadata:** commits within sampled repositories and UTC windows, PR/review activity if later collected, observed active days, review participation. These are *measures of visible behavior* under an observation process.
- **Subjective attributes:** self-rated skills, motivation, teamwork quality, perceived expertise. Not directly observable in public GitHub metadata. These require separately justified instruments such as voluntary surveys or literature framing.
- **Expertise:** latent and context-dependent. It is not equal to number of commits, PRs, followers, or cluster membership. No verified expertise labels are currently available.

## Minimum dataset contract to confirm

- Population: contributors to a predefined set of public repositories; selection and exclusion criteria recorded before analysis.
- Unit: GitHub-linked account × repository × prespecified observation period. Account aliases and shared accounts are limitations.
- Collection source: GitHub REST API `List commits`; later endpoints only after a methodological update.
- Start/end timestamps: ISO-8601 instants, UTC normalization.
- Raw data: excluded from Git by default. Store only required fields; avoid commit emails and private payloads.
- Reproducibility: data manifest with endpoint, date interval, retrieval timestamp, page caps, counts and truncation warning; code tests and explicit dependencies.

## Biases and threats to validity

1. **Coverage:** pagination caps; GitHub history can change. A full page at the configured cap implies possibly incomplete records.
2. **Attribution:** users with no linked account are excluded; bot and merge handling affects the metrics.
3. **Representativeness:** a developer's work on a selected repository is not their full job, and contributions depend on role and repository norms.
4. **Sampling:** repository, time-window and popularity selection can create confounding or selection bias.
5. **Temporal leakage:** define cutoff dates before fitting features; prevent future activity from informing earlier evaluations.
6. **Developer/repository leakage:** if any supervised approach is later proposed, define group-wise and/or time-wise splits rather than random commit-row splits.
7. **Circular validity:** do not define "expertise" using commit count and then claim a model predicts expertise because it correlates with count.
8. **Privacy:** public usernames are personal data, not anonymized identifiers. Follow ITMO guidance before sharing raw data or survey data.

## Proposed baseline and evaluation

The reviewed proposal compares a W1-fitted commit-volume cutoff with two-cluster k-means, then applies both to W2. One versus repeated commits remains a descriptive reference. The [evaluation contract](research_questions.md) specifies the returning-account comparison, reporting thresholds and sensitivity checks. Industrial usefulness requires a separate outcome agreed with the client and Sergey.

## Stage 4B synthetic stability check

The [offline replay](../README.md#replay-synthetic-stage-4b-stability) exercises the proposed primary comparison in [Issue #6](https://github.com/HazemDaw/itmo-nir-developer-profiles/issues/6). Its seven-day windows and invented accounts are test inputs. Approval of the proposed cases and 56-day study windows remains open.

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

The adjusted Rand index measures chance-adjusted agreement in which pairs of returning accounts share a group. Swapping group names leaves it unchanged. Returners are selected for activity in both windows, and commit count equals D × (C/D). Agreement can therefore reflect selection or shared inputs. It cannot verify professional expertise, personality, quality of work or industrial usefulness. The proposed seed and merge-exclusion sensitivity checks and client evaluation remain future work.

## Timestamp semantics checked on the fixture

The version 2 collector retains both clocks and assigns a commit to a half-open window using its UTC committer timestamp. The linked author ID supplies attribution. Integration can occur after authorship, so the recorded date can differ from the date the author wrote the change. The [preflight instructions](../README.md#replay-the-stage-3-collector-preflight) and [research log](research_log.md) describe the known-history check. Its result applies to the technical fixture.
