# Archived first Codex prompt · Superseded

This setup prompt predates repository publication and the change to **Research Project**. Preserve it as history. Do not execute it. Use [AGENTS.md](../AGENTS.md), the [decision register](RESEARCH_CONTEXT.md) and [protocol v1.0](empirical_study_design.md) for current work.

## Original prompt for publishing the initial repository

You are operating inside my extracted local ITMO Master's NIR starter folder. This is the formal *Industrial Project* supervised by Sergey. First read `AGENTS.md`, `docs/RESEARCH_CONTEXT.md`, `README.md`, `docs/research_plan.md`, `docs/methodology.md`, and `docs/research_log.md`. The approved topic and seven-stage my.itmo plan must not be altered.

## Allowed one-time actions

1. Inspect all existing project files. Keep the supplied implementation and documentation; do not replace the scaffold with a different research topic or blank project.
2. Run `python -m unittest discover -s tests -v` and report the **actual** outcome. Fix any genuine environment/test issues before publishing.
3. Check that the package is Python 3.11+ compatible; inspect `.gitignore`, exclude `.env`, tokens, caches and raw data; ensure no secret is staged.
4. Check whether `HazemDaw/itmo-nir-developer-profiles` already exists on GitHub. If it does, stop before overwriting or force-pushing anything and explain what you found.
5. If it does not exist and my GitHub account is authenticated, initialize Git in the current folder using my **actual configured** Git name and email. Ask me to configure authentication if necessary; do not invent credentials.
6. Create one authentic initial commit such as `chore: initialize documented ITMO NIR Python scaffold` with real dates, then create an initially PRIVATE GitHub repository `HazemDaw/itmo-nir-developer-profiles` and push using authenticated `gh repo create ... --private --source=. --remote=origin --push` or an equivalent safe workflow.
7. Check the real repository URL, default branch, commit SHA, and CI status if available. Do not falsely claim a successful push or CI run.
8. Summarize what is implemented and not implemented, the next three feasible research tasks, and what scientific decisions need my approval.

## Boundaries

- **Do not start autonomous or daily schedules yet.** We'll configure them once the repository is demonstrably working.
- Do not collect large datasets or start unsupported experiments during initial setup.
- No fabricated dataset, citations, grades, metrics, Git commits or industrial review.
- Do not change the official Russian topic or conflate our repository commits with external developers' commits used as dataset records.
- Subsequent improvements should be on dedicated branches with reviewable PRs; do not automatically merge substantial research changes.

Proceed with the allowed setup instead of just giving instructions. If blocked by GitHub login, tell me exactly what to click/do, then continue when authenticated.
