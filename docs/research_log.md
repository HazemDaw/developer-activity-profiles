# Research log

## 2026-11-20 · Initial repository scaffold (prepared by ChatGPT; awaiting first GitHub commit)

- **Question:** What minimal, inspectable foundation can begin the approved Industrial НИР without pretending the empirical study has started?
- **Change:** Built stdlib-only bounded GitHub commit metadata collector, descriptive contributor feature extraction, offline tests, CI config, and methodology/requirement notes.
- **Data:** None collected. A sample repository in README is a command example only.
- **Results:** Unit tests may verify code behavior. No benchmark or empirical research results.
- **Decision:** Preserve official topic. Count only visible activity; do not claim professional expertise from GitHub counts.
- **Next:** Student/Codex creates a remote GitHub repository and makes its first authentic commit; agree on sample, industrial use case, reviewer and evaluation contract before scaling experiments.
- **Limitations:** A GitHub account may not correspond to one person; public commit counts are affected by selection, APIs and attribution.

## 2026-11-22 · Local setup verification

- Inspected the supplied collector, feature extractor, tests, ignore rules and CI workflow.
- Ran `python -m unittest discover -s tests -v` on Python 3.11.5. All seven offline tests passed. Both CLI subcommands appeared in `python -m nir_devprofiles --help`.
- The tests used fixtures. No research data were collected or models evaluated.
- Next research decision: confirm the industrial use case and potential reviewer with Sergey before selecting the sample and baseline.

## 2026-11-29 · Stage 2 literature review and proposed study

- Verified six publications on repository coverage, contribution patterns, project roles and expertise. The [review](literature_review.md) links the sources and identifies one methodological implication per paper.
- Documented a [proposed question and comparison](research_questions.md) and a [bounded sampling protocol](data_sampling_protocol.md) on branch `codex/stage-2-literature-scope`. The comparison would test whether two date-based profiles persist across adjacent periods among returning accounts.
- Inspected the existing collector and extractor. The current implementation uses author dates and logins. The proposal needs a pinned history, validated committer-date filtering and stable account IDs before collection.
- Ran `python -m unittest discover -s tests -v`. All seven offline tests passed. Checked relative Markdown links, six distinct DOI references and two adjacent 56-day windows. These checks cover the scaffold and documents. No research data were collected or models fitted.
- Next decision belongs to the student and Sergey. Review the design, confirm the industrial use case and reviewer, and agree on how to address expertise and subjective characteristics. The next technical increment is the Stage 3 collector preflight.

## 2026-11-29 · Methodological revisions on PR #1

