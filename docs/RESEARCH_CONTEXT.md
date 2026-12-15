# Research context and decision register for Codex

**Last consolidated:** 2026-11-22. This file condenses the user's ChatGPT/Notion research discussions for *coding context*, not as evidence of completed research. Read it together with `AGENTS.md`, `README.md`, and the official university requirements.

## 1. Formal academic facts (confirmed by the student)

- Institution: ITMO University, Master's programme in Big Data and Machine Learning.
- Official topic assigned by Sergey: **«Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».** Preserve it verbatim. Do **not** silently replace the official title with a narrower GitHub study.
- Project classification: **Industrial Project** (not Scientific Project).
- The **Individual Assignment is submitted and approved by Sergey on my.itmo**, as the student confirmed on 20 November 2026. The exact approval timestamp is not recorded.
- The individual assignment includes seven registered stages totalling **36 days**; days are planned allocations rather than a claim of completed execution.
- Official artifact-submission deadline: **11 January 2027, 23:59**, per the university announcement. The time zone was not specified in the announcement provided. Other working dates below are planning targets, not requirements in that announcement.
- An initial presentation to the supervisor by **25 December 2026**, defense window **18–28 January 2027**, and final presentation placement by **28 January 2027** were recorded from internship instructions. Confirm details with the programme if necessary.

## 2. Approved seven stages (registered allocation)

| Stage | Days |
| --- | ---: |
| 1. Student Briefing (occupational / fire safety and internal procedures) | 1 |
| 2. Literature Review and Analysis of Existing Approaches | 5 |
| 3. Data Collection and Preparation | 6 |
| 4. Feature Extraction and Developer Profiling | 8 |
| 5. Analysis of Developer Profiles and Expertise Indicators | 5 |
| 6. Evaluation and Practical Applicability | 5 |
| 7. Preparation of Reporting Materials | 6 |
| **Total** | **36** |

## 3. Industrial-project assessment and required artifacts

The university's official document calls for:

1. A substantive **industry representative's review**, sent by the reviewer personally through the university submission channel under the university's stated process.
2. A project description as an allowed **technical article / full technical report / popular-science article**, in Russian or English.
3. A **presentation** explaining the problem, process, outcome and practical relevance.
4. A **verifiable technical result** for the practical project; reproducible code, experiments and a well documented repository support evaluation.

For the highest grade, the documented rubric emphasizes a real industrial problem/client, practical value, a defensible baseline or existing process, **quantitative comparison**, reproducibility, authentic development commits, and the student's ability to explain decisions and limitations. Neither an industry reviewer nor a real client is confirmed yet. The user and Sergey must resolve this early.

Important: the university's admonition about **Git commit history** refers to authentic, incremental commits in **this research project's own repository** as evidence of development. GitHub commits gathered **from other open-source repositories** are a **separate research dataset** and do not substitute for our own repository history.

## 4. Our working approach: proposals, not approved results

**Question under consideration:** Can observable contributions in a preselected sample of GitHub repositories describe reproducible developer activity profiles, and what *can and cannot* those profiles establish about expertise?

**Proposed empirical path:** choose a small sample and fixed UTC windows → literature matrix → collect public commit metadata (possibly PRs/reviews later if approved) → define objective features and missingness → implement an interpretable baseline → test clustering/other profiling if justified → evaluate stability and practical utility using independent evidence → report limitations.

- Objective observables include selected repository activity, active days, observed commits and possibly reviewed PRs; these are not validated skill labels.
- Subjective traits (motivation, teamwork, self-rated skills) cannot be inferred directly from public GitHub metadata; a separate validated source would be necessary to claim them.
- Expertise is context-dependent; avoid claiming a model measures expertise merely because it groups commit counts.
- Define the unit of analysis, bot policy, developer IDs, repos and time windows before analysis.
- Control temporal, developer and repository leakage; do not construct a ground-truth label from the same features and then claim independent validation.
- Predefine a relevant comparison and measurement before reporting improvements. No empirical results or evaluated clustering exist yet.

## 5. Current status · 15 December 2026

