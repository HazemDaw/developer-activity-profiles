# Stage 6B.2 · E1.0 replication infrastructure

The replication followed approved protocol [E1.0 at 95b0fe3](https://github.com/HazemDaw/developer-activity-profiles/blob/899a3b24c88a40b5b73e4ef066db530514e48b19/docs/extended_empirical_study_design.md). [Approval record](../../docs/research_log.md) · [Study contract](../../docs/extended_empirical_study_design.md) · [Original study](../README.md)

Stage 6B.2 validated the implementation with synthetic data. Its counts and scores describe the fixtures only. The [coverage report](../stage6b3b/README.md) and [empirical results](../stage6b4/README.md) document the subsequent, separately authorized work.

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

## Collection controls and recovery

The [initial acquisition](../stage6b3/README.md) consumed four eligibility requests. The approved [R1 amendment](../../docs/replication_recovery_r1.md) charged these against the original ceiling of 1,624. The [recovery](../stage6b3b/README.md) used 41 more requests. This exhausted the authorization for one recovery campaign. [Reviewer checks](../../docs/reproducibility.md) require no further collection.

The [driver](__main__.py) separates synthetic, capture and replay modes. Real capture required a clean revision, an unused destination and two explicit acknowledgements. The [transport](transport.py) used serial verified HTTPS without redirects and a 30-second connection timeout. Changes in repository eligibility required review.

- Each page held at most 100 records. A full hundredth page made coverage uncertain. The initial pass allowed 812 REST requests including eligibility and repository lookups. Each case allowed one HEAD observation and one history fetch, each with a 900-second timeout.
- The driver counted requests before transmission. For transient interruptions, server errors or confirmed throttling, the policy permitted a single retry per check or whole window after at least 60 seconds and all applicable server deadlines. A window retry began at page one with the same pin. Unknown waits stopped further REST access.
- Permission, certificate, redirect, integrity and structural failures were terminal. The private receipts preserve failed attempts. Operational success alone does not establish statistical feasibility.


## Analysis safeguards

The [offline analysis](analysis.py) shares the [Stage 6A fits and sensitivity logic](../stage6a/sensitivity.py). E1.0 injects an independent contingency-table check in place of enumerating all pairs. The original study keeps its pair-counting default. Each fit uses every eligible W1 account for that repository. W2 uses frozen W1 parameters. Selecting the common returning population never triggers a refit.

Each method needs ten returners and at least two in each paired group per window. Verify each eligible ARI against the exact rational result derived from the four cell counts and margins. For a table with n observations, the expected number of pairs together in both partitions is the product of the row and column within-group pair counts divided by n choose two. The verifier uses constant additional space. Tests compare it to explicit unordered-pair intersections and scikit-learn.

The comparison keeps seed 42 primary, evaluates seeds 0–9 on W1 alone and rebuilds both windows after excluding multi-parent commits. A verified W1 can support initialization checks when W2 fails. Incomplete pairs never receive temporal scores. The four-case tally uses exact primary directions and ties, excludes inconclusive comparisons from its eligible denominator and keeps v1.0 separate. Never infer expertise, competence, seniority or productivity from these activity partitions.

[Acquisition tests](../../tests/test_replication_acquire.py) · [History, validation and analysis tests](../../tests/test_replication_replay.py)