- Addressed the [methodological review](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/1#issuecomment-7253317757) on the existing branch. The proposal keeps one versus repeat commits as a descriptive reference and fits a tie-preserving volume cutoff on all eligible W1 accounts per repository. The evaluation specifies paired group sizes, feature medians, ARI reporting thresholds and an inconclusive outcome.
- Checked the proposed cutoff and reporting rules on synthetic examples with ties, constant counts, frozen W2 assignment and sparse groups. Clarified which date information the two features retain and marked the old setup status as historical.
- Ran the [clock preflight](data_sampling_protocol.md) on a three-commit public example outside both study repositories. The offline fixture and three paginated REST queries agreed on the exact SHA sets. Python's HTTPS client failed certificate verification on this workstation, so the successful live check used Windows curl with certificate verification enabled and Python to evaluate UTC boundaries. Verify the Python collector's HTTPS path during Stage 3.
- Ran `python -m unittest discover -s tests -v`. All seven offline tests passed. This revision changes documentation only. No study-window data or model fits were used.
- Next technical step is to implement and replay these checks through the collector after scope confirmation. The industrial user, use case and reviewer, and the proposed literature-based treatment of expertise and subjective characteristics, await confirmation with Sergey.

## 2026-11-30 · Stage 3 collector preflight, Issue #2

- Implemented the pinned, numeric-ID collector against the [Stage 2 protocol at its reviewed revision](https://github.com/HazemDaw/itmo-nir-developer-profiles/blob/031e5175f343645442be84b37e528424b1610667/docs/data_sampling_protocol.md). This increment branches from main and covers the [technical issue](https://github.com/HazemDaw/itmo-nir-developer-profiles/issues/2). The study design remains a proposal.
- Ran `python -m unittest discover -s tests -v`. All 22 offline tests passed on Python 3.11.5. The fixtures exercised pinned paging, offsets, clock disagreement, tied timestamps, identity changes, exclusions, audit reconciliation, failed or capped requests, and checksummed feature replay.
- Used the Python CLI and the pinned three-commit Spoon-Knife fixture in the [README](../README.md). With page size 1 and cap 4, the three windows in the protocol matched their expected SHA sets exactly. For the 4 February author-date check the collector read one empty page. For the left window it read four pages, received three rows, excluded the upper-bound commit and retained two. For the right window it read two pages and retained the boundary commit. Page totals include the terminating empty page. Verified the SHA-256 and reconciled counts for each snapshot. The HTTPS requests succeeded on this workstation.
- Ran `features` twice on the frozen left window with separate outputs. The CSVs were byte-identical. The runs produced only ignored local preflight files. These checks provide technical evidence about the fixture. Study-window collection and model evaluation have not begun.
- Next decision before a study run is student approval of the cases, windows, baseline and sparse-sample rules, with Sergey consulted on industrial use, reviewer and the treatment of expertise and subjective characteristics.

## 2026-12-01 · Integration of reviewed Stage 2 and the Stage 3 collector

- Integrated main's Stage 2 merge `b50979e` into the existing Stage 3 branch at `bdd3750` in response to the [PR #3 integration review](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/3#issuecomment-7313673769). Git combined the overlapping files cleanly. Updated the status, methodology and sampling instructions to distinguish the completed fixture preflight from the proposed empirical study.
- Observed the public Spoon-Knife remote's symbolic HEAD and SHA in a single ref query. The advertised branch and SHA agreed with the saved fixture manifest. The protocol now explains how to save one freeze record and compare both window manifests against it. This check read refs only.
- Documented the Git for Windows CA bundle used in the successful 30 November retry. Verified locally that Python resolves that bundle with certificate and hostname verification enabled.
- Ran `python -m unittest discover -s tests -v` on the integrated tree. All 22 offline tests passed. Checked Markdown links and anchors, conflict markers and whitespace. Compared the official topic, assignment, literature review, research question and proposed windows with main, and the collector, tests and workflow with the original Stage 3 commit.
- Next decision is review of PR #3. Study collection still requires the student's scope decision and consultation with Sergey as set out in the sampling protocol.

## 2026-12-02 · Stage 4A synthetic feature and baseline validation

- Implemented [Issue #4](https://github.com/HazemDaw/itmo-nir-developer-profiles/issues/4) on a topic branch from merged main. The feature table adds C/D to C, D and M. The comparison checks complete v2 snapshots, matching repository ID and pinned SHA, query and analysis bounds, uniqueness and count invariants.
- Ran the [offline replay](../README.md#replay-the-synthetic-stage-4a-volume-comparison) on two invented account histories. In W1 the counts 1, 2, 3, 4 and 5 gave equally balanced splits at 2 and 3. The smaller cutoff, 2, produced group sizes of 2 and 3. W2 used the same cutoff and produced sizes of 1 and 4. Two accounts returned and three appeared only in each respective window. Account matches used numeric IDs despite changed fixture logins.
- Two CLI runs on the same fixtures produced byte-identical [aggregate JSON](../experiments/stage4a_synthetic_report.json), SHA-256 `c9a702523431f0e56f2c0cd29c9acddace9ac13605a3bf0e50f85c4181b9a7f6`. Ran `python -m unittest discover -s tests -v`. All 33 offline tests passed, including shifted W2 counts, imbalanced and uniform W1 counts, invalid rows, provenance mismatches and empty groups.
- The reported values are fixture expectations and replay results. Before empirical collection the student must record the proposed repositories and windows, timestamp/coverage rules, baseline and inconclusive-evaluation thresholds, and consult Sergey about the industrial user, use case, reviewer and treatment of expertise and subjective characteristics.

## 2026-12-12 · Stage 4A verification and scope update

- Continued the existing Stage 4A implementation at `6e546ba` on a separate review branch. Added checks for contradictory pagination and coverage records, retained bot rows and input ordering. Verified the proposed cutoff against an exhaustive search over 791 small synthetic count distributions, including uniform samples.
- Fixed a Windows CLI error when printing a Cyrillic output path to a restricted console after saving the report. Added a regression test with an ASCII output stream and reran the CLI successfully.
- Ran `python -m unittest discover -s tests -v` with Python 3.12.14. All 37 offline tests passed. Replayed the [synthetic example](../README.md#replay-the-synthetic-stage-4a-volume-comparison), checked the four measures in both five-row feature tables and verified that two JSON outputs matched the checked-in synthetic report byte for byte. The SHA-256 matched the 2 December entry.
- The student reported Sergey's acceptance of GitHub analysis as a starting point. Industrial Project remains the official classification while a possible change to Research Project is under discussion. The [decision register](RESEARCH_CONTEXT.md) records the outstanding decisions before any study collection. Only synthetic data were used for this increment.

## 2026-12-15 · Stage 4B synthetic temporal stability

- Implemented the primary comparison from [Issue #6](https://github.com/HazemDaw/itmo-nir-developer-profiles/issues/6) on `codex/stage-4b-frozen-kmeans` from merged main `6680861`. Reused the complete v2 input checks and Stage 4A volume split. Both fits use all W1 accounts before matching. The [methodology](methodology.md#stage-4b-synthetic-stability-check) records the group order, distance tie rule, thresholds and interpretation.
- On Windows with Python 3.12.14, installed the project in an isolated environment with `python -m pip install -e . --disable-pip-version-check --retries 1`. Verified scikit-learn 1.7.2, NumPy 2.3.5, SciPy 1.16.3, joblib 1.5.2 and threadpoolctl 3.6.0. The Python 3.11 CI workflow installs the same pins. `python -m pip check` and `python -m compileall -q nir_devprofiles experiments tests` passed.
- Ran `python -m unittest discover -s tests -v`. All 56 offline tests passed, including 19 new checks covering W1 isolation, constant columns, label order, sparse and collapsed partitions, reference ARIs, invalid inputs and deterministic output. Windows joblib reported a fallback to logical CPU count when it could not detect physical cores. The K-Means fit limits native thread pools to one.
- Ran `python -m experiments.stage4b_synthetic` and the [stability command](../README.md#replay-synthetic-stage-4b-stability) with output names `stability.json` and `replay.json`. Both files matched the [synthetic aggregate](../experiments/stage4b_synthetic_report.json) byte for byte, SHA-256 `135553d323062e185366865c7ee16c49c19c086c3a55940e655a606cff65f9f4`. The fixture had 10 returning accounts, two W1-only and one W2-only. The hand-counted W1 × W2 tables were `[[3, 2], [0, 5]]` for volume and `[[4, 1], [0, 5]]` for K-Means. Both passed the proposed gate and matched `sklearn.metrics.adjusted_rand_score` on the expected labels.
- These are software checks on invented records. No case data were collected and no empirical comparison was made. Next, record the [student's design decision](RESEARCH_CONTEXT.md) before sampling and confirm the industrial reviewer, practical use and expertise evidence with Sergey. Sensitivity checks remain separate.

## 2026-12-15 · Stage 5A design freeze before study access

- Verified [PR #7](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/7) merged into main at `ccda5e563e03b86254c3ff5159e04b549e1ec351`. Created `codex/stage-5a-study-design-freeze` from that commit. The local project snapshot lacked Git metadata, so branch operations used GitHub. Compared the project files with the merged tree and kept unrelated local material out of the change.
- Recorded the student's confirmation of the official **Research Project** classification. The Research Paper Draft, Presentation and GitHub Repository are due 11 January 2027 at 23:59. Marked earlier industrial requirements as historical. Verified the verbatim topic and the seven registered stage names and allocations (36 days) against main.
- Recorded the student's 2026-12-15 approval of [protocol v1.0](empirical_study_design.md) following methodological review with ChatGPT. Checked the two adjacent 56-day intervals and reviewed the collector, account measures, W1 fits, paired ARI gates and synthetic tests against the protocol. Documented that the study requires explicit page settings, exact dates and independent tip provenance checks. No change to scientific code was needed.
- Ran `python -m unittest discover -s tests -v` on Windows with Python 3.12.14. All 56 offline tests passed. Generated fresh Stage 4A and 4B synthetic pairs with the fixture writers in temporary directories under ignored `data/`. Ran `python -m nir_devprofiles volume-baseline` and `python -m nir_devprofiles stability` twice each on the respective pairs with fresh outputs. Both replays of each method matched its checked-in aggregate byte for byte. SHA-256 values matched the 2 December Stage 4A and 15 December Stage 4B entries above.
- Checked relative documentation links and anchors. Verified the linked GitHub records and availability of the archived template links. All six literature DOI links returned redirects. This was a link check only.
- **Data access.** No case snapshots, study-window counts or contributor distributions were collected or inspected. No empirical fitting, sensitivity implementation or study analysis took place. The next steps are to record Sergey's response on the narrowed scope and theoretical discussion, then establish per-case tip records in a separate authorized collection task under the [sampling procedure](data_sampling_protocol.md).

## 2026-12-18 · Stage 5B real collection and validation

- Verified [PR #10](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/10) merged at `6d8a89f836932fc49ebdddcdb4a26ed764a0c08d`. Created `codex/stage-5b-real-data-collection` from that commit. The student authorized real collection and descriptive validation under [protocol v1.0](empirical_study_design.md). No amendment was made.
- The student reported the following feedback in the Stage 5B request. “Sergey responded positively to the methodology explanation and requested quantitative results for review and inclusion in the presentation.” This is the student's account. No verbatim message from Sergey was supplied. Confirmation of every methodological detail and the sufficiency of the theoretical treatment remains open.
- **Access on 18 December, UTC.** Repository metadata confirmed the two canonical public, non-fork Python projects. Before either study query, saved both lines from each `git ls-remote --symref` observation. Flask (ID 596892) advertised `main` at `49943b5a94413a530761350f04e896f76e8d620e` at 17:48:11 UTC. Pytest (ID 37489525) advertised `main` at `8b0f186316f578f82ccc844a5202e94817b1a5ae` at 17:48:13 UTC.
- Ran the [four recorded v2 CLI commands](../experiments/README.md#collection-record) from 17:48:41 to 17:49:00 UTC using the recorded per-case pins, frozen intervals and explicit `--per-page 100 --max-pages 10`. All attempts completed on the first try, with 1, 1, 2 and 3 pages respectively. The workspace lacked Git metadata, so the original manifests have null collector revisions. The source matched the merged Git tree after excluding a pre-existing local-only log note. Private command records preserve the verified revision and source file digests.
- The [aggregate release](../experiments/stage5b_v1.json) records every exclusion category. Flask retained 1 of 1 and 17 of 17 commits, with 1 and 3 accounts. Pytest retained 143 of 171 and 177 of 207 commits, with 32 and 30 accounts. Its W1 exclusions were 24 bots and 4 unlinked authors. W2 excluded 28 bots and 2 unlinked authors. All other exclusion counts were zero.
- Independently checked both pins, IDs, manifest schema, query padding and exact dates, pagination, reconciled counts, SHA-256, UTC timestamps, retained SHA uniqueness and zero overlap within each case. Ran `python -m experiments.stage5b_validate --root data/stage5b-v1 --out data/stage5b-v1/replay-01`. Both feature CSVs per window were byte-identical and matched their audits. Independently recomputed C, D, C/D and M from the retained rows and checked all eight CSVs. The published summary matches the local aggregate byte for byte, SHA-256 `5a681b1c75dec886d5980e90833c92ee12b7d869e794a3dff3daf10abc13c293`.
- Kept minimized JSONL, tip records, manifests, runs, account-level features and audits under ignored `data/stage5b-v1/`. Verified the private 31-file checksum inventory. This workspace is the only storage location created for those files. GitHub cannot restore them.
- Ran `python -m unittest discover -s tests -v` on Windows with Python 3.12.14. All 60 offline tests passed, including four new synthetic validation tests. The existing synthetic clustering tests used fixtures only. No empirical fitting, temporal ARI or sensitivity analysis was performed.
- Flask had one returner and cannot meet the minimum of ten. Pytest had exactly ten. Its paired group sizes remain unknown. Share these coverage counts for review. In a separate authorized step, use the saved inputs for the primary comparison, fit only on all eligible W1 rows per case and preserve inconclusive outcomes. Keep the two cases separate.

## 2026-12-18 · Stage 5C primary experiment

- Verified [PR #11](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/11) merged at `e855d61c4ef9a8ba222e4afa0bed30d983da3b96`. Created `codex/stage-5c-primary-experiment` from that commit. The student authorized the primary analysis of the four frozen snapshots. No new sample, protocol amendment or change to the collector, feature definitions or models was made.
- Checked the [private archive](../experiments/README.md#private-archive-and-offline-replay) before using it. All 31 SHA-256 inventory entries matched. Verified all four original manifests, `.run.json` revision records and source hashes for the six modules against `6d8a89f836932fc49ebdddcdb4a26ed764a0c08d`. Rechecked the feature tables against the minimized rows. The working snapshot had no local Git metadata. Project branch operations used GitHub, with the pre-existing local-only portfolio note excluded.
- **Coverage before fitting.** At 18:05 UTC, read all 5,566 Flask and 18,027 pytest commits reachable from their saved tips in temporary non-shallow bare clones. Used unbounded `git rev-list --timestamp --parents` and applied the exact half-open UTC filters locally. Both parent graphs were complete. The [coverage audit](../experiments/stage5c/coverage.json) confirms 1 and 17 Flask commits, with no exclusions. For pytest, original manifests held counts only for excluded SHAs. Replayed the same pinned two and three API pages in memory at 18:05–18:06 UTC for verification only. The 171 and 207 pre-exclusion SHA sets matched Git, as did the retained sets against the 143 and 177 archived commits. All retained timestamps and exclusion counts agreed. No verification rows entered the experiment.
- **Primary runs.** At 18:06 UTC, ran the unchanged `python -m nir_devprofiles stability` twice per case offline with separate outputs under ignored `data/stage5c-v1/`. The [report](../experiments/stage5c/README.md) records commands, versions and matching output hashes. Both fits used all eligible W1 rows before pairing. The two JSON files per case matched byte for byte.
- **Outcome.** Flask had one W1 account and one returner. Both fits were unavailable and both temporal comparisons inconclusive. The ten pytest returners passed the paired gates for both methods. Volume transitions were `[[2,0],[5,3]]` and K-Means transitions were `[[5,0],[2,3]]`. ARIs were −0.132931 and 0.294118 respectively, with an unrounded-score difference of +0.427048 to six decimals. Only one small case supported scoring.
- **Checks.** Ran `python -m experiments.stage5c_verify`. The independent audit matched assignments, W1 centers, medians, tables and exact pair-count ARIs (−44/331 and 5/17). Ran `python -m unittest discover -s tests -v` on Windows with Python 3.12.14. All 65 offline tests passed, including five new synthetic verifier tests. `python -m pip check` and `python -m compileall -q nir_devprofiles tests experiments` passed. Rechecked all 31 archive checksums after the runs.
- **Next step.** Review the aggregate findings with Sergey for the paper and presentation. Explain the sparse Flask result, the small paired margins and the limits of interpreting activity as evidence of expertise. Initialization and merge-exclusion sensitivity analyses remain separate, unexecuted tasks.

## Template for future entries

### YYYY-MM-DD · Short meaningful title
- Question/hypothesis:
- Changes and commit/PR:
- Dataset and sampling version:
- Commands, settings, tests:
- Outcomes (quantitative if real):
- Limitations and blockers:
- Next task:
