# Guidance for Codex and AI agents

Read `docs/RESEARCH_CONTEXT.md` at the start of every new Codex session to load academic decisions, current status, and the separation between our project commit history and research data.

This is the student's ITMO Master's **Research Project**. Official assigned topic:
«Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

- **Never** silently change or narrow the official title. Preserve the registered seven-stage Individual Assignment. The student confirmed the Research Paper Draft, Presentation and GitHub Repository are due 11 January 2027 at 23:59. Earlier Industrial Project requirements are historical.
- Read the [authoritative protocol](docs/empirical_study_design.md). The student froze v1.0 on 2026-12-15. Sergey's confirmation of the narrowed scope and theoretical treatment of expertise and subjective characteristics is pending. Separate student decisions from supervisor approval.
- Use synthetic fixtures for software checks. Only access case data in an authorized study step. Preserve v1.0 and record dated amendments, reasons and prior data access. Keep amended analyses separate.
- Maintain a modest reproducible Python-first experiment. Tests must pass before claiming completion.
- Distinguish objective GitHub activity from subjective skills/verified competence. No inference that frequent commits = high expertise.
- Do not fabricate data, experimental metrics, citations, or approvals. Document unknowns and limitations.
- Avoid time/repository/developer leakage, circular labels, and unverifiable outcome claims.
- Use meaningful branches, PRs and **authentic commits only**. Do not backdate commits or manufacture daily activity; if blocked, report the blocker.
- Never push private raw datasets, access tokens, `.env` values, or account emails. Read `.gitignore`.
- Run `python -m unittest discover -s tests -v` after code changes. If tests are blocked, explicitly say so.
- Keep `docs/research_log.md` updated with actual actions, tests, results, and next steps. Do not record unfinished tasks as completed.
- Keep the student involved in scientific decisions, paper and presentation, supervisor discussions, and defense understanding.
- Work on a topic branch (e.g. `codex/next-feature`); don't merge to `main` without review.
- Finish **a small, meaningful, validated increment** per run, rather than make changes solely for commit frequency.
