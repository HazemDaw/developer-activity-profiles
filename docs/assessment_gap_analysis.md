# Evidence and limitations of the activity comparison

The study examines whether two grouping rules preserve account relationships across consecutive windows. This note describes what the comparison can establish and how to check it.

## Scope of the comparison

### How strong is the comparator?

The volume rule learns a W1 threshold that minimizes group imbalance without splitting ties. It produced higher temporal agreement in Django and scikit-learn and was independently interpretable. Its substantive rationale is simplicity, comparable binary output and access to the same volume information as the two features together. Observing favorable scores cannot establish baseline strength by itself.

[Joblin et al., related work](https://homepages.dcc.ufmg.br/~figueiredo/disciplinas/papers/icse17joblin.pdf#page=2) discuss percentile cutoffs on contribution counts. The present rule has a different objective from an 80th-percentile cutoff. Measures of core membership, review centrality and task performance answer different questions. Their published scores cannot be placed alongside temporal ARI as if the data and target were shared.

[Cheng and Guo](literature_review.md#13-activity-based-analysis-of-open-source-software-contributors-roles-and-dynamics) provide a closer methodological precedent for longitudinal grouping. Replicating their feature space would require additional activity channels. Assigning W2 observations to a W1 hierarchy would also require an explicit assignment rule. A two-group cut on commit data with a nearest-center rule would be an adaptation requiring justification. This prior work rules out claiming that longitudinal clustering of developer activity is itself new.

### Evidence from the supplementary component comparison

The [supplementary comparison](../experiments/stage6d/README.md) adds Method B after the primary results were observed.

1. Method B used one-dimensional K-Means on standardized ln C, preserving each case, eligible W1 accounts, W1-only preprocessing, k, initialization policy, frozen W2 assignment, paired population and gates. [Five cases](../experiments/stage6d/tables.md#full) supported comparison with A and four with C. In pandas only B and A qualified. Flask remained inconclusive.
2. Against the count threshold this changes the partition rule on the same underlying count information, including its distance scale. Against the original two-feature K-Means it holds the algorithm fixed while changing representation and geometry. Because ln C = ln D + ln(C/D), this tests the value of retaining the separate coordinates under that algorithm. It cannot identify independent causal effects.
3. In pytest the entire gain over A was reproduced by B. In NumPy the profile retained higher agreement than B when its advantage over A reversed. This explains why the chosen reference method matters. The 13 complete triples, including repeated sensitivity populations, reconciled exactly. That identity checks arithmetic and does not establish causal attribution.

### Statistical justification

ARI measures co-membership relative to a fixed-margin chance reference and tolerates label permutations. The matrices also show the direction of moves under the frozen labels. Shared accounts make the pairs dependent. The group minimum of two and sample minimum of ten protect against particular degeneracies without guaranteeing precision. Cases were purposively selected, the extension followed observation of the original results, and each project supplies a single pair of periods. A pooled ranking, a significance test treating pairs or seeds as independent, or a claim about a population of developers would overstate the evidence.

## Independent reproducibility and disclosure risk

The [first campaign](../experiments/stage6e1/README.md) stopped before graph verification. The separately authorized [recovery](../experiments/stage6e3/README.md) established coverage for twelve of twelve windows without the original archives. The project team matched the published analyses twice, including the offline replay, the canonical raw E1 digest and intentionally omitted scores. An additional public JSON byte comparison failed after that replay. It does not change any estimate. This establishes a working technical reproduction route. An external reviewer has yet to verify the results.

| Reproduction task | Evidence available with a clone | Residual dependency |
| --- | --- | --- |
| Check reported comparisons | The [reviewer checks](reproducibility.md#reviewer-quick-start) cover published temporal arithmetic, contrasts, both sets of seed tables, the historical tally and frozen source and result hashes. | The tables cannot establish that the assignments follow from the source measurements. |
| Exercise software | Synthetic fixtures and CI test many details, including eligibility and leakage prevention. | Synthetic success cannot verify the empirical estimates. |
| Refit and independently assign W2 | The isolated reconstruction matched [5C](../experiments/stage5c/README.md), [6A](../experiments/stage6a/README.md), [6B.4](../experiments/stage6b4/README.md) and [6D](../experiments/stage6d/README.md). | The reviewer needs controlled read access to the newly sealed reconstruction or the historical inputs. A clean clone alone supports arithmetic and synthetic checks. |
| Audit provenance and preparation | Coverage reports describe pins, reconciliation and exclusions. | Rechecking source timestamps, author linkage, exclusions and complete history requires protected evidence. A derived table would start after these decisions. New retrieval could change linkage or availability. |

### What the feasibility check resolved

A case-local key links the two windows. Ordered integer measures C, D, M and the remaining number of active dates after merge exclusion support the historical model inputs. The [private check](derived_dataset_feasibility.md) reproduced the original and supplementary scores, including failed gates, without persisting the candidate. Numerical equivalence answers an engineering question. It provides no evidence that these exact trajectories can be published safely. A feature replay starts after source selection and exclusion.

Known intervals, exact repository pins, rare trajectories, singleton groups, filtering differences and row order can support linkage to public histories. Random keys provide pseudonymization only. Coarsening, suppressing or perturbing measurements could change assignments and eligibility. Continue to withhold account-level values and complementary summaries. [NIST guidance on de-identification](https://csrc.nist.gov/pubs/sp/800/188/final) informs this risk assessment.

### Limits of public verification

The public checks verify published arithmetic and software behaviour. Independent empirical verification would also require a reviewer to [replay the analysis](reproducibility.md#committee-replay) with controlled access to historical or reconstructed inputs. The [access and attribution record](public_release_checklist.md) explains why account-level data remain private.
