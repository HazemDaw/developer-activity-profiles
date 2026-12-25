# Stage 6B.2 · E1.0 replication infrastructure

The replication followed approved protocol [E1.0 at 95b0fe3](https://github.com/HazemDaw/itmo-nir-developer-profiles/blob/95b0fe3c269d107026da29501b7c6141444381df/docs/extended_empirical_study_design.md). [Approval record](../../docs/research_log.md) · [Study contract](../../docs/extended_empirical_study_design.md) · [Original study](../README.md)

**Historical Stage 6B.2 instructions.** Only offline synthetic validation was authorized at this milestone. No new repository tips, histories or observations are needed. Real acquisition and empirical analysis require separate authorization from the author. None of the synthetic counts or scores is scientific evidence about the four projects.

## Run the offline regression

Use Python 3.11 or 3.12, Git and the [pinned packages](../../pyproject.toml) from a Git checkout. Run at the repository root in an activated environment. On Windows PowerShell use the following commands with fresh names.

```powershell
$env:LOKY_MAX_CPU_COUNT = "1"
python -m unittest discover -s tests -v
python -m experiments.replication synthetic fixture-01
python -m experiments.replication replay fixture-01 fixture-02 --synthetic
```

The [fixture](synthetic.py) uses the case configuration to route in-memory requests. Its records, SHA values, linked accounts and parent graphs are invented. The first command after the tests creates an archive and runs two passes. The second runs two more against the same archive. Neither path invokes the live adapters. Existing destinations are refused.

On 20 December 2026 all four passes produced byte-identical aggregate JSON and four identical private feature and assignment audits per pass across replays. Synthetic aggregate SHA-256 was `69590f8330a1f26d69420a3ec50749fa75921594ebb81412dc4d619afc2f09aa`. This digest belongs to the synthetic fixture only. Timestamped operational receipts vary. No archive or report from this fixture belongs in the paper's results.

## Archive and verification

All outputs stay in ignored `data/extended-e1/`. The example above writes `fixture-01/capture/`, `fixture-01/replay/` and `fixture-02/`. Preserve failed attempts and original checksums privately. Never publish those directories, credentials, request logs, individual assignments or pre-exclusion digests.

| Component | Evidence and checks |
| --- | --- |
| [Configuration](config.py) | Four fixed case names and numeric IDs, eight exact windows, fixed budgets, approved revision and protocol digest. Run receipts record the local Git revision, source hashes, package versions, Python version, command and UTC times. |
| [Acquisition](acquire.py) | Each case keeps its eligibility check, saved symbolic HEAD and SHA, each window attempt in a separate directory, request ledger, minimized JSONL, v2 manifest, independent coverage evidence and status. Attempts include sanitized errors and exit codes. |
| [History](history.py) | One temporary bare fetch at the recorded pin for both windows. Traverse the full non-shallow parent graph in topological order without date pruning. Compare retained timestamps and parent counts. Compare both pre-exclusion sets by count and SHA-256 of sorted unique lowercase SHAs, one per LF-terminated line. Bots and unlinked authors enter this digest before identity exclusions. |
| [Validation](verify.py) | Verify inventory checksums, identity, tip, query, attempt order, page arithmetic, exclusions, bounds, row schema, digests and non-overlap. Short pagination alone cannot prove coverage. Keep the affected case inconclusive when evidence is missing. Other cases remain independently evaluable. |
| [Replay](replay.py) | Check inputs before and after each pass. Compare both output inventories, including private rows, before recording a successful receipt. A changed input, source mismatch or unequal replay blocks a clean release. Back up the original checksum inventories separately. Local checksums detect corruption but do not authenticate the archive against deliberate replacement. |

## Collection controls for a later authorized stage

**Update after Stage 6B.3.** The [failed collection](../stage6b3/README.md) spent four eligibility requests. The limits below describe the original full campaign. The current driver reserves those four, requires the [proposed R1 controls](../../docs/replication_recovery_r1.md) and rejects a fresh full-budget run. Follow the [fixed non-study diagnostic](../stage6b3a/README.md#reproduce-the-safe-check) for TLS checks only. R1 was subsequently approved by the author. The [single campaign](../stage6b3b/README.md) and [offline replication](../stage6b4/README.md) are complete. Never restart acquisition. See the [current review procedure](../../docs/reproducibility.md).

The [driver](__main__.py) separates synthetic, capture and replay modes. Real capture now requires a clean revision, a fixed unused destination and both explicit authorization switches. These switches record operator acknowledgements. They cannot confer permission. Stage 6B.2 did not run live capture. A future acquisition must remain separate from empirical analysis.

- The [transport](transport.py) uses serial verified HTTPS, no redirect following and a 30-second connection timeout. Optional authentication comes from the local environment. A metadata change, including an unexpected branch, license identifier or project-description change affecting the purpose check, stops the affected acquisition for review.
- Use 100 rows per page and 100 pages per window. A full page 100 is terminal and possibly truncated. The first pass allows 812 REST requests including eligibility and repository lookups. The hard ceiling is 1,624 across all attempts. The separate Git operations permit one HEAD observation and one history fetch per case, each with a 900-second subprocess timeout. Transfer sizes remain unknown.
- Count requests before sending. Wait before quota exhaustion. Retry transient interruptions, 5xx or confirmed throttling at most once per check or whole window after at least 60 seconds and all applicable server deadlines. Restart from page 1 using the same pin. No stitching or repinning. Unknown required waits stop further REST requests. Permission, certificate, redirect, integrity and structural failures receive no retry.
- A nonzero capture or replay status requires inspection of the private receipts. Preserve every failed attempt. Never restart a failed study under a new name to evade the budget. A case may be statistically inconclusive even when its operational checks pass. Record unresolved acquisition issues before interpreting results.

## Analysis safeguards

The [offline analysis](analysis.py) shares the [Stage 6A fits and sensitivity logic](../stage6a/sensitivity.py). E1.0 injects an independent contingency-table check in place of enumerating all pairs. The original study keeps its pair-counting default. Each fit uses every eligible W1 account for that repository. W2 uses frozen W1 parameters. Selecting the common returning population never triggers a refit.

Each method needs ten returners and at least two in each paired group per window. Verify each eligible ARI against the exact rational result derived from the four cell counts and margins. For a table with n observations, the expected number of pairs together in both partitions is the product of the row and column within-group pair counts divided by n choose two. The verifier uses constant additional space. Tests compare it to explicit unordered-pair intersections and scikit-learn.

The comparison keeps seed 42 primary, evaluates seeds 0–9 on W1 alone and rebuilds both windows after excluding multi-parent commits. A verified W1 can support initialization checks when W2 fails. Incomplete pairs never receive temporal scores. The four-case tally uses exact primary directions and ties, excludes inconclusive comparisons from its eligible denominator and keeps v1.0 separate. Never infer expertise, competence, seniority or productivity from these activity partitions.

[Acquisition tests](../../tests/test_replication_acquire.py) · [History, validation and analysis tests](../../tests/test_replication_replay.py)
