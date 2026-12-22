# Stability of developer activity profiles on GitHub

**ITMO · Research Project · НИР**

«Модели профессионального поведения разработчиков ПО: профили, уровни экспертизы, субъективные и объективные характеристики».

## Research question

Do accounts with similar patterns of commit activity stay grouped together over time? This study compares grouping by commit count alone with K-Means clustering based on two measures, the number of dates with commits and the average number of commits per such date.

**Neither method consistently produced more stable groups.** In the four additional repositories, the commit-count baseline had higher agreement in Django and scikit-learn. K-Means had a small advantage in NumPy that reversed when the analysis excluded multi-parent commits. The pandas comparison was inconclusive.

[Scientific report](experiments/stage6b4/README.md) · [Results tables](experiments/stage6b4/tables.md) · [Replication data in aggregate](experiments/stage6b4/results.json) · [Reproduction guide](experiments/stage6b4/reproduction.md)

## Results across six repositories

The analysis retained 2,712 commits. Each row describes one repository. A returning account had at least one retained commit in both periods in that repository. The adjusted Rand index (ARI) measures agreement between the two partitions of returning accounts, adjusted for chance. Higher values indicate greater agreement.

| Study | Repository | Returning accounts | Commit-count ARI | K-Means ARI |
| --- | --- | ---: | ---: | ---: |
| Original | Flask | 1 | N/A | N/A |
| Original | pytest | 10 | −0.133 | 0.294 |
| Replication | Django | 17 | 0.533 | 0.381 |
| Replication | pandas | 13 | 0.076 | N/A |
| Replication | NumPy | 21 | 0.211 | 0.237 |
| Replication | scikit-learn | 19 | 0.589 | 0.299 |

Flask had only one eligible account in the first period. In pandas, only one returning account belonged to the smaller first-period K-Means group. Scoring required at least ten returners and at least two in each group in each period.

In NumPy, restricting the original assignments to the 19 accounts that also qualified after excluding multi-parent commits reversed the difference in ARI (K-Means minus baseline) from +0.026 to −0.059. Rebuilding the profiles without those commits changed the difference to −0.406. Both the choice of accounts and the treatment of commits mattered.

## Design and scope

Each repository has two consecutive 56-day periods in 2026, 1 June through 26 July and 27 July through 20 September, using UTC committer dates. Both methods used all eligible first-period accounts for fitting. The second period used the frozen cutoff, scaling and cluster centers. Only then were returning accounts matched for evaluation.

The groups describe recorded GitHub activity. They cannot establish professional expertise, productivity or subjective characteristics. The [literature review](docs/literature_review.md) and [research questions](docs/research_questions.md) explain the broader scope. The small returning populations and purposive selection of repositories limit generalization.

