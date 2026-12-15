# ITMO НИР: Developer Behavior & Expertise

**Official assigned topic (unchanged):** «Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

**Project type:** Industrial Project. **Semester artifact deadline:** 11 January 2027, 23:59 (university announcement). **Individual Assignment:** seven stages, 36 days, approved by Sergey according to the student's 20 November 2026 confirmation.

## Status (15 December 2026)

Sergey confirmed that analysing GitHub activity is an acceptable starting point. The official classification is **Industrial Project**. A possible change to Research Project is under discussion with university administration. The [decision register](docs/RESEARCH_CONTEXT.md) records the current scope.

The [six-paper literature review](docs/literature_review.md), [proposed comparison](docs/research_questions.md) and [sampling protocol](docs/data_sampling_protocol.md) are on main. Stage 3 checked the collector on a technical fixture. Stage 4A implemented the volume comparator. Stage 4B compares that baseline with frozen K-Means on synthetic examples. Study-window collection and empirical analysis await a scope decision. See the [approved stage plan](docs/research_plan.md) and [research log](docs/research_log.md).

## Industrial research goal (working proposal)

Investigate whether **observable** open-source GitHub contribution patterns can be summarized as interpretable developer activity profiles, and identify the limits of using those patterns to discuss expertise. The intended industrial user and precise industry problem **must be confirmed with Sergey**. This work does not equate commit count with competence and does not claim subjective characteristics can be recovered from public activity.

## Codex onboarding

Read the [project context](docs/RESEARCH_CONTEXT.md) and the latest entry in the [research log](docs/research_log.md) when continuing work in this repository.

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

## Decision before study collection

The student still needs to record the choice of repositories, the two 56-day windows, timestamp and coverage rules, the volume baseline, the two-cluster method and the ARI sparse-sample rules. Consult Sergey about the industrial user, use case, reviewer and whether the literature-based discussion adequately covers expertise and subjective characteristics. The [evaluation contract](docs/research_questions.md) records the proposals for review.

## Student deliverables

Industrial project evaluation requires a technical artifact, project description / technical report or article, presentation, and an industry representative's review. Industrial value and quantitative comparison with relevant existing methods/processes are important for a high assessment. See [requirements](docs/industrial_requirements.md) and [methodology notes](docs/methodology.md).

## Repository workflow

- Make **authentic, incremental changes**. Explain what each commit implements or documents. Do not create commits merely to simulate activity or backdate them.
- Codex works on a branch, runs tests, and opens reviewable PRs. Ask the student to approve important scientific decisions and the official submission materials.
- Do not modify the official topic without the supervisor's approval. Record genuine limitations and blockers.
- The main defense focus is a small **reproducible and interpretable result**, not an overbuilt web application.

## Sources

- [ITMO research-project requirements](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit)
- [GitHub REST: list commits](https://docs.github.com/en/rest/commits/commits#list-commits)
