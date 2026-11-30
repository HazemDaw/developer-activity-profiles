# Research log

## 2026-11-30 · Stage 3 collector preflight, Issue #2

- Implemented the pinned, numeric-ID collector against the [Stage 2 protocol at its reviewed revision](https://github.com/HazemDaw/itmo-nir-developer-profiles/blob/031e5175f343645442be84b37e528424b1610667/docs/data_sampling_protocol.md). This increment branches from main and covers the [technical issue](https://github.com/HazemDaw/itmo-nir-developer-profiles/issues/2). The study design remains a proposal.
- Ran `python -m unittest discover -s tests -v`. All 22 offline tests passed on Python 3.11.5. The fixtures exercised pinned paging, offsets, clock disagreement, tied timestamps, identity changes, exclusions, audit reconciliation, failed or capped requests, and checksummed feature replay.
- Used the Python CLI and the pinned three-commit Spoon-Knife fixture in the [README](../README.md). With page size 1 and cap 4, the three windows in the protocol matched their expected SHA sets exactly. For the 4 February author-date check the collector read one empty page. For the left window it read four pages, received three rows, excluded the upper-bound commit and retained two. For the right window it read two pages and retained the boundary commit. Page totals include the terminating empty page. Verified the SHA-256 and reconciled counts for each snapshot. The HTTPS requests succeeded on this workstation.
- Ran `features` twice on the frozen left window with separate outputs. The CSVs were byte-identical. The runs produced only ignored local preflight files. These checks provide technical evidence about the fixture. Study-window collection and model evaluation have not begun.
- Next decision before a study run is student approval of the cases, windows, baseline and sparse-sample rules, with Sergey consulted on industrial use, reviewer and the treatment of expertise and subjective characteristics.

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

## Template for future entries

### YYYY-MM-DD · Short meaningful title
- Question/hypothesis:
- Changes and commit/PR:
- Dataset and sampling version:
- Commands, settings, tests:
- Outcomes (quantitative if real):
- Limitations and blockers:
- Next task:
