# Independent reconstruction validation

**23 December 2026 · Stage 6E.1 · Technical validation by the project team with Codex assistance**

**Outcome. Independent empirical reconstruction remains unverified.** The one authorized campaign stopped in the Git history step for Flask. Four study REST requests succeeded, one pinned fetch was launched, and no graph traversal or empirical replay completed. No other case was contacted. The available evidence supports a technical failure before comparison. It cannot establish agreement or disagreement with the historical estimates. No external reviewer has signed off.

[Machine-readable record](validation.json) · [Reviewer instructions](../../docs/reproducibility.md) · [Plan and pins](../../docs/reconstruction_validation_plan.md) · [Release assessment](../../docs/public_release_checklist.md)

## Procedure and controls

The authorization covered one bounded campaign after [PR #24](https://github.com/HazemDaw/developer-activity-profiles/commit/3bb2610a2136bb8ffbdd9ad52cfc9f331e73bb23). The procedure uses [the reviewed merge](https://github.com/HazemDaw/developer-activity-profiles/commit/3bb2610a2136bb8ffbdd9ad52cfc9f331e73bb23) unchanged. The [authorization log](../../docs/research_log.md) records the scope. Supervisor acceptance of the evidence remains a separate decision.

| Check | Observation |
| --- | --- |
| Source and storage | A fresh single-branch clone used Git transport from the synchronized checkout without local object sharing. Its remote was removed. The revision was clean, the only initial data path was `data/.gitkeep` and the unused `data/reconstruction-v1/` path was ignored. At final preflight 34,949,877,760 bytes were free. |
| Isolation | A [restricted Windows access token](https://learn.microsoft.com/en-us/windows/win32/api/securitybaseapi/nf-securitybaseapi-createrestrictedtoken) imposed a second file access check. The new runtime, home and temporary directories were separate. An open of the old checkout's README and directory-open probes of all three original archive roots returned access denied. No protected files were used. This is a local process boundary on the same host. |
| Software | Python 3.11.5, OpenSSL 3.0.9 and Git 2.51.0.windows.1. PyPI connections ended early. Installation from cached wheels with the index disabled passed `pip check` and all five [analytical pins](../../pyproject.toml). An offline Git fixture required a restricted temporary path outside the profile. All 159 tests at the validation revision then passed. |
| Transport | Certificate and hostname checks enabled. The reviewed Git for Windows bundle passed its SHA-256 check with 150 CAs. One authenticated non-study quota check returned HTTP 200 with 4,999 of 5,000 available. The [version schedule](https://docs.github.com/en/rest/about-the-rest-api/api-versions) listed the configured 2022-11-28 REST version. This did not test a study endpoint. |
| Controls | The six pins, dependencies and four fingerprint groups in the [manifest](../../scripts/reconstruction.json) passed the [source checks](../../scripts/reconstruction_checks.py). The offline demonstration validated six invented histories, four with fully eligible comparisons. |

## Initial launcher error before reservation

The private launcher log spans **14:10:17–14:10:18 UTC**. The project-specific launcher removed the credential from the child environment during initialization to prevent inheritance by Git. It planned to make it available only during authenticated GETs to the approved URLs. The [driver](../../scripts/reconstruct.py) requires its presence earlier, before output reservation. That check raised `ValueError` and the process exited with status 1. The source was clean. The credential guard in the local launcher caused the failure. There was no study HTTP response, TLS rejection, coverage mismatch or observed attribution drift from which to draw a scientific conclusion.

The local process log was retained outside Git. It contained zero study send events and zero Git fetch or traversal events. The isolated data directory still held only its placeholder. No start, failure, receipt or match file was created because the campaign function was never entered. No receipt was synthesized. An absent reservation alone does not grant another invocation.

## Authorized campaign and stopping point

After reviewing this incident, the author explicitly authorized correction of the launcher and execution of the single campaign. The operator preserved the original log and used the same clone. The operator used the existing GitHub sign-in via the local credential manager. Its underlying authorization was not verified as fine-grained. The launcher made the credential available during the startup check and the allowlisted API requests. It withheld the credential from Git and rejected other request paths. An offline test with an invented credential and mocked HTTP responses passed. The driver, its source checks, endpoints, TLS verification, request caps and study definitions were unchanged.

The driver reserved its ignored output at **14:23:14.418357 UTC** and recorded failure at **14:23:16.825254 UTC** on 23 December. The private event sequence and the local operation log agreed.

| Flask step | Evidence | Conclusion |
| --- | --- | --- |
| W1 | Requests 1 and 2, both HTTP 200 | Metadata and a single commit page passed the acquisition checks. |
| W2 | Requests 3 and 4, both HTTP 200 | Metadata and a single commit page passed the acquisition checks. The in-memory pre-exclusion SHA sets passed the disjointness check before Git was called. |
| Pinned Git | One `fetch` launch, no `rev-list` launch, `CalledProcessError` | A Git subprocess exited unsuccessfully. The [helper](../../experiments/replication/history.py) suppresses standard error. The log cannot distinguish failure of the fetch itself from the following shallow-history check. No matching Windows application crash event was found in the incident interval. The root cause is unknown. |
| Case completion | The [driver](../../scripts/reconstruct.py) saves a packet only after the history check. Only the start and failure records exist. | No graph proof, saved window rows, sealed input inventory or match receipt. The driver stopped before pytest, Django, pandas, NumPy and scikit-learn. |

The two REST windows reached the history step. Neither is verified. In particular, HTTP success alone does not establish agreement on reachable commits, coverage, retained counts or linked accounts. The partial observations were not recovered from memory or reconstructed from the historical summaries. A local checksum sidecar covers the start and failure records and six private process logs. All eight SHA-256 checks passed twice. This protects the available incident evidence. It does not substitute for the missing case inventory.

## Resource ledger

| Resource | Authorized maximum | Used for reconstruction |
| --- | ---: | ---: |
| Controlled campaign | 1 | 1 reserved, failed on the first case |
| Study REST requests | 852 | 4, all HTTP 200 |
| Pinned Git traversals | 6 | 1 case charged, 0 graph walks started |
| Automatic retries | 0 | 0 |

The quota check, university project administration, release audit and CI are separate from the six-case acquisition ledger. The original acquisition ledgers remain unchanged. The attempt is spent. The unused numerical capacity does not authorize resumption. No retry, alternative transport, new pin, other case or model run followed the stop.

## Comparison targets

These are **historical references only** from [Stage 5B](../stage5b_v1.json), [5C coverage](../stage5c/coverage.json) and [6B.3b](../stage6b3b/coverage.json). Paired counts are W1 / W2, using UTC committer time in [2026-06-01, 2026-07-27) and [2026-07-27, 2026-09-21). Verified inputs are unavailable for all twelve windows. In the JSON, `null` denotes no independently verified value. A zero in the resource ledger denotes measured non-use.

| Repository | Reachable | Before exclusions | Retained | Eligible accounts | Returning |
| --- | ---: | ---: | ---: | ---: | ---: |
| pallets/flask | 5566 | 1 / 17 | 1 / 17 | 1 / 3 | 1 |
| pytest-dev/pytest | 18027 | 171 / 207 | 143 / 177 | 32 / 30 | 10 |
| django/django | 35209 | 173 / 136 | 171 / 133 | 54 / 48 | 17 |
| pandas-dev/pandas | 40166 | 409 / 576 | 377 / 547 | 62 / 73 | 13 |
| numpy/numpy | 42794 | 385 / 518 | 349 / 486 | 63 / 54 | 21 |
| scikit-learn/scikit-learn | 34305 | 169 / 142 | 169 / 142 | 52 / 43 | 19 |

## Evidence by layer

| Layer | Result and limit |
| --- | --- |
| Byte equivalence | Software and reference fingerprints matched under their documented serialization and line-ending rules. Historical raw API bytes, receipt bytes and numeric identities cannot be certified from a new acquisition. No new input checksum or regenerated empirical output digest exists. |
| Coverage and populations | No independent graph or historical comparison of UTC timestamps, parents, overlap, exclusion categories, eligible or returning accounts was possible. The planned digest compares the newly retrieved pre-exclusion set with the independent pinned graph. Published counts alone cannot prove equality with a private historical set. |
| Numerical verification | The offline checks verified 17 A, 17 B and 13 C eligible temporal entries, 13 complete triples, 40 original and 50 supplementary initialization entries. These are counts of published comparisons, including repeated samples. They establish arithmetic consistency only. |
| End-to-end reproduction | Primary fits and transitions, merge exclusion, common-returner comparisons, initialization, the E1 tally and digest, and the S1 supplement all remain unevaluated on fresh inputs. No historical value was used to fill a missing result. |
| Metadata | A pin fixes the reachable graph. Author linkage, deleted accounts, bot classification and repository metadata can change. Flask passed the repository metadata gate twice. The evidence cannot establish whether author linkage changed, and the remaining five repositories were never queried. The joint signature can detect many changes in retained observations and matching, while rank-preserving identity changes can go undetected. |

## Implications for review

Do not infer a TLS problem, inaccessible pin, permission error or mutable account discrepancy from the recorded exception. A future technical review should first exercise the exact Git helper in an equivalent isolated environment on a non-study fixture. Consider a separately reviewed, sanitized diagnostic that records which Git operation failed, its exit status and a bounded error category. Avoid raw command lines, server text and credential-bearing traces. No future attempt is authorized by this recommendation.

The historical conclusions remain unchanged. For independent assessment, prioritize a controlled read-only review of the sealed inputs if acceptable to ITMO. Keep the public-facing arithmetic checks and synthetic examples available for code review. No data or license grant accompanies this report.
