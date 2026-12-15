# Literature review and analysis of existing approaches

Stage 2 of the [approved Individual Assignment](research_plan.md) asks for a review of existing approaches. The six studies below inform the [student-approved empirical design](empirical_study_design.md) within the official topic. Their findings belong to their respective samples.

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
