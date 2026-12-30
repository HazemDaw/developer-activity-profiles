# Research log

This record follows the scientific decisions, authorizations and results of Hazem Daw's ITMO [Research Project](RESEARCH_CONTEXT.md). Dates refer to the work recorded by the author. Revision labels identify original development commits and link to their equivalents in the [academic history](revision_map.md). The [AI-use disclosure](public_release_checklist.md#ai-use-and-academic-integrity) describes assistance throughout the project.

## 20–29 November 2026 · Research question and comparison

On 20 November the author reported approval of the [Individual Assignment](research_plan.md). The initial prototype, prepared with ChatGPT, was checked locally on 22 November. It measured observable account activity. There were no independent observations of competence or subjective experience.

The initial six-study [literature review](literature_review.md) on 29 November motivated a comparison between a threshold on commit volume and a profile separating frequency from intensity. The [research question](research_questions.md) concerned agreement between successive partitions. A tie-preserving cutoff, chance-adjusted agreement and minimum group sizes made the comparison explicit before observation.

## 29 November–15 December 2026 · Measurement and synthetic validation

A [collector check](data_sampling_protocol.md) on a separate fixture distinguished the UTC committer timestamp used for window membership from the linked author account used for attribution. Both windows use the same pinned repository revision.

The [synthetic examples](../experiments/README.md#synthetic-checks) tested feature extraction, threshold selection and frozen second-window assignment. The volume cutoff agreed with exhaustive search over 791 small count distributions. The transition tables matched hand counts, and the adjusted Rand index (ARI) matched the reference implementation. No study outcomes informed these tests.

## 15 December 2026 · Original design (5A)

Following methodological review with ChatGPT, the author approved [Protocol v1.0](empirical_study_design.md) before study access. The [merged design](https://github.com/HazemDaw/developer-activity-profiles/commit/6b53de60805282f1aae1ccfb8a4748465ef048fd) fixed Flask and pytest and two consecutive 56-day windows in 2026. W1 ran from 1 June to 27 July and W2 from 27 July to 21 September, with inclusive starts and exclusive ends in UTC.

The protocol required each rule to use all eligible W1 accounts within a repository before matching returners. Where estimable, the W1 cutoff, scaling parameters and K-Means centers remained fixed for W2. Scoring required ten or more returners and at least two in each paired group in each window for the method evaluated. A difference required both scores.

## 18 December 2026 · Original observations and primary results (5B–5C)

The author authorized collection and descriptive validation under v1.0. The [four snapshots](../experiments/README.md#collection-record) retained 1 and 17 commits in Flask and 143 and 177 in pytest. The collector ran without local Git metadata. Separate revision and source records establish provenance for the null manifest revision fields.

The author separately authorized primary analysis. Independent traversal of both pinned Git histories confirmed window coverage before fitting. Two offline runs produced byte-identical [primary reports](../experiments/stage5c/README.md) per case.

Flask had one returner and no eligible fit. Among ten pytest returners, five changed volume groups and two changed profile groups. Volume ARI was −0.132931 and profile ARI was 0.294118. Their difference, calculated before rounding, was +0.427048. Only one small case supported the comparison.

## 20 December 2026 · Sensitivity and replication design (6A–6B.2)

The author authorized the [prespecified sensitivity analyses](../experiments/stage6a/README.md). In pytest, seeds 0–9 reproduced the seed-42 W1 partition. Excluding multi-parent commits reduced the ten returners to nine. Both the filtered and common-returner comparisons fell below the sample threshold. Flask remained inconclusive.

With the original outcomes known, the author requested four additional cases. Selection used repository metadata before inspecting their study windows. The author approved [Protocol E1.0](extended_empirical_study_design.md) at [`95b0fe3`](https://github.com/HazemDaw/developer-activity-profiles/commit/899a3b24c88a40b5b73e4ef066db530514e48b19) for [infrastructure and synthetic verification](../experiments/replication/README.md). The four replication cases retained a separate reporting denominator.

## 20–21 December 2026 · Replication acquisition and recovery (6B.3)

The author recorded [collection authorization](https://github.com/HazemDaw/developer-activity-profiles/commit/a3d0d528d3e8a49eee8a6201cb059ba277611154) before access. [Four eligibility requests failed](../experiments/stage6b3/README.md) during TLS verification. No study tips or observations were obtained. [Non-study diagnostics](../experiments/stage6b3a/README.md) reproduced intermittent trust failures without establishing the cause of each original failure.

On 21 December the author approved [amendment E1.0-R1](replication_recovery_r1.md) at [`510f93d`](https://github.com/HazemDaw/developer-activity-profiles/commit/458d1af6e15d6cd6cfafcbff40ebd1a3f2c015bf) and [separately authorized one recovery](https://github.com/HazemDaw/developer-activity-profiles/commit/aa1bd0adfa2ea4881feb063f75e4cc017a14dafa) before access. Certificate verification remained enabled. The [coverage audit](../experiments/stage6b3b/README.md) verified all eight windows. The recovery used 41 study requests, bringing acquisition to 45 of 1,624 including the four failures.

## 21 December 2026 · Replication results (6B.4)

After [separate authorization for offline analysis](https://github.com/HazemDaw/developer-activity-profiles/commit/4f5190ebad2a070851007d9b69e519ed02451c3b), three of the four replication cases supported both scores. The volume rule showed higher agreement in Django and scikit-learn. The profile led in NumPy. In pandas, 13 accounts returned but the smaller paired W1 profile group contained one account. Only the volume ARI qualified (0.076316).

The replication also distinguished sensitivity to initialization from change over time. In NumPy, two of ten W1 refits differed from the reference partition. The [replication tables](../experiments/stage6b4/tables.md) distinguish sample composition from reassignment. In NumPy the profile-minus-volume ARI difference was +0.025790 for 21 returners. Keeping the original assignments and restricting evaluation to 19 common returners reversed it to −0.058616. Excluding multi-parent commits and rebuilding the models on eligible filtered W1 accounts gave −0.406053 on those same 19 returners.

## 22 December 2026 · Interpretation and supplementary comparison (6C–6D)

The [discussion](scientific_discussion.md) examined the transitions and [threats to validity](threats_to_validity.md) in each case. The results supported no consistent winner. The [proposed follow-up](future_research.md) prioritizes repeated observations to examine the sensitivity to returning populations.

The author authorized one post-hoc comparison using the existing six cases. The original results were known. The [S1.0 protocol commit](https://github.com/HazemDaw/developer-activity-profiles/commit/3bd09a02630f50dd9d704e1698547901979a86ed) preceded [implementation and fitting](https://github.com/HazemDaw/developer-activity-profiles/commit/7b92f875315c665fb41f30e1b0ed7d8e09625529). The [supplementary protocol](supplementary_component_protocol.md) added K-Means on standardized log commit count (B) between the volume threshold (A) and the two-feature model (C).

In the [supplementary results](../experiments/stage6d/README.md), C exceeded B in Django and NumPy, tied in pytest and scored lower in scikit-learn. Only B versus A qualified in pandas. Flask supported no contrast. Two offline runs agreed. Independent arithmetic checks covered 47 temporal scores, 50 B initialization comparisons and 13 complete triples, including repeated sensitivity populations.

## 22–23 December 2026 · Reproducibility (6E–6E.3)

The author first authorized offline checks and a private [derived-data feasibility assessment](derived_dataset_feasibility.md). The features supported numerical replay, but rare account trajectories posed disclosure risks. The [public checks](reproducibility.md) use synthetic inputs and aggregate evidence.

On 23 December the author [authorized one isolated reconstruction](https://github.com/HazemDaw/developer-activity-profiles/commit/25c4686619345de13fda87a5c09fe5e28d23b35e). A credential check stopped startup before reservation. The author approved correction of that check within the same authorization. The [first campaign](../experiments/stage6e1/README.md) stopped during Git verification of Flask after four REST requests and one Git case. [Transport diagnostics](../experiments/stage6e2/README.md) on a non-study fixture verified a correction. The original failing operation could not be established.

The author approved the [recovery plan](reconstruction_recovery_plan.md) at [`a74c5b7`](https://github.com/HazemDaw/developer-activity-profiles/commit/e353357d3be6c14f2b64c5579da275956a4509fd) and [authorized one additional campaign](https://github.com/HazemDaw/developer-activity-profiles/commit/2be972431735318cd275ab2fc7965c06a7119bea) before access. The [isolated reconstruction](../experiments/stage6e3/README.md) verified six pinned histories and twelve windows. Both the reconstruction and subsequent offline replay reproduced the reported numerical results and omissions. The two reconstruction campaigns used 52 study REST requests and seven Git cases with zero retries, separately from acquisition.

An additional comparison of public file bytes stopped at a serialization difference in the 6B.4 JSON. Four later byte comparisons were not reached. Numerical agreement in this project-team validation does not establish full byte identity or external reproduction.

## 23–26 December 2026 · Reporting and provenance

The author authorized [figures and tables](figures_and_tables.md) from published aggregates only. The academic edition preserves the scientific protocols and results. Its [revision index](revision_map.md) documents the privacy edits, mapping of 89 commits and loss of original signatures. The [access and attribution record](public_release_checklist.md) distinguishes the public evidence from protected research inputs.