The student reported that Sergey accepted GitHub activity analysis as a starting point. The university administration is discussing a possible change to Research Project. The official classification is still **Industrial Project**. Record any formal decision here before revising the project requirements.

[Stage 4A](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/5) merged the feature table and volume comparator. [Issue #6](https://github.com/HazemDaw/itmo-nir-developer-profiles/issues/6) adds synthetic checks of frozen W1 K-Means and temporal agreement. The [replay](../README.md#replay-synthetic-stage-4b-stability) supplies software checks only. No study-window data have been collected.

**Pending student decision before collection.** Approve or revise the following together and record the date. Running synthetic checks grants no empirical approval.

- Use `pallets/flask` and `pytest-dev/pytest` separately. Use the UTC committer clock for W1 [2026-06-01, 2026-07-27) and W2 [2026-07-27, 2026-09-21), all boundaries at midnight.
- Record one observed default-branch tip per repository for both windows. Cap each query at 10 pages of 100 rows. Treat failed or potentially truncated windows as inconclusive under the [sampling protocol](data_sampling_protocol.md).
- Fit the volume cutoff and two clusters on all eligible W1 accounts. Require at least 10 returners and at least two per group per window for each ARI. Keep the [evaluation rules](research_questions.md) fixed after seeing outcomes.

Consult Sergey on the industrial user, use case, reviewer and acceptable evidence for expertise and subjective characteristics. Seed and merge-exclusion sensitivity checks, the industrial evaluation and the final report remain separate tasks.

### Integration history

[PR #1](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/1) merged the [six-paper review](literature_review.md) and [proposed activity comparison](research_questions.md) into main. [PR #3](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/3) integrated the collector and technical fixture replay. See the [sampling protocol](data_sampling_protocol.md) and [dated log](research_log.md) for the proposed study and checks performed.

### Historical snapshot · 22 November 2026 (superseded)

The completion statements and setup instructions below describe what was known on 22 November.

**Completed:** official topic and classification established, individual assignment entered and approved by Sergey, university requirements reviewed, and an initial *local* Python starter prepared with offline tests.

**Not yet completed/verified:** remote `HazemDaw/itmo-nir-developer-profiles` repository, initial Git commit, selected dataset or live API collection, research literature review, empirical baseline, model/profile experiments, validation, industry reviewer, technical report, and presentation. The starter does **not** constitute a finished experiment or a semester-long commit history. A file in this ZIP must not be misrepresented as a GitHub commit.

**Current owner context:** the student wants to delegate *bounded, reviewable coding tasks* to Codex while retaining control of scientific decisions. Practical feasibility and defensibility by 11 January 2027 take priority over ambitious scope.

**Next steps recorded on 22 November:** create the remote repository; authenticate GitHub CLI on the user's machine if required; perform truthful first commit after tests; contact Sergey to confirm industrial use case and reviewer; choose sample and minimum baseline; start real incremental development.

## 6. Roles, tools and safeguards

- **Student:** owns research decisions, supervisor and industry communications, understanding/defense of code and results; authorizes publishing and merges.
- **ChatGPT research project:** explanations, plan, methodology, papers, experiment design, result interpretation, and report drafting.
- **Codex:** implementation, real tests, reproducibility, meaningful commits, reviewable PRs. It cannot assume it automatically sees the ChatGPT research project's chat history.
- **GitHub:** authoritative source of code, authentic commits, branches, PRs and CI checks.
- **Notion:** canonical progress/decision log.

**Commit policy:** commit real verified increments only; never fabricate commit history or backdate. Working on an automatic daily schedule does not imply that a commit must be produced every day. Test first and work on a branch for subsequent changes.

## 7. Scope of the repository

Keep the registered assignment and its approved research scope separate from other work.

## 8. Reliable source links

- University project requirements: https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit
- Industry review template: https://docs.google.com/document/d/12tEaJ2NDj3OHqitxXPnE99OIz9yLAVBq/edit
- Industrial slides template: https://docs.google.com/presentation/d/1L1gKf6V96eXrpdG1wL2tztWXA9wdmVCP/edit
- Notion project hub (private).

Treat the linked documents and student-approved assignment as sources, not as permission to invent missing facts. When uncertain, mark items as proposed or unresolved.
