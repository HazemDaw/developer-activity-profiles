# Assessment gap analysis for a 5A target

**ITMO Master's Research Project · Stage 6C assessment updated after Stage 6D · 22 December 2026**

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

**Finding.** A compact derived table could in principle support the numerical analysis without raw commits. No safely publishable, numerically equivalent table has been demonstrated. Do not release exact account rows on present evidence. The Stage 6C disclosure assessment used code and published aggregates only. Stage 6D subsequently used private inputs for authorized model comparison. No account-level release or empirical disclosure test was conducted.

The [reproduction criterion](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.haptxfhwarm0) asks whether another researcher can understand the data, preparation, algorithm, parameters, execution, main results and limitations. The scientific standard requires the repository to enable reproduction of the main experiments. The artifact list explicitly requires public code. It gives neither an explicit requirement to publish identifiable records nor an automatic exemption for controlled access.

| Reproduction task | Evidence available with a clone | Residual dependency |
| --- | --- | --- |
| Check reported comparisons | The [Stage 6D verifier](../scripts/verify_stage6d.py) checks eligible ARIs by direct pair counting, gates, differences and earlier A and C results from aggregate tables alone. | The tables cannot establish that the assignments follow from the source measurements. |
| Exercise software | Synthetic fixtures and CI test many details, including eligibility and leakage prevention. | Synthetic success cannot verify the empirical estimates. |
| Refit and independently assign W2 | [Stage 5C](../experiments/stage5c/README.md), [6A](../experiments/stage6a/README.md) and [6B.4](../experiments/stage6b4/README.md) document offline procedures. Repeated local replication outputs matched. | Current replay needs verified private inputs. An independent researcher with a clean clone alone cannot execute this step. |
| Audit provenance and preparation | Coverage reports describe pins, reconciliation and exclusions. | Rechecking source timestamps, author linkage, exclusions and complete history requires protected evidence. A derived table would start after these decisions. New retrieval could change linkage or availability. |

### Minimum information for a possible derived replay

This is a design assessment, with no dataset or new code produced.

- Keep separate cases. Within each project generate an opaque random key for each account, stable across both windows and filtering variants only. Keep the mapping private and separate. Remove GitHub account and repository IDs, logins, names, email, URLs, commit hashes, precise times, dates and free text from rows. Avoid deterministic hashes of enumerable identifiers and any cross-project key. Project context would still be inferable from published case counts.
- Retain all eligible account-windows, including one-commit accounts, exits and entrants. For the primary analysis the necessary measurements include integer C, D and M. Derive C/D at full precision. Use the same keys to intersect independently assigned accounts. Do not select returners before fitting.
- For exclusion sensitivity C′ = C − M and M′ = 0. Compute D′ independently as the number of dates with at least one retained non-merge commit. C, D and M alone do not reveal which dates disappear. If C′ is zero, omit that account-window only from the filtered population. Never turn absence into a zero-valued activity vector. Recompute filtered and common returners.
- [Feature construction](../nir_devprofiles/features.py) sorts by numeric identifiers. [K-Means](../nir_devprofiles/stability.py) uses seeded initialization, which can select different observations after a row permutation. Sorting random keys can therefore change results even with the same seed. An ordinal that recovers original order can itself assist linkage. Preserve ordering privately for validation and assess any proposed public ordering separately. Do not search permutations for favorable scores.

### Why deleting names is insufficient

An observer could match rare activity totals and active-date counts against public histories for the named projects and known windows. Joint W1/W2 trajectories, absence patterns, changes after excluding merges and row order add information. A one-account W1 case in Flask and the singleton cluster in pandas make disclosure particularly consequential. Publishing complementary summaries alongside existing aggregates can reveal suppressed values by subtraction. A stable local key permits linkage of new facts about the same account. These are plausible disclosure paths, with no measured re-identification rate.

Coarsening or perturbing counts, suppressing rare trajectories and releasing synthetic substitutes can reduce exposure. Each can change ties, standardization, thresholds, membership, returner sets and even eligibility. Frequency tables of joint trajectories still expose rare patterns and lose row ordering. The [NIST guidance on de-identification and release models](https://csrc.nist.gov/pubs/sp/800/188/final) informs this risk assessment. It supplies no ITMO waiver or project-specific safety certification.

### Recommended route and acceptance tests

1. **Seek agreement on verification first.** Ask Sergey and the assessment committee whether a public, reproducible codebase with aggregates and synthetic fixtures plus an independently operated, access-controlled offline replay is acceptable. An authorized reviewer could run the pinned code in an isolated environment, with protected inputs mounted read-only and only reviewed aggregates exported. Record access conditions, revision, input checks, commands and discrepancies. This would still depend on a custodian and would not make public-only reproduction possible.
2. **If a derived route is pursued, review disclosure before release.** Obtain separate authorization for private preparation and review. Establish data-use permissions, access and retention limits, plausible auxiliary information and acceptable residual risk. Examine uniqueness and linkage across both windows, filtering variants, sort order and all existing releases in a protected setting. Include complementary disclosure. Reject public release if residual risk is unacceptable or uncertain.
3. **Verify equivalence privately.** Use a separately versioned feature-input adapter that documents its trust boundary. Keep the original archive checks intact. In a clean pinned environment compare each case and variant against verified source replay, including order, eligibility, feature values, ties, thresholds, W1 scaling, retained dimensions, centers, all seeds, full assignments, medians, intersections, margins, transitions, failure reasons, ARIs and unrounded differences. Check exact discrete equality and predeclare numerical tolerances for floating-point intermediates. Require identical published values and suppression. Preserve a discrepancy report and repeat independently. An aggregate match alone cannot certify row-level equality.
4. **Keep the claims separate.** A successful derived replay could verify modelling from measurements onwards. Source coverage and raw-to-feature validation would remain separate audits. A privacy failure blocks release even if arithmetic matches. An equivalence failure rules out describing a safer approximation as exact reproduction.

## Artifacts, authorship and defense

| Requirement | Status and remaining action |
| --- | --- |
| [Public repository and code quality](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.xvaqbee3b9ii) | GitHub reported **private** at review. The README, dependency pins, configuration, modular Python code, tests, experiment directories and Git history support inspection. Before any separately authorized visibility change, review all reachable history, branches, logs, attachments and CI artifacts for secrets, contact information and recoverable private values. Check redistribution rights, naming, duplication, architecture documentation where needed, installation and reproduction from a clean clone. Verify unauthenticated access after any approved release. |
| Full scientific preprint | The student's “Research Paper Draft” should meet the scientific standard of an effectively submission-ready paper. No such artifact was verified here. Choose the intended conference or journal template, or an [example journal template](https://ru.overleaf.com/latex/templates/tagged/academic-journal) if undecided. The guidance anticipates submission within three months after project completion. This leaves the January artifact deadline intact. It does not demand acceptance by that date. |
| [Presentation and defense](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.eeahwwglg793) | No finished presentation or independent defense was assessed. Use the [scientific template](https://docs.google.com/presentation/d/1mw6tgiEPNdKEl-wNTT2bkaPifAAbZiHy/edit?slide=id.g3b30c722ffd_42_136#slide=id.g3b30c722ffd_42_136). Show the problem, relevance, analogues, gap, personal contribution, method, experimental design, quantitative comparisons, limitations and supported conclusions concisely and visually. Explain the work without reading slides. |
| [Independent understanding](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.hu6bjrw45az0) | Preserve genuine development history throughout the semester. Document student decisions and assistance, including AI support, accurately. Git activity alone cannot establish independence. The student should be able to trace acquisition through verification, fitting and evaluation, justify the baseline and gates, derive a score, explain the NumPy reversal and address difficult questions about privacy, missing evidence and limitations. |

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
| Repository cannot verify the declared result | 4C | A serious risk while empirical replay requires private inputs. |
| Presentation obscures the problem, method or results | 4C | Check the eventual presentation with an independent reader. |
| Student cannot answer basic questions | 3D | Rehearse reasoning and limitations independently. |

The separate 4B limit for a missing industry partner review concerns Industrial Projects. It does not apply here. No separate numeric ceiling for private visibility alone is asserted. Public availability is part of the artifact requirement.

**Priority before Stage 7.** Resolve the access and verification route, confirm the scope of the contribution with Sergey and complete the analogue screen. Review the completed supplementary comparison while protecting time for the preprint, presentation and defense. No public release, visibility change or further experiment is authorized by this assessment.