- **Original study.** [Protocol v1.0](docs/empirical_study_design.md) was fixed before data collection. See the [coverage audit](experiments/stage5b_v1.json), [primary results](experiments/stage5c/README.md) and [sensitivity analyses](experiments/stage6a/README.md).
- **Replication.** Limited coverage in the original study motivated the [four additional cases](docs/extended_empirical_study_design.md). The [replication plan](docs/extended_empirical_study_design.md#six-case-reporting-plan) was fixed before examining their outcomes. See the [offline checks](experiments/replication/README.md) and [verified coverage](experiments/stage6b3b/README.md).
- **Acquisition history.** The [first collection attempt](experiments/stage6b3/README.md) stopped before any study windows were observed. [TLS diagnostics](experiments/stage6b3a/README.md) informed the [recovery amendment](docs/replication_recovery_r1.md).

## Supplementary component comparison

[Stage 6D](experiments/stage6d/README.md) adds a post-hoc log-volume K-Means control. The original two-coordinate profile had higher agreement in Django and NumPy, equal agreement in pytest and lower agreement in scikit-learn relative to that control. Flask and pandas could not support this particular comparison. See the [separate protocol](docs/supplementary_component_protocol.md), [complete tables](experiments/stage6d/tables.md) and [clone-only arithmetic check](experiments/stage6d/reproduction.md#what-can-be-checked-with-a-clone). The original results and replication tally are unchanged.

## Reproducibility

The repository includes aggregate results, verification scripts and synthetic examples. Replaying the empirical analysis requires the private snapshots. The synthetic examples below can run without those snapshots.

## Current code

- A bounded GitHub REST collector for one public repository, pinned branch-tip SHA and half-open UTC committer-date window.
- Per-account features for a complete window: commit count (C), distinct UTC committer dates (D), commits per recorded date (C/D) and multi-parent commit count (M).
- An offline unit test suite and GitHub Actions workflow.
- A per-repository comparison of two W1 fits with guarded temporal adjusted Rand indices (ARI).

### Requirements

Use Python 3.11 (CI) or 3.12 in a fresh virtual environment. From the repository root, install the [pinned dependencies](pyproject.toml) once. All tests and both Stage 4 replays then run offline without a GitHub token. The collector, features and standalone volume command still use only the standard library.

```text
python -m pip install -e .
python -m unittest discover -s tests -v
```

### Replay the Stage 3 collector preflight

Run these commands at the repository root. This three-commit public example is the technical fixture from [PR #1](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/1). Network access is required only for `collect`. Anonymous access works within GitHub's rate limit. Authentication via the environment variable `GITHUB_TOKEN` is optional.

```text
python -m nir_devprofiles collect --repo octocat/Spoon-Knife --sha d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9 --since 2014-02-12T23:18:55Z --until 2014-02-12T23:20:44Z --per-page 1 --max-pages 4 --out data/preflight/left.jsonl
python -m nir_devprofiles features --input data/preflight/left.jsonl --out data/preflight/left.csv
```

**Inputs and migration.** Supply the full tip SHA from the repository's dated freeze record for both windows and every retry. The collector checks the format and uses the supplied SHA on every page. The [default-branch tip procedure](docs/data_sampling_protocol.md#record-the-default-branch-tip) establishes where that SHA came from. Version 1 files lack the numeric identity, committer timestamp and coverage evidence required by version 2. Recollect an authorized window from its pinned history to migrate. Use a fresh output basename for each run. CLI input and output files belong under the checkout's Git-ignored `data/`.

**Snapshot and manifest.** The JSONL retains repository and linked author IDs, commit SHA, both UTC dates, account type and parent count. An unavailable author date is null. The sidecar `.manifest.json` records repository identity and observed default branch, endpoints, API version, pinned query and padded bounds, exact analysis bounds, retrieval time, page budget and consumption, collector revision when available, snapshot SHA-256 and coverage status. The default branch name is descriptive. The caller supplies the provenance of the selected tip. Account attribution can change on GitHub after a snapshot, so use the saved checksum for replay.

**Coverage.** Count each received row once. Deduplicate by repository ID and SHA before checking the committer date, window, linked author ID and bot rule (type `Bot` or login ending in `[bot]`). Report missing SHA, duplicate, invalid date, out of window, unlinked author, bot, malformed record and retained counts. Unknown retained account types and missing author dates are additional diagnostics within the retained count. A full page at the cap yields `possibly_truncated`. A failed request or malformed response yields `failed`. Both preserve the audit and cause a nonzero CLI exit. Features require a complete manifest, matching snapshot checksum and reconciled counts.

**Feature replay.** Run `features` again with a fresh CSV path to compare the SHA-256 in its `.audit.json`. Process one window at a time. For in-memory feature rows, `nir_devprofiles.features.pair_windows(first, second)` aligns returning accounts by `(repo_id, author_id)`. One-window accounts remain in their original tables for coverage reporting. Recorded dates describe visible commits. Numeric account IDs and commit SHAs can still identify contributors. Keep all account-level files local.

### Windows certificate trust for Python

On 30 November a fixture replay returned failed coverage with `SSLCertVerificationError`. A fresh invocation succeeded using the CA bundle supplied by the installed Git for Windows. To reproduce that invocation, open a fresh PowerShell session at the checkout root:

```powershell
$bundle = 'C:\Program Files\Git\mingw64\etc\ssl\certs\ca-bundle.crt'
if (-not (Test-Path -LiteralPath $bundle -PathType Leaf)) { throw 'Git CA bundle missing at this path' }
$env:SSL_CERT_FILE = $bundle
python -m nir_devprofiles collect --repo octocat/Spoon-Knife --sha d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9 --since 2014-02-12T23:18:55Z --until 2014-02-12T23:20:44Z --per-page 1 --max-pages 4 --out data/preflight/left-ca-replay.jsonl
```

Use an unused output name on each replay to preserve the earlier audit. Python continues to verify the certificate chain and hostname. Closing this session discards the environment setting. The successful replay's manifest reported complete coverage, and its JSONL matched the earlier fixture snapshot byte for byte.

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

The report keeps group sizes and medians even when a fitted method cannot be scored. Each ARI requires at least ten paired accounts with at least two in each group in each window. If either method is inconclusive, the difference is omitted. Invalid input pairs stop the command with a reason and no report. See the [table conventions and interpretation](docs/methodology.md#stage-4b-synthetic-stability-check). ARI describes agreement between partitions of returning accounts. It cannot establish expertise, subjective traits, work quality or industrial value.

## Reproduce the Stage 5B coverage report

Use the [offline procedure](experiments/README.md#private-archive-and-offline-replay) with the private archive under ignored `data/stage5b-v1/`. A fresh clone can run the synthetic tests. Reproducing the original account tables or the [Stage 5C primary analysis](experiments/stage5c/README.md#implementation-limits-and-reproducibility) requires the local archive. See the [decision register](docs/RESEARCH_CONTEXT.md) and [sampling instructions](docs/data_sampling_protocol.md).

Follow the [Stage 6A offline replay](experiments/stage6a/README.md#offline-reproduction) for the [prespecified secondary analyses](docs/empirical_study_design.md#prespecified-secondary-analyses). The [aggregate JSON](experiments/stage6a/results.json) includes the primary comparison, seed checks, merge exclusion and common returners. The original snapshots stay private.

## Project documentation

The [scientific discussion](docs/scientific_discussion.md) explains the six transition tables and the limits of interpreting activity as professional behavior. See [threats to validity](docs/threats_to_validity.md) and [ranked future directions](docs/future_research.md) for what remains uncertain and how a longer study could address it.

The [5A assessment review](docs/assessment_gap_analysis.md) applies ITMO's Scientific Project and general criteria. Independent empirical replay and the public repository requirement remain open. No account-level dataset is approved for release.

The [individual assignment](docs/research_plan.md) covers seven stages. The research paper draft, presentation and GitHub repository are due on 11 January 2027 at 23:59. The [project context](docs/RESEARCH_CONTEXT.md) and [research log](docs/research_log.md) record the study decisions and items awaiting supervisor confirmation.

Codex assisted with implementation, testing and documentation. The research log records the development workflow and protocol revisions.

## Sources

- [Current academic requirements and decision history](docs/RESEARCH_CONTEXT.md)
- [GitHub REST: list commits](https://docs.github.com/en/rest/commits/commits#list-commits)
