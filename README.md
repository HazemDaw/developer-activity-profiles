# Stability of developer activity profiles on GitHub

Does grouping accounts by how often and how intensively they contribute produce more stable groups than using commit counts alone? This study compares a commit-count threshold with K-Means using two features, the number of distinct commit dates and the average commits per recorded date.

**Main finding.** Neither method consistently produced more stable groups. Of six repositories, four supported both methods. K-Means had higher agreement in pytest and NumPy, and the threshold had higher agreement in Django and scikit-learn. In NumPy, removing two accounts from the evaluation reversed the comparison even before refitting.

**Scope.** The study measures GitHub activity. It cannot establish expertise, productivity or subjective traits. The paired samples in the four comparisons range from 10 to 21 accounts.

[Results](#results-across-six-repositories) · [Quick start](#quick-start) · [Study design](#design-and-scope) · [Reviewer guide](docs/reproducibility.md) · [Figures](#scientific-figures-and-tables)

## Results across six repositories

We retained **2,712 commits**. Each row covers one repository. A returning account contributed at least one retained commit in each of two consecutive 56-day periods. The [adjusted Rand index (ARI)](docs/literature_review.md#7-comparing-partitions) measures how consistently pairs of returning accounts were grouped together, accounting for chance. Higher scores indicate greater agreement.

| Study | Repository | Returning accounts | Commit-count ARI | K-Means ARI |
| --- | --- | ---: | ---: | ---: |
| Original | Flask | 1 | N/A | N/A |
| Original | pytest | 10 | −0.133 | 0.294 |
| Replication | Django | 17 | 0.533 | 0.381 |
| Replication | pandas | 13 | 0.076 | N/A |
| Replication | NumPy | 21 | 0.211 | 0.237 |
| Replication | scikit-learn | 19 | 0.589 | 0.299 |

**N/A means that method could not be scored.** Flask had only one eligible account in the first period. In pandas, only one returning account belonged to the smaller first-period K-Means group. Scoring required at least ten returners and at least two in each group in each period.

In NumPy, restricting the original assignments to the 19 accounts that also qualified after excluding multi-parent commits reversed the difference in ARI (K-Means minus baseline) from +0.026 to −0.059. Rebuilding the profiles without those commits changed the difference to −0.406. Both the choice of accounts and the treatment of commits mattered.

[Scientific report](experiments/stage6b4/README.md) · [Results tables](experiments/stage6b4/tables.md) · [Replication data in aggregate](experiments/stage6b4/results.json) · [Reproduction guide](experiments/stage6b4/reproduction.md)

## Quick start

Use **Git** and **Python 3.11**. The verification commands read Git metadata, so a source ZIP alone is insufficient. If you already have a clone, start in its root. Otherwise, with repository access, run:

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

To inspect the two grouping rules on a small example, open the [synthetic stability report](experiments/stage4b_synthetic_report.json). Of 12 accounts in the first period and 11 in the second, 10 appear in both. All 12 first-period accounts determine the grouping rules. Only the 10 returning accounts enter the temporal comparison.

## Reproducibility

This is the academic edition of an ITMO Research Project. The [revision index](docs/revision_map.md) connects the original research record to this privacy-reviewed history, including the archived references in frozen protocols. For routine verification, use the current `main` branch.

After installation, these checks also run offline.

```bash
python -m pip check
python -m unittest discover -s tests -v
python -m scripts.reconstruct check
python -m scripts.verify_stage6e3
```

The [Python checks workflow](.github/workflows/tests.yml) runs the unit tests, dependency check, synthetic demo and aggregate checks on Python 3.11. These checks require no access to contributor records. The reconstruction check verifies pinned versions, fingerprints and numerical comparisons. The final command checks the reported populations, comparisons and omitted scores against the published aggregates. Replaying the empirical analysis requires access to protected inputs.

**[Stage 6E.3 validation](experiments/stage6e3/README.md)** recovered all twelve windows and reproduced all reported analyses in an isolated project-team run. [Stage 6E.1](experiments/stage6e1/README.md) remains recorded as a failed attempt. The offline replay matched numerically. A supplementary check found a byte difference in the public 6B.4 JSON serialization. See the [machine-readable record](experiments/stage6e3/validation.json) for the limits of the comparison.

The [reviewer guide](docs/reproducibility.md) describes how to replay the analysis offline with controlled access. The project team reproduced the numerical results. External verification remains pending. Account-level data are private.

## Design and scope

Each repository has two consecutive 56-day periods in 2026, 1 June through 26 July and 27 July through 20 September, using UTC committer dates. Both methods used all eligible first-period accounts for fitting. The second period used the frozen cutoff, scaling and cluster centers. Only then were returning accounts matched for evaluation.

The groups describe recorded GitHub activity. They cannot establish professional expertise, productivity or subjective characteristics. The [literature review](docs/literature_review.md) and [research questions](docs/research_questions.md) explain the broader scope. The small returning populations and purposive selection of repositories limit generalization.

- **Original study.** [Protocol v1.0](docs/empirical_study_design.md) was fixed before data collection. See the [coverage audit](experiments/stage5b_v1.json), [primary results](experiments/stage5c/README.md) and [sensitivity analyses](experiments/stage6a/README.md).
- **Replication.** Limited coverage in the original study motivated the [four additional cases](docs/extended_empirical_study_design.md). The [replication plan](docs/extended_empirical_study_design.md#six-case-reporting-plan) was fixed before examining their outcomes. See the [offline checks](experiments/replication/README.md) and [verified coverage](experiments/stage6b3b/README.md).

<details>
<summary>Collection history and recovery</summary>

- **Acquisition history.** The [first collection attempt](experiments/stage6b3/README.md) stopped before any study windows were observed. [TLS diagnostics](experiments/stage6b3a/README.md) informed the [recovery amendment](docs/replication_recovery_r1.md).

</details>

## Supplementary component comparison

[Stage 6D](experiments/stage6d/README.md) adds a post-hoc log-volume K-Means control. The original two-coordinate profile had higher agreement in Django and NumPy, equal agreement in pytest and lower agreement in scikit-learn relative to that control. Flask and pandas could not support this particular comparison. See the [separate protocol](docs/supplementary_component_protocol.md), [complete tables](experiments/stage6d/tables.md) and [clone-only arithmetic check](experiments/stage6d/reproduction.md#what-can-be-checked-with-a-clone). The original results and replication tally are unchanged.

## Scientific figures and tables

[Combined preview](figures/preview.png) · [Figure captions, tables and source files](docs/figures_and_tables.md) · [Regeneration instructions](docs/figures_and_tables.md#offline-regeneration)

[![Paired adjusted Rand indices for the original and replication cases. Flask has no usable split and pandas has no eligible two-feature score.](figures/png/figure04.png)](figures/pdf/figure04.pdf)

The [transition matrices](figures/png/figure06.png) show which paired accounts changed groups in aggregate. The [NumPy sensitivity figure](figures/png/figure07.png) separates changes in the returning population from changes after excluding multi-parent commits. The [supplementary comparison](figures/png/figure05.png) adds the post-hoc log-volume model.

With [rendering dependencies](requirements-figures.txt) installed in a separate Python 3.11 environment, run `python -m scripts.generate_figures` from the repository root. Generation uses tracked aggregates only.

## Additional reproduction procedures

<details>
<summary>Collector preflight and Windows certificates</summary>

### Replay the Stage 3 collector preflight

The [sampling procedure](docs/data_sampling_protocol.md) records this historical network fixture. Use the offline demonstration above for current review. The live preflight and original acquisition drivers are outside this review workflow.

### Windows certificate trust for Python

The [TLS diagnosis](experiments/stage6b3a/README.md) explains the verified trust configuration for the original recovery. Offline commands require no changes to certificate settings. Keep TLS chain and hostname verification enabled.

</details>

<details>
<summary>Synthetic examples for the volume baseline and temporal stability</summary>

### Replay the synthetic Stage 4A volume comparison

Run from the checkout root. The first command creates two synthetic v2 snapshots under ignored `data/` without network access. Run it once per checkout. Reuse the snapshots with fresh output names for subsequent runs.

```text
python -m experiments.stage4a_synthetic
python -m nir_devprofiles features --input data/stage4a-synthetic/w1.jsonl --out data/stage4a-synthetic/w1.csv
python -m nir_devprofiles volume-baseline --w1 data/stage4a-synthetic/w1.jsonl --w2 data/stage4a-synthetic/w2.jsonl --out data/stage4a-synthetic/volume-report.json
```

The CSV exposes the four measures per account, including `commits_per_observed_date`. The comparison rebuilds its tables from the checksummed snapshots and their complete v2 manifests. Run it once per repository with adjacent, equal-duration windows from the same pinned tip. It verifies record dates, account and repository keys, unique commits and reconciled counts. The page count must also show a final short or empty page within the cap. The two seven-day fixture windows are deliberately short for replay.

All W1 accounts contribute to the cutoff. Of the observed counts below the W1 maximum, choose the cutoff that brings the two group sizes closest. On a tie, choose the smaller cutoff. Assign each account in either window by comparing C with that frozen value. The report gives the number at the cutoff, sizes and medians for both groups, one-commit versus repeat-commit counts, and the number of returning and single-window accounts. Medians of C/D are taken over individual account ratios. Empty groups have null medians. An empty or uniform W1 yields an unavailable comparator and preserves the descriptive counts.

In this fixture the frozen cutoff is 2. Two of five W1 accounts and one of five W2 accounts fall at or below it. Two accounts return. Generated account-level files stay under ignored `data/`. The checked-in output contains only aggregates and repository/window provenance and is labeled synthetic. [Synthetic report](experiments/stage4a_synthetic_report.json) · [Fixture generator](experiments/stage4a_synthetic.py)

### Replay synthetic Stage 4B stability

Run the generator once. Reuse its snapshots with a fresh output filename for each replay.

```text
python -m experiments.stage4b_synthetic
python -m nir_devprofiles stability --w1 data/stage4b-synthetic/w1.jsonl --w2 data/stage4b-synthetic/w2.jsonl --out data/stage4b-synthetic/stability.json
```

The [synthetic example](experiments/stage4b_synthetic_report.json) has 12 W1 accounts and 11 W2 accounts. Ten return. Equal commit counts can occupy different numbers of dates. All 12 W1 accounts determine both fits, including the two absent from W2. The command applies the same cutoff, log transformation, W1 scaling and centroids to W2. Only the transition tables and ARIs use paired accounts.

The report keeps group sizes and medians even when a fitted method cannot be scored. Each ARI requires at least ten paired accounts with at least two in each group in each window. If either method is inconclusive, the difference is omitted. Invalid input pairs stop the command with a reason and no report. See the [table conventions and interpretation](docs/methodology.md#stage-4b-synthetic-stability-check). ARI describes agreement between partitions of returning accounts. It cannot establish expertise, subjective traits, work quality or practical impact.

</details>

<details>
<summary>Coverage and sensitivity checks with the private archive</summary>

## Reproduce the Stage 5B coverage report

Use the [offline procedure](experiments/README.md#private-archive-and-offline-replay) with the private archive under ignored `data/stage5b-v1/`. A fresh clone can run the synthetic tests. The original [Stage 5C driver](experiments/stage5c/README.md#implementation-limits-and-reproducibility) requires the historical local archive. The separate [reconstruction replay](docs/reproducibility.md#committee-replay) verifies the analysis from its own sealed inputs. See the [sampling instructions](docs/data_sampling_protocol.md).

Follow the [Stage 6A offline replay](experiments/stage6a/README.md#offline-reproduction) for the [prespecified secondary analyses](docs/empirical_study_design.md#prespecified-secondary-analyses). The [aggregate JSON](experiments/stage6a/results.json) includes the primary comparison, seed checks, merge exclusion and common returners. The original snapshots stay private.

</details>

## Project documentation

**ITMO · Research Project · НИР**

«Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

The [scientific discussion](docs/scientific_discussion.md) explains the six transition tables and the limits of interpreting activity as professional behavior. See [threats to validity](docs/threats_to_validity.md) and [ranked future directions](docs/future_research.md) for what remains uncertain and how a longer study could address it.

**AI assistance.** The [disclosure and integrity record](docs/public_release_checklist.md#ai-use-and-academic-integrity) describes how ChatGPT and OpenAI Codex supported the research. The author is responsible for the methods, verification and conclusions.

## Development and licensing

The [development guide](docs/development.md) describes testing and review. The project has no repository-wide license. See the [release checklist](docs/public_release_checklist.md) for rights and data-access restrictions.

## Sources

- [Research questions](docs/research_questions.md) and [literature review](docs/literature_review.md)
- [GitHub REST: list commits](https://docs.github.com/en/rest/commits/commits#list-commits)
