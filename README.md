# ITMO НИР: Developer Behavior & Expertise

**Official assigned topic (unchanged):** «Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

**Project type:** Industrial Project. **Semester artifact deadline:** 11 January 2027, 23:59 (university announcement). **Individual Assignment:** seven stages, 36 days, approved by Sergey according to the student's 20 November 2026 confirmation.

## Status (20 November 2026)

**Research implementation is just beginning.** This repository contains an initial Python foundation, not a validated study. No real-world dataset, experiment, expertise label, clustering result, industrial validation or industry review is claimed. See [the consolidated research context](docs/RESEARCH_CONTEXT.md), [the research plan](docs/research_plan.md), and [research log](docs/research_log.md).

## Industrial research goal (working proposal)

Investigate whether **observable** open-source GitHub contribution patterns can be summarized as interpretable developer activity profiles, and identify the limits of using those patterns to discuss expertise. The intended industrial user and precise industry problem **must be confirmed with Sergey**. This work does not equate commit count with competence and does not claim subjective characteristics can be recovered from public activity.

## Codex onboarding

Open this extracted root folder as a Codex project. Read [the project context](docs/RESEARCH_CONTEXT.md), then ask Codex to execute [the first setup task](docs/FIRST_CODEX_PROMPT.md). Do not assume Codex automatically knows conversations held in ChatGPT Projects.

## Current code

- A bounded GitHub REST collection utility for **commit metadata only**, scoped to a specified repository and date interval.
- Descriptive per-contributor features: observed commit count, observed active days, and observed merge commit count.
- An offline unit test suite and GitHub Actions workflow.
- A documented baseline/evaluation plan **to be finalized before any modeling**.

### Requirements

Python 3.11+; standard library only. You can run tests without an API token or Internet.

```bash
python -m unittest discover -s tests -v
```

### Collect a small, real example (requires network)

The repository below is only a **smoke-test example**, not an approved research sample. Set `GITHUB_TOKEN` in your local environment to authenticate when available; never commit or paste credentials.

```bash
python -m nir_devprofiles collect \
  --repo psf/requests \
  --since 2026-01-01T00:00:00Z \
  --until 2026-02-01T00:00:00Z \
  --max-pages 2 \
  --out data/raw/requests_commits.jsonl

python -m nir_devprofiles features \
  --input data/raw/requests_commits.jsonl \
  --out data/processed/requests_features.csv
```

On PowerShell, put a command on one line or use PowerShell backticks instead of Unix backslashes.

Collection writes a JSONL file and a `.manifest.json` file documenting the observation window, retrieval date, page cap, and possible truncation. Feature extraction deliberately omits contributors with no linked GitHub account or whose account is marked as a Bot; such exclusions must be reported as a limitation.

**Data handling:** `data/` is ignored by Git; do not upload raw records or personally identifying details without a reasoned research data policy. The processed CSV still contains public usernames and is **not anonymous**. No private data, emails, access tokens, or source-code contents are collected.

## What has not been done

The selected repositories, sampling frame, collection windows, industrial use case, target population, objective feature set, evaluation criteria, and any external expertise or subjective labels remain to be approved. No baseline comparison or ML clustering has been run.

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
