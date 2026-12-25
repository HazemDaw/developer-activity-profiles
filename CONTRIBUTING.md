# Contributing to the ITMO research project

Consult the [research context](docs/RESEARCH_CONTEXT.md) for the registered assignment and decision history. The official topic is:

«Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

## Research scope

- Preserve the official title and seven registered stages. The paper draft, presentation and repository are due 11 January 2027 at 23:59. Industrial Project requirements are historical.
- Distinguish research decisions from supervisor approval. Confirmation of the empirical scope and theoretical treatment of expertise is pending.
- Keep the [original protocol](docs/empirical_study_design.md) frozen as of 15 December 2026. Record the date, rationale and prior data access for amendments. Report extensions separately.
- Treat commit activity as an observable measure. Expertise, productivity and subjective characteristics require independent evidence. Guard against temporal, repository and contributor leakage and circular labels.

## Development and review

- Use synthetic fixtures for software checks. Access study data only within an authorized research step. Check `.gitignore` and keep raw data, credentials, environment values and contributor emails out of Git.
- Keep experiments reproducible in Python. After code changes, run `python -m unittest discover -s tests -v`. Report failures or blocked checks explicitly. Only claim success for checks that passed.
- Use a topic branch and submit focused changes for review before merging to `main`. Commit actual work with its original dates. Never backdate commits or manufacture activity.
- Record actions, tests, results, limitations and next steps in the [research log](docs/research_log.md). Do not invent data, results, citations or approvals.
- The researcher makes scientific decisions, reviews the analysis, communicates with the supervisor and takes responsibility for the paper, presentation and defense.
