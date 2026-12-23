# Reproducibility and independent review

**ITMO Master's Research Project · Stage 6E.2 · 23 December 2026**

**A fresh clone supports arithmetic verification and an offline demonstration.** The [Stage 6E.1 campaign](../experiments/stage6e1/README.md) stopped during the pinned Git step for Flask after four successful REST requests. Zero of twelve windows achieved verified coverage. Empirical reconstruction remains unconfirmed. See the [machine-readable status](../experiments/stage6e1/validation.json). The [Git transport correction](../experiments/stage6e2/README.md) passed a separate public fixture. It does not change the empirical status.

## Reviewer quick start

Use a Git clone of the review revision with Git and Python 3.11. Start in the repository root. Create a fresh environment with `python -m venv .venv`. Activate it with `.\.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` in Linux shells. Alternatively invoke the environment's Python directly. Installation requires access to the packages or a trusted wheel cache. The remaining commands need neither a network nor a GitHub token.

```text
python -m pip install -e .
python -m pip check
python -m unittest discover -s tests -v
python -m scripts.reconstruct check
python -m scripts.reconstruct demo
```

The [environment](../pyproject.toml) fixes NumPy 2.3.5, SciPy 1.16.3, scikit-learn 1.7.2, joblib 1.5.2 and threadpoolctl 3.6.0. Use the reviewed versions. Keep the Git checkout intact for provenance checks. A source ZIP lacks Git metadata. A change to a fingerprinted file should prompt investigation. Never edit a stored hash to accept local changes.

| Command | Expected result at this revision | Scope |
| --- | --- | --- |
| `pip check` via Python | No broken requirements | Package compatibility. Exact analytical pins are also checked by the reconstruction command. |
| Unit tests | 174 at Stage 6E.2 | Offline tests include synthetic transport, privacy, integrity and terminal failure scenarios. |
| `scripts.reconstruct check` | Six pins and reference hashes, 40 eligible original initialization scores, 50 supplementary initialization scores, 17 A, 17 B and 13 C temporal entries, 13 fully comparable triples | Includes repeated real populations and deliberate omissions. The command checks exact arithmetic on existing published tables. |
| `scripts.reconstruct demo` | Six invented histories, four fully eligible reference comparisons | Exercises metadata and pagination, pre-exclusion coverage against a parent graph, eligibility, three fits and sensitivities. These counts describe the fixture alone. |

The [standalone arithmetic verifier](../scripts/verify_stage6d.py) also runs as `python -m scripts.verify_stage6d` using only the standard library. The [Stage 4A](../README.md#replay-the-synthetic-stage-4a-volume-comparison) and [Stage 4B](../README.md#replay-synthetic-stage-4b-stability) exercises provide smaller file-based examples. Use fresh ignored paths for those generators. The quick start above writes no study data.

**Local independence check.** A temporary Windows clone of [the implementation revision](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/469f4d6607dc93286c062a7389891733932a8cf7) initially contained only `data/.gitkeep` under `data/`. A new Python 3.11 environment installed the pinned packages, with one successful installer retry after a transient TLS interruption. All commands above and the standalone verifier passed. This checks independence from the original directories. The project team performed the check. External reviewer acceptance remains outstanding.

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
| New reconstruction at the six stored tips | No | If validated, repeat collection, verify history, rebuild measurements and compare all reported analyses | The single campaign failed before graph verification. The attempt is spent. No further invocation is authorized. |
| Controlled replay of sealed snapshots | Yes | Audit the historical inputs, preparation and reported fits against original receipts | Locally operational. Requires custodian access, an independent operator and agreement on assessment acceptability. |
| Controlled derived-feature replay | Requires protected preparation, then only the candidate for model fitting | Reproduce W1 fitting, W2 assignments and comparison arithmetic from measures | [Private feasibility confirmed](derived_dataset_feasibility.md). No table is distributed. Original coverage, exclusions and human identity cannot be verified from these rows. |

A frozen historical replay, a fresh observation of pinned history and a reimplementation of the arithmetic answer different questions. A live match would strengthen reproducibility of the reported findings. It would leave historical account identity, independent implementation of the models and generalization to new periods unresolved.

## Reproduce the Stage 6E.1 software checks

Use a separate machine, VM or restricted user with no access to the three roots below or their backups. The project team used a restricted Windows process, a separate Python runtime, a dedicated scratch directory and a clean clone. A virtual environment isolates packages but cannot restrict file access. Check the boundary with harmless access probes before supplying credentials. The following commands select the precise revision used for validation. A private project requires approved read access.

```text
git clone --no-local https://github.com/HazemDaw/itmo-nir-developer-profiles.git itmo-review
cd itmo-review
git switch --detach f7fe125249a9f4d85e67d8f7af77afdcf2e5b810
git status --porcelain
git ls-files data
git check-ignore data/reconstruction-v1/inputs/a.json
python -m venv .venv
```

Expect a clean status, only `data/.gitkeep` tracked, and the proposed private output listed as ignored. Check the actual data directory separately for ignored files. Stop if it holds any existing evidence. Activate the environment as above. For an offline installation with a trusted wheel directory named `wheelhouse` beside the clone, use `python -m pip install --no-index --find-links ../wheelhouse -e .`. Include compatible build tools and all five pinned wheels. Otherwise use the installation command in the quick start. Run the remaining quick-start commands and `python -m scripts.verify_stage6d`.

### Conditional empirical procedure

**Stop here without fresh operator authorization.** Do not reuse the original collection or recovery commands. The [bounded plan](reconstruction_validation_plan.md) specifies how to record authorization, verify current service and quota availability, preserve evidence and stop on discrepancies. A reviewer must keep credential material out of command arguments, output, shell history, Git and persistent configuration. Use a short-lived, read-only credential provided by an approved process-level secret mechanism. Verify availability without printing it. The startup check and the HTTP transport both require access. Test any process wrapper with an invented value and mocked network first. A future operator must first obtain approval for the [supplementary plan and cumulative ledger](reconstruction_recovery_plan.md), then use the specifically approved Stage 6E.2 or later clone. The historical checkout above is unsuitable for recovery. Local Git fixture success and REST access alone cannot verify the HTTPS fetch path.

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
| Stage 6E.2 | [Windows diagnosis](../experiments/stage6e2/README.md) and [fixture](../scripts/reconstruction_git.py) | The public fixture requires Git HTTPS access and no private archives. No study reconstruction was run. The proposed recovery requires new authorization and a fresh, isolated checkout. |

Rejected author and bot records were counted during collection. The minimized historical files cannot recover discarded raw response bodies. Checksums demonstrate consistency with stored evidence and do not prove that the service was complete or that a historical attribution was correct.

## Comparison contract and drift

The [manifest](../scripts/reconstruction.json) contains the six immutable **repository tip** revisions, separate from project-development commits. They were reconciled with the Stage 5B release and verified R1 tip records. The manifest contains no individual study rows or per-account digests. Source checks bind the original package, the recovery source inventory, the protocols and analysis scripts, and published reference files. The original inventories were compared with the archived source receipts during preparation. The new checks use the same normalized source text convention. They never substitute a newly fabricated historical receipt.

One joint retained-input checksum covers the six separately keyed cases. Within a case, each retained account is replaced in memory by its rank in the numeric union of both windows. The checksum binds each selected event, its rank, recorded dates, parent count and retained author type, with consistent matching across windows. It uses no numeric account IDs in the hashed representation. The same canonical ordering tolerates response-order differences. No pooling enters any fit. The joint checksum is a consistency check, with possible confirmation risk if an observer already holds nearly all inputs. It cannot identify the original numeric IDs, certify unchanged people or distinguish a consistent relabeling preserving ranks and membership.

A commit pin fixes Git history, while the platform supplies linked author objects separately through the [commits API](https://docs.github.com/en/rest/commits/commits#list-commits). Deleted or newly associated accounts, changed email linkage, missing identifiers, account types and bot-like login suffixes can alter attribution. Repositories can move, change branch metadata or become unavailable. The [versioned endpoint](https://docs.github.com/en/rest/about-the-rest-api/api-versions) can change or retire. A complete Git graph cannot reconstruct these platform decisions. Even equal exclusion counts need not identify the same excluded accounts. Changes invisible to all retained fields and published diagnostics remain unresolved.

**Any detected discrepancy prevents a successful match.** Preserve the new evidence separately, identify the earliest failing layer and report the mismatch or incomplete case. Do not select new tips, relax gates, update the reference or describe a failed attempt as independent confirmation. The [bounded validation plan](reconstruction_validation_plan.md) describes the conditional commands and acceptance criteria. The [release checklist](public_release_checklist.md) explains remaining privacy and assessment decisions.
