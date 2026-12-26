# Reproducibility and independent review

**ITMO Master's Research Project · Reviewer checks updated 26 December 2026**

**The project team reproduced the published numerical results without the historical private archives.** [Stage 6E.1](../experiments/stage6e1/README.md) stopped during the first pinned Git check. After the [transport correction](../experiments/stage6e2/README.md), [Stage 6E.3](../experiments/stage6e3/README.md) matched all twelve windows and the offline replay. An extra check of regenerated public 6B.4 JSON bytes failed after the reviewed replay returned. The [validation record](../experiments/stage6e3/validation.json) identifies what was verified. External operator confirmation remains open.

## Choosing a revision

Use [the academic repository](https://github.com/HazemDaw/developer-activity-profiles) for all commands below. The [revision index](revision_map.md) maps original research IDs to this repository. Historical evidence retains its original IDs, including the values checked by the acquisition verifiers. Leave those constants, the package name and the six external study pins as recorded. Use the publication ID for Git commands and record both IDs when documenting a replay.

The two checkouts below have identical tracked trees to the corresponding execution revisions. The historical instructions in those checkouts can still refer to the private development repository. Keep this guide open at `main`. If a review requires an original signature or a matching original Git object, arrange controlled access to the private record.

## Reviewer quick start

Use a Git clone of the review revision with Git and Python 3.11. Start in the repository root. Create a fresh environment with `python -m venv .venv`. Activate it with `.\.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` in Linux shells. Alternatively invoke the environment's Python directly. Installation requires access to the packages or a trusted wheel cache. The remaining commands need neither a network nor a GitHub token.

```text
python -m pip install -e .
python -m pip check
python -m unittest discover -s tests -v
python -m scripts.reconstruct check
python -m scripts.reconstruct demo
python -m scripts.verify_stage6e3
```

The [environment](../pyproject.toml) fixes NumPy 2.3.5, SciPy 1.16.3, scikit-learn 1.7.2, joblib 1.5.2 and threadpoolctl 3.6.0. Use the reviewed versions. Keep the Git checkout intact for provenance checks. A source ZIP lacks Git metadata. A change to a fingerprinted file should prompt investigation. Never edit a stored hash to accept local changes.

| Command | Expected result at this revision | Scope |
| --- | --- | --- |
| `pip check` via Python | No broken requirements | Package compatibility. Exact analytical pins are also checked by the reconstruction command. |
| Unit tests | 192 at the [reviewed revision](https://github.com/HazemDaw/developer-activity-profiles/commit/e9872b542df8ae09373c08c3ba3cce3a29bbb1f5) | The 180 tests reported at Stage 6E.3 precede the 12 publication checks. The suite uses synthetic inputs and tracked aggregates. |
| `scripts.reconstruct check` | Six pins and reference hashes, 40 eligible original initialization scores, 50 supplementary initialization scores, 17 A, 17 B and 13 C temporal entries, 13 fully comparable triples | Includes repeated real populations and deliberate omissions. The command checks exact arithmetic on existing published tables. |
| `scripts.reconstruct demo` | Six invented histories, four fully eligible reference comparisons | Exercises metadata and pagination, pre-exclusion coverage against a parent graph, eligibility, three fits and sensitivities. These counts describe the fixture alone. |
| `scripts.verify_stage6e3` | Published ledger, populations and score counts reconcile | Checks the aggregate record against prior evidence. It cannot certify private execution. |

The [standalone arithmetic verifier](../scripts/verify_stage6d.py) also runs as `python -m scripts.verify_stage6d` using only the standard library. The [Stage 4A](../README.md#replay-the-synthetic-stage-4a-volume-comparison) and [Stage 4B](../README.md#replay-synthetic-stage-4b-stability) exercises provide smaller file-based examples. Use fresh ignored paths for those generators. The quick start above writes no study data.

**Clean-clone check.** On 26 December 2026 the project team verified the commands above in a fresh Windows clone with Python 3.11.5. The clone initially contained only `data/.gitkeep` under `data/`. Both optional synthetic examples matched their tracked reports. With the [separate graphics environment](figures_and_tables.md#offline-regeneration), `python -m scripts.generate_figures --check` reproduced all 56 figure and table exports byte for byte. These exports start from published aggregates. The historical 6B.4 serialization difference and the need for independent empirical review remain as documented above.

## Optional public Git fixture

This separate command uses the network. The script accepts only the fixed technical fixture and has no study mode or repository argument. It needs no GitHub token. Use the Stage 6E.2 checkout, a private writable temporary directory and the same process isolation as the intended reviewer. Avoid storing credentials in the environment. From the project root run the following once per fresh process.

```text
python -m scripts.reconstruction_git --check-fixture
```

Require exit zero, `octocat/Spoon-Knife` at `d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9`, three reachable commits, `shallow=false`, `cleanup=passed` and SHA-256 `587f7b249846fa9fa853f01d036c2844200c2cc5871103db8a2e3e005800df03`. Compare with the [diagnostic record](../experiments/stage6e2/diagnostics.json). Three separate passing invocations in the intended environment are proposed for future qualification. A failed check ends qualification. Report only the safe operation, exit code, category and diagnostic.

Windows uses the reviewed Git for Windows installation and the [pinned trust profile](../experiments/replication/transport.py). The corrected path verifies the bundle, selects Git's OpenSSL backend per process and retains certificate verification. A changed installation, CA digest or unsupported backend requires review. Never override validation or edit a hash to accept local software. Linux uses system Git. The Windows evidence does not establish Linux live compatibility.

## What the evidence can establish

| Approach | Original private inputs required? | What an independent reviewer can establish | Limitation and status |
| --- | --- | --- | --- |
| Published JSON and aggregate checks | No | Arithmetic of reported ARIs, paired margins, omitted scores and contrasts, seed summaries and original replication tally | Operational now. A correct table can still come from incorrect assignments. |
| Synthetic reconstruction | No | Known-input coverage, control flow, exclusion, leakage, fitting and failure behavior | Operational now. It cannot establish historical observations. |
| Pinned reconstruction and its protected replay | No | The team verified six independent Git graphs against the API, rebuilt measurements and matched all analyses. A reviewer can replay the newly sealed packets under supervision. | Both live authorizations are spent. The offline replay requires controlled access to the reconstruction. It checks recorded graph proofs without fetching the histories again. |
| Controlled replay of sealed snapshots | Yes | Audit the historical inputs, preparation and reported fits against original receipts | Locally operational. Requires custodian access, an independent operator and agreement on assessment acceptability. |
| Controlled derived-feature replay | Requires protected preparation, then only the candidate for model fitting | Reproduce W1 fitting, W2 assignments and comparison arithmetic from measures | [Private feasibility confirmed](derived_dataset_feasibility.md). No table is distributed. Original coverage, exclusions and human identity cannot be verified from these rows. |

The numerical match establishes consistency with the measurements visible to these checks. Historical account identity, independent implementation of the models and generalization to new periods remain unresolved.

## Committee replay

**Recommended sequence.** First use the quick start at the reporting revision. For empirical verification, arrange a separate authorized, supervised session in which the reviewer operates the following procedure. No GitHub API credential or new retrieval is required.

1. Have the custodian prepare a private, clean Git clone at the publication counterpart of the Stage 6E.3 execution revision and an isolated Python 3.11 environment with the pinned packages. Use the same qualified Windows configuration for the closest match. Before exposing any data, check the following from the clone root.

```text
git switch --detach 0385bccc1e1b29c097d9f8a7dee7124460a8f8c1
git status --porcelain
git ls-files data
git check-ignore data/reconstruction-v1/inputs/a.json
python -m pip check
python -m scripts.reconstruct check
```

2. Require clean status, only `data/.gitkeep` tracked, the proposed file ignored, and successful checks. The reporting verifier is absent at this earlier revision. Remove credentials and block network access for the worker. Deny access to the original archives, backups and failed attempt. Confirm the restrictions before opening protected files.
3. With authorization, have the custodian verify all ten files against the separately kept SHA-256 inventory and provide a read-only copy at the actual ignored directory `data/reconstruction-v1/` in that checkout. Do not use a symlink, overwrite evidence or include the private sidecar in that directory. The inventory includes six case packets, their checksum manifest, start, receipt and match records.
4. Run `python -m scripts.reconstruct replay`. Require a zero exit from the reviewed driver and a match with 48 recorded REST requests. These are historical ledger entries. Recheck the file inventory independently. On any failure stop, retain the evidence privately and report the failing layer. No collection fallback is permitted.
5. Have the reviewer record the checkout, dependencies, input integrity, command, status and limitations. Export only approved aggregate findings. This command checks the sealed evidence and numerical results. The separate 6B.4 public byte assertion was a local diagnostic outside the driver. Its failure remains in the [technical report](../experiments/stage6e3/README.md#offline-replay-and-exactness).

The custodian must authorize any protected session separately. Authorization for Stage 6E.3 did not authorize public distribution, a third campaign or an independent reviewer's access.

## Reproduce the Stage 6E.1 software checks

Use a separate machine, VM or restricted user with no access to the three roots below or their backups. The project team used a restricted Windows process, a separate Python runtime, a dedicated scratch directory and a clean clone. A virtual environment isolates packages but cannot restrict file access. Check the boundary with harmless access probes before supplying credentials. The following commands select the publication counterpart of the Stage 6E.1 execution revision. A private project requires approved read access.

```text
git clone --no-local https://github.com/HazemDaw/developer-activity-profiles.git itmo-review
cd itmo-review
git switch --detach 3bb2610a2136bb8ffbdd9ad52cfc9f331e73bb23
git status --porcelain
git ls-files data
git check-ignore data/reconstruction-v1/inputs/a.json
python -m venv .venv
```

Expect a clean status, only `data/.gitkeep` tracked, and the proposed private output listed as ignored. Check the actual data directory separately for ignored files. Stop if it holds any existing evidence. Activate the environment as above. For an offline installation with a trusted wheel directory named `wheelhouse` beside the clone, use `python -m pip install --no-index --find-links ../wheelhouse -e .`. Include compatible build tools and all five pinned wheels. Otherwise use the installation command in the quick start. Run the tests, `scripts.reconstruct check`, `scripts.reconstruct demo` and `python -m scripts.verify_stage6d`. The 6E.3 verifier is absent here.

### Conditional empirical procedure

**Historical procedure only. Both authorizations have been consumed.** The [first plan](reconstruction_validation_plan.md) and [supplementary plan](reconstruction_recovery_plan.md) together account for two campaigns, 52 study REST attempts and seven charged Git cases. The following records the reviewed procedure for audit. No further live execution is authorized. The Stage 6E.1 checkout above predates the transport correction. Use the [committee replay](#committee-replay) for review.

1. With the separately approved clean environment and an unused evidence location, invoke `python -m scripts.reconstruct live --independent-validation-authorized` exactly once. Record times, revision and counts privately. Never switch pins or initiate an automatic retry. On any failure preserve the private attempt and stop. A pre-reservation failure may have only a launcher log.
2. Only on a complete match, remove the credential and disconnect network access. From the same clean checkout run `python -m scripts.reconstruct replay`. Require a second match, the same request ledger and unchanged evidence inventory. The replay makes no study requests.
3. Certify the evidence layers separately. Compare the independent Git and API window digests and historical audits, then the joint input signature. Require exact parsed report equality for the original, sensitivity and supplementary outputs, including absent scores. Confirm the canonical raw E1 digest and the disclosure-filtered reports. Record the distinction between file bytes, numeric equality and unobservable historical account identity. Obtain independent operator sign-off. Never attach packets or private diagnostics to GitHub.

## Pipeline and private dependencies

| Stage and contract | Tracked evidence | Protected input or state needed for exact replay |
| --- | --- | --- |
| Original acquisition and preparation under [v1.0](empirical_study_design.md) | [Two pins, acquisition counts and selection](../experiments/stage5b_v1.json), [pinned coverage](../experiments/stage5c/coverage.json) | `data/stage5b-v1/`, 31 inventory entries plus `SHA256SUMS`. Tip advertisements, original source and run records, four minimized JSONL windows, manifests, checksums and derived files are private. Historical independent coverage evidence includes the earlier pinned history/API checks. The public coverage summary alone cannot regenerate the original response. |
| [Stage 5C](../experiments/stage5c/README.md) and [Stage 6A](../experiments/stage6a/README.md) | Original threshold and two-coordinate outputs, full and filtered comparisons, common samples, seed tables and report digests | The same Stage 5B root. `data/stage5c-v1/` and `data/stage6a/` are output locations. Prior generated runs are unnecessary for a new sealed-input replay. The legacy Stage 5C source-byte verifier requires LF files. Stage 6A normalizes tracked source line endings only. |
| [E1.0](extended_empirical_study_design.md) and [E1.0-R1](replication_recovery_r1.md) | [Failed attempt](../experiments/stage6b3/README.md), [transport diagnosis](../experiments/stage6b3a/README.md) and [recovery coverage](../experiments/stage6b3b/coverage.json) | Both `data/extended-e1/e1-stage6b3-20261220/` and `data/extended-e1/e1-stage6b3-r1/`. The 14 and 51 files preserve separate ledgers, failure evidence, checksums, verified pins, request events, private pre-exclusion digests, graph proofs, manifests and retained records. Four failed calls plus 41 recovery calls remain the historical ledger. The original source revision is required for the initial failure verifier. No acquisition driver should be restarted. |
| [Stage 6B.4](../experiments/stage6b4/reproduction.md) | Four independent replication cases, original tally and disclosure-filtered sensitivities | Both sealed directories and the pinned dependency/source inventory. The original verifier also takes two fresh replay directories with private assignments, full centers, checksums and receipts. Private backups support recovery and are unnecessary for normal offline replay. |
| [S1.0](supplementary_component_protocol.md) and [Stage 6D](../experiments/stage6d/reproduction.md) | Post-hoc log-volume control, all three contrasts, gates and sensitivities | All three historical archive roots for the original driver. It validates earlier A and C outputs before accepting B. `data/stage6d/` holds fresh outputs. The independent pathway below instead supplies verified reconstructed windows to the frozen comparison functions. |
| Stage 6E | [Manifest](../scripts/reconstruction.json), [source checks](../scripts/reconstruction_checks.py), [reconstruction driver](../scripts/reconstruct.py) | No historical paths for check, demo or the fresh acquisition path. A successful authorized acquisition creates its own ignored evidence directory. Its subsequent offline replay depends only on that new evidence and the tracked project. The [private feasibility verifier](../scripts/verify_derived.py) intentionally uses the three original roots. |
| Stage 6E.1 | [Incident and aggregate evidence](../experiments/stage6e1/README.md) | The separate restricted clone has an incomplete reservation. Retain the protected start and failure records, private logs and local integrity sidecar. There is no replayable input inventory. Do not remove the reservation or rerun acquisition. |
| Stage 6E.2 | [Windows diagnosis](../experiments/stage6e2/README.md) and [fixture](../scripts/reconstruction_git.py) | The public fixture requires Git HTTPS access and no private archives. No study reconstruction was run. The later recovery used a separate checkout. |
| Stage 6E.3 | [Recovery and byte-level limits](../experiments/stage6e3/README.md) | The fresh restricted clone has its own ignored evidence directory. Keep both that directory and the separate private integrity inventory protected. A clean clone alone supports the aggregate verifier. |

Rejected author and bot records were counted during collection. The minimized historical files cannot recover discarded raw response bodies. Checksums demonstrate consistency with stored evidence and do not prove that the service was complete or that a historical attribution was correct.

## Comparison contract and drift

The [manifest](../scripts/reconstruction.json) contains the six immutable **repository tip** revisions, separate from project-development commits. They were reconciled with the Stage 5B release and verified R1 tip records. The manifest contains no individual study rows or per-account digests. Source checks bind the original package, the recovery source inventory, the protocols and analysis scripts, and published reference files. The original inventories were compared with the archived source receipts during preparation. The new checks use the same normalized source text convention. They never substitute a newly fabricated historical receipt.

One joint retained-input checksum covers the six separately keyed cases. Within a case, each retained account is replaced in memory by its rank in the numeric union of both windows. The checksum binds each selected event, its rank, recorded dates, parent count and retained author type, with consistent matching across windows. It uses no numeric account IDs in the hashed representation. The same canonical ordering tolerates response-order differences. No pooling enters any fit. The joint checksum is a consistency check, with possible confirmation risk if an observer already holds nearly all inputs. It cannot identify the original numeric IDs, certify unchanged people or distinguish a consistent relabeling preserving ranks and membership.

A commit pin fixes Git history, while the platform supplies linked author objects separately through the [commits API](https://docs.github.com/en/rest/commits/commits#list-commits). Deleted or newly associated accounts, changed email linkage, missing identifiers, account types and bot-like login suffixes can alter attribution. Repositories can move, change branch metadata or become unavailable. The [versioned endpoint](https://docs.github.com/en/rest/about-the-rest-api/api-versions) can change or retire. A complete Git graph cannot reconstruct these platform decisions. Even equal exclusion counts need not identify the same excluded accounts. Changes invisible to all retained fields and published diagnostics remain unresolved.

**Any detected discrepancy prevents a successful match.** Preserve the new evidence separately, identify the earliest failing layer and report the mismatch or incomplete case. Do not select new tips, relax gates, update the reference or describe a failed attempt as independent confirmation. The [bounded validation plan](reconstruction_validation_plan.md) describes the conditional commands and acceptance criteria. The [release checklist](public_release_checklist.md) explains remaining privacy and assessment decisions.
