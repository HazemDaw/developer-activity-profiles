# Figures and tables for scientific review

**ITMO Master's Research Project · Stage 6F · 23 December 2026**

[Combined preview](../figures/preview.png) · [Generation code](../scripts/generate_figures.py) · [Validation tests](../tests/test_publication.py)

The main comparison asks how similarly two grouping rules partition returning GitHub accounts across consecutive 56-day windows in each of six repositories. The adjusted Rand index (ARI) measures chance-adjusted co-membership. A negative value indicates agreement below the fixed-margin chance reference. A value of one can occur after exchanging the two labels. Read the transition counts alongside the scores.

## Figure files

| Figure | Content | Preview | Print | Edit |
| --- | --- | --- | --- | --- |
| 1 | Research procedure | [PNG](../figures/png/figure01.png) | [PDF](../figures/pdf/figure01.pdf) | [SVG](../figures/svg/figure01.svg) |
| 2 | Dataset overview | [PNG](../figures/png/figure02.png) | [PDF](../figures/pdf/figure02.pdf) | [SVG](../figures/svg/figure02.svg) |
| 3 | Returning accounts | [PNG](../figures/png/figure03.png) | [PDF](../figures/pdf/figure03.pdf) | [SVG](../figures/svg/figure03.svg) |
| 4 | Primary temporal comparison | [PNG](../figures/png/figure04.png) | [PDF](../figures/pdf/figure04.pdf) | [SVG](../figures/svg/figure04.svg) |
| 5 | Supplementary component comparison | [PNG](../figures/png/figure05.png) | [PDF](../figures/pdf/figure05.pdf) | [SVG](../figures/svg/figure05.svg) |
| 6 | Transitions on primary returners | [PNG](../figures/png/figure06.png) | [PDF](../figures/pdf/figure06.pdf) | [SVG](../figures/svg/figure06.svg) |
| 6b | Original assignments on common returners | [PNG](../figures/png/figure06b.png) | [PDF](../figures/pdf/figure06b.pdf) | [SVG](../figures/svg/figure06b.svg) |
| 6c | Filtered assignments on filtered and common returners | [PNG](../figures/png/figure06c.png) | [PDF](../figures/pdf/figure06c.pdf) | [SVG](../figures/svg/figure06c.svg) |
| 7 | NumPy sensitivity | [PNG](../figures/png/figure07.png) | [PDF](../figures/pdf/figure07.pdf) | [SVG](../figures/svg/figure07.svg) |
| 8 | Initialization agreement | [PNG](../figures/png/figure08.png) | [PDF](../figures/pdf/figure08.pdf) | [SVG](../figures/svg/figure08.svg) |

## Captions

**Figure 1. Research procedure.** Each repository contributes two consecutive 56-day windows of commits reachable from a single pinned revision. Window membership follows the UTC committer timestamp, with the upper bound excluded. Eligible linked accounts enter the first-window fit before matching. The second window receives the frozen assignments. Primary methods A and C and the prespecified checks precede the supplementary post-hoc method B. Each case is analyzed separately.

**Figure 2. Dataset size by observation window.** Retained commits and eligible accounts use separate zero-based scales. Eligibility requires at least one retained commit in the window. Across the six histories, 2,712 commits were retained. The association between commit volume and participation varies by repository. For example, NumPy retained more commits in W2 than in W1 while fewer accounts qualified.

**Figure 3. Overlap between windows.** The three count columns partition the union of eligible accounts within each repository. Each percentage uses the shared count as its numerator and the specified window's eligible count as its denominator. Flask's 100% W1 return rate reflects a single account. Accounts are never linked across repositories. These percentages describe window overlap and cannot identify career or employment transitions.

**Figure 4. Primary temporal agreement.** Circles show the W1 commit-count threshold (A), triangles the two-feature K-Means model (C). A line joins estimates for the same returners. The vertical line at zero marks the chance reference. The original pytest case favored C. In the replication, A had higher ARI in Django and scikit-learn, while C had a small advantage in NumPy. Flask had no usable split. In pandas, only one returner was assigned to the smaller W1 group of C. Its score is inconclusive, while A remains eligible. These case-specific contrasts support no universal ranking.

**Figure 5. Supplementary component comparison.** Squares add post-hoc K-Means on standardized log commit volume (B). Method A uses the underlying count and a different partition rule. Method C retains log recorded dates and log commits per recorded date as two standardized coordinates. In pytest, B and C tied. In Django and NumPy, C exceeded B. In scikit-learn, B exceeded C. The comparison cannot isolate causal effects of representation. Vertical offsets separate coincident markers and carry no numerical meaning.

