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

## Template for future entries

### YYYY-MM-DD · Short meaningful title
- Question/hypothesis:
- Changes and commit/PR:
- Dataset and sampling version:
- Commands, settings, tests:
- Outcomes (quantitative if real):
- Limitations and blockers:
- Next task:
