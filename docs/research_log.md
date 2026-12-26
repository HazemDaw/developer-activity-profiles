# Research log

## 2026-11-20 · Initial repository scaffold (prepared by ChatGPT; awaiting first GitHub commit)

- **Question:** What minimal, inspectable foundation can begin the approved НИР without pretending the empirical study has started?
- **Change:** Built stdlib-only bounded GitHub commit metadata collector, descriptive contributor feature extraction, offline tests, CI config, and methodology/requirement notes.
- **Data:** None collected. A sample repository in README is a command example only.
- **Results:** Unit tests may verify code behavior. No benchmark or empirical research results.
- **Decision:** Preserve official topic. Count only visible activity; do not claim professional expertise from GitHub counts.
- **Planned work at this point.** The initial plan assigned repository setup and the first commit to the author with Codex assistance. Sampling and the evaluation criteria were still undecided.
- **Limitations:** A GitHub account may not correspond to one person; public commit counts are affected by selection, APIs and attribution.

## 2026-11-22 · Local setup verification

- Inspected the supplied collector, feature extractor, tests, ignore rules and CI workflow.
- Ran `python -m unittest discover -s tests -v` on Python 3.11.5. All seven offline tests passed. Both CLI subcommands appeared in `python -m nir_devprofiles --help`.
- The tests used fixtures. No research data were collected or models evaluated.

## 2026-11-29 · Stage 2 literature review and proposed study

- Verified six publications on repository coverage, contribution patterns, project roles and expertise. The [review](literature_review.md) links the sources and identifies one methodological implication per paper.
- Documented a [proposed question and comparison](research_questions.md) and a [bounded sampling protocol](data_sampling_protocol.md) on branch `codex/stage-2-literature-scope`. The comparison would test whether two date-based profiles persist across adjacent periods among returning accounts.
- Inspected the existing collector and extractor. The current implementation uses author dates and logins. The proposal needs a pinned history, validated committer-date filtering and stable account IDs before collection.
- Ran `python -m unittest discover -s tests -v`. All seven offline tests passed. Checked relative Markdown links, six distinct DOI references and two adjacent 56-day windows. These checks cover the scaffold and documents. No research data were collected or models fitted.
- Next decision belongs to the author and Sergey. Review the design and agree on how to address expertise and subjective characteristics. The next technical increment is the Stage 3 collector preflight.

## 2026-11-29 · Methodological revisions on PR #1

- Addressed the [methodological review](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/1#issuecomment-7253317757) on the existing branch. The proposal keeps one versus repeat commits as a descriptive reference and fits a tie-preserving volume cutoff on all eligible W1 accounts per repository. The evaluation specifies paired group sizes, feature medians, ARI reporting thresholds and an inconclusive outcome.
- Checked the proposed cutoff and reporting rules on synthetic examples with ties, constant counts, frozen W2 assignment and sparse groups. Clarified which date information the two features retain and marked the old setup status as historical.
- Ran the [clock preflight](data_sampling_protocol.md) on a three-commit public example outside both study repositories. The offline fixture and three paginated REST queries agreed on the exact SHA sets. Python's HTTPS client failed certificate verification on this workstation, so the successful live check used Windows curl with certificate verification enabled and Python to evaluate UTC boundaries. Verify the Python collector's HTTPS path during Stage 3.
- Ran `python -m unittest discover -s tests -v`. All seven offline tests passed. This revision changes documentation only. No study-window data or model fits were used.
- Next technical step is to implement and replay these checks through the collector after scope confirmation. The proposed literature-based treatment of expertise and subjective characteristics awaits confirmation with Sergey.

## 2026-11-30 · Stage 3 collector preflight, Issue #2

- Implemented the pinned, numeric-ID collector against the [Stage 2 protocol at its reviewed revision](https://github.com/HazemDaw/itmo-nir-developer-profiles/blob/031e5175f343645442be84b37e528424b1610667/docs/data_sampling_protocol.md). This increment branches from main and covers the [technical issue](https://github.com/HazemDaw/itmo-nir-developer-profiles/issues/2). The study design remains a proposal.
- Ran `python -m unittest discover -s tests -v`. All 22 offline tests passed on Python 3.11.5. The fixtures exercised pinned paging, offsets, clock disagreement, tied timestamps, identity changes, exclusions, audit reconciliation, failed or capped requests, and checksummed feature replay.
- Used the Python CLI and the pinned three-commit Spoon-Knife fixture in the [README](../README.md). With page size 1 and cap 4, the three windows in the protocol matched their expected SHA sets exactly. For the 4 February author-date check the collector read one empty page. For the left window it read four pages, received three rows, excluded the upper-bound commit and retained two. For the right window it read two pages and retained the boundary commit. Page totals include the terminating empty page. Verified the SHA-256 and reconciled counts for each snapshot. The HTTPS requests succeeded on this workstation.
- Ran `features` twice on the frozen left window with separate outputs. The CSVs were byte-identical. The runs produced only ignored local preflight files. These checks provide technical evidence about the fixture. Study-window collection and model evaluation have not begun.
- Next decision before a study run is the author’s approval of the cases, windows, baseline and sparse-sample rules, with Sergey consulted on the treatment of expertise and subjective characteristics.

## 2026-12-01 · Integration of reviewed Stage 2 and the Stage 3 collector

- Integrated main's Stage 2 merge `b50979e` into the existing Stage 3 branch at `bdd3750` in response to the [PR #3 integration review](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/3#issuecomment-7313673769). Git combined the overlapping files cleanly. Updated the status, methodology and sampling instructions to distinguish the completed fixture preflight from the proposed empirical study.
- Observed the public Spoon-Knife remote's symbolic HEAD and SHA in a single ref query. The advertised branch and SHA agreed with the saved fixture manifest. The protocol now explains how to save one freeze record and compare both window manifests against it. This check read refs only.
- Documented the Git for Windows CA bundle used in the successful 30 November retry. Verified locally that Python resolves that bundle with certificate and hostname verification enabled.
- Ran `python -m unittest discover -s tests -v` on the integrated tree. All 22 offline tests passed. Checked Markdown links and anchors, conflict markers and whitespace. Compared the official topic, assignment, literature review, research question and proposed windows with main, and the collector, tests and workflow with the original Stage 3 commit.
- Next decision is review of PR #3. Study collection still requires the author's scope decision and consultation with Sergey as set out in the sampling protocol.

## 2026-12-02 · Stage 4A synthetic feature and baseline validation

- Implemented [Issue #4](https://github.com/HazemDaw/itmo-nir-developer-profiles/issues/4) on a topic branch from merged main. The feature table adds C/D to C, D and M. The comparison checks complete v2 snapshots, matching repository ID and pinned SHA, query and analysis bounds, uniqueness and count invariants.
- Ran the [offline replay](../README.md#replay-the-synthetic-stage-4a-volume-comparison) on two invented account histories. In W1 the counts 1, 2, 3, 4 and 5 gave equally balanced splits at 2 and 3. The smaller cutoff, 2, produced group sizes of 2 and 3. W2 used the same cutoff and produced sizes of 1 and 4. Two accounts returned and three appeared only in each respective window. Account matches used numeric IDs despite changed fixture logins.
- Two CLI runs on the same fixtures produced byte-identical [aggregate JSON](../experiments/stage4a_synthetic_report.json), SHA-256 `c9a702523431f0e56f2c0cd29c9acddace9ac13605a3bf0e50f85c4181b9a7f6`. Ran `python -m unittest discover -s tests -v`. All 33 offline tests passed, including shifted W2 counts, imbalanced and uniform W1 counts, invalid rows, provenance mismatches and empty groups.
- The reported values are fixture expectations and replay results. Before empirical collection I must record the proposed repositories and windows, timestamp/coverage rules, baseline and inconclusive-evaluation thresholds, and consult Sergey about the treatment of expertise and subjective characteristics.

## 2026-12-12 · Stage 4A verification and scope update

- Continued the existing Stage 4A implementation at `6e546ba` on a separate review branch. Added checks for contradictory pagination and coverage records, retained bot rows and input ordering. Verified the proposed cutoff against an exhaustive search over 791 small synthetic count distributions, including uniform samples.
- Fixed a Windows CLI error when printing a Cyrillic output path to a restricted console after saving the report. Added a regression test with an ASCII output stream and reran the CLI successfully.
- Ran `python -m unittest discover -s tests -v` with Python 3.12.14. All 37 offline tests passed. Replayed the [synthetic example](../README.md#replay-the-synthetic-stage-4a-volume-comparison), checked the four measures in both five-row feature tables and verified that two JSON outputs matched the checked-in synthetic report byte for byte. The SHA-256 matched the 2 December entry.
- I reported Sergey's acceptance of GitHub analysis as a starting point. The [decision register](RESEARCH_CONTEXT.md) records the outstanding decisions before any study collection. Only synthetic data were used for this increment.

## 2026-12-15 · Stage 4B synthetic temporal stability

- Implemented the primary comparison from [Issue #6](https://github.com/HazemDaw/itmo-nir-developer-profiles/issues/6) on `codex/stage-4b-frozen-kmeans` from merged main `6680861`. Reused the complete v2 input checks and Stage 4A volume split. Both fits use all W1 accounts before matching. The [methodology](methodology.md#stage-4b-synthetic-stability-check) records the group order, distance tie rule, thresholds and interpretation.
- On Windows with Python 3.12.14, installed the project in an isolated environment with `python -m pip install -e . --disable-pip-version-check --retries 1`. Verified scikit-learn 1.7.2, NumPy 2.3.5, SciPy 1.16.3, joblib 1.5.2 and threadpoolctl 3.6.0. The Python 3.11 CI workflow installs the same pins. `python -m pip check` and `python -m compileall -q nir_devprofiles experiments tests` passed.
- Ran `python -m unittest discover -s tests -v`. All 56 offline tests passed, including 19 new checks covering W1 isolation, constant columns, label order, sparse and collapsed partitions, reference ARIs, invalid inputs and deterministic output. Windows joblib reported a fallback to logical CPU count when it could not detect physical cores. The K-Means fit limits native thread pools to one.
- Ran `python -m experiments.stage4b_synthetic` and the [stability command](../README.md#replay-synthetic-stage-4b-stability) with output names `stability.json` and `replay.json`. Both files matched the [synthetic aggregate](../experiments/stage4b_synthetic_report.json) byte for byte, SHA-256 `135553d323062e185366865c7ee16c49c19c086c3a55940e655a606cff65f9f4`. The fixture had 10 returning accounts, two W1-only and one W2-only. The hand-counted W1 × W2 tables were `[[3, 2], [0, 5]]` for volume and `[[4, 1], [0, 5]]` for K-Means. Both passed the proposed gate and matched `sklearn.metrics.adjusted_rand_score` on the expected labels.
- These are software checks on invented records. No case data were collected and no empirical comparison was made. Next, record the [design decision](RESEARCH_CONTEXT.md) before sampling and discuss the evidence needed to assess expertise with Sergey. Sensitivity checks remain separate.

## 2026-12-15 · Stage 5A design freeze before study access

- Verified [PR #7](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/7) merged into main at `ccda5e563e03b86254c3ff5159e04b549e1ec351`. Created `codex/stage-5a-study-design-freeze` from that commit. The local project snapshot lacked Git metadata, so branch operations used GitHub. Compared the project files with the merged tree and kept unrelated local material out of the change.
- Recorded the author's confirmation of the official **Research Project** classification. The Research Paper Draft, Presentation and GitHub Repository are due 11 January 2027 at 23:59. Verified the verbatim topic and the seven registered stage names and allocations (36 days) against main.
- Recorded the author's 2026-12-15 approval of [protocol v1.0](empirical_study_design.md) following methodological review with ChatGPT. Checked the two adjacent 56-day intervals and reviewed the collector, account measures, W1 fits, paired ARI gates and synthetic tests against the protocol. Documented that the study requires explicit page settings, exact dates and independent tip provenance checks. No change to scientific code was needed.
- Ran `python -m unittest discover -s tests -v` on Windows with Python 3.12.14. All 56 offline tests passed. Generated fresh Stage 4A and 4B synthetic pairs with the fixture writers in temporary directories under ignored `data/`. Ran `python -m nir_devprofiles volume-baseline` and `python -m nir_devprofiles stability` twice each on the respective pairs with fresh outputs. Both replays of each method matched its checked-in aggregate byte for byte. SHA-256 values matched the 2 December Stage 4A and 15 December Stage 4B entries above.
- Checked relative documentation links and anchors. Verified the linked GitHub records and availability of the archived template links. All six literature DOI links returned redirects. This was a link check only.
- **Data access.** No case snapshots, study-window counts or contributor distributions were collected or inspected. No empirical fitting, sensitivity implementation or study analysis took place. The next steps are to record Sergey's response on the narrowed scope and theoretical discussion, then establish per-case tip records in a separate authorized collection task under the [sampling procedure](data_sampling_protocol.md).

## 2026-12-18 · Stage 5B real collection and validation

- Verified [PR #10](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/10) merged at `6d8a89f836932fc49ebdddcdb4a26ed764a0c08d`. Created `codex/stage-5b-real-data-collection` from that commit. I authorized real collection and descriptive validation under [protocol v1.0](empirical_study_design.md). No amendment was made.
- I reported the following feedback in the Stage 5B request. “Sergey responded positively to the methodology explanation and requested quantitative results for review and inclusion in the presentation.” This is my account. No verbatim message from Sergey was supplied. Confirmation of every methodological detail and the sufficiency of the theoretical treatment remains open.
- **Access on 18 December, UTC.** Repository metadata confirmed the two canonical public, non-fork Python projects. Before either study query, saved both lines from each `git ls-remote --symref` observation. Flask (ID 596892) advertised `main` at `49943b5a94413a530761350f04e896f76e8d620e` at 17:48:11 UTC. Pytest (ID 37489525) advertised `main` at `8b0f186316f578f82ccc844a5202e94817b1a5ae` at 17:48:13 UTC.
- Ran the [four recorded v2 CLI commands](../experiments/README.md#collection-record) from 17:48:41 to 17:49:00 UTC using the recorded per-case pins, frozen intervals and explicit `--per-page 100 --max-pages 10`. All attempts completed on the first try, with 1, 1, 2 and 3 pages respectively. The workspace lacked Git metadata, so the original manifests have null collector revisions. The source matched the merged Git tree after excluding a pre-existing local-only log note. Private command records preserve the verified revision and source file digests.
- The [aggregate release](../experiments/stage5b_v1.json) records every exclusion category. Flask retained 1 of 1 and 17 of 17 commits, with 1 and 3 accounts. Pytest retained 143 of 171 and 177 of 207 commits, with 32 and 30 accounts. Its W1 exclusions were 24 bots and 4 unlinked authors. W2 excluded 28 bots and 2 unlinked authors. All other exclusion counts were zero.
- Independently checked both pins, IDs, manifest schema, query padding and exact dates, pagination, reconciled counts, SHA-256, UTC timestamps, retained SHA uniqueness and zero overlap within each case. Ran `python -m experiments.stage5b_validate --root data/stage5b-v1 --out data/stage5b-v1/replay-01`. Both feature CSVs per window were byte-identical and matched their audits. Independently recomputed C, D, C/D and M from the retained rows and checked all eight CSVs. The published summary matches the local aggregate byte for byte, SHA-256 `5a681b1c75dec886d5980e90833c92ee12b7d869e794a3dff3daf10abc13c293`.
- Kept minimized JSONL, tip records, manifests, runs, account-level features and audits under ignored `data/stage5b-v1/`. Verified the private 31-file checksum inventory. This workspace is the only storage location created for those files. GitHub cannot restore them.
- Ran `python -m unittest discover -s tests -v` on Windows with Python 3.12.14. All 60 offline tests passed, including four new synthetic validation tests. The existing synthetic clustering tests used fixtures only. No empirical fitting, temporal ARI or sensitivity analysis was performed.
- Flask had one returner and cannot meet the minimum of ten. Pytest had exactly ten. Its paired group sizes remain unknown. Share these coverage counts for review. In a separate authorized step, use the saved inputs for the primary comparison, fit only on all eligible W1 rows per case and preserve inconclusive outcomes. Keep the two cases separate.

## 2026-12-18 · Stage 5C primary experiment

- Verified [PR #11](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/11) merged at `e855d61c4ef9a8ba222e4afa0bed30d983da3b96`. Created `codex/stage-5c-primary-experiment` from that commit. I authorized the primary analysis of the four frozen snapshots. No new sample, protocol amendment or change to the collector, feature definitions or models was made.
- Checked the [private archive](../experiments/README.md#private-archive-and-offline-replay) before using it. All 31 SHA-256 inventory entries matched. Verified all four original manifests, `.run.json` revision records and source hashes for the six modules against `6d8a89f836932fc49ebdddcdb4a26ed764a0c08d`. Rechecked the feature tables against the minimized rows. The working snapshot had no local Git metadata. Project branch operations used GitHub, with the pre-existing local-only portfolio note excluded.
- **Coverage before fitting.** At 18:05 UTC, read all 5,566 Flask and 18,027 pytest commits reachable from their saved tips in temporary non-shallow bare clones. Used unbounded `git rev-list --timestamp --parents` and applied the exact half-open UTC filters locally. Both parent graphs were complete. The [coverage audit](../experiments/stage5c/coverage.json) confirms 1 and 17 Flask commits, with no exclusions. For pytest, original manifests held counts only for excluded SHAs. Replayed the same pinned two and three API pages in memory at 18:05–18:06 UTC for verification only. The 171 and 207 pre-exclusion SHA sets matched Git, as did the retained sets against the 143 and 177 archived commits. All retained timestamps and exclusion counts agreed. No verification rows entered the experiment.
- **Primary runs.** At 18:06 UTC, ran the unchanged `python -m nir_devprofiles stability` twice per case offline with separate outputs under ignored `data/stage5c-v1/`. The [report](../experiments/stage5c/README.md) records commands, versions and matching output hashes. Both fits used all eligible W1 rows before pairing. The two JSON files per case matched byte for byte.
- **Outcome.** Flask had one W1 account and one returner. Both fits were unavailable and both temporal comparisons inconclusive. The ten pytest returners passed the paired gates for both methods. Volume transitions were `[[2,0],[5,3]]` and K-Means transitions were `[[5,0],[2,3]]`. ARIs were −0.132931 and 0.294118 respectively, with an unrounded-score difference of +0.427048 to six decimals. Only one small case supported scoring.
- **Checks.** Ran `python -m experiments.stage5c_verify`. The independent audit matched assignments, W1 centers, medians, tables and exact pair-count ARIs (−44/331 and 5/17). Ran `python -m unittest discover -s tests -v` on Windows with Python 3.12.14. All 65 offline tests passed, including five new synthetic verifier tests. `python -m pip check` and `python -m compileall -q nir_devprofiles tests experiments` passed. Rechecked all 31 archive checksums after the runs.
- **Next step.** Review the aggregate findings with Sergey for the paper and presentation. Explain the sparse Flask result, the small paired margins and the limits of interpreting activity as evidence of expertise. Initialization and merge-exclusion sensitivity analyses remain separate, unexecuted tasks.

## 2026-12-20 · Stage 6A sensitivity analysis and empirical robustness

- **Authorization and inputs.** I authorized the prespecified secondary analyses in [frozen protocol v1.0](empirical_study_design.md). Worked on `codex/stage-6a-sensitivity-analysis` from the PR #12 merge at `15f72f0a312fb7035ac2573e1a79a0ad0008c98e`. Paused for the author to transfer the original archive to the desktop. No additional collection, replacement cases, changed gates or amendments.
- **Provenance.** All 31 archive checksums passed before and after the runs. All four source records matched the six original Python modules. Checked Git LF source bytes against the collection revision in a temporary directory to accommodate Windows line endings. Both saved primary runs per case and the coverage audit matched their published Git files byte for byte. The original Stage 5C files and a content fingerprint of all pre-existing data were unchanged at the end.
- **Implementation and execution.** Added the [aggregate comparison, code and reproduction procedure](../experiments/stage6a/README.md). Ran `python -m experiments.stage6a --out data/stage6a/replay-N.json` offline on Windows with Python 3.11.5, the pinned dependencies and `LOKY_MAX_CPU_COUNT=1`. Replays 1 and 2 matched. Repeated as 3 and 4 after simplifying the fit code and seed diagnostics. All four outputs and the published JSON were byte-identical (SHA-256 `6dd5ee84164e1b2c22bb8c1446451686435d39982c79cd459ae73d2b5d72b2bd`). Only aggregate results are published.
- **Initialization.** All ten pytest W1 refits matched seed 42 on all 32 eligible accounts. ARI minimum, maximum and mean were 1, population SD 0. Flask had one W1 account and no reference fit, so zero of ten comparisons were possible. Seed 42 remains primary.
- **Merge exclusion and common returners.** Flask retained 1 and 12 commits, with 1 and 3 accounts and one returner. Both methods remained unavailable. Pytest retained 107 and 121 commits with 31 and 28 accounts. Nine of ten primary returners remained. Each excluded and common comparison was inconclusive under the ten-account rule. On the common nine, volume labels were unchanged. One W1 K-Means assignment changed and none changed in W2.
- **Independent checks.** Reconstructed account measures, cutoff, scaling, centroid means, assignments, group summaries and transition tables with the Stage 5C audit functions. Exact pair counting reproduced −44/331 and 5/17 for primary pytest, a difference of 2403/5627. An independent contingency-table calculation confirmed all ten seed ARIs. No ineligible ARI was evaluated.
- **Validation.** `python -m unittest discover -s tests -v` passed all 78 tests, including 13 new synthetic regressions. `python -m pip check`, `python -m compileall -q nir_devprofiles tests experiments`, internal Markdown link checks and `git diff --check` passed.
- **Next step.** Show Sergey the primary comparison with its paired margins and the loss of eligibility under merge exclusion. Confirm the theoretical treatment of expertise and subjective characteristics. Keep any future multi-repository replication separate and obtain prior approval from the author for its design.

## 2026-12-20 · Stage 6B.1 extended empirical study design

- **Decision and baseline.** I requested a prospective plan for four additional retrospective cases after seeing the limited temporal coverage in Stages 5B, 5C and 6A. Verified [PR #13](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/13) merged into main at `e76cedc6daa7767f100fc0138a4fbc84f718ed1f`. Created `codex/stage-6b-replication-protocol` from that commit.
- **Access boundary.** Checked only repository eligibility metadata for Django, pandas, NumPy and scikit-learn, including the published NumPy license where GitHub did not identify an SPDX license. All four were public, unarchived, non-fork Python projects. No new case tips, commit listings, study-window counts, contributor distributions or empirical fits were accessed. No private inputs were needed.
- **Plan.** Drafted [Extended Empirical Study Protocol E1.0](extended_empirical_study_design.md) for review. Kept the original windows, exclusions, W1 fits, paired gates and sensitivities. Specified a separate four-case directional tally, including ties and inconclusive outcomes. Proposed 100 pages of 100 rows per new window, 812 REST requests in one pass including metadata, and a ceiling of 1,624 with one bounded restart per failed check or window. No collector, API or pagination behavior changed.
- **Offline feasibility.** Injected synthetic responses into the current collector with network calls blocked. Totals of 0, 9,900 and 9,999 rows produced complete windows in 1, 100 and 100 pages respectively. At 10,000 rows the collector reported `possibly_truncated` and the generic validator refused the window. Actual coverage for the four cases remains unknown.
- **Checks.** All 78 tests passed with `python -m unittest discover -s tests -v`. Dependency, compilation, internal Markdown links, consistency and whitespace checks passed. Compared 35 protected files including v1.0 and all published experiment artifacts against the merge commit with Git line endings. All matched. Only `data/.gitkeep` is tracked under data.
- **Next step.** Review the proposed budget, failure rules and coverage evidence. Prepare an E1.0 driver and validators with synthetic tests in a separate implementation task. Record the approved revision and separate authorization before any new collection or empirical replication. Supervisor confirmation remains open.

## 2026-12-20 · Stage 6B.2 approval and offline infrastructure

- **Design approval before access.** I approved [Extended Empirical Study Protocol E1.0 at revision 95b0fe3c269d107026da29501b7c6141444381df](https://github.com/HazemDaw/itmo-nir-developer-profiles/blob/95b0fe3c269d107026da29501b7c6141444381df/docs/extended_empirical_study_design.md). Verified [PR #14](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/14) merged into main at `3c38d4b7ec1cab48e98af3ec818b505fb54bffa2`. Started `codex/stage-6b2-replication-infrastructure` from that merge. Approval covers infrastructure and offline synthetic validation only. Observing replication tips, collecting data and conducting empirical analyses await separate authorization. Supervisor confirmation remains open.

- **Implementation.** Added the [E1.0 replication driver and offline procedure](../experiments/replication/README.md) with four isolated cases, explicit 100 × 100 pagination, request budgets, sanitized failure receipts, whole-window retries, a private pre-exclusion digest, independent Git traversal and checksum-verified replay. Added an injectable agreement function to the Stage 6A fit code. Its default remains unchanged. E1.0 checks the same gates and scores with exact contingency-table arithmetic.
- **Access and reproducibility.** No contact with the four project remotes, observation of their branch tips, study-window queries, private empirical input reads or empirical fits. Used invented records, in-memory responses and a temporary local Git graph. Ran `python -m experiments.replication synthetic b2-validation-final` and `python -m experiments.replication replay b2-validation-final b2-validation-independent --synthetic` with networking and remote Git adapters blocked. All four passes matched byte for byte for the aggregates and four private audits. Synthetic aggregate SHA-256 was `69590f8330a1f26d69420a3ec50749fa75921594ebb81412dc4d619afc2f09aa`.
- **Validation.** Fixed an attempted rewrite of a sealed test fixture and isolated temporary Git tests from inherited configuration. Final `python -m unittest discover -s tests -v` passed all 109 tests including 31 new ones. Checked exact ARI against independent pair counting and scikit-learn on synthetic partitions of sizes 10 through 50, plus sparse and large cases. Dependency, compilation, internal Markdown links and Git whitespace checks passed. Verified 27 protected files against the PR #14 merge, including both protocols and all published results. The E1.0 file also matches the reviewed revision. No amendment.
- **Limits and next step.** Live quota behavior, metadata, history transfer cost and actual coverage remain unknown. Review the infrastructure and obtain separate authorization from the author before Stage 6B.3. Preserve any future incomplete cases and keep private archives outside Git.

## 2026-12-20 · Stage 6B.3 authorization and preflight

- **Authorization before acquisition.** I explicitly authorized real collection, independent coverage verification and descriptive counts for Django, pandas, NumPy and scikit-learn under [E1.0](extended_empirical_study_design.md), reviewed at `95b0fe3c269d107026da29501b7c6141444381df`. Validation was the endpoint for this stage. Empirical fitting, temporal scoring and sensitivity analysis remain outside this authorization.
- **Starting revision.** Waited for [PR #15](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/15) to merge. Verified the merge at `5e458fc741da302889cf95242b6d10c0c6448145`, refreshed main and created `codex/stage-6b3-replication-collection`. Verified a clean checkout, the protocol digest, Python 3.11.5 and all five package pins. All 109 offline tests passed. The destination was fresh and ignored, with approximately 31.7 GiB free.
- **Network preflight.** One authenticated quota probe returned HTTP 200 with 4,991 of 5,000 core requests available. The private project required credentials. Verified credential-free Git transport on the public technical fixture before accessing any study case. No study requests or target tip observations during preflight.

### Stage 6B.3 · Acquisition outcome and verification · 20 December 2026

- **One capture.** From clean revision `28096083cbd2d0d521ed5c1b8267e64b526b9638`, ran the E1.0 capture command once from 16:20:29 to 16:20:30 UTC. Each of the four repository eligibility checks encountered a terminal TLS failure before any HTTP status was available. The driver exited with code 1. Its ledger counted four requests, zero retries and zero commit pages. The preflight quota request was separate. No campaign was restarted. No branch tips, histories or window observations were obtained.
- **Interpretation.** The driver recorded `retryable=false` in all four cases. A subsequent verified TLS handshake to the API host, without an HTTP request, succeeded. The original cause remains undetermined. All eight windows are unattempted and all sample sizes unknown. No exclusion, pairing, overlap, timestamp, parent-count or pre-exclusion SHA comparison was possible. See the [coverage tables and read-only verification procedure](../experiments/stage6b3/README.md).
- **Evidence.** Preserved the private archive under ignored `data/extended-e1/e1-stage6b3-20261220/`. Verified the run receipt, all four inventories and all eight attempt and status records. The 14 files occupy 5,790 bytes including the top-level checksum. Repeated offline validation reproduced the [aggregate record](../experiments/stage6b3/coverage.json). No empirical replay, fitting, ARI or sensitivity analysis was performed.
- **Local checks.** All 109 offline tests passed again after capture. Ran the documented validation twice without loading the model library. Both passes matched the aggregate JSON. Dependency, compilation, 203 relative Markdown link, privacy and whitespace checks passed. Verified 48 existing protocol, plan, experiment, source, test and settings files unchanged against the PR #15 merge.
- **Acquisition failure.** Stage 6B.4 lacked verified inputs. The failed cases and request counts were retained for review. Further study access required transport diagnostics and a documented recovery decision.

## 2026-12-20 · Stage 6B.3a · TLS diagnostics and recovery preparation

- **Authority and starting point.** Verified [PR #16](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/16) merged at `6909d04d4496522ee5281d247ec3228334e4cc06` and branched `codex/stage-6b3a-tls-recovery` from that clean main. I authorized diagnostics and preparation only. No replication endpoints, tips, histories or new empirical outcomes were accessed before planning or during this work. No empirical fitting or scoring took place.
- **Evidence.** [Non-study comparisons](../experiments/stage6b3a/README.md) reproduced intermittent OpenSSL issuer verification failure (code 2) on the Python default path. In six paired processes the Windows-loaded context passed three times and the installed Git CA bundle passed six. The original four terminal failures lack detailed codes. Their exact causes remain unknown.
- **Changes and live checks.** Added sanitized TLS diagnostics and a fixed, digest-checked Windows trust profile. Five fresh processes running `python -m experiments.replication.tls_check --profile git-windows` returned five consecutive authenticated HTTP 200 responses from the GitHub quota endpoint, with zero retries. Kept TLS and hostname verification enabled. No system settings or certificate stores changed.
- **Integrity and tests.** Verified all 13 original checks before and after the work. The same 14 files and 5,790 bytes matched the original fingerprint and [published audit](../experiments/stage6b3/README.md). Independently matched the 22 source hashes to the original Git revision. All 121 offline tests passed with `python -m unittest discover -s tests -v`, including 12 new TLS and recovery tests. Compilation, dependency, relative documentation link and whitespace checks passed.
- **Decision pending.** [Proposed E1.0-R1](replication_recovery_r1.md) would permit one controlled campaign after explicit approval and renewed authorization. Four spent requests leave 1,620 at most, with one final eligibility call per case. The recovery directory has not been created. All eight replication windows remain unobserved. Both protocols remained frozen pending review.

## 2026-12-21 · Stage 6B.3b · Decision before recovery

- **Approval.** I explicitly approved [E1.0-R1](replication_recovery_r1.md) as reviewed at [510f93d](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/510f93d7b3694a8975d33001832fced1c2d77684). Verified [PR #17](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/17) merged into main at `2377bb0851db2824413649eff286b327f0d753e5` with the identical reviewed tree. Created `codex/stage-6b3b-controlled-recovery` from that revision.
- **Separate collection authorization.** I authorized one controlled campaign for `django/django`, `pandas-dev/pandas`, `numpy/numpy` and `scikit-learn/scikit-learn`, conditional on every mandatory preflight check passing. Use the reviewed driver once with both acknowledgements and the reserved `e1-stage6b3-r1` destination. Stop on a failed prerequisite or interrupted campaign. No restart or substitution.
- **Prior access and limits.** Stage 6B.3 recorded four terminal TLS eligibility failures and no tips, pages or window observations. Stage 6B.3a used non-study probes. Those four calls remain charged to the 1,624 ceiling. At most 1,620 additional REST calls remain, 405 per case including one final eligibility call. Preserve both archives and separate verified backups privately.
- **Scope.** The authorization preserved [v1.0](empirical_study_design.md), [E1.0](extended_empirical_study_design.md) and R1. It covered verification of coverage and reporting of descriptive aggregates only. Fitting, scoring and sensitivity analysis required separate review. This entry records authorization before any Stage 6B.3b study access.

### Stage 6B.3b · Acquisition and coverage outcome · 21 December 2026

- **Preflight.** Verified all 13 original checks on the failed archive and its separate copy. Confirmed the ignored, unused recovery path, clean [authorization revision](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/7e1c7dc5566a0b5402127bc60b292b4903baf69d), Python 3.11.5, five pinned dependencies, 121 passing offline tests, 35.57 GiB free, verified Git transport on the non-study fixture and the reviewed Git for Windows CA digest with 150 CAs. Quota was 4,999 of 5,000. Five consecutive fresh authenticated collector processes returned HTTP 200 on the quota endpoint. The quota probe and five checks are separate from study traffic.
- **Single invocation.** Ran `python -m experiments.replication capture e1-stage6b3-r1 --collection-authorized --recovery-authorized` once from 13:35:18 to 13:36:19 UTC. Exit code 0. Request IDs 5–45 cover four final eligibility calls, eight metadata lookups and 29 commit pages. The 41 new HTTP 200 responses bring cumulative traffic to 45 of 1,624. No retry, repinning, replacement or restart occurred.
- **Verification.** Each case passed eligibility and used one main tip and one independent Git traversal. All eight pre-exclusion counts and digests agreed. Retained timestamps, parent counts, page arithmetic, exclusions and zero cross-window SHA overlap passed. The [full tables](../experiments/stage6b3b/README.md) reconcile 2,508 received rows to 2,374 retained commits, 121 bots and 13 unlinked authors. Django, pandas, NumPy and scikit-learn had 17, 13, 21 and 19 returning accounts respectively.
- **Preservation.** The original 14 files (5,790 bytes) and recovery 51 files (504,885 bytes) each have an independent copy and a full SHA-256 inventory under ignored `data/extended-e1-backups/20261221/`. Both copies are local to the same disk. Before and after verification, all files matched. The recovery ledger also matched the sealed original receipt.
- **Offline reproducibility.** `python -m scripts.verify_stage6b3b` matched the aggregate JSON. Separate runs against the original and backup archives produced byte-identical JSON. A second calculation using in-memory SQL confirmed the account and commit statistics. All 124 offline tests passed after adding three synthetic reporting checks.
- **Collection outcome.** All four cases met the sample minimum. Model fitting, scoring and sensitivity analysis were outside this stage and required separate Stage 6B.4 authorization. The earlier failed campaign and both protocols were preserved.

## 2026-12-21 · Stage 6B.4 · Authorization before offline analysis

- I explicitly authorized the complete [E1.0](extended_empirical_study_design.md) offline experiment on the verified [Stage 6B.3b](../experiments/stage6b3b/README.md) private archive `e1-stage6b3-r1` for Django, pandas, NumPy and scikit-learn. The published counts and coverage are already known. This decision covers the primary comparisons, all three prespecified sensitivities, independent checks and aggregate reporting.
- Verified [PR #18](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/18) merged into main at `6dc9f49f28d092170dd33063f581788620c398cc`. Created `codex/stage-6b4-empirical-replication` from that tree. The scope protected the acquisition source fingerprints, both ledgers and all original results. It excluded new study access, parameter changes, case expansion and post-hoc tests. Scientific reporting was the endpoint for review.

### Stage 6B.4 · Offline results and verification · 21 December 2026

- **Evidence.** At [2b4f059](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/2b4f059092aa1e74078cbf7c6038bb20523ecab3) reproduced both acquisition ledgers, all eight verified windows and the published coverage. Verified all 14 original and 51 recovery files against both private backup inventories before and after the experiment. No new case access or history retrieval. Preserved the original scientific implementation and source fingerprints.
- **Execution.** Ran the frozen replay command twice in fresh processes with private destinations `e1-6b4-20261221-a` and `e1-6b4-20261221-b`. Both exited 0. All four passes matched byte for byte for the aggregates and each of four private feature and label files. Raw aggregate SHA-256 was `681caed4faafaf609196d9f5af662699ccfecf3e510a89d8158727d06a40e7eb`. See [commands, settings and independent checks](../experiments/stage6b4/reproduction.md).
- **Primary.** Among four E1.0 cases, three supported both methods. Unrounded comparisons yielded two higher volume scores, one higher K-Means score, zero ties and one inconclusive. K-Means minus volume was −0.151685 for Django, +0.025790 for NumPy and −0.290221 for scikit-learn. The pandas volume ARI was 0.076316. A W1 K-Means paired margin of one prevented its ARI and difference.
- **Sensitivities.** All eligible seed comparisons matched the reference in Django and scikit-learn. All ten pandas seed scores were unavailable. NumPy seeds 5 and 9 differed from the reference. Excluding 156 NumPy multi-parent commits reduced returners from 21 to 19. On those 19, original Δ was −0.058616 and filtered Δ was −0.406053. All three other repositories had zero multi-parent commits and reproduced their primary results exactly.
- **Validation.** W1-only checks reproduced the fits and assignments. A separate verifier rebuilt features, paired tables, margins and exact ratios. It verified all 28 eligible temporal and 30 eligible initialization entries and the corresponding omissions. All 128 offline tests passed. The [public results](../experiments/stage6b4/results.json) withhold the pandas W1 singleton medians and both reconstructible centroids. Complete tables remain private.
- **Boundary.** The [English report and six-case comparison](../experiments/stage6b4/README.md) separate v1.0 and E1.0. No general method advantage follows from these selected cases. The limitations, theoretical scope and reporting were pending review. No additional study, final paper or presentation was started.

## Template for future entries

### YYYY-MM-DD · Short meaningful title
- Question/hypothesis:
- Changes and commit/PR:
- Dataset and sampling version:
- Commands, settings, tests:
- Outcomes (quantitative if real):
- Limitations and blockers:
- Next task:

## 2026-12-21 · Research overview for review

Reorganized the [README](../README.md) around the research question, six-case comparison, NumPy sensitivity analysis and reproduction requirements. Checked the 27 distinct local link targets in the revised overview. This documentation change leaves the protocols, private snapshots, published results and analysis code unchanged. The paper draft and presentation remain in preparation.

## 2026-12-21 · Repository maintenance

Retired the duplicate manual task checklist. [The development guide](development.md) remains the entry point for development instructions. No scheduling configuration, study protocol, data or analysis code changed.

## 2026-12-22 · Stage 6C · Interpretation and assessment review

I relayed Sergey's preliminary support for a first exploratory investigation and his request to examine the details and identify the most promising next direction. This leaves approval of the narrowed scope and theoretical treatment open. Verified the [Stage 6B.4 merge](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/19) and based `research/scientific-discussion` on main at `4aa0066`.

- The [discussion](scientific_discussion.md) and [validity review](threats_to_validity.md) explain the six cases from existing aggregates. The common-sample change in NumPy precedes reassignment. The single paired member in pandas and unavailable Flask fits remain inconclusive. The [literature supplement](literature_review.md#stage-6c-supplement-and-coverage-assessment) adds seven publications identified after the results were known.
- The [future research review](future_research.md) recommends repeated non-overlapping periods. The [evidence review](assessment_gap_analysis.md) separates the public repository requirement from possible controlled verification, and identifies the case for a separately approved component comparison. Corrected the description of the university source and the stale link to the retired checklist.
- Local validation used `python -m pip check` and `python -m unittest discover -s tests -v` in the project environment. Dependencies were consistent and all 128 tests passed. A separate in-memory check against the published JSON verified the population and transition tables, nine eligible primary ARIs by exact pair arithmetic, unrounded differences, medians, seed patterns, group bounds and the NumPy comparisons. Local documentation links and anchors were checked.
- This review accessed no private study rows, collected no additional data and performed no new experimental runs. Protocols, code, published results and repository visibility remain unchanged. No derived dataset was created or released.

Next, review the contribution and the acceptable independent verification route with Sergey. Obtain separate decisions before any further analysis or disclosure. The final preprint and presentation remain outside Stage 6C.

## 2026-12-22 · Stage 6D · Authorization and design freeze

I authorized one supplementary offline component comparison on the six existing verified cases, including initialization, merge exclusion and common returners. Confirmed [PR #22](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/22) merged at `1209bd7` and created `research/component-comparison` from that revision. The prior empirical results were known. The [S1.0 design](supplementary_component_protocol.md) records that prior knowledge and fixes the contrasts and checks before execution of the new empirical model. This is post hoc work. No new collection or release of account data was authorized. The dependency check passed and the private output path is ignored.

## 2026-12-22 · Stage 6D · Supplementary results

The [protocol commit](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/1595315d0fc76d659d5f56c945d1522588878f2c) preceded the [implementation revision](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/be204f7a088f5df504250662f22f469a45aa024d). The initial 142 tests passed before empirical execution. Two fresh offline processes ran at clean revision `be204f7` with the [recorded commands and dependencies](../experiments/stage6d/reproduction.md). No source fingerprint exemptions or protocol changes were used.

- The original 31 inventory entries and both replication archives passed checks before and after each run. All six original A and C comparisons and sensitivities reproduced, including failed gates. The [supplementary JSON](../experiments/stage6d/results.json) matched across processes, SHA-256 `2e80b8fd39c7e2fa7d4aeea335f9e18df62d1ebc9688635997939ea894b767b1`.
- [Full comparisons and sensitivities](../experiments/stage6d/tables.md) show higher profile agreement than log-volume clustering in Django and NumPy, equality in pytest and lower agreement in scikit-learn. pandas supported only B versus A. Flask supported no contrast. All 50 eligible B seed comparisons gave ARI 1. The ten Flask comparisons lacked a reference fit.
- The [aggregate verifier](../scripts/verify_stage6d.py) independently enumerated pairs for 47 eligible temporal entries and 50 initialization scores. All 13 complete triples reconciled exactly, including repeated sensitivity populations. `python -m pip check` passed. With two additional verifier tests, `python -m unittest discover -s tests -v` passed all 144 tests.
- No new collection, contributor-level publication or visibility change occurred. The [report](../experiments/stage6d/README.md) and [assessment update](assessment_gap_analysis.md) preserve the exploratory interpretation. Independent empirical reproduction still requires protected inputs.

Stop at Stage 6D for review. Discuss the scientific scope and controlled verification route with Sergey. Further experiments and disclosure decisions require separate authorization.

## 2026-12-22 · Stage 6E · Independent reproducibility and release review

Verified the [PR #23 merge](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/23) at `b96ee69`. I authorized a reproducibility and public-readiness audit, an offline reconstruction workflow with synthetic tests and private derived-data validation. The empirical phase remains complete. No new study acquisition, scientific comparison, history rewrite, change of visibility or release of account data was authorized or performed.

- [Implementation](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/469f4d6607dc93286c062a7389891733932a8cf7) reconciles the recorded repository pins and frozen source fingerprints. The [reviewer guide](reproducibility.md) identifies every historical archive dependency and distinguishes numerical verification, private replay and independent reconstruction.
- The [in-memory feasibility check](derived_dataset_feasibility.md) matched the existing calculations on all six cases. Original inputs and the prior and recovery archives passed integrity checks before and after validation. The process did not save derived records or keys. Pseudonymization leaves linkage risks.
- A new Windows clone containing no historical data passed installation, `python -m pip check`, all 159 tests, `python -m scripts.reconstruct check`, `python -m scripts.reconstruct demo` and the standalone Stage 6D verifier. The six synthetic cases include incomplete eligibility. The arithmetic audit verified 47 eligible temporal entries and 90 eligible seed entries across the existing reports. These include repeated populations.
- The [release audit](public_release_checklist.md) covered the baseline tracked files, branches, reachable blobs, messages and metadata. Current documentation removes obsolete contacts and private planning details. Historical copies remain. The [assessment update](assessment_gap_analysis.md) records the current ITMO disclosure and independent verification questions.

The [live validation proposal](reconstruction_validation_plan.md) requires separate authorization. Independent review, AI disclosure, rights and historical exposure remained open release questions.

## 2026-12-23 · Stage 6E.1 · Authorization and isolation

I explicitly authorized one [bounded validation](reconstruction_validation_plan.md) of six existing pins in the original two periods, up to 852 study REST requests and six Git traversals with no retries. The project team is operating the procedure with Codex assistance. This is a technical check of archive independence. External review and acceptance by Sergey remain open. No new scientific comparison or publication of records is authorized.

Verified the [PR #24 merge](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/24) at `f7fe125249a9f4d85e67d8f7af77afdcf2e5b810`. Prepared a private, single-branch clone of that revision without local Git object sharing or a remote. The restricted Windows process could not open the original checkout's README or enumerate any of the three archive roots. Only `data/.gitkeep` was present under the clone's data directory. Reserved location for any new evidence is the ignored `data/reconstruction-v1/` in that separate checkout.

After PyPI connection interruptions, installation used cached wheels offline. A synthetic Git fixture initially failed because Git could not traverse a profile path. A separate restricted scratch directory resolved this without changing study code. Dependency and fingerprint checks, the aggregate verifier, the synthetic demonstration and all 159 tests passed before any study requests.

### 2026-12-23 · Stage 6E.1 · Startup stop and release audit

One non-study quota check returned HTTP 200 with 4,999 requests available. The [live command](../experiments/stage6e1/README.md) stopped at its initial credential check. The local launcher withheld the credential until the transport call, too late for the startup check. The isolated log showed no study request or pinned Git operation. This invocation did not reach the campaign or reserve a directory. Preserved the log privately and paused for clarification. [Aggregate status](../experiments/stage6e1/validation.json) records missing comparisons explicitly.

- Reconciled the six historical reference rows, twelve window counts and 2,712 retained commits with published evidence. No fresh account, attribution, coverage, model or sensitivity result was obtained.
- Added two offline regression tests for startup conditions using mocked campaign entry. All 161 tests passed on the review branch. Dependency, source and arithmetic checks, the synthetic demonstration and local documentation link checks passed.
- The [release review](public_release_checklist.md) covered the merged history, 19 PRs, five issues, six comments, 72 CI logs and inventory of artifacts and caches. Recommended MIT for original software subject to rights review. No license was applied and no visibility or history was changed.

At this point the operator stopped for a decision. Independent acceptance, historical privacy and publication rights remain unresolved.

### 2026-12-23 · Stage 6E.1 · Clarification before reservation

After reviewing the startup failure I explicitly authorized correcting the credential guard and starting the one controlled campaign. The earlier invocation had neither reserved an attempt nor contacted a study endpoint. Its private log was retained. The corrected launcher allows the credential at the driver's initial check and approved API calls, withholding it from Git subprocesses. A dry check with an invented credential and simulated HTTP responses passed without network use, history traversal or reservation. All original limits, sources, comparison rules and the isolated clone remain unchanged.

### 2026-12-23 · Stage 6E.1 · Controlled attempt concluded

The [one campaign](../experiments/stage6e1/README.md) started at 14:23:14 UTC and stopped at 14:23:16 UTC. Four REST requests for Flask succeeded, two per window. The driver reached the independent history check. The operation log records one Git fetch launch and no graph walk. A Git subprocess failed before traversal. The evidence cannot distinguish the fetch itself from the following shallow check or establish the underlying cause. Count one of six Git cases against the ceiling. No retry or additional case was attempted.

No input packet or match receipt was saved. All twelve independent coverage comparisons and empirical equivalence remain unresolved. No replay or new experiment ran. The start and failure records are retained in the private reservation. A separate local integrity sidecar verified both records and six process logs twice. The original data and published results remain unchanged.

A third synthetic regression test reproduces failure of the history step after four successful requests. It verifies the stop, sanitized ledger, absence of case outputs and no scoring. The pinned dependencies, aggregate checks and full branch suite passed with 162 tests. The [assessment](assessment_gap_analysis.md) keeps independent review open. The authorization is spent. Stop at Stage 6E.1.

## 2026-12-23 · Stage 6E.2 · Git transport diagnosis and recovery preparation

Verified the [PR #25 merge](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/25) at `50a1b0e`. I authorized a separate technical fixture and planning only. The eight saved Stage 6E.1 evidence files verified before and after the checks. No study endpoint, empirical experiment, new study reconstruction, license grant, visibility change or history rewrite was involved.

- The original pinned Git helper passed on Spoon-Knife under ordinary Windows permissions. With process restrictions it failed at fetch with exit 128 and Schannel `SEC_E_NO_CREDENTIALS`. Independent controls and limitations appear in the [technical report](../experiments/stage6e2/README.md). Stage 6E.1 lacked the diagnostic needed to establish the same root cause conclusively.
- The [reconstruction transport](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/a808e589d9c79c41c42d0e4b945280b37e98c950) uses the verified Git for Windows CA bundle and process-specific OpenSSL selection. It reports fixed diagnostic fields and retains the original graph validator and source fingerprints. Three independent restricted fixture executions returned the same complete three-commit graph, with successful cleanup.
- All 174 tests passed in both ordinary and restricted Windows processes. Dependency checks, the six-case synthetic demonstration, aggregate arithmetic and source fingerprints passed. The [reviewer guide](reproducibility.md) separates offline checks, the optional fixture and conditional study validation.
- The [proposed supplementary campaign](reconstruction_recovery_plan.md) would charge four earlier study REST requests and one Git case alongside at most 852 additional requests and six Git cases. This requires separate approval. The [publication decision list](https://github.com/HazemDaw/itmo-nir-developer-profiles/blob/5b1b9b5daa4b7d9e1ce3977ed22dfef0964d4293/docs/public_release_checklist.md#stage-6e2-decision-list) distinguishes release blockers from assessment issues and optional improvements.

Stop at Stage 6E.2. The single earlier authorization remains spent.

## 2026-12-23 · Stage 6E.3 · Recovery authorization before study access

I explicitly approved the [supplementary plan](reconstruction_recovery_plan.md) at [a74c5b7](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/a74c5b7c3809d90cb59d0effb872acf5a885f21c) and separately authorized one controlled technical reconstruction. Verified the [PR #26 merge](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/26) at `5b1b9b5daa4b7d9e1ce3977ed22dfef0964d4293`. The merged tree matches the reviewed revision. The Git transport and orchestration are unchanged from `a808e58`. The project team operates the isolated worker with Codex assistance. This provides no external reviewer attestation or supervisor approval.

| Validation resource | Prior charge | Additional authorization | Cumulative limit |
| --- | ---: | ---: | ---: |
| Campaigns | 1 | 1 | 2 |
| Study REST requests | 4 | 852 | 856 |
| Pinned Git cases including failed fetches | 1 | 6 | 7 |
| Automatic retries | 0 | 0 | 0 |

The original empirical results, prior failure and technical fixture outcomes were already known. The eight prior incident checksums passed before preparation. Preserve the earlier reservation. Use only a distinct private Stage 6E.3 clone on the Windows workstation, with ignored `data/reconstruction-v1/` inside it and checkout identities recorded privately. No additional study access is allowed unless the isolation, software, fixture, authentication and quota checks all pass. Stop on failure. The original acquisition ledgers, scientific protocols and conclusions remain unchanged.

## 2026-12-23 · Stage 6E.3 · Controlled validation outcome

- [Approval](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/beb3762b24566c405f892c801f0adf9814781e7a) preceded study access. A fresh restricted Windows checkout at the unchanged PR #26 merge passed archive-denial probes, fingerprint and dependency checks, 174 offline tests, the synthetic demonstration, three independent Git fixture checks and the authenticated quota check. I supplied a dedicated public-read credential. The observed expiry was about 28 hours away. No token was supplied to Git.
- The [reconstruction](../experiments/stage6e3/README.md) verified all six pinned graphs, twelve windows, the joint retained signature, primary results, sensitivities and S1 comparison. The recovery charged 48 study REST requests and six Git cases. Cumulative usage is two campaigns, 52 study requests and seven Git cases with zero retries. The failed reservation remains intact.
- A credential-free worker with network operations blocked matched the frozen evidence offline. The canonical raw E1 digest matched. An extra public byte assertion after the reviewed replay failed on the 6B.4 serialization. The observer stopped with exit 1 and did not check the other four regenerated files for byte identity. No retry or altered reference. A separate inventory recheck confirmed all ten new and eight prior private files unchanged.
- Added the [aggregate record](../experiments/stage6e3/validation.json), an offline consistency check and six regression tests. The reporting checkout passed 180 tests, dependency checks, the fingerprint and arithmetic checks, the demonstration and the recovery record verifier.
- Technical validation is complete within the documented limits. The [controlled committee replay](reproducibility.md#committee-replay) was proposed for external verification. No external reviewer attestation, publication clearance or new live authorization exists.

## 2026-12-23 · Stage 6F · Scientific figures and tables

I authorized publication materials from tracked aggregates only. Confirmed [PR #27](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/27) merged into main at `62436c16e3762c597e2212d85da476f18875dc61` and created `research/scientific-visualizations` from that commit. No study endpoint, private input, new fit or model selection was required. The earlier failed reconstruction and later numerical match with its serialization limitation remain as recorded.

- Created [eight figures and seven tables](figures_and_tables.md), with two additional transition panels and two parts to the sensitivity table. The filtered and filtered-on-common panels share the same reported objects in all six repositories. The original assignments on common returners remain separate. Preserved all missing estimates.
- Validated the reference fingerprint and paired arithmetic across six cases and twelve windows. The audit covered 47 temporal ARIs, 43 contrasts and 90 initialization ARIs, with 25, 29 and 30 unavailable entries respectively. These counts include repeated samples.
- Rendered and inspected each vector PDF and the combined review sheet. Separated coincident symbols, cleared grid lines behind values and checked cell contrast. Compiled all seven LaTeX tables in a 10-point article with Tectonic and inspected the five-page proof. An initial bundle retrieval issue cleared on a verified connection. The revised tables compiled from the local cache with no overfull boxes. Fontconfig reported a missing default configuration, with fonts present in the rendered output.
- Dependency checks passed in both environments. All 192 local tests passed, including 12 publication checks. The aggregate verifiers and existing synthetic demonstration passed. A separate offline regeneration check matched all 56 generated files byte for byte on this workstation. The analytical environment and its pins were unchanged.
- AI assistance included chart and table programming, visual review, tests and caption drafting. The author retains scientific responsibility. Figure placement and accessibility remained to be reviewed in the manuscript template. No paper, slide deck, visibility change or additional empirical work was undertaken.

## 2026-12-25 · Contributor documentation

Replaced session-specific setup instructions with contributor guidance, summarized the superseded local setup notes and linked the existing assistance disclosure. Checked the official title, protocol links and disclosure heading against the source documents. No scientific code, protocol, data or results changed. Review the documentation diff before merging.

### README navigation and offline review

Reorganized the entry page around the research question, limitations, results and a synthetic quick start. Retained the original results table, linked procedures and disclosure. Checked the navigation anchors and existing link targets. No new acquisition or empirical analysis.

## 2026-12-25 · Research documentation scope

Removed grading targets and submission planning from the overview. Retained the methodological discussion, data-access limits and verification status. No changes to protocols, measured results or code.

### Editorial review of historical records

Recast obsolete session instructions as dated scope and outcome notes in this log and the Stage 6B.3a and 6B.3b reports. Authorization limits and protocol stop conditions remain unchanged.

### Documentation maintenance

Removed two obsolete setup notices and moved the contributor guide to the standard root location. Updated links to the guide. Research protocols, results, disclosure and access controls are unchanged.

## 2026-12-25 · Reviewer workflow

Documented the Git checkout requirement and the expected synthetic demonstration output. Added dependency, reconstruction, demonstration and ledger checks to the Python workflow. The checks use synthetic inputs and tracked aggregates. They do not replay private empirical records or establish independent external verification.

### Editorial consistency

Clarified who made research decisions and which points awaited supervisor review. The frozen protocols, software, data and empirical results are unchanged.

### Documentation layout

Moved the development guide into `docs/`, documented the checks run by CI and updated relative links. No changes to the research procedures or software.

## 2026-12-26 · Publication review

After [PR #34](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/34), updated the repository description and nine topics and verified private visibility. A clean clone passed all 192 tests, both dependency checks, the offline synthetic examples and aggregate checks. The 56 figure and table exports matched byte for byte. Checked the README against the published results and verified all local documentation links.

Codex assisted with the audit, metadata update and [reviewer guidance](reproducibility.md#reviewer-quick-start). The [release review](public_release_checklist.md#release-decisions) records the historical disclosure and rights decisions still required. No empirical replay, new study access, license grant or visibility change occurred.
