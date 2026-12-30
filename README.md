# Stability of developer activity profiles on GitHub

**Hazem Daw · ITMO University · Research Project (НИР)**

Ten commits can fall on ten different dates or on a single date. Does separating activity frequency from intensity yield more stable groups of GitHub accounts than a threshold on commit count alone?

**Neither method consistently led.** Of the four repositories with two eligible scores, the two-feature K-Means model showed greater temporal agreement in pytest and NumPy. The volume threshold showed greater agreement in Django and scikit-learn. The NumPy result reversed when the returning population changed.

[Results](#results-across-six-repositories) · [Quick start](#quick-start) · [Study design](#design-and-scope) · [Reviewer guide](docs/reproducibility.md) · [Figures](#scientific-figures-and-tables)

## Results across six repositories

Of 2,904 commits, **2,712** remained after excluding 173 attributed to bots and 19 without a linked author. Each row covers one repository. A returning account contributed at least one retained commit in each of two consecutive 56-day periods. The [adjusted Rand index (ARI)](docs/literature_review.md#7-comparing-partitions) measures how consistently pairs of returning accounts were grouped together, accounting for chance. Higher scores indicate greater agreement.

| Study | Repository | Returning accounts | Commit-count ARI | K-Means ARI |
| --- | --- | ---: | ---: | ---: |
| Original | Flask | 1 | N/A | N/A |
| Original | pytest | 10 | −0.133 | 0.294 |
| Replication | Django | 17 | 0.533 | 0.381 |
| Replication | pandas | 13 | 0.076 | N/A |
| Replication | NumPy | 21 | 0.211 | 0.237 |
| Replication | scikit-learn | 19 | 0.589 | 0.299 |

**N/A means that method could not be scored.** Flask had just one eligible account in the first period and one returner. In pandas, only one returning account belonged to the smaller first-period K-Means group. Scoring required at least ten returners and at least two in each group in each period.

In NumPy, restricting the original assignments to the 19 accounts that also qualified after excluding multi-parent commits reversed the difference in ARI (K-Means minus baseline) from +0.026 to −0.059. Rebuilding the profiles without those commits changed the difference to −0.406. Both the choice of accounts and the treatment of commits mattered.

[Original results](experiments/stage5c/README.md) · [Sensitivity analysis](experiments/stage6a/README.md) · [Replication report](experiments/stage6b4/README.md) · [Detailed tables](experiments/stage6b4/tables.md) · [Aggregate data](experiments/stage6b4/results.json)

## Design and scope

Each repository has two consecutive 56-day periods in 2026, 1 June through 26 July and 27 July through 20 September, using UTC committer dates. Both methods used all eligible first-period accounts for fitting. The second period used the frozen cutoff, scaling and cluster centers. Only then were returning accounts matched for evaluation. K-Means used two log-transformed features, the number of active UTC dates and the mean commits per active date. The [methodology](docs/methodology.md) defines both grouping rules.

- **Original study.** [Protocol v1.0](docs/empirical_study_design.md) was fixed before data collection. See the [coverage audit](experiments/stage5b_v1.json), [primary results](experiments/stage5c/README.md) and [sensitivity analyses](experiments/stage6a/README.md).
- **Replication.** Only one original case supported both scores. This motivated the [four additional cases](docs/extended_empirical_study_design.md). The [replication plan](docs/extended_empirical_study_design.md#six-case-reporting-plan) was fixed before examining their outcomes. See the [offline checks](experiments/replication/README.md) and [verified coverage](experiments/stage6b3b/README.md).
- **Supplementary analysis.** A separate [post-hoc comparison](experiments/stage6d/README.md) added K-Means on log commit count. It helps distinguish the choice of features from the grouping rule. The [supplementary protocol](docs/supplementary_component_protocol.md) records which outcomes were already known.

The temporal comparison covers returning accounts only. Small groups, selection of returners and differences in how repositories integrate commits limit generalization. Activity alone cannot establish expertise, productivity or subjective characteristics. See the [scientific discussion](docs/scientific_discussion.md), [threats to validity](docs/threats_to_validity.md) and [future directions](docs/future_research.md).

## Quick start

Use **Git** and **Python 3.11**. The checks read Git metadata and require a clone.

```bash
git clone https://github.com/HazemDaw/developer-activity-profiles.git
cd developer-activity-profiles
```

Choose one setup below. Installation requires access to a package source.

**Windows PowerShell**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
```

**Linux or macOS**

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

Run this example offline. It uses synthetic records and needs no token or private archive.

```bash
python -m scripts.reconstruct demo
```

A successful demo reports `Six invented histories verified offline.` The empirical counts above come from separate, recorded experiments.

[Worked examples](experiments/README.md#synthetic-checks) illustrate the volume threshold and the frozen second-period assignments.

## Reproducibility

After installation, these checks also run offline.

```bash
python -m pip check
python -m unittest discover -s tests -v
python -m scripts.reconstruct check
python -m scripts.verify_stage6e3
```

The [Python checks workflow](.github/workflows/tests.yml) runs these checks and the synthetic demo on Python 3.11. The checks verify pinned versions, source and protocol fingerprints, numerical comparisons and omitted scores against published evidence. They require no access to contributor records.

**[Stage 6E.3 validation](experiments/stage6e3/README.md)** recovered all twelve windows and reproduced all reported analyses in an isolated project-team run. [Stage 6E.1](experiments/stage6e1/README.md) remains recorded as a failed attempt. The offline replay matched numerically. A supplementary check found a byte difference in the public 6B.4 JSON serialization. See the [machine-readable record](experiments/stage6e3/validation.json) for the limits of the comparison.

External verification remains pending. The [reviewer guide](docs/reproducibility.md) explains how to replay the analysis offline with controlled access to the private account-level inputs.

## Scientific figures and tables

[Combined preview](figures/preview.png) · [Figure captions, tables and source files](docs/figures_and_tables.md) · [Regeneration instructions](docs/figures_and_tables.md#offline-regeneration)

[![Paired adjusted Rand indices for the original and replication cases. Flask has no usable split and pandas has no eligible two-feature score.](figures/png/figure04.png)](figures/pdf/figure04.pdf)

The [transition matrices](figures/png/figure06.png) show how many returning accounts changed groups. The [NumPy sensitivity figure](figures/png/figure07.png) separates changes in the returning population from changes after excluding multi-parent commits. The [supplementary comparison](figures/png/figure05.png) adds the post-hoc log-volume model.

With [rendering dependencies](requirements-figures.txt) installed in a separate Python 3.11 environment, run `python -m scripts.generate_figures --check` from the repository root. This compares regenerated files against the published exports using only tracked aggregates.

## Research record and AI use

«Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

[Research context](docs/RESEARCH_CONTEXT.md) · [Research questions](docs/research_questions.md) · [Literature review](docs/literature_review.md) · [Research log](docs/research_log.md) · [Revision index](docs/revision_map.md)

**AI assistance.** Hazem Daw used OpenAI ChatGPT and Codex for research planning, literature review, implementation, authorized data collection and analysis, verification, interpretation and writing. The author is responsible for the methods and conclusions. The [full disclosure](docs/public_release_checklist.md#ai-use-and-academic-integrity) records the scope and limits of that assistance.

The [development guide](docs/development.md) describes the software checks. There is no repository-wide license. See [access and attribution](docs/public_release_checklist.md) for data and reuse conditions.
