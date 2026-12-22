# Literature review and analysis of existing approaches

Stage 2 of the [approved Individual Assignment](research_plan.md) asks for a review of existing approaches. The original six studies inform the [student-approved empirical design](empirical_study_design.md) within the official topic. Their findings belong to their respective samples. The [Stage 6C supplement](#stage-6c-supplement-and-coverage-assessment) separates subsequent interpretation from the evidence available at design time.

## How the papers were selected

On 29 November 2026, a targeted search combined GitHub mining with terms for activity patterns, work rhythms, core/peripheral roles, library expertise and developer self-assessment. Selection required an empirical study, an identifiable publication, accessible methods and findings, and a decision it could inform here. The links pair the publication identifier with the paper used to check the evidence. This purposive review covers complementary methods and makes no claim of systematic coverage.

### 1. The Promises and Perils of Mining GitHub

Eirini Kalliamvakou, Georgios Gousios, Kelly Blincoe, Leif Singer, Daniel M. German and Daniela Damian. MSR, 2014. [DOI](https://doi.org/10.1145/2597073.2597074) · [Author copy, §§3–4](https://kblincoe.github.io/publications/2014_MSR_Promises_Perils.pdf)

- **Problem and method.** What can a repository tell us about a software project? The authors analysed the January 2014 GHTorrent snapshot and manually inspected a random sample of 434 projects. An earlier exploratory survey of GitHub users helped motivate the investigation.
- **Finding.** Some repositories hosted websites or experiments. Work on a single project could span forks, and some active projects coordinated development elsewhere. A repository identifier alone therefore gives an incomplete account of a team's work.
- **Limit and application.** The snapshot describes an earlier GitHub population. Its prevalence estimates should stay attached to that period. For this study, document why each selected repository qualifies and describe precisely which branch history the collector observes.

### 2. Classifying Developers into Core and Peripheral: An Empirical Study on Count and Network Metrics

Mitchell Joblin, Sven Apel, Claus Hunsen and Wolfgang Mauerer. ICSE, 2017. [DOI](https://doi.org/10.1109/ICSE.2017.23) · [Published paper, abstract and empirical study](https://homepages.dcc.ufmg.br/~figueiredo/disciplinas/papers/icse17joblin.pdf)

- **Problem and method.** Do contribution counts and collaboration networks identify similar project roles? The study used version-control and mailing-list histories from ten open-source projects and compared classifications with role judgments from a survey of 166 developers.
- **Finding.** The two approaches often agreed. Network measures agreed more closely with developers' perceptions and captured how persistently people occupied central positions.
- **Limit and application.** Peer judgments concerned roles within particular projects. They provide no direct test of proficiency on a programming task. Use an inexpensive count-based comparator and require independent evidence before giving a group an organizational role name.

### 3. Do Programmers Work at Night or During the Weekend?

Maëlick Claes, Mika V. Mäntylä, Miikka Kuutila and Bram Adams. ICSE, 2018. [DOI](https://doi.org/10.1145/3180155.3180193) · [University publication record](https://oulurepo.oulu.fi/handle/10024/25798) · [Author text, §4 and RQ1](https://arxiv.org/abs/1802.05084)

- **Problem and method.** How do submission times vary across developers and projects? The authors examined commit timestamps from 86 large open-source projects and a company comparison case. They applied k-means to each included developer's distribution of commits over the 168 hours of a week.
- **Finding.** Two of three developer clusters concentrated commits around weekday office hours. A third had later and weekend activity. The project-level distributions also varied substantially.
- **Limit and application.** A timestamp records a submission event. The hours spent discussing, designing and testing a change may precede it. Count distinct UTC dates in a fixed window and describe them as dates present in the record. A short sample does not support an individual's hour-by-hour work schedule.

### 4. Towards a Theory of Software Development Expertise

Sebastian Baltes and Stephan Diehl. ESEC/FSE, 2018. [DOI](https://doi.org/10.1145/3236024.3236061) · [Author text, study design and results](https://arxiv.org/abs/1807.06087)

- **Problem and method.** What constitutes expertise, and how do developers describe its development? A mixed-methods survey of 335 developers combined qualitative responses and quantitative self-assessments with prior research on expertise.
- **Finding.** The resulting theory treats expertise as task-specific. Self-assessments depended on their frame of reference, and years of experience alone did not reliably capture expertise.
- **Limit and application.** The theory concentrates on programming and draws on participant reports. A subjective measure would need a stated task, reference group and independent instrument. For this semester, the proposed treatment of this part of the topic is a literature-based account of what evidence is missing.

### 5. Identifying Experts in Software Libraries and Frameworks among GitHub Users

João Eduardo Montandon, Luciana L. Silva and Marco Túlio Valente. MSR, 2019. [DOI](https://doi.org/10.1109/MSR.2019.00054) · [Conference record](https://2019.msrconf.org/details/msr-2019-papers/10/Identifying-Experts-in-Software-Libraries-and-Frameworks-among-GitHub-Users) · [Author text, §§II–V](https://arxiv.org/abs/1903.08113)

- **Problem and method.** Can public traces identify people familiar with a particular library? The authors examined React, the MongoDB Node.js driver and Socket.IO. They combined 13 GitHub-derived features, including changes to files using the libraries, with self-ratings from 575 developers. They tested supervised classifiers and a clustering approach.
- **Finding.** Low visible activity occurred among both novices and people reporting expertise. A cluster with high feature values helped identify some plausible React experts, with additional evidence from professional profiles.
- **Limit and application.** Self-ratings and professional profiles supply different kinds of evidence, both open to selection and reporting bias. Even this library-specific design struggled to distinguish people with little visible activity. Our commit-only design lacks both task-specific features and external labels.

### 6. Understanding Work Rhythms in Software Development and Their Effects on Technical Performance

Jiayun Zhang, Qingyuan Gong, Yang Chen, Yu Xiao, Xin Wang and Aaron Yi Ding. IET Software, 2024. [DOI](https://doi.org/10.1049/2024/8846233) · [Published paper, §§4.1–4.3 and results](https://pure.tudelft.nl/ws/portalfiles/portal/220976600/IET_Software_-_2024_-_Zhang_-_Understanding_Work_Rhythms_in_Software_Development_and_Their_Effects_on_Technical_Performance.pdf)

- **Problem and method.** Do commit rhythms recur within company-associated GitHub projects? Across 110 organizations the authors constructed developer and repository samples. They used local timestamps, selected developers with at least 30 commits, and applied spectral biclustering to weekday and weekend frequency vectors.
- **Finding.** They identified four developer rhythms and three repository rhythms. The distributions varied with work region and collaboration role.
- **Limit and application.** The activity threshold excluded occasional contributors, and the selection favoured work visible through organization accounts. Our proposal retains one-commit accounts, reports how many recur, and avoids transferring the published cluster labels or performance interpretations to a smaller sample.

## Implications for the Research Project

A count can establish that an account appears repeatedly. Counting distinct UTC dates further distinguishes eight commits on one date from one commit on each of eight dates, regardless of the gaps between those dates. The study asks how consistently each grouping describes returning accounts across windows. Joblin et al. and Montandon et al. illustrate the independent evidence needed to interpret a role or domain-specific expertise. The [research question and comparison](research_questions.md) and [sampling protocol](data_sampling_protocol.md) explain how the study uses these distinctions. Expertise and subjective characteristics are reserved for literature-based and theoretical discussion. Supervisor confirmation of the sufficiency of this approach is pending.

## Stage 6C supplement and coverage assessment

The original six papers provide a basis for studying incomplete platform traces, time patterns and the distinction between project roles and expertise. They leave three questions open. What does agreement between partitions establish? What might a short commit window omit? What would count as an independent assessment of skill? The targeted supplement below addresses those questions. These are interpretive sources identified **after** the results were known. They did not determine the fitted methods, thresholds or hypotheses.

On 22 December 2026 the search combined terms for partition comparison and chance correction, K-Means initialization, GitHub inactivity and return, modern code review and programming skill measurement. The additions are peer-reviewed journal or conference papers checked against publisher records, published papers or author-institution records. Scope is limited to the evidence available in the linked sources. A further targeted search combined GitHub contributor roles, temporal stability, transitions and clustering. It identified a longitudinal study directly relevant to the novelty claim. The review remains selective.

### 7. Comparing partitions

Lawrence Hubert and Phipps Arabie (1985). *Journal of Classification* 2, 193–218. [Publisher and abstract](https://link.springer.com/article/10.1007/BF01908075) · [DOI](https://doi.org/10.1007/BF01908075)

The paper examines chance correction for partition correspondence and how pairwise relations encode partitions. It supplies the methodological basis for interpreting adjusted agreement on a fixed set of accounts. Such correspondence does not validate the substantive meaning of the groups. Only the publisher's record and abstract were used here.

### 8. The Impact of Random Models on Clustering Similarity

Alexander J. Gates and Yong-Yeol Ahn (2017). *Journal of Machine Learning Research* 18(87), 1–28. [Journal record and article](https://jmlr.org/papers/v18/17-039.html)

The authors derived chance corrections for alternative clustering ensembles and examined synthetic and applied examples. The choice of chance model can affect rankings. Their distinction between fixed group sizes and a fixed number of groups motivates reporting the observed margins alongside the frozen ARI. Their experiments do not establish which reference distribution describes repository activity.

### 9. How the initialization affects the stability of the k-means algorithm

Sébastien Bubeck, Marina Meilă and Ulrike von Luxburg (2012). *ESAIM: Probability and Statistics* 16, 436–452. [DOI](https://doi.org/10.1051/ps/2012013) · [Published paper](https://www.tml.cs.uni-tuebingen.de/team/luxburg/publications/BubeckMeilaLuxburg12.pdf)

The authors analyze how different starting points of Lloyd's algorithm can converge to the same or different local optima. Their theoretical treatment concerns the partition reached by an algorithm on given data. It motivates checking W1 refits separately from changes in activity over time. Seed agreement alone cannot establish that the chosen number of clusters reflects underlying professional categories.

### 10. Will you come back to contribute? Investigating the inactivity of OSS core developers in GitHub

Fabio Calefato, Marco Aurélio Gerosa, Giuseppe Iaffaldano, Filippo Lanubile and Igor Steinmacher (2022). *Empirical Software Engineering* 27, article 76. [Publisher, full text](https://link.springer.com/article/10.1007/s10664-021-10012-6) · [DOI](https://doi.org/10.1007/s10664-021-10012-6)

The authors studied contribution rhythms in 18 open-source organizations and sought feedback on inferred breaks and transitions. Their model distinguishes interruptions and periods of non-coding participation. This motivates repeated observations and caution about interpreting absence. The selected core developers differ from the present population, which includes every eligible single-commit account. Their transition rates cannot be transferred here.

### 11. Expectations, Outcomes, and Challenges of Modern Code Review

Alberto Bacchelli and Christian Bird (2013). *35th International Conference on Software Engineering*, 712–721. [DOI](https://doi.org/10.1109/ICSE.2013.6606617) · [Published paper](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf) · [Institutional record](https://research.tudelft.nl/en/publications/expectations-outcomes-and-challenges-of-modern-code-review/)

Observations, interviews, surveys and analysis of review comments at Microsoft identified exchange of knowledge, team awareness and discussion of alternative solutions alongside defect finding. This makes review a plausible additional dimension of observable work. A review count cannot identify those outcomes, and the organizational context differs from the selected projects.

### 12. Construction and Validation of an Instrument for Measuring Programming Skill

Gunnar R. Bergersen, Dag I. K. Sjøberg and Tore Dybå (2014). *IEEE Transactions on Software Engineering* 40(12), 1163–1184. [DOI](https://doi.org/10.1109/TSE.2014.2348997) · [SINTEF publication record and abstract](https://www.sintef.no/en/publications/publication/0198cc53f0be-b1d3292c-ae80-4c6d-afbc-661be60f1f04/)

Using performance by 65 professionals on 19 Java tasks, the authors developed a Rasch-based skill instrument and examined its measurement properties. This illustrates how task performance can supply evidence independent of repository traces. Transfer to Python maintenance, review or broader professional expertise would require a separate validation argument. The study does not supply cut points for our accounts.

### 13. Activity-Based Analysis of Open Source Software Contributors: Roles and Dynamics

Jinghui Cheng and Jin L. C. Guo (2019). *12th IEEE/ACM International Workshop on Cooperative and Human Aspects of Software Engineering (CHASE)*, 11–18. [DOI](https://doi.org/10.1109/CHASE.2019.00011) · [Institutional record](https://publications.polymtl.ca/44142/) · [Workshop program and review procedure](https://www.chaseresearch.org/workshops/chase-2019) · [Authors' manuscript](https://arxiv.org/pdf/1903.05277)

Cheng and Guo examined how contributors' roles varied across 12 quarters in 29 GitHub projects. They used 19 measures spanning commits, issues and pull requests, then applied factor analysis and agglomerative clustering with Ward's method. They identified six activity dimensions and distinguished four active roles and five supporting roles. This is a direct precedent for studying role dynamics. Its richer event channels and descriptive hierarchy address a different target from assigning later observations with a frozen two-group rule. The reported roles supply no independent skill labels or matched ARI benchmark.

## What remains unresolved

Joblin et al. discuss percentile rules for contribution counts in their [related work](https://homepages.dcc.ufmg.br/~figueiredo/disciplinas/papers/icse17joblin.pdf#page=2). Their [temporal analysis](https://homepages.dcc.ufmg.br/~figueiredo/disciplinas/papers/icse17joblin.pdf#page=4) estimates role transitions using network degree and includes inactivity. Our balanced W1 split belongs to the count-based family but uses a different rule and conditions on return. Cheng and Guo also establish that studying change in contributor groupings has prior art. Claes et al. and Zhang et al. model rhythms with other features and eligibility policies. Calefato et al. study inactivity states. None of those results provides a directly comparable temporal ARI under our frozen conditions. This review establishes neither worldwide novelty nor exhaustive coverage of contemporary methods. A focused search for same-task longitudinal baselines and an explicit comparability screen remain priorities before a publication claim.

Baltes and Diehl, Montandon et al. and Bergersen et al. together distinguish perceived expertise, platform evidence and demonstrated task performance. The present study has no validated instrument for subjective traits or independent expertise levels. Further work on questionnaire validity and task-specific assessment is necessary before collecting either. See the [interpretation](scientific_discussion.md), [validity analysis](threats_to_validity.md) and [assessment gaps](assessment_gap_analysis.md).