**Figure 6. Temporal transitions under the primary inclusion rule.** Cells count accounts assigned to W1 row and W2 column groups. The threshold places counts at or below the cutoff in group 0. K-Means orders standardized W1 centers lexicographically. These local identifiers have no professional interpretation. The shared scale runs from 0 to 13 accounts. The annotated pandas C matrix shows why an available transition table can fail a scoring requirement. Method B is supplementary throughout.

**Figure 6b. Original assignments on common returners.** The cohort contains only accounts returning under both inclusion rules. Primary W1 fits and W2 assignments remain unchanged. Pytest retains a transition table at nine returners, below the scoring minimum. No model is fitted on this intersection.

**Figure 6c. Merge-excluded assignments.** Exclusion of multi-parent commits in both windows precedes feature reconstruction and fitting on the filtered W1 population. For all six repositories, the filtered returners are exactly the common returners. The complete reported transition and score objects for these two evaluations agree. One panel therefore covers both. Comparisons with Figure 6b hold the returning cohort fixed while the inputs and fitted rules change together.

**Figure 7. Sensitivity of the NumPy contrast to population and filtering.** The ARI difference C minus A was +0.025790 on 21 original returners. Restricting the same assignments to the 19 common returners reversed it to −0.058616. With multi-parent commits excluded, recomputed features and refitted rules yielded −0.406053 on those same 19 accounts. Sample composition suffices for the observed sign change. The final step combines changes in measurements and fitted rules. No causal mechanism is identified.

**Figure 8. Initialization sensitivity within W1.** Each symbol compares a refit on all eligible W1 accounts with the seed-42 partition of the same method. All 50 eligible B comparisons matched exactly. For C, 38 of 40 eligible comparisons matched exactly. NumPy seeds 5 and 9 yielded 0.671762. Flask lacked W1 fits and the pandas C reference contained a singleton. High agreement across initializations supplies no evidence by itself about agreement across time.

## Table files

| Table | Content | Read | Data | Typeset |
| --- | --- | --- | --- | --- |
| 1 | Dataset characteristics | [Markdown](../tables/markdown/table1.md) | [CSV](../tables/csv/table1.csv) | [LaTeX](../tables/latex/table1.tex) |
| 2 | Feature definitions and interpretation | [Markdown](../tables/markdown/table2.md) | [CSV](../tables/csv/table2.csv) | [LaTeX](../tables/latex/table2.tex) |
| 3 | Experimental configuration | [Markdown](../tables/markdown/table3.md) | [CSV](../tables/csv/table3.csv) | [LaTeX](../tables/latex/table3.tex) |
| 4 | Primary temporal agreement | [Markdown](../tables/markdown/table4.md) | [CSV](../tables/csv/table4.csv) | [LaTeX](../tables/latex/table4.tex) |
| 5 | Supplementary component comparison | [Markdown](../tables/markdown/table5.md) | [CSV](../tables/csv/table5.csv) | [LaTeX](../tables/latex/table5.tex) |
| 6a | Filtering and sample composition | [Markdown](../tables/markdown/table6a.md) | [CSV](../tables/csv/table6a.csv) | [LaTeX](../tables/latex/table6.tex) |
| 6b | Initialization agreement | [Markdown](../tables/markdown/table6b.md) | [CSV](../tables/csv/table6b.csv) | [LaTeX](../tables/latex/table6.tex) |
| 7 | Findings and limitations | [Markdown](../tables/markdown/table7.md) | [CSV](../tables/csv/table7.csv) | [LaTeX](../tables/latex/table7.tex) |

Table 6 has two panels with different units and denominators. Its [LaTeX wrapper](../tables/latex/table6.tex) includes both panels under one caption. Include `booktabs` and `tabularx` in the preamble. With the project root as the working directory use, for example, `\input{tables/latex/table6.tex}`. Include the numbered wrappers 1 through 7 once each. Keep the two panel files beside the wrapper. The template supplies table numbers. CSV files are UTF-8. Import the Valid column as text to preserve fractions such as 10/10.

## Data provenance and interpretation

| Source | Role |
| --- | --- |
| [v1.0](empirical_study_design.md), [E1.0](extended_empirical_study_design.md), [R1](replication_recovery_r1.md), [S1.0](supplementary_component_protocol.md) | Definitions, recorded windows, inclusion, comparisons and scope. S1.0 was specified after the primary results were known. |
| [Stage 5B](../experiments/stage5b_v1.json), [original coverage](../experiments/stage5c/coverage.json), [replication coverage](../experiments/stage6b3b/coverage.json) | Acquired window totals and coverage. |
| [Flask](../experiments/stage5c/flask.json), [pytest](../experiments/stage5c/pytest.json), [6A](../experiments/stage6a/results.json), [6B.4](../experiments/stage6b4/results.json) | Original and replication A and C comparisons, populations, windows and C initialization. |
| [6D](../experiments/stage6d/results.json) | Matched A and C reports, B, paired differences, full and restricted assignments in aggregate, and B initialization. |
| [Reconstruction manifest](../scripts/reconstruction.json) and [public verifier](../scripts/verify_stage6d.py) | Digest of eight normalized public references and independent exact ARI checks. No access to historical or reconstructed private packets. |

