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

## Baseline and evaluation (not yet chosen)

Candidate: interpretable descriptive feature summaries or pre-specified rule-based grouping vs. a clustering approach. Use held-out periods or repository-level sensitivity checks for profile stability as appropriate. Internal cluster scores alone do not establish expertise validity or industrial utility. Define relevant industrial outcome/metric with Sergey before claiming measurable impact.

**No evaluation results or experimental superiority claims exist at repository initialization.**

## Timestamp semantics to validate before empirical reporting

The first collector saves Git commit **author date**, while API date filtering may follow commit timestamp semantics that differ from author date. Validate the endpoint behavior against a small known commit set and choose a consistent timestamp definition before interpreting activity by calendar day. No empirical claim should rely on this without validation.
