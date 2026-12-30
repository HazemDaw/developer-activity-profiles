# Git transport diagnosis for independent reconstruction

**Stage 6E.2 · 23 December 2026 · Non-study validation**

Restricted Git failed at the HTTPS fetch with **Schannel `AcquireCredentialsHandle`, `SEC_E_NO_CREDENTIALS` (0x8009030E), exit 128**. Using Git's OpenSSL backend with a verified CA bundle resolved this failure on the technical fixture. Three fresh restricted processes independently verified the same complete parent graph. This is a plausible explanation for [Stage 6E.1](../stage6e1/README.md). Its original log lacked the Git diagnostic and cannot establish the historical cause.

[Aggregate observations](diagnostics.json) · [Reviewer instructions](../../docs/reproducibility.md) · [Recovery plan](../../docs/reconstruction_recovery_plan.md)

## Comparison design

Starting from [the merge of PR #25](https://github.com/HazemDaw/developer-activity-profiles/commit/2de1ee060ec9fe6c4fbcdb073894d74fa60428f7), the operator used only the [existing Spoon-Knife fixture](../../docs/data_sampling_protocol.md#record-the-default-branch-tip), `octocat/Spoon-Knife` at `d0dd1f61b33d64e29d8bc1372a94ef6a2fee76a9`. No tip refresh, study repository contact, empirical replay or model fitting occurred. The independent graph digest is a technical test value. It has no bearing on the empirical estimates.

The ordinary and restricted processes used Windows, Python 3.11.5 and Git 2.51.0.windows.1. A separate diagnostic checkout used the same isolated runtime, restricted Windows token policy, noninteractive desktop, private home and protected scratch directory as Stage 6E.1. In each restricted run, access to the original project README and all three historical archive directories was denied. The eight saved Stage 6E.1 evidence files passed their private checksum checks before and after the diagnostics.

The baseline ran the [original helper](../replication/history.py) with a local observer of subprocess outcomes. The observer replaced discarded standard error with in-memory classification and recorded only fixed categories. The Git arguments, isolation settings, timeout and graph checks were unchanged for the baseline. Each control below varied the specified setting. No token, GitHub REST call or raw error transcript was needed for the fixture.

| Test | Result | Interpretation |
| --- | --- | --- |
| Ordinary process, default scratch, original procedure | All operations passed. Three commits reachable. | The fixture and pin were available. |
| Ordinary process with restricted scratch path | Passed. | The scratch path alone did not reproduce the failure. |
| Ordinary token with the minimal process environment and same scratch path | Original, explicit Schannel and verified OpenSSL runs all passed. | Removing the usual profile environment alone was insufficient to trigger the failure. |
| Restricted process, original procedure | Two observed fetch failures, both exit 128 and the same Schannel error. | Failure was reproducible before the shallow check. |
| Explicit absolute Git executable in the restricted process | Same failure. Both environments resolved the same Git executable. | PATH selection does not explain the difference. |
| Restricted, allow the empty private global configuration | Same failure. | Disabling global configuration alone does not explain it. |
| Restricted, allow system configuration after checking for unsafe overrides, credential helper disabled | Same failure. The system configuration selected Schannel. | The default isolation policy can remain in place. |
| Restricted, force Schannel with both configuration sources disabled | Same failure. | The TLS provider failed while obtaining a security context. |
| Restricted, OpenSSL with a deliberately absent CA file | Fetch rejected, exit 128, certificate file configuration error. | Negative control with verification enabled. This does not test every invalid certificate condition. |
| Restricted, OpenSSL with the reviewed bundle | The diagnostic control and the subsequent implementation check passed. | The correction works without access to the original archives or a change to system trust. |

Microsoft documents the [Schannel credential function](https://learn.microsoft.com/en-us/windows/win32/secauthn/acquirecredentialshandle--schannel) and [status code](https://learn.microsoft.com/en-us/windows/win32/com/com-error-codes-4). The error concerns acquisition of a Windows security handle. It provides no evidence of an invalid GitHub API token, a missing Git object or a rejected server certificate. The exact Windows policy or token attribute responsible was not isolated. Ordinary operation with the same minimal environment narrows the explanation to the restricted execution context.

## Operation-level evidence

| Operation | Baseline in restricted process | Corrected transport |
| --- | --- | --- |
| Create temporary directory and access its contents | A probe could create, write, read and remove a test file. | Fresh private directory per execution. |
| Bare initialization | Passed. | Passed with an empty template. |
| HTTPS connection and certificate configuration | Schannel failed during credential acquisition. | Verified OpenSSL connection to GitHub through the pinned fetch. No second endpoint or TLS fallback. |
| Pinned fetch | Failed with `--no-tags --filter=tree:0`. | Same flags, same immutable commit, one fetch. |
| Shallow detection | Unreached. | `rev-parse --is-shallow-repository` returned `false`. |
| Parent graph | Unreached. | `rev-list --topo-order --timestamp --parents` from the pin, followed by the unchanged closed-graph validator, covered all three commits. |
| Cleanup | Temporary directory removed on failure. | Removed after each successful traversal. A cleanup error is terminal. |

### Three independent executions of the corrected implementation

The [implementation revision](https://github.com/HazemDaw/developer-activity-profiles/commit/e77f653d2cc42a05be3ccefb2fdc3e65903124cd) contains the [transport](../../scripts/reconstruction_git.py) and [offline tests](../../tests/test_reconstruction_git.py). The tested transport file matched the committed LF source, SHA-256 `71ce8a0a798d7d9aacbe58f9f14a33c868d19b2b2bd8b4e4f0c5c1c09cc96dcc`. The parent process checked the copied files before execution. Each run used a new restricted process and a fresh temporary bare repository.

| Run | Completion UTC | Exit | Reachable | Shallow | Graph and cleanup |
| --- | --- | ---: | ---: | --- | --- |
| 1 | 14:43:54 | 0 | 3 | No | Passed |
| 2 | 14:43:55 | 0 | 3 | No | Passed |
| 3 | 14:43:57 | 0 | 3 | No | Passed |

All three runs matched the ordinary baseline SHA-256 `587f7b249846fa9fa853f01d036c2844200c2cc5871103db8a2e3e005800df03`. This hashes the lexicographically sorted timestamp, commit and ordered-parent lines in ASCII, with LF after each line. Topological order and parent closure are checked before sorting. This small graph cannot establish transfer capacity or availability of other revisions.

## Correction and evidence boundaries

The new [reconstruction path](../../scripts/reconstruct.py) keeps the frozen historical helper intact. On Windows it chooses the Git installation associated with the existing trust profile, verifies the reviewed bundle digest and 150 CA entries, then selects `http.sslBackend=openssl` and `http.sslCAInfo` for the Git process. [Git documents these options](https://git-scm.com/docs/git-config/2.51.0) and the need for backend selection support in libcurl. This machine demonstrated support. Other installations need qualification. Linux uses system Git and its normal verified trust. A verified Linux live fetch was outside this Windows diagnostic.

The transport keeps HTTPS verification on. Redirects, prompts, credential helpers, lazy fetches, replacement objects and ambient Git configuration are disabled. The history process uses a minimal environment and a temporary home. The serial CLI removes its REST token during local Git checks and restores it afterwards. No certificate, system setting, original source receipt, protocol, published result or private study record was modified.

For Git-history failures the private receipt records `operation`, `exit_code`, `category` and `diagnostic`. The latter is a fixed message selected by classification. Null exit status means a process exit was unavailable or the failure occurred outside Git. A status of zero can accompany rejected output such as a shallow graph. Unknown diagnostics stop with a generic category. If cleanup also fails, the first failure is retained with a secondary flag. The CLI emits the sanitized error without reproducing Git's stderr, command line or private path.

The full offline suite passed in both Windows contexts, **174 tests** each. The 12 new tests include failure injection, TLS configuration, environment isolation, graph rejection, cleanup and safe failure reporting. The aggregate arithmetic and synthetic checks passed. The author subsequently approved the [recovery plan](../../docs/reconstruction_recovery_plan.md). The [reconstruction report](../stage6e3/README.md) records its outcome and verification limits.
