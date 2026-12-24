# Research context and decision register for Codex

**Updated 2026-12-23.** This register distinguishes the student's academic confirmations, the [registered plan](research_plan.md), the [student-approved protocol](empirical_study_design.md) and pending supervisor decisions. Use the [dated log](research_log.md) for work actually performed.

## 1. Formal academic facts (confirmed by the student)

- Institution: ITMO University, Master's programme in Big Data and Machine Learning.
- Official topic assigned by Sergey: **«Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».** Preserve it verbatim. Do **not** silently replace the official title with a narrower GitHub study.
- The student confirms that the official classification changed from Industrial Project to **Research Project**. This update records that confirmation without assigning an administrative effective date.
- The student confirmed three required submission artifacts, the **Research Paper Draft**, **Presentation** and **GitHub Repository**.
- Apply ITMO's Scientific Project and general criteria to those artifacts. The [5A assessment review](assessment_gap_analysis.md) distinguishes the public code requirement, full preprint and defense expectations from proposed improvements.
- The **Individual Assignment is submitted and approved by Sergey on my.itmo**, as the student confirmed on 20 November 2026. The exact approval timestamp is not recorded.
- The individual assignment includes seven registered stages totalling **36 days**; days are planned allocations rather than a claim of completed execution.
- Official artifact-submission deadline: **11 January 2027, 23:59**, per the university announcement. The time zone was not specified in the announcement provided.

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

## 3. Decision history

