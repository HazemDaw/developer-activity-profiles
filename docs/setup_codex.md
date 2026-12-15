# Archived starter setup · Superseded

The repository already exists. The setup and scheduling suggestions below are historical and provide no current authorization. Continue the **Research Project** from [AGENTS.md](../AGENTS.md) and the [decision register](RESEARCH_CONTEXT.md). Use [the manual checklist](../CODEX_DAILY_TASK.md) for an authorized task.

## Original instructions for publishing the starter

The starter files were prepared in ChatGPT and tested locally. No GitHub repository, Git commit, or remotely scheduled Codex job has been created yet.

## One-time setup

1. Download the ZIP from ChatGPT and extract it to a local folder named `itmo-nir-developer-profiles`.
2. Open this **extracted folder** in Codex Desktop and let Codex inspect `README.md`, `AGENTS.md`, `docs/RESEARCH_CONTEXT.md`, `docs/FIRST_CODEX_PROMPT.md`, and `docs/research_log.md`.
3. Use `docs/FIRST_CODEX_PROMPT.md` as the latest complete setup prompt (the older prompt below is retained for reference). If the GitHub CLI (`gh`) is not installed or authenticated, first install/authenticate it with assistance from Codex, or create an empty private GitHub repository yourself.
4. Keep Git credentials on your own computer; never paste tokens or passwords into chat.
5. After creation, verify the GitHub repository URL and first commit yourself. Make future changes as reviewable PRs rather than direct pushes to `main`.

## One-time Codex setup prompt

```text
You are working inside the extracted ITMO НИР starter folder. Before editing, read README.md, AGENTS.md, docs/research_plan.md, docs/methodology.md and docs/research_log.md.

1. Verify that this is a real runnable Python project. Run python -m unittest discover -s tests -v. Do not invent test results.
2. Check that no secrets, user tokens, or generated raw datasets are staged; confirm .gitignore protects data/**, .env, and private files.
3. Initialize the local repository on branch main if it is not already a Git repository. Use my real local Git author configuration. Do not invent my identity or backdate commit dates.
4. Commit the verified starter scaffold with an accurate message, e.g. "chore: initialize reproducible ITMO NIR research scaffold".
5. Create an initially PRIVATE remote repository named `HazemDaw/itmo-nir-developer-profiles` using GitHub CLI if authenticated: `gh repo create HazemDaw/itmo-nir-developer-profiles --private --source=. --remote=origin --push`. If CLI login or remote creation is blocked, stop and give me the minimum next steps, without pretending it succeeded.
6. Confirm the actual remote URL, commit SHA, branch and GitHub Actions check status if accessible.
7. Provide a summary of what changed and exactly what I need to review before any data collection.

Do not change the official project title, invent empirical results, or create cosmetic commits. Do not schedule unattended jobs yet.
```

## After the repository exists

Open `CODEX_DAILY_TASK.md` and use its content when configuring a recurring Codex task if your account/app supports it. Start it only after confirming the working folder/cloud environment, GitHub write permissions, and branch/PR approval policy. Prefer a human-reviewed PR rather than an automatic merge.

A daily task does not guarantee a daily commit. It should log legitimate work or blockers and never create artificial activity.
