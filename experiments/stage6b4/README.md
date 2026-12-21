# Stage 6B.4 · Temporal stability of GitHub activity profiles

**21 December 2026 · Offline empirical replication under [E1.0](../../docs/extended_empirical_study_design.md)**

[Full numerical tables](tables.md) · [Aggregate results](results.json) · [Coverage and exclusions](../stage6b3b/README.md) · [Reproduction and verification](reproduction.md)

**Three of four replication cases supported a comparison.** The commit-volume split had higher temporal agreement in Django and scikit-learn. The two-feature K-Means partition had slightly higher agreement in NumPy, where the direction reversed on the smaller common sample. In pandas one W1 K-Means group contained a single returning account. The mixed directions and NumPy sensitivity limit the evidence for a consistent advantage of either method.

## Question and design

How often can both methods be evaluated, and which grouping better preserves pairwise agreement across consecutive windows among returning accounts? The student authorized this offline experiment after the [coverage audit](../stage6b3b/README.md). The original results were known when the extension was proposed. E1.0 fixed the four additional cases and analyses before their window outcomes were observed. The [R1 amendment](../../docs/replication_recovery_r1.md) addressed acquisition after four TLS failures. Both ledgers and all eight verified windows were checked before analysis.

Within each repository we counted the retained commits C, distinct UTC committer dates D, individual ratio C/D and commits with multiple parents M for every eligible linked author account. W1 covered `[2026-06-01, 2026-07-27)` and W2 covered `[2026-07-27, 2026-09-21)`. Both were 56 days. The [input audit](../stage6b3b/README.md#window-statistics) reconciles all 2,508 received records with 13 unlinked author exclusions, 121 bot exclusions and 2,374 retained commits. Every other exclusion category was zero in each window. No case was replaced or pooled.

The volume cutoff balanced the two W1 group sizes as closely as possible without breaking count ties, preferring the smaller cutoff on a tie. K-Means used ln(D) and ln(C/D), each centered and divided by its W1 population SD. Both features varied in every fit. The frozen implementation uses two groups, k-means++ initialization, 20 starts, Lloyd iterations, Euclidean distances and seed 42. Labels follow lexicographic centroid order. Exact distance ties go to group 0.

Each fit used **all eligible W1 accounts** before identifying returners. The same cutoff, W1 scaling and centers assigned W2. Both methods used the same paired IDs within each comparison. The adjusted Rand index (ARI) measures chance-adjusted agreement in which pairs share a group. A complete label swap can leave ARI unchanged. The [transition tables](tables.md#temporal-transitions) therefore report direction of movement and both paired margins. Each ARI requires an available fit, two verified windows, ten or more returners, and at least two returners per group in both windows.

## Six-repository comparison

Δ = K-Means ARI − volume ARI. A dash indicates a failed feasibility condition. The original cases come directly from the [published v1.0 analysis](../stage5c/README.md). They have a separate denominator and did not enter the replication tally.

| Study | Case | W1 accounts | W2 accounts | Paired | Volume ARI | K-Means ARI | Δ | Result |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| v1.0 original | Flask | 1 | 3 | 1 | — | — | — | Neither W1 fit available |
| v1.0 original | pytest | 32 | 30 | 10 | −0.132931 | 0.294118 | +0.427048 | Higher K-Means |
| E1.0 replication | Django | 54 | 48 | 17 | 0.532967 | 0.381282 | −0.151685 | Higher volume |
| E1.0 replication | pandas | 62 | 73 | 13 | 0.076316 | — | — | W1 K-Means paired margin of one |
| E1.0 replication | NumPy | 63 | 54 | 21 | 0.211268 | 0.237057 | +0.025790 | Higher K-Means |
| E1.0 replication | scikit-learn | 52 | 43 | 19 | 0.588826 | 0.298605 | −0.290221 | Higher volume |

**E1.0 tally.** Three of four planned comparisons were eligible. Of these three, one favored K-Means, two favored volume and zero tied exactly. One of four was inconclusive. The tally compares exact fractions before rounding. Each project contributes at most one primary direction. No test of statistical significance or assumption of case independence enters the tally.

Flask had only one eligible W1 account, hence no distinct counts for a cutoff, no two-group fit and only one returner. The pytest comparison reached exactly the minimum of ten. Its [earlier merge-exclusion analysis](../stage6a/README.md) fell to nine, leaving robustness unresolved. These original results retain their original scope.

## What differed between the groupings

All four W1 volume cutoffs were **one commit**. The baseline consequently separated single-commit and repeat accounts in both windows. In every replication window, every singleton was in K-Means group 0. Some repeat accounts were also in that group. For example, in Django W1 the 21 repeat accounts split into nine in K-Means group 0 and twelve in group 1. The [group summaries](tables.md#groups-and-cross-tabulations) quantify how that distinction varied by project.

- **Django.** Two of 17 returners changed volume group and three changed K-Means group. Volume margins were 4/13 in both windows. K-Means margins moved from 9/8 to 10/7. Volume had the higher ARI.
- **pandas.** All 62 W1 accounts were used to fit K-Means. Its full W1 groups were 61/1, shrinking to 12/1 among returners. W2 paired sizes were 11/2. Despite 13 returners and only one off-diagonal K-Means assignment, the W1 margin precludes an ARI and Δ. The volume score remains reportable. The one-account group's exact medians and both reconstructible centers stay private.
- **NumPy.** Five of 21 returners changed labels under each method. The paired margins differed, so the pair-based scores differed despite equal switch counts. K-Means led by 0.025790 in the primary comparison. The sign was sensitive to the paired population.
- **scikit-learn.** Two of 19 returners changed volume group. Four changed K-Means group, all from 1 to 0. K-Means paired counts shifted from 8/11 to 12/7, while volume retained margins of 5/14. This case had the largest absolute replication difference.

## Prespecified sensitivities

### A · Initialization on the same W1 accounts

[Seed-by-seed results and tables](tables.md#a--initialization-on-w1-only) compare seeds 0–9 to the seed-42 W1 partition. Django and scikit-learn each had ten eligible ARIs of 1. In pandas all ten refits reproduced the 61/1 split with diagonal reference-by-refit tables. Both the reference and refit singleton violate the group minimum in every run, leaving zero valid scores and no numerical summary.

NumPy had ten eligible runs. Eight reproduced the reference partition. For seeds 5 and 9, five of the 16 reference group 1 accounts moved to group 0. The range was 0.671762–1.000000, mean 0.934352 and population SD 0.131295. Seed 42 remained primary. Agreement across starting points on W1 says nothing by itself about whether an account's group will persist in W2.

### B and C · Multi-parent exclusion and common returners

Django, pandas and scikit-learn contained zero retained multi-parent commits in either window. Removing them reproduced all primary parameters, summaries, private assignments, returners and temporal results exactly, including the pandas failure. This identity is a useful implementation check. It gives no evidence about the effect of removing commits in a project where such commits occur.

NumPy lost **76 of 349 W1 commits and 80 of 486 W2 commits**. Eligibility fell from 63 to 61 and from 54 to 53. Returners fell from 21 to 19. The filtered W1 fit used all 61 remaining accounts. The [common-returner analysis](tables.md#b-and-c--exclusion-and-common-returners) reused the two runs' assignments for their intersection. There was no fit on those 19 accounts.

| NumPy comparison | Returners | Volume ARI | K-Means ARI | Δ |
| --- | ---: | ---: | ---: | ---: |
| Primary, own returners | 21 | 0.211268 | 0.237057 | +0.025790 |
| Primary assignments, common returners | 19 | 0.237628 | 0.179012 | −0.058616 |
| Filtered assignments, common and own returners | 19 | 0.591656 | 0.185603 | −0.406053 |

**Sample composition.** Keeping the original assignments and restricting the comparison to the 19 common returners already changed the direction. Two returners were absent from the filtered intersection. The filtered sample lost none relative to that intersection.

**Assignment changes.** On those same 19 accounts, filtering and refitting moved one volume assignment in each window from group 1 to 0. Four K-Means assignments moved from 1 to 0 in W1 and two in W2. The cutoff remained one. The volume score increased markedly while the K-Means score changed little. The two steps distinguish sample composition from the combined effects of changing features and refitting. They cannot isolate a causal effect of merge practice.

## Interpretation and limits

Only 20.97%–36.54% of W1 accounts returned across the four cases. Returners comprised 17.81%–44.19% of W2 accounts. Most eligible accounts were absent from the paired evaluation in either window. Observed scores describe those repeatedly present. With 13–21 paired accounts and sometimes very uneven groups, a few assignments can substantially affect the margins and pair counts. The minimum sizes provide no guarantee of precision or statistical power.

**C = D × (C/D).** A commit count contains information shared with both profile features. One commit implies D = 1 and C/D = 1. The comparison changes both the representation and the grouping method, so it cannot attribute any difference to a feature or to K-Means alone. Two Euclidean groups impose a structure that may be poorly balanced. Recorded dates do not measure hours, regularity or work quality.

The selected Python projects may share contributors, tooling and development practices. No identities were linked across repositories. The extension followed inspection of the original results, and the original and extended studies used different pagination caps and later observed tips. Squash merges, rebases, integration delays and release practices can change recorded counts and dates. A zero multi-parent count does not establish that no integration occurred. Linked public activity misses private, unlinked and review-only work. An account need not correspond to one person.

These results support a descriptive comparison of observed GitHub activity in the selected windows. They cannot establish general method superiority, professional expertise, competence, seniority, productivity or subjective characteristics. The [registered topic](../../docs/RESEARCH_CONTEXT.md) and seven-stage assignment remain unchanged. The sufficiency of the theoretical treatment remains for supervisor review.
