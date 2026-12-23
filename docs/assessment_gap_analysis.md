# Assessment gap analysis for a 5A target

**ITMO Master's Research Project · Stage 6C assessment updated after Stage 6E.3 · 23 December 2026**

**Decision.** The current evidence supports a bounded empirical contribution. A 5A submission is not yet demonstrated. The most urgent risks are independent verification of the main experiments, public repository readiness, the strength of the comparison with existing work and the unfinished reporting artifacts. More runs alone would leave these risks unresolved.

## Authority and scope

The [ITMO guidance in Russian](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.bqdlf4d5yy8f) covers several project types. Apply the [Scientific Project artifacts](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.ltt9qk7l7f43), [general requirements for 5A](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.5hx9xbm11yx0), [scientific criteria](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.d7qxwkwglhps), [general matrix](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.64bm53mzd4ix) and [scientific matrix](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.7a96m848j85w) to the student's confirmed **Research Project**. Only the earlier Industrial Project checklist is historical here. Industry review and collaborative contribution forms apply to other project types.

The [registered plan](research_plan.md) and official Russian topic remain unchanged. The student reports a submission deadline of **11 January 2027 at 23:59**, with no time zone specified. Sergey's response supports further exploratory discussion. It does not settle the adequacy of the contribution, the theoretical treatment of expertise and subjective characteristics, or the acceptable reproduction route.

ITMO requires all four conditions for 5A. The artifacts must be complete and substantive, the comparison with relevant existing solutions quantitative and fair, the main results reproducible by others, and the student's independent understanding evident at defense. The [weakest critical components](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.l6nkenf1vixa) govern the assessment. This review identifies gaps and possible responses. It assigns no grade.

## Scientific evidence against the standard

| Criterion for 5A | Current evidence | Gap and proposed response |
| --- | --- | --- |
| Relevance and precise problem | Researchers comparing activity profiles and maintainers interpreting aggregate participation need to know whether a profile persists long enough to support longitudinal description. The [protocol](empirical_study_design.md) specifies inputs, two W1 rules, W2 assignments, paired ARI, comparison direction and failure conditions. | Document the consequences of unstable grouping for longitudinal descriptions. Provide literature evidence for the need. No operational benefit or individual assessment has been validated. |
| Independent contribution and novelty | The [six-case analysis](scientific_discussion.md) separates infeasible fits, insufficient paired support and changes in agreement under common sampling. NumPy's sign reversal under unchanged assignments shows why sample composition matters. | The candidate contribution is evidence about the conditions under which temporal comparison is informative. The algorithms and ARI are established. Demonstrate what prior work leaves unanswered before claiming substantive novelty. |
| Prior work, strong baseline and contemporary methods | The [review](literature_review.md) covers contribution counts, work rhythms, inactivity, agreement, optimization and expertise. Volume and K-Means share the same data, time split, evaluation accounts, metric and gates within each case. | A relevant quantitative comparison exists. Its breadth and correspondence to a published analogue remain open. Screen modern alternatives, justify omissions and document how each implemented rule differs from its source. |
| Component contributions | [Stage 6D](../experiments/stage6d/README.md) adds a log-volume control under the same K-Means settings. The two-coordinate representation had higher agreement in two cases, equal agreement in one and lower agreement in one. | Substantive component evidence now exists. Interpretation remains conditional on this clustering geometry, the observed periods and selection. Individual coordinate effects are unresolved. |
| Methodological fit and validation | The [original](../experiments/stage5c/README.md) and [extension](../experiments/stage6b4/README.md) separate fitting from evaluation. The studies retain negative, unavailable and sensitive outcomes. | Justify the scope of descriptive conclusions, explain the limits of each gate and show margins and transitions with ARI. The inability to select a generally better method is itself important to report. |
| Analysis, robustness and interpretation | [Validity review](threats_to_validity.md) distinguishes seed stability, calendar persistence, paired selection, imbalance, measurement choices and sensitivity. | Demonstrate why observed differences arise arithmetically. Preserve uncertainty about motivations and external validity. A sensitive sign cannot support a claim of robust superiority. |

### How strong is the comparator?

The volume rule learns a W1 threshold that minimizes group imbalance without splitting ties. It produced higher temporal agreement in Django and scikit-learn and was independently interpretable. Its substantive rationale is simplicity, comparable binary output and access to the same volume information as the two features together. Observing favorable scores cannot establish baseline strength by itself.

[Joblin et al., related work](https://homepages.dcc.ufmg.br/~figueiredo/disciplinas/papers/icse17joblin.pdf#page=2) discuss percentile cutoffs on contribution counts. The present rule has a different objective from an 80th-percentile cutoff. Measures of core membership, review centrality and task performance answer different questions. Their published scores cannot be placed alongside temporal ARI as if the data and target were shared.

**Required standard.** Demonstrate limitations of existing approaches and compare comprehensively with strong, relevant analogues, including modern state-of-the-art methods where possible. No directly interchangeable state-of-the-art comparator has been established by the current review.

[Cheng and Guo](literature_review.md#13-activity-based-analysis-of-open-source-software-contributors-roles-and-dynamics) provide a closer methodological precedent for longitudinal grouping. Replicating their feature space would require additional activity channels. Assigning W2 observations to a W1 hierarchy would also require an explicit assignment rule. A two-group cut on commit data with a nearest-center rule would be an adaptation requiring justification. This prior work rules out claiming that longitudinal clustering of developer activity is itself new.

**Proposed extension to the literature search.** Before specifying another method, record databases, dates, terms and inclusion decisions. Search for longitudinal developer activity clustering, developer role persistence and contribution-count baselines. Tabulate unit, input channels, observation horizon, eligibility, fit time, handling of new accounts, output and metric. Prioritize rules that can assign unseen W2 observations using only W1 estimates. Explain any adaptation and any exclusion. Do not select by the resulting score.

### Evidence from the supplementary component comparison

ITMO asks for ablation or equivalent evidence about key components. It specifies no particular algorithm. The student authorized the narrow comparison proposed in Stage 6C. The [post-hoc protocol](supplementary_component_protocol.md) was committed after the original outcomes were known and before fitting the new empirical model.

1. Method B used one-dimensional K-Means on standardized ln C, preserving each case, eligible W1 accounts, W1-only preprocessing, k, initialization policy, frozen W2 assignment, paired population and gates. [Five cases](../experiments/stage6d/tables.md#full) supported comparison with A and four with C. In pandas only B and A qualified. Flask remained inconclusive.
2. Against the count threshold this changes the partition rule on the same underlying count information, including its distance scale. Against the original two-feature K-Means it holds the algorithm fixed while changing representation and geometry. Because ln C = ln D + ln(C/D), this tests the value of retaining the separate coordinates under that algorithm. It cannot identify independent causal effects.
3. In pytest the entire gain over A was reproduced by B. In NumPy the profile retained higher agreement than B when its advantage over A reversed. This explains why the chosen reference method matters. The 13 complete triples, including repeated sensitivity populations, reconciled exactly. That identity checks arithmetic and does not establish causal attribution.

**Remaining judgment.** The supplement improves component analysis but cannot establish comprehensive comparison with published methods, novelty or temporal generalization. A source-grounded analogue or separate single-coordinate controls might be justified by a specific unresolved scientific question. Neither is prescribed by the rubric. Further experiments would need separate authorization. The leading [longer-term direction](future_research.md) remains temporal recurrence.

### Statistical justification

ARI measures co-membership relative to a fixed-margin chance reference and tolerates label permutations. The matrices also show the direction of moves under the frozen labels. Shared accounts make the pairs dependent. The group minimum of two and sample minimum of ten protect against particular degeneracies without guaranteeing precision. Cases were purposively selected, the extension followed observation of the original results, and each project supplies a single pair of periods. A pooled ranking, a significance test treating pairs or seeds as independent, or a claim about a population of developers would overstate the evidence.

The cited criteria require convincing justification and robust interpretation. They prescribe no universal p-value, sample size or number of repositories. For a future inferential question, first specify the population, independent sampling unit, meaningful effect and treatment of repeated accounts and unevaluable periods. Justify precision under that design. Here the defensible outputs are conditional estimates, observed sensitivity and explicit failures.

## Independent reproducibility and disclosure risk

**Assessment after Stage 6E.3.** The [first campaign](../experiments/stage6e1/README.md) stopped before graph verification. The separately authorized [recovery](../experiments/stage6e3/README.md) established coverage for twelve of twelve windows without the original archives. The project team matched the published analyses twice, including the offline replay, the canonical raw E1 digest and intentionally omitted scores. An additional public JSON byte comparison failed after that replay. It does not change any estimate. This establishes a working technical reproduction route. Independent reviewer execution and committee acceptance remain open.

The [reproduction criterion](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.haptxfhwarm0) asks whether another researcher can understand the data, preparation, algorithm, parameters, execution, main results and limitations. The scientific standard requires the repository to enable reproduction of the main experiments. The artifact list explicitly requires public code. It gives neither an explicit requirement to publish identifiable records nor an automatic exemption for controlled access.

| Reproduction task | Evidence available with a clone | Residual dependency |
| --- | --- | --- |
| Check reported comparisons | The [reviewer checks](reproducibility.md#reviewer-quick-start) cover published temporal arithmetic, contrasts, both sets of seed tables, the historical tally and frozen source and result hashes. | The tables cannot establish that the assignments follow from the source measurements. |
| Exercise software | Synthetic fixtures and CI test many details, including eligibility and leakage prevention. | Synthetic success cannot verify the empirical estimates. |
| Refit and independently assign W2 | The isolated reconstruction matched [5C](../experiments/stage5c/README.md), [6A](../experiments/stage6a/README.md), [6B.4](../experiments/stage6b4/README.md) and [6D](../experiments/stage6d/README.md). | The reviewer needs controlled read access to the newly sealed reconstruction or the historical inputs. A clean clone alone supports arithmetic and synthetic checks. |
| Audit provenance and preparation | Coverage reports describe pins, reconciliation and exclusions. | Rechecking source timestamps, author linkage, exclusions and complete history requires protected evidence. A derived table would start after these decisions. New retrieval could change linkage or availability. |

### What the feasibility check resolved

A case-local key links the two windows. Ordered integer measures C, D, M and the remaining number of active dates after merge exclusion support the historical model inputs. The [private check](derived_dataset_feasibility.md) reproduced the original and supplementary scores, including failed gates, without persisting the candidate. Numerical equivalence answers an engineering question. It provides no evidence that these exact trajectories can be published safely. A feature replay starts after source selection and exclusion.

Known intervals, exact repository pins, rare trajectories, singleton groups, filtering differences and row order can support linkage to public histories. Random keys provide pseudonymization only. Coarsening, suppressing or perturbing measurements could change assignments and eligibility. Continue to withhold account-level values and complementary summaries. [NIST guidance on de-identification](https://csrc.nist.gov/pubs/sp/800/188/final) informs this risk assessment.

### Decision required for independent reproduction

1. **Preferred route.** Arrange the [committee replay](reproducibility.md#committee-replay) with an independent operator. Use the sealed 6E.3 inputs, the tested execution revision, disabled network and an external integrity check. Permit export only of reviewed aggregates and a record of the checks. Ask Sergey and the committee whether this meets the standard alongside public code and the clone-only verifier.
2. **Scope of review.** This replay checks preparation from retained evidence, W1 fitting, W2 assignment, eligibility, sensitivities and the supplementary contrasts. A reviewer can inspect the graph proofs and custody record. Independent observation of the original platform responses is unavailable. Neither campaign permits a new retrieval. If historical receipts are essential, discuss supervised access to the original evidence separately.
3. **Assessment boundary.** Public access to code remains an explicit artifact requirement. No public microdata requirement or controlled-access waiver was established. The 4C risk for an unverifiable repository remains open until the committee accepts a practical path to verification. A successful internal replay and CI cannot settle this.

## Artifacts, authorship and defense

| Requirement | Status and remaining action |
| --- | --- |
| [Public repository and code quality](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.xvaqbee3b9ii) | GitHub reported **private** at review. The [release audit](public_release_checklist.md) identified historical contact and planning material, an outstanding license decision and the need for consent. Stage 6E.1 screened 24 issue and PR descriptions, six comments and the logs of 72 CI runs. No artifacts or caches were listed. This evidence does not settle release rights. The README, dependency pins, configuration, modular Python code, tests, experiment directories and Git history support inspection. Before any separately authorized visibility change, review all reachable history, branches, logs, attachments and CI artifacts for secrets, contact information and recoverable private values. Check redistribution rights, naming, duplication, architecture documentation where needed, installation and reproduction from a clean clone. Verify unauthenticated access after any approved release. |
| Full scientific preprint | The student's “Research Paper Draft” should meet the scientific standard of an effectively submission-ready paper. No such artifact was verified here. Choose the intended conference or journal template, or an [example journal template](https://ru.overleaf.com/latex/templates/tagged/academic-journal) if undecided. The guidance anticipates submission within three months after project completion. This leaves the January artifact deadline intact. It does not demand acceptance by that date. |
| [Presentation and defense](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.eeahwwglg793) | No finished presentation or independent defense was assessed. Use the [scientific template](https://docs.google.com/presentation/d/1mw6tgiEPNdKEl-wNTT2bkaPifAAbZiHy/edit?slide=id.g3b30c722ffd_42_136#slide=id.g3b30c722ffd_42_136). Show the problem, relevance, analogues, gap, personal contribution, method, experimental design, quantitative comparisons, limitations and supported conclusions concisely and visually. Explain the work without reading slides. |
| [Independent understanding](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.hu6bjrw45az0) | Preserve genuine development history throughout the semester. Apply [ITMO's AI principles](https://edu.itmo.ru/files/920), verify service and model details, and include the purpose and extent of assistance in the submitted work. The [repository disclosure](public_release_checklist.md#ai-use-and-academic-integrity) records known uses. Git activity alone cannot establish independence. The student should be able to trace acquisition through verification, fitting and evaluation, justify the baseline and gates, derive a score, explain the NumPy reversal and address difficult questions about privacy, missing evidence and limitations. |

## Maximum-grade restrictions

The [limits table](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.n7bhyp5q393m) lists the following ceilings. Treat them as assessment risks for the submitted work. The Russian text presents proposed limits. The committee determines applicability. Meeting a ceiling condition does not entitle the student to that grade.

| Condition | Ceiling | Relevance to this project |
| --- | --- | --- |
| Incomplete mandatory artifact set | 4B | Public repository, preprint and presentation all require substantive completion. |
| No quantitative comparison with existing analogues | 4C | A numerical comparison exists. Document its relationship to existing methods and address any mismatch. |
| No substantive baseline or analogue at all | 3D | The volume rule is substantive. Defend its choice and limitations. |
| Complex multi-component system without contribution analysis | 4C | Conditional on classification as complex. Scientific 5A independently calls for convincing component evidence. |
| Student unable to explain a substantial part | 3D | Independent understanding has yet to be demonstrated. |
| Relevance undemonstrated | 4C | Identify users of the scientific result and the consequences of unstable profiles. |
| No working or verifiable result | 3E, or 2FX if no substantive result | Working code and published calculations exist. Independent verification remains incomplete. |
| Repository cannot verify the declared result | 4C | Technical feasibility demonstrated. Residual risk persists until an acceptable reviewer access route is confirmed. |
| Presentation obscures the problem, method or results | 4C | Check the eventual presentation with an independent reader. |
| Student cannot answer basic questions | 3D | Rehearse reasoning and limitations independently. |

The separate 4B limit for a missing industry partner review concerns Industrial Projects. It does not apply here. No separate numeric ceiling for private visibility alone is asserted. Public availability is part of the artifact requirement.

**Priority before Stage 7.** Resolve the access and verification route, confirm the scope of the contribution with Sergey and complete the analogue screen. Review the completed supplementary comparison while protecting time for the preprint, presentation and defense. No public release, visibility change or further experiment is authorized by this assessment.