The original repositories are `pallets/flask` and `pytest-dev/pytest`. The replication uses `django/django`, `pandas-dev/pandas`, `numpy/numpy` and `scikit-learn/scikit-learn`. W1 spans [2026-06-01, 2026-07-27) and W2 spans [2026-07-27, 2026-09-21), with boundaries at midnight Coordinated Universal Time (UTC). Each window is 56 days. The case unit is an account within a repository. No summed count of distinct people is reported.

A uses the count threshold. In feature notation C denotes retained commits and D denotes distinct recorded dates. B uses ln(C) and method C uses ln(D) and ln(C/D). All scaling is learned on W1. Temporal n counts returners. Initialization n counts W1 accounts. Each method requires a valid fit, at least ten paired accounts and at least two in each group in each partition. NA means an unavailable estimate. A printed zero is an observed value, including exact ties. ARIs and differences use six decimal places and percentages use two. Differences precede display rounding.

The [scientific discussion](scientific_discussion.md) and [validity review](threats_to_validity.md) explain the purposive sample, short observation horizon, returner selection and possible instability. The charts contain descriptive results. They cannot establish statistical significance, professional expertise, productivity or subjective characteristics.

## Offline regeneration

Use a fresh Python 3.11 environment separate from the analytical environment. From a Git clone, create it with `python -m venv .venv/graphics`. Activate it with `.\.venv\graphics\Scripts\Activate.ps1` on Windows or `source .venv/graphics/bin/activate` on Linux. Install the [locked rendering packages](../requirements-figures.txt) with `python -m pip install -r requirements-figures.txt`. A trusted local wheel directory can replace network installation. No external fonts or TeX installation are needed for generation.

Run this single command from the project root to regenerate all figures, the combined sheet and every table.

```text
python -m scripts.generate_figures
```

Run `python -m scripts.generate_figures --check` for a read-only comparison against all 56 tracked exports. The [generator](../scripts/generate_figures.py) validates the sources before writing. It creates editable SVG text and vector primitives, uses the same elements for the PDF and renders the PDF to a 2,880-pixel-wide PNG at 320 dots per inch. The PDF embeds subsets of Bitstream Vera supplied by ReportLab. Retain the [font notice](../figures/bitstream-vera-notice.txt) with the exports. The SVG requests DejaVu Sans or a compatible fallback. Prefer the PDF for fixed typography. Rendering libraries and system differences can affect binary equality across platforms. Investigate differences before replacing files.

## Verification and placement

Run `python -m unittest discover -s tests -p test_publication.py -v` without rendering dependencies. These tests read the tracked SVG, PNG, PDF and table files. They check source classifications, windows, ARI arithmetic and omissions, count and rate labels, mark positions, seed symbols, transitions, heatmap contrast and correspondence with the tables. The ordinary [project test procedure](../README.md#reproducibility) includes these tests. The full rendering comparison uses the separate graphics environment.

Across four evaluations per repository, the source audit verifies 47 eligible temporal estimates, 25 omissions, 43 paired differences and 29 omitted differences. The initialization check covers 90 eligible and 30 unavailable comparisons. These counts include repeated populations. They provide no additional independent cases. Generation reproduces the published aggregates only. The [empirical reconstruction record](../experiments/stage6e3/README.md) addresses a different verification question.

| Destination | Recommendation |
| --- | --- |
| Main paper | Figures 1, 4 and 7 establish the design, primary contrast and population sensitivity. Keep Tables 1 and 4 near the results and cross-reference Figure 6 for paired margins. |
| Appendix | Figures 2, 3, 5, 6, 6b, 6c and 8, plus Tables 2, 3, 5 and 6. Move Figure 5 into a clearly marked supplementary section if the component question receives substantial discussion. |
| Presentation | Use Figures 1, 3, 4 and 7. Keep Figure 5 and the transition panels for questions. Table 7 can guide the oral summary. Avoid projecting the entire preview sheet. |

Use full text width for figures, especially matrices. Verify fonts, labels, numbering and the height of Table 6 again in the selected submission template. No final manuscript or presentation is included.
