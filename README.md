# ITMO НИР: Developer Behavior & Expertise

**Official assigned topic (unchanged):** «Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

**Research Project** · Submission due **11 January 2027 at 23:59**. The student confirmed three required artifacts, the **Research Paper Draft**, **Presentation** and **GitHub Repository**. The [seven-stage Individual Assignment](docs/research_plan.md) approved by Sergey remains unchanged.

## Study status · 21 December 2026

The student approved [empirical study design v1.0](docs/empirical_study_design.md) before study data access. This is the authoritative protocol for two independent retrospective cases. The earlier Industrial Project classification and [industrial checklist](docs/industrial_requirements.md) are historical.

Among linked GitHub accounts with recorded commits in two selected public Python repositories, how stable are activity profiles based on the number of recorded dates and commits per recorded date across two consecutive eight-week windows, compared with grouping accounts by commit count alone?

The original cases are `pallets/flask` and `pytest-dev/pytest`. Each uses two consecutive 56-day UTC windows. The comparison fits both methods on all eligible W1 accounts and applies their frozen rules in W2. The [research questions](docs/research_questions.md) explain what observable activity can establish. The [literature review](docs/literature_review.md) informs the theoretical treatment of expertise and subjective characteristics.

**[Primary results and reproducibility report](experiments/stage5c/README.md).** The frozen two-cluster method showed higher temporal agreement than the volume split among ten returning pytest accounts. The adjusted Rand indices were 0.2941 and −0.1329 respectively, a difference of +0.4270. Both methods met the feasibility rules. Flask had only one eligible W1 account and yielded no usable fit or temporal score.

Independent checks of both pinned Git histories confirmed the [four study windows](experiments/stage5b_v1.json), including the single Flask W1 commit. The same-seed offline runs reproduced both reports byte for byte. Only one case supported comparison, at the exact minimum sample size. These results concern observable activity among returners and cannot establish expertise, productivity or a general advantage for either method.

**[Stage 6A sensitivity results](experiments/stage6a/README.md).** All ten alternative initializations reproduced the seed-42 groups on the 32 pytest W1 accounts (ARI 1 each). Excluding multi-parent commits reduced pytest returners from ten to nine. Both the filtered and common-returner comparisons fell below the minimum of ten, so robustness of the temporal difference remains unresolved. Flask remained inconclusive.

The student reports that Sergey responded positively and requested quantitative results for review and the presentation. Confirmation of every methodological detail and of the sufficiency of the theoretical discussion remains open.

### Stage 6B.2 · Approved replication design and offline infrastructure

The student approved [Extended Empirical Study Protocol E1.0](docs/extended_empirical_study_design.md) at [revision 95b0fe3](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/95b0fe3c269d107026da29501b7c6141444381df). Limited temporal coverage motivated four additional cases, Django, pandas, NumPy and scikit-learn. The plan retains the original windows, W1 fits, paired thresholds and sensitivities. Each new window has a cap of 100 pages of 100 records. The [six-case reporting plan](docs/extended_empirical_study_design.md#six-case-reporting-plan) keeps the original results separate and counts directions and ties only among eligible replications.

The [Stage 6B.2 offline procedure](experiments/replication/README.md) exercises the acquisition, coverage, integrity and replication checks with synthetic inputs.

### Stage 6B.3b · Replication coverage verified

The [first attempt](experiments/stage6b3/README.md) stopped after four TLS failures. Following [diagnostics](experiments/stage6b3a/README.md), the student approved [E1.0-R1](docs/replication_recovery_r1.md) and authorized one controlled campaign. The [collection and coverage report](experiments/stage6b3b/README.md) verifies all eight windows against independently fetched pinned Git histories. Returning accounts numbered 17 for Django, 13 for pandas, 21 for NumPy and 19 for scikit-learn. All four met the sample minimum.

### Stage 6B.4 · Offline replication results

The [six-case report](experiments/stage6b4/README.md#six-repository-comparison) keeps the original study separate. Of four replications, three supported both temporal scores. Volume agreement was higher for Django and scikit-learn. K-Means was slightly higher for NumPy, where the direction reversed on common returners. The pandas W1 K-Means group of one failed the minimum of two. No exact ties occurred. The results show mixed directions across projects.

[Numerical tables](experiments/stage6b4/tables.md) · [Aggregate JSON](experiments/stage6b4/results.json) · [Offline reproduction and checks](experiments/stage6b4/reproduction.md)

## Codex onboarding

Read the [project context](docs/RESEARCH_CONTEXT.md), [frozen protocol](docs/empirical_study_design.md) and the latest entry in the [research log](docs/research_log.md) when continuing work in this repository.

## Current code

- A bounded GitHub REST collector for one public repository, pinned branch-tip SHA and half-open UTC committer-date window.
- Per-account features for a complete window: commit count (C), distinct UTC committer dates (D), commits per recorded date (C/D) and multi-parent commit count (M).
- An offline unit test suite and GitHub Actions workflow.
- A per-repository comparison of two W1 fits with guarded temporal adjusted Rand indices (ARI).

### Requirements

Use Python 3.11 (CI) or 3.12 in a fresh virtual environment. From the repository root, install the [pinned dependencies](pyproject.toml) once. All tests and both Stage 4 replays then run offline without a GitHub token. The collector, features and standalone volume command still use only the standard library.

```text
python -m pip install -e .
python -m unittest discover -s tests -v
```

### Replay the Stage 3 collector preflight

Run these commands at the repository root. This three-commit public example is the technical fixture from [PR #1](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/1). Network access is required only for `collect`. Anonymous access works within GitHub's rate limit. Authentication via the environment variable `GITHUB_TOKEN` is optional.

```text
python -m nir_devprofiles collect --repo octocat/Spoon-Knife --sha d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9 --since 2014-02-12T23:18:55Z --until 2014-02-12T23:20:44Z --per-page 1 --max-pages 4 --out data/preflight/left.jsonl
python -m nir_devprofiles features --input data/preflight/left.jsonl --out data/preflight/left.csv
```

**Inputs and migration.** Supply the full tip SHA from the repository's dated freeze record for both windows and every retry. The collector checks the format and uses the supplied SHA on every page. The [default-branch tip procedure](docs/data_sampling_protocol.md#record-the-default-branch-tip) establishes where that SHA came from. Version 1 files lack the numeric identity, committer timestamp and coverage evidence required by version 2. Recollect an authorized window from its pinned history to migrate. Use a fresh output basename for each run. CLI input and output files belong under the checkout's Git-ignored `data/`.

**Snapshot and manifest.** The JSONL retains repository and linked author IDs, commit SHA, both UTC dates, account type and parent count. An unavailable author date is null. The sidecar `.manifest.json` records repository identity and observed default branch, endpoints, API version, pinned query and padded bounds, exact analysis bounds, retrieval time, page budget and consumption, collector revision when available, snapshot SHA-256 and coverage status. The default branch name is descriptive. The caller supplies the provenance of the selected tip. Account attribution can change on GitHub after a snapshot, so use the saved checksum for replay.

**Coverage.** Count each received row once. Deduplicate by repository ID and SHA before checking the committer date, window, linked author ID and bot rule (type `Bot` or login ending in `[bot]`). Report missing SHA, duplicate, invalid date, out of window, unlinked author, bot, malformed record and retained counts. Unknown retained account types and missing author dates are additional diagnostics within the retained count. A full page at the cap yields `possibly_truncated`. A failed request or malformed response yields `failed`. Both preserve the audit and cause a nonzero CLI exit. Features require a complete manifest, matching snapshot checksum and reconciled counts.

**Feature replay.** Run `features` again with a fresh CSV path to compare the SHA-256 in its `.audit.json`. Process one window at a time. For in-memory feature rows, `nir_devprofiles.features.pair_windows(first, second)` aligns returning accounts by `(repo_id, author_id)`. One-window accounts remain in their original tables for coverage reporting. Recorded dates describe visible commits. Numeric account IDs and commit SHAs can still identify contributors. Keep all account-level files local.

### Windows certificate trust for Python

On 30 November a fixture replay returned failed coverage with `SSLCertVerificationError`. A fresh invocation succeeded using the CA bundle supplied by the installed Git for Windows. To reproduce that invocation, open a fresh PowerShell session at the checkout root:

```powershell
$bundle = 'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt'
if (-not (Test-Path -LiteralPath $bundle -PathType Leaf)) { throw 'Git CA bundle missing at this path' }
$env:SSL_CERT_FILE = $bundle
python -m nir_devprofiles collect --repo octocat/Spoon-Knife --sha d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9 --since 2014-02-12T23:18:55Z --until 2014-02-12T23:20:44Z --per-page 1 --max-pages 4 --out data/preflight/left-ca-replay.jsonl
```

Use an unused output name on each replay to preserve the earlier audit. Python continues to verify the certificate chain and hostname. Closing this session discards the environment setting. The successful replay's manifest reported complete coverage, and its JSONL matched the earlier fixture snapshot byte for byte.

### Replay the synthetic Stage 4A volume comparison

Run from the checkout root. The first command creates two synthetic v2 snapshots under ignored `data/` without network access. Run it once per checkout. Reuse the snapshots with fresh output names for subsequent runs.

```text
python -m experiments.stage4a_synthetic
python -m nir_devprofiles features --input data/stage4a-synthetic/w1.jsonl --out data/stage4a-synthetic/w1.csv
python -m nir_devprofiles volume-baseline --w1 data/stage4a-synthetic/w1.jsonl --w2 data/stage4a-synthetic/w2.jsonl --out data/stage4a-synthetic/volume-report.json
```

The CSV exposes the four measures per account, including `commits_per_observed_date`. The comparison rebuilds its tables from the checksummed snapshots and their complete v2 manifests. Run it once per repository with adjacent, equal-duration windows from the same pinned tip. It verifies record dates, account and repository keys, unique commits and reconciled counts. The page count must also show a final short or empty page within the cap. The two seven-day fixture windows are deliberately short for replay.

All W1 accounts contribute to the cutoff. Of the observed counts below the W1 maximum, choose the cutoff that brings the two group sizes closest. On a tie, choose the smaller cutoff. Assign each account in either window by comparing C with that frozen value. The report gives the number at the cutoff, sizes and medians for both groups, one-commit versus repeat-commit counts, and the number of returning and single-window accounts. Medians of C/D are taken over individual account ratios. Empty groups have null medians. An empty or uniform W1 yields an unavailable comparator and preserves the descriptive counts.

In this fixture the frozen cutoff is 2. Two of five W1 accounts and one of five W2 accounts fall at or below it. Two accounts return. Generated account-level files stay under ignored `data/`. The checked-in output contains only aggregates and repository/window provenance and is labeled synthetic. [Synthetic report](experiments/stage4a_synthetic_report.json) · [Fixture generator](experiments/stage4a_synthetic.py)

### Replay synthetic Stage 4B stability

Run the generator once. Reuse its snapshots with a fresh output filename for each replay.

```text
python -m experiments.stage4b_synthetic
python -m nir_devprofiles stability --w1 data/stage4b-synthetic/w1.jsonl --w2 data/stage4b-synthetic/w2.jsonl --out data/stage4b-synthetic/stability.json
```

The [synthetic example](experiments/stage4b_synthetic_report.json) has 12 W1 accounts and 11 W2 accounts. Ten return. Equal commit counts can occupy different numbers of dates. All 12 W1 accounts determine both fits, including the two absent from W2. The command applies the same cutoff, log transformation, W1 scaling and centroids to W2. Only the transition tables and ARIs use paired accounts.

The report keeps group sizes and medians even when a fitted method cannot be scored. Each ARI requires at least ten paired accounts with at least two in each group in each window. If either method is inconclusive, the difference is omitted. Invalid input pairs stop the command with a reason and no report. See the [table conventions and interpretation](docs/methodology.md#stage-4b-synthetic-stability-check). ARI describes agreement between partitions of returning accounts. It cannot establish expertise, subjective traits, work quality or industrial value.

## Reproduce the Stage 5B coverage report

Use the [offline procedure](experiments/README.md#private-archive-and-offline-replay) with the private archive under ignored `data/stage5b-v1/`. A fresh clone can run the synthetic tests. Reproducing the original account tables or the [Stage 5C primary analysis](experiments/stage5c/README.md#implementation-limits-and-reproducibility) requires the local archive. See the [decision register](docs/RESEARCH_CONTEXT.md) and [sampling instructions](docs/data_sampling_protocol.md).

Follow the [Stage 6A offline replay](experiments/stage6a/README.md#offline-reproduction) for the [prespecified secondary analyses](docs/empirical_study_design.md#prespecified-secondary-analyses). The [aggregate JSON](experiments/stage6a/results.json) includes the primary comparison, seed checks, merge exclusion and common returners. The original snapshots stay private.

## Repository workflow

- Make **authentic, incremental changes**. Explain what each commit implements or documents. Do not create commits merely to simulate activity or backdate them.
- Codex works on a branch, runs tests, and opens reviewable PRs. Ask the student to approve important scientific decisions and the official submission materials.
- Do not modify the official topic without the supervisor's approval. Record genuine limitations and blockers.
- Keep analyses reproducible and explain the assumptions and limitations in the Research Paper Draft and Presentation.

## Sources

- [Current academic requirements and decision history](docs/RESEARCH_CONTEXT.md)
- [GitHub REST: list commits](https://docs.github.com/en/rest/commits/commits#list-commits)
