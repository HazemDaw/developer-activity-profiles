# Stage 6D supplementary component protocol · S1.0

**22 December 2026 · ITMO Master's Research Project · Post hoc, offline**

«Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

## Authority, motivation and prior knowledge

The student authorized one supplementary comparison and its specified checks using the existing six verified cases. This document fixes the analysis before fitting the new empirical model. The [original study](empirical_study_design.md), [replication](extended_empirical_study_design.md), [recovery](replication_recovery_r1.md), seven-stage assignment and all historical results remain unchanged. The supplementary study has its own outputs and does not enter the original replication tally. No new acquisition, publication of individual records or change of repository visibility is authorized.

The [Stage 6C discussion](scientific_discussion.md) and [assessment review](assessment_gap_analysis.md) preceded this design. The analyst knows the populations, transitions, scores and sensitivities of A and C. Volume had higher temporal agreement in Django and scikit-learn, the two-feature model had higher agreement in pytest and NumPy, the NumPy contrast reversed on common returners, and Flask and pandas lacked a joint comparison. This knowledge motivated an intermediate method. The study is supplementary and post hoc even though its own design is committed before execution. It provides no independent confirmation or new supervisor approval.

**Question.** On the same returning accounts in each case, how does temporal agreement change when the count threshold is replaced by clustering log volume, and when log volume is then represented by two separate coordinates under the same clustering algorithm?

## Observations and eligibility

- Preserve the original cases `pallets/flask` and `pytest-dev/pytest` and the separate extension cases `django/django`, `pandas-dev/pandas`, `numpy/numpy` and `scikit-learn/scikit-learn`. Never pool cases or link accounts between them.
- Use only the original pinned, verified windows **W1 [2026-06-01, 2026-07-27)** and **W2 [2026-07-27, 2026-09-21)** at 00:00 UTC, on the committer clock. Keep each recorded tip, coverage decision and protocol-specific pagination audit. Verify inventories, source fingerprints, provenance, coverage and within-case SHA disjointness. Stop on any integrity or published-result mismatch. An incomplete window cannot yield a temporal score.
- Preserve the original SHA validation and deduplication, timestamp bounds, linked positive numeric author ID and bot exclusions. Include every account with at least one retained commit in a window. An absence supplies no row. Retain multi-parent commits in the reference analysis.
- Rebuild each account's distinct retained commit count C, number of distinct UTC committer dates D, individual mean C/D and number M of commits with more than one parent. D measures recorded dates, without measuring effort or elapsed time.

## Three rules

Fit separately within each repository on **all eligible W1 accounts**, including single-commit accounts and those absent from W2. Use numeric repository and account order. W2 contributes no training data or decisions. Apply each rule unchanged to all W2 observations before selecting the evaluation population.

| Rule | W1 representation and fit | Frozen assignment |
| --- | --- | --- |
| A · original volume | Choose a distinct count below the observed maximum minimizing the absolute difference in group sizes. Prefer the smaller cutoff on ties. | Group 0 for C at or below the cutoff, 1 otherwise. Equal counts stay together. |
| B · log-volume K-Means | Standardize the single feature ln(C) with the W1 mean and population SD. | Apply W1 scaling and centers to ln(C). |
| C · original profile K-Means | Standardize ln(D) and ln(C/D) separately with their W1 means and population SDs. | Apply the retained W1 columns, scaling and centers in that order. |

For B and C, remove W1-constant columns even if they vary in W2. Use scikit-learn 1.7.2 with Euclidean distance, k = 2, k-means++, Lloyd iterations, `n_init=20`, seed 42, pinned defaults and a single native thread. Order the standardized centers lexicographically. Predict in both windows at full precision by nearest center with exact ties assigned to group 0. No alternative representation, k, parameter selection or seed optimization is planned.

A needs two distinct W1 counts. B and C require at least two accounts, a varying feature, two distinct standardized vectors, two finite distinct centers and a nondegenerate W1 assignment. Preserve specific reasons for unavailability. A collapsed W2 partition precludes its score without changing the fit.

## Outcomes and comparison rules

Match both windows once per variant by numeric repository and author ID. Use the same sorted returning keys for all three methods. Record retained commits, eligible and paired populations, group sizes, W1-row by W2-column transitions, paired margins, eligible adjusted Rand indices (ARI) and failed gates. Keep group order fixed. A permutation of labels can preserve ARI even when every label changes.

Each score independently requires a verified pair of windows, an available fit, at least **ten returners**, at least **two returners in each group in each paired window**, and defined ARI. A zero cell is permissible. Never remove an account to satisfy a gate. Omit an unavailable score and only the contrasts that depend on it. Negative values and exact ties are reportable.

Report **B − A**, **C − B** and **C − A** as differences in ARI on the same population, computed before display rounding. Verify (B − A) + (C − B) = C − A exactly with rational scores and within 10⁻¹² for floating-point arithmetic whenever all three qualify. Check each eligible ARI independently against exact contingency-table arithmetic. Preserve denominators and reasons even when no contrast qualifies.

## Sensitivities

1. **Initialization of B.** Compare seed 42 with each of seeds 0–9 on the unfiltered full W1 sample, keeping scaling, order and all other settings fixed. Require at least ten W1 accounts and two in each group of both partitions. Record reference-by-seed tables, eligible ARIs, valid count out of ten, minimum, maximum, mean and population SD over valid runs and reasons for omissions. If the reference fit fails, report all ten comparisons unavailable. Never substitute an alternative reference.
2. **Merge exclusion.** Remove commits with more than one parent from both windows. Recompute all features, eligibility and populations from the remaining commits. Refit all three methods on the full filtered W1 and freeze for filtered W2. Evaluate on filtered returners with the same independent gates.
3. **Common returners.** Intersect the reference and filtered returning sets within each case. Re-evaluate the two sets of existing assignments on that same intersection without refitting. Report attrition, temporal results and same-window reference-by-filtered tables. Reapply all gates. Changes under restriction describe sample composition. The remaining contrast includes changed measurements and fitted rules.

## Verification and release

Before accepting supplementary output, reproduce A and C against [Stage 5C](../experiments/stage5c/README.md), [Stage 6A](../experiments/stage6a/README.md) and [Stage 6B.4](../experiments/stage6b4/README.md), including sensitivity results and original disclosure rules. Use the existing validators without changing fingerprinted files. Check original and recovery archives, including the failed attempt, before and after each run. Run at least two fresh offline processes to distinct unused paths and require byte-identical aggregate output. Preserve discrepancies for review. Never regenerate a receipt, replace a case or weaken validation.

Only aggregate tables, non-identifying JSON and documentation may be released. Keep records, identifiers, per-account features and labels private. Omit singleton measurements and reconstructible centers. Record the protocol revision, software, checks, output digest and any deviation. Any change after inspecting B requires a separate dated disclosure and approval.

## Interpretation

A versus B changes the split criterion and introduces logarithmic distance on the same count information. B versus C retains the clustering settings while changing dimensionality, scaling and geometry. Because ln(C) = ln(D) + ln(C/D), separating the coordinates distinguishes some equal-volume observations. A positive C − B indicates higher observed agreement under that representation for the evaluated population. A negative value indicates lower agreement and zero indicates equal ARI. Equal ARI alone does not establish identical assignments.

The additive reconciliation is arithmetic. It provides no causal decomposition or individual feature effects. Assess direction alongside margins, attrition and sensitivities. Seed agreement concerns optimization on fixed W1 data. Temporal agreement concerns returning accounts across two periods. Neither establishes statistical significance, general superiority, professional expertise, productivity or subjective characteristics. Keep the original exploratory conclusions intact.