| Record | Authority and scope |
| --- | --- |
| 20 November 2026 | The student reported Sergey's approval of the Individual Assignment on my.itmo. The seven stages and allocations above remain registered. |
| 12 December 2026 | The student reported that Sergey accepted GitHub activity analysis as a starting point. At that time the project was still classified as Industrial Project and a change was under discussion. |
| Stage 5A update | The student confirms the official Research Project classification and the three artifacts in section 1. The [former industrial checklist](industrial_requirements.md), including the external industry review and industrial reporting formats, is retained as history. It does not govern the current submission. |
| 15 December 2026 | Following methodological review with ChatGPT, the student approved [study design v1.0](empirical_study_design.md) before study data access. This decision covers the cases, windows, eligibility, fits, evaluation gates and secondary analyses. |
| 18 December 2026 | The student authorized real collection and validation under v1.0 and reported positive feedback from Sergey. He requested quantitative results for review and the presentation. See the [student's account](research_log.md). |
| 20 December 2026 | The student requested the four-case extension, then approved [Protocol E1.0](extended_empirical_study_design.md) at [95b0fe3](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/95b0fe3c269d107026da29501b7c6141444381df). The approved document retains its historical proposal wording. Stage 6B.2 authorizes infrastructure and offline synthetic validation only. |
| 21 December 2026 | The student approved [E1.0-R1](replication_recovery_r1.md) at [510f93d](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/510f93d7b3694a8975d33001832fced1c2d77684) and separately authorized one controlled recovery. The [authorization record](research_log.md) precedes acquisition. The campaign is complete. Further acquisition and empirical analysis are outside that authorization. |
| 21 December 2026 · Stage 6B.4 | The student separately authorized offline E1.0 replication, sensitivities and reporting on the verified recovery archive. The [results](../experiments/stage6b4/README.md) informed the later scientific discussion. |
| 22 December 2026 · Stage 6C | The student relayed preliminary support from Sergey for an exploratory first investigation and his request for deeper analysis and a promising next step. The [discussion](scientific_discussion.md), [validity review](threats_to_validity.md) and [future directions](future_research.md) respond to that request. |
| 22 December 2026 · Stage 6D | The student authorized one post-hoc offline component comparison on the existing six cases. [S1.0](supplementary_component_protocol.md) was committed before the new fits. The [supplementary results](../experiments/stage6d/README.md) are separate from v1.0 and E1.0. |
| 22 December 2026 · Stage 6E | The student authorized the reproducibility and publication audit, synthetic reconstruction tests and a private feasibility check of the existing calculations. [Reviewer guide](reproducibility.md) and [release decisions](public_release_checklist.md). No live reconstruction or public release was authorized. |
| 23 December 2026 · Stage 6E.1 | The student authorized a single bounded reconstruction of the six fixed case histories for verification. The [validation report](../experiments/stage6e1/README.md) distinguishes software checks, archive isolation and empirical evidence. No new scientific study or public release was authorized. |
| 23 December 2026 · Stage 6E.2 | The student authorized Git transport diagnosis and recovery preparation only. A non-study [public fixture](../experiments/stage6e2/README.md) passed with verified OpenSSL in restricted Windows processes. The [supplementary proposal](reconstruction_recovery_plan.md) requires a new decision. |
| 23 December 2026 · Stage 6E.3 | The student approved one controlled recovery. The [isolated reconstruction](../experiments/stage6e3/README.md) matched all twelve windows and analytical results. The reviewed offline replay matched. A later auxiliary check of public 6B.4 JSON bytes failed. Both live authorizations are spent. External review remains open. |
| 23 December 2026 · Stage 6F | The student requested scientific visualizations and publication tables from published aggregates only. The [figure guide](figures_and_tables.md) distinguishes primary, sensitivity and post-hoc comparisons. This stage authorizes neither a new experiment nor public release. |
| Pending | Confirmation of the narrowed scope, theoretical coverage of expertise and subjective characteristics, and an acceptable independent reproduction route. No further experiment, dataset release or visibility change is authorized. |

The earlier internship planning notes recorded 25 December for an initial presentation, 18–28 January for defense and 28 January for final presentation placement. These dates are historical planning context. The current submission deadline confirmed by the student is 11 January 2027 at 23:59.

## 4. Boundaries of the study

The [primary question](empirical_study_design.md#primary-research-question) concerns temporal agreement in observable account activity. The two original repositories are separate retrospective cases. Apply the full W1 fits before matching returners and retain inconclusive comparisons. There are no independent expertise labels or measurements of subjective traits. Never infer them from activity groups.

Stage 6B.1 planned a distinct replication in Django, pandas, NumPy and scikit-learn. Preserve v1.0 and its published findings. The [larger cap](extended_empirical_study_design.md#proposed-collection-budget) applies only to the new cases. The [Stage 6B.2 infrastructure](../experiments/replication/README.md) has been tested with synthetic inputs. Separate student authorization is required before observing replication branch tips, collecting study windows or performing empirical analysis.

The project's own Git history documents development. Commit records from external repositories constitute a separate study dataset. Neither synthetic examples nor the collector's public technical fixture supply observations for the two cases.

### Stage 6B.3b · 21 December 2026

The [recovery coverage audit](../experiments/stage6b3b/README.md) verified all eight replication windows. The four original failures remain in the cumulative count of 45 REST calls. Both sealed archives and their local backups are private. Never restart capture. The ten-returner minimum was met in each case.

### Stage 6B.4 · 21 December 2026

The [separately authorized experiment](../experiments/stage6b4/README.md) yielded three eligible primary comparisons among four cases. Volume agreement was higher in Django and scikit-learn. K-Means was higher in NumPy, where the sign reversed on common returners. The pandas W1 paired K-Means group of one precluded comparison. Keep the two original cases outside this tally. All four passes matched. Leave singleton measurements, complementary centers and all individual files private. Stop at scientific review before preparing the final paper or presentation.

## 5. Primary experiment · 18 December 2026

The student authorized Stage 5C using the frozen snapshots from [PR #11](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/11). Both complete pinned Git histories agreed with the window audits. The [primary results](../experiments/stage5c/README.md) preserve the unavailable Flask fits and inconclusive temporal comparison. Both methods qualified for pytest with ten paired accounts. Volume ARI was −0.132931, K-Means ARI was 0.294118 and the difference was +0.427048 using unrounded scores.

Report the paired margins and transitions with these scores. The result is descriptive for one small sample. Preserve the original protocol, four private inputs and both cases.

### Stage 6A · 20 December 2026

The student authorized the [prespecified sensitivity analyses](../experiments/stage6a/README.md). Seeds 0–9 reproduced the pytest W1 partition exactly. Removing multi-parent commits reduced the returning population from ten to nine. Both rules on the common nine also failed the sample gate. Flask remained inconclusive. Keep seed 42 and the original primary estimates. Temporal robustness remains unresolved. Review the small denominators and theoretical coverage with Sergey before finalizing the paper and presentation. Additional cases would require a separately approved study.

### Collection status · 18 December 2026

[PR #10](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/10) merged the frozen design into main. Stage 5B used that unchanged protocol to collect and validate four complete windows. The [aggregate report and replay instructions](../experiments/README.md) record the coverage and private storage layout. Account-level material stays in ignored `data/stage5b-v1/` on the collection machine. A clone alone cannot restore these inputs.

Flask had one returning account and pytest had ten. At the end of Stage 5B no empirical fits or scores had been computed. No protocol amendment was made.

### Status at design freeze · 15 December 2026

[PR #1](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/1) integrated the literature review and proposed comparison. [PR #3](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/3) added the collector and technical replay. [PR #5](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/5) implemented features and the volume baseline. [PR #7](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/7) merged the synthetic W1 K-Means and temporal evaluation into main at `ccda5e563e03b86254c3ff5159e04b549e1ec351`.

At the Stage 5A freeze no study-window data had been collected, inspected or analyzed. Collection required [per-repository provenance records](data_sampling_protocol.md#record-the-default-branch-tip). Initialization and merge-exclusion sensitivity analyses await separate implementation. Preserve the frozen version and document any [amendment and data access](empirical_study_design.md#amendments-and-data-access).

### Historical snapshot · 22 November 2026 (superseded)

The completion statements and setup instructions below describe what was known on 22 November.

**Completed:** official topic and classification established, individual assignment entered and approved by Sergey, university requirements reviewed, and an initial *local* Python starter prepared with offline tests.

**Not yet completed/verified:** remote `HazemDaw/itmo-nir-developer-profiles` repository, initial Git commit, selected dataset or live API collection, research literature review, empirical baseline, model/profile experiments, validation, industry reviewer, technical report, and presentation. The starter does **not** constitute a finished experiment or a semester-long commit history. A file in this ZIP must not be misrepresented as a GitHub commit.

**Scientific responsibility.** The student retained scientific decisions and delegated bounded implementation and review tasks to Codex.

**Next steps recorded on 22 November:** create the remote repository; authenticate GitHub CLI on the user's machine if required; perform truthful first commit after tests; contact Sergey to confirm industrial use case and reviewer; choose sample and minimum baseline; start real incremental development.

## 6. Roles, tools and safeguards

- **Student:** owns research decisions, supervisor communications, understanding/defense of code and results; authorizes publishing and merges.
- **ChatGPT research project:** explanations, plan, methodology, papers, experiment design, result interpretation, and report drafting.
- **Codex:** implementation, real tests, reproducibility, meaningful commits, reviewable PRs. It cannot assume it automatically sees the ChatGPT research project's chat history.
- **GitHub:** authoritative source of code, authentic commits, branches, PRs and CI checks.

**Commit policy:** commit real verified increments only; never fabricate commit history or backdate. Test first and work on a branch for subsequent changes.

## 7. Scope of the repository

Keep unrelated research collaborations and personal planning records outside this project. The registered assignment, original studies and separately documented supplement define the scope.

## 8. Assessment sources and project notes

The [university requirements](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.bqdlf4d5yy8f) cover multiple project types. Use the Scientific Project section and general assessment rules with section 1. The industry review and industrial presentation templates below are historical.

- Industry review template: https://docs.google.com/document/d/12tEaJ2NDj3OHqitxXPnE99OIz9yLAVBq/edit
- Industrial slides template: https://docs.google.com/presentation/d/1L1gKf6V96eXrpdG1wL2tztWXA9wdmVCP/edit

Record future confirmations with their source and date. Keep the approved assignment, student decisions and supervisor responses separate.
