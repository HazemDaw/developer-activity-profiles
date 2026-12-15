# Synthetic checks and study status

The student froze [study protocol v1.0](../docs/empirical_study_design.md) on 2026-12-15 for the Research Project. No study-window data were collected or inspected during the freeze. These examples test software with invented records.

| Offline check | Replay instructions | Expected aggregate |
| --- | --- | --- |
| Stage 4A volume cutoff | [Generate and compare](../README.md#replay-the-synthetic-stage-4a-volume-comparison) | [Synthetic volume report](stage4a_synthetic_report.json) |
| Stage 4B frozen assignment and ARI | [Generate and compare](../README.md#replay-synthetic-stage-4b-stability) | [Synthetic stability report](stage4b_synthetic_report.json) |

Run from the repository root with the pinned dependencies. Reuse each generated pair with a fresh output name for the second run. Compare the JSON bytes to each other and to the corresponding example. The full offline suite checks these replays. The synthetic seven-day windows are independent of the two 56-day study windows.

Keep generated snapshots, manifests and account-level tables under ignored `data/`. Publish only reviewed, non-identifying aggregates. The initialization and merge-exclusion analyses in the protocol await separate implementation. No empirical analysis is implied by these checks.
