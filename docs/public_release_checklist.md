# Public access, attribution and research integrity

## Release decisions

Hazem Daw authorized publication of this academic edition. The original development repository remains private. The [revision index](revision_map.md) records the historical privacy edits, changes to commit identifiers and loss of original signatures. The academic edition preserves authorship, timestamps, merge structure and scientific evidence. Development discussions, private archives and historical CI logs were outside the transfer.

This repository contains source code, synthetic examples, aggregate observations, figures and tables. Contributor-level records, account identifiers, reconstructed histories and private logs are withheld. Even repository-specific pseudonyms can be linked to public activity through rare counts and combinations of dates. The [derived-data assessment](derived_dataset_feasibility.md) documents this risk.

Readers can [check published results](reproducibility.md) without credentials. Empirical replay requires controlled access to protected inputs. The project team [reconstructed the numerical results](../experiments/stage6e3/README.md) in isolation. External review remains unverified.

## AI use and academic integrity

**Hazem Daw** supplied the registered topic and assignment, relayed supervisor feedback, made project decisions and authorized data access and analysis. He is responsible for the study, its verification, interpretation and academic presentation.

- **OpenAI ChatGPT** helped prepare the initial software scaffold and supported research planning, methodological review and interpretation.
- **OpenAI Codex** assisted with literature searches and reference checks, proposed and implemented procedures, wrote and ran tests, and executed authorized collection, analysis, sensitivity checks and numerical verification. It also helped interpret findings, draft and edit scientific documentation, prepare Git changes and review the repository for publication.
- **Codex based on GPT-6** assisted in Stages 6E–6E.3 with environment preparation, the repository audit, Git transport diagnosis, authorized reconstruction and replay, interpretation of the extra byte comparison and regression tests. In Stage 6F it supported aggregate validation, figure and table code, captions, rendering checks and documentation. Earlier model versions have not been independently established.

Codex also assisted with the privacy audit, backup and restore checks, removal of unrelated historical material from the academic copy, revision mapping, repository metadata and documentation editing. This disclosure describes assistance with the research and repository. It does not certify independent evaluation or supervisor endorsement of every use.

[ITMO's AI principles](https://edu.itmo.ru/files/920) and [guidance](https://edu.itmo.ru/ru/ai_standard/) address disclosure of tools and purposes, confidentiality, verification and the author's ability to explain the work. The submitted academic work requires its own disclosure.

## Sources and reuse

The [original study](empirical_study_design.md) and [replication](extended_empirical_study_design.md) identify all six upstream projects. Published results summarize activity associated with those projects. The [literature review](literature_review.md) identifies the research sources.

There is no repository-wide license. The software, research materials and third-party content have separate rights considerations. The [analysis dependencies](../pyproject.toml) and [rendering dependencies](../requirements-figures.txt) are installed separately under their respective terms. The exported figures are accompanied by a [font notice](../figures/bitstream-vera-notice.txt).
