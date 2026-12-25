# Bounded live validation of independent reconstruction

**Stage 6E.1 · 23 December 2026.** A separate authorization covered one controlled validation of the procedure below at the [PR #24 merge](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/f7fe125249a9f4d85e67d8f7af77afdcf2e5b810). See the [execution record](../experiments/stage6e1/README.md) before considering any commands. The campaign terminated during the Flask Git check. The single attempt is spent. No repeat is authorized. The remainder preserves the original plan and the status at proposal time.

**Status on 22 December 2026.** The initial authorization covered offline validation only. The live path is implemented and unvalidated against current GitHub responses. The commands in the conditional section have not been executed. This is a separate verification proposal. It grants no new requests under v1.0, E1.0 or R1 and proposes no change to the original scientific analyses.

## Conditions before use

1. Obtain separate, recorded authorization from the author for the named operator, implementation revision, intended validation date, budget and private storage. Agree with the supervisor on the evidence required, including how to report drift. Ensure the operator can handle the minimized records under the applicable research, institutional and platform rules.
2. Use a clean, dedicated clone without historical datasets and with an unused ignored `data/reconstruction-v1/` path. Check available disk space and time for six history traversals. Ensure an independent reviewer can inspect code, dependencies and result comparison logic. Complete the [offline quick start](reproducibility.md#reviewer-quick-start).
3. Verify that the approved API version remains available and that the token has sufficient remaining quota. Supply a least-privilege GitHub token through the process environment only. Never record the token. Use verified certificate and hostname checks, the reviewed Git for Windows CA profile on Windows or system trust on Linux. Stop if trust or connectivity is uncertain. Use the existing Git HTTPS helper, which prevents redirects, URL rewriting and replacement objects. Do not query HEAD or discover new branch tips.

## Cases and bounds

| Repository | Original immutable tip | Page cap per window | REST ceiling |
| --- | --- | ---: | ---: |
| pallets/flask | `49943b5a94413a530761350f04e896f76e8d620e` | 10 | 22 |
| pytest-dev/pytest | `8b0f186316f578f82ccc844a5202e94817b1a5ae` | 10 | 22 |
| django/django | `75c356457b9c742933124e6dc2eb7422135c5c30` | 100 | 202 |
| pandas-dev/pandas | `4df45fc08a4dc25364f0c97fdf080666e8060836` | 100 | 202 |
| numpy/numpy | `7361c45161ded212b26b8183e6d31bac01336f91` | 100 | 202 |
| scikit-learn/scikit-learn | `3426b1c6a974eff135d8a36291f96203fad0a4db` | 100 | 202 |

Each project has two windows, **[2026-06-01, 2026-07-27)** and **[2026-07-27, 2026-09-21)** at midnight UTC. The [machine-readable pins](../scripts/reconstruction.json) match the recorded repository provenance. The driver fixes 100 records per page, one metadata lookup per window and one independent complete Git traversal per repository. The maximum is **852 REST calls** across twelve windows, plus at most six tree-filtered Git fetches, one per case. No extra API pass, retries, HEAD advertisements or fallback transports are proposed. This intentionally conservative one-attempt validation ceiling is independent of the exhausted historical authorization. The Git transfer size is unknown.

The original serial client counts attempts before sending and honors known waits. A transport or permission failure, rate-limit response, unknown timing, malformed response or full final page ends the attempt. An interruption can leave an incomplete reservation. Do not delete it to retry. The operator must stop and seek a new decision if an independent validation fails or cannot finish.

## Conditional commands

**Only after separate approval.** From the dedicated root with the approved environment active, the custodian would invoke the following command once. The flag is an operator acknowledgement. It cannot grant authorization.

```text
python -m scripts.reconstruct live --independent-validation-authorized
```

The [driver](../scripts/reconstruct.py) reserves the output before study traffic. A second invocation in that checkout cannot reuse the reservation. This filesystem safeguard cannot prevent a person from using another clone. The operator must respect the campaign-wide limit. All new minimized evidence remains private, including per-window manifests, SHA digests, retained records, Git proofs, events, checksums and receipts. No original archive location is used. Keep the entire failed directory, including any evidence from earlier completed cases. An interrupted or incomplete current case may have only event diagnostics.

After a complete, verified run the reviewer can rerun the analysis **offline**, with the new directory in place and the token removed.

```text
python -m scripts.reconstruct replay
```

This subsequent replay reads only the new checksummed evidence and the project checkout. It rechecks the supplied graph proof against the recorded window digests. It cannot independently redo a Git traversal without the history. The initial proposed live command performs the independent Git traversal.

## Acceptance and failure criteria

| Layer | Required agreement | On failure |
| --- | --- | --- |
| Provenance | Original dependency pins and archived source fingerprints, project reference hashes, immutable SHA, repository identity, public non-fork status and default branch. E1.0 also checks its recorded purpose, language and license metadata. | Stop on a changed case or fingerprint. Record what could not be verified. No substitution or new source receipt. |
| Coverage | One-second query padding followed by exact local UTC committer bounds. Short final page, reconciled diagnostics and zero window overlap. Complete non-shallow parent graph from the pin, no date pruning, agreement on reachable size, pre-exclusion SHA sets, timestamps and parent counts. | Save the failure or incomplete reservation. A graph match cannot override an API exclusion discrepancy. |
| Activity inputs | Frozen deduplication, date, linked numeric author and bot rules, original exclusion totals, and joint retained-input signature. Single-commit accounts remain eligible. | Flag unexpected attribution, activity or ordering drift. Investigate privately only with authorization. |
| Reproduction | Reuse the frozen per-case W1 fits before matching returners. Apply frozen W2 rules and the original ten-returner and two-per-paired-group gates. Compare original primary outputs, seed checks, merge exclusion, common returners and the four-case tally. Require the original raw E1.0 aggregate digest, disclosure-filtered reports and all S1.0 cases to match. | Preserve negative, missing and inconclusive results. Stop on any discrepancy, including numerical drift. Do not retune, switch a seed or amend a reference. |
| Independent sign-off | Record reviewer, clean revision, environment, request counts, evidence inventory, start/end times, status of each case and repeat offline result. Report agreement at each verifiable layer and what remains unobservable. | A mismatch, incomplete run or absence of an independent operator leaves independent empirical validation open. |

Any report for wider distribution requires a separate disclosure review. Publish only approved non-identifying outcomes. No live result or authorization is claimed here.
