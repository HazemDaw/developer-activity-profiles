# Research log

## 2026-11-20 · Initial repository scaffold (prepared by ChatGPT; awaiting first GitHub commit)

- **Question:** What minimal, inspectable foundation can begin the approved Industrial НИР without pretending the empirical study has started?
- **Change:** Built stdlib-only bounded GitHub commit metadata collector, descriptive contributor feature extraction, offline tests, CI config, and methodology/requirement notes.
- **Data:** None collected. A sample repository in README is a command example only.
- **Results:** Unit tests may verify code behavior. No benchmark or empirical research results.
- **Decision:** Preserve official topic. Count only visible activity; do not claim professional expertise from GitHub counts.
- **Next:** Student/Codex creates a remote GitHub repository and makes its first authentic commit; agree on sample, industrial use case, reviewer and evaluation contract before scaling experiments.
- **Limitations:** A GitHub account may not correspond to one person; public commit counts are affected by selection, APIs and attribution.

## 2026-11-22 · Local setup verification

- Inspected the supplied collector, feature extractor, tests, ignore rules and CI workflow.
- Ran `python -m unittest discover -s tests -v` on Python 3.11.5. All seven offline tests passed. Both CLI subcommands appeared in `python -m nir_devprofiles --help`.
- The tests used fixtures. No research data were collected or models evaluated.
- Next research decision: confirm the industrial use case and potential reviewer with Sergey before selecting the sample and baseline.

## 2026-11-29 · Stage 2 literature review and proposed study

- Verified six publications on repository coverage, contribution patterns, project roles and expertise. The [review](literature_review.md) links the sources and identifies one methodological implication per paper.
- Documented a [proposed question and comparison](research_questions.md) and a [bounded sampling protocol](data_sampling_protocol.md) on branch `codex/stage-2-literature-scope`. The comparison would test whether two date-based profiles persist across adjacent periods among returning accounts.
- Inspected the existing collector and extractor. The current implementation uses author dates and logins. The proposal needs a pinned history, validated committer-date filtering and stable account IDs before collection.
- Ran `python -m unittest discover -s tests -v`. All seven offline tests passed. Checked relative Markdown links, six distinct DOI references and two adjacent 56-day windows. These checks cover the scaffold and documents. No research data were collected or models fitted.
- Next decision belongs to the student and Sergey. Review the design, confirm the industrial use case and reviewer, and agree on how to address expertise and subjective characteristics. The next technical increment is the Stage 3 collector preflight.

## 2026-11-29 · Methodological revisions on PR #1

- Addressed the [methodological review](https://github.com/HazemDaw/itmo-nir-developer-profiles/pull/1#issuecomment-7253317757) on the existing branch. The proposal keeps one versus repeat commits as a descriptive reference and fits a tie-preserving volume cutoff on all eligible W1 accounts per repository. The evaluation specifies paired group sizes, feature medians, ARI reporting thresholds and an inconclusive outcome.
- Checked the proposed cutoff and reporting rules on synthetic examples with ties, constant counts, frozen W2 assignment and sparse groups. Clarified which date information the two features retain and marked the old setup status as historical.
- Ran the [clock preflight](data_sampling_protocol.md) on a three-commit public example outside both study repositories. The offline fixture and three paginated REST queries agreed on the exact SHA sets. Python's HTTPS client failed certificate verification on this workstation, so the successful live check used Windows curl with certificate verification enabled and Python to evaluate UTC boundaries. Verify the Python collector's HTTPS path during Stage 3.
- Ran `python -m unittest discover -s tests -v`. All seven offline tests passed. This revision changes documentation only. No study-window data or model fits were used.
- Next technical step is to implement and replay these checks through the collector after scope confirmation. The industrial user, use case and reviewer, and the proposed literature-based treatment of expertise and subjective characteristics, await confirmation with Sergey.

## Template for future entries

### YYYY-MM-DD · Short meaningful title
- Question/hypothesis:
- Changes and commit/PR:
- Dataset and sampling version:
- Commands, settings, tests:
- Outcomes (quantitative if real):
- Limitations and blockers:
- Next task:
