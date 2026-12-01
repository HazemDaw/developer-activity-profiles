# Methodology and risks (draft)

The [Stage 2 research question](research_questions.md) specifies the proposed baseline and stability tests. The [sampling protocol](data_sampling_protocol.md) defines the proposed clock, eligibility rules and handling of incomplete windows for student review.

## Objective vs subjective

- **Observed GitHub metadata:** commits within sampled repositories and UTC windows, PR/review activity if later collected, observed active days, review participation. These are *measures of visible behavior* under an observation process.
- **Subjective attributes:** self-rated skills, motivation, teamwork quality, perceived expertise. Not directly observable in public GitHub metadata. These require separately justified instruments such as voluntary surveys or literature framing.
- **Expertise:** latent and context-dependent. It is not equal to number of commits, PRs, followers, or cluster membership. No verified expertise labels are currently available.

## Minimum dataset contract to confirm

- Population: contributors to a predefined set of public repositories; selection and exclusion criteria recorded before analysis.
- Unit: GitHub-linked account × repository × prespecified observation period. Account aliases and shared accounts are limitations.
- Collection source: GitHub REST API `List commits`; later endpoints only after a methodological update.
- Start/end timestamps: ISO-8601 instants, UTC normalization.
- Raw data: excluded from Git by default. Store only required fields; avoid commit emails and private payloads.
- Reproducibility: data manifest with endpoint, date interval, retrieval timestamp, page caps, counts and truncation warning; code tests and explicit dependencies.

## Biases and threats to validity

1. **Coverage:** pagination caps; GitHub history can change. A full page at the configured cap implies possibly incomplete records.
2. **Attribution:** users with no linked account are excluded; bot and merge handling affects the metrics.
3. **Representativeness:** a developer's work on a selected repository is not their full job, and contributions depend on role and repository norms.
4. **Sampling:** repository, time-window and popularity selection can create confounding or selection bias.
5. **Temporal leakage:** define cutoff dates before fitting features; prevent future activity from informing earlier evaluations.
6. **Developer/repository leakage:** if any supervised approach is later proposed, define group-wise and/or time-wise splits rather than random commit-row splits.
7. **Circular validity:** do not define "expertise" using commit count and then claim a model predicts expertise because it correlates with count.
8. **Privacy:** public usernames are personal data, not anonymized identifiers. Follow ITMO guidance before sharing raw data or survey data.

## Proposed baseline and evaluation

The reviewed proposal compares a W1-fitted commit-volume cutoff with two-cluster k-means, then applies both to W2. One versus repeated commits remains a descriptive reference. The [evaluation contract](research_questions.md) specifies the returning-account comparison, reporting thresholds and sensitivity checks. Industrial usefulness requires a separate outcome agreed with the client and Sergey.

**No evaluation results or experimental superiority claims exist at repository initialization.**

## Timestamp semantics checked on the fixture

The version 2 collector retains both clocks and assigns a commit to a half-open window using its UTC committer timestamp. The linked author ID supplies attribution. Integration can occur after authorship, so the recorded date can differ from the date the author wrote the change. The [preflight instructions](../README.md#replay-the-stage-3-collector-preflight) and [research log](research_log.md) describe the known-history check. Its result applies to the technical fixture.
