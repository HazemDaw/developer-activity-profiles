# ITMO НИР: Developer Behavior & Expertise

**Official assigned topic (unchanged):** «Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

**Project type:** Industrial Project. **Semester artifact deadline:** 11 January 2027, 23:59 (university announcement). **Individual Assignment:** seven stages, 36 days, approved by Sergey according to the student's 20 November 2026 confirmation.

## Status (1 December 2026)

The [six-paper literature review](docs/literature_review.md), [proposed comparison](docs/research_questions.md) and [sampling protocol](docs/data_sampling_protocol.md) are on main. The Stage 3 collector reproduced the expected commits in three technical fixture windows. Study-window collection and experiments await a scope decision. See the [approved stage plan](docs/research_plan.md) and [research log](docs/research_log.md).

## Industrial research goal (working proposal)

Investigate whether **observable** open-source GitHub contribution patterns can be summarized as interpretable developer activity profiles, and identify the limits of using those patterns to discuss expertise. The intended industrial user and precise industry problem **must be confirmed with Sergey**. This work does not equate commit count with competence and does not claim subjective characteristics can be recovered from public activity.

## Codex onboarding

Read the [project context](docs/RESEARCH_CONTEXT.md) and the latest entry in the [research log](docs/research_log.md) when continuing work in this repository.

## Current code

- A bounded GitHub REST collector for one public repository, pinned branch-tip SHA and half-open UTC committer-date window.
- Per-account counts of commits, distinct UTC committer dates and multi-parent commits in a complete window.
- An offline unit test suite and GitHub Actions workflow.
- A documented baseline/evaluation plan **to be finalized before any modeling**.

### Requirements

Python 3.11+; standard library only. You can run tests without an API token or Internet.

```bash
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

## Decision before study collection

The student still needs to confirm the two proposed repositories, the two 56-day windows, the volume baseline and the ARI sparse-sample rules. Consult Sergey about the industrial user, use case, reviewer and whether the literature-based discussion adequately covers expertise and subjective characteristics. The [evaluation contract](docs/research_questions.md) records these decisions for review.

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
