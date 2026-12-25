# Controlled reconstruction of the six pinned histories

**Stage 6E.3 · 23 December 2026 · Project-team technical validation**

The isolated worker reconstructed all twelve observation windows without the original archives. The reviewed comparison passed during acquisition and again in a separate offline process. All eligible estimates, non-estimates and reasons matched the published analyses. **An additional check of public JSON bytes failed after the offline comparison returned.** The evidence supports numerical reproduction and the specific digest matches below. A claim of universal file identity would exceed this evidence. No external reviewer has certified this run.

[Aggregate record](validation.json) · [Reviewer instructions](../../docs/reproducibility.md) · [Authorization and prior exposure](../../docs/research_log.md) · [Recovery plan](../../docs/reconstruction_recovery_plan.md)

## Authority and preflight

The recovery authorization covered [revision a74c5b7](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/a74c5b7c3809d90cb59d0effb872acf5a885f21c) and one additional campaign. The execution checkout was [PR #26's merge](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/5b1b9b5daa4b7d9e1ce3977ed22dfef0964d4293), with the same Git tree and unchanged [transport](../../scripts/reconstruction_git.py) and [driver](../../scripts/reconstruct.py). [Approval commit beb3762](https://github.com/HazemDaw/itmo-nir-developer-profiles/commit/beb3762b24566c405f892c801f0adf9814781e7a) preceded study access. The team knew the original outcomes and [previous failure](../stage6e1/README.md). This validation adds no independent scientific sample.

| Prerequisite | Evidence before reservation |
| --- | --- |
| Separation | Fresh clean Windows clone with no shared object store, alternate objects or remote, dedicated runtime and temporary storage. Only `data/.gitkeep` initially present. The reservation path was absent and ignored. Ten access probes under the restricted process identity denied access to the development checkout, historical inputs, backups and prior validation evidence. A custodian checked the eight prior incident files separately. |
| Software | Python 3.11.5, five pinned analytical dependencies, dependency check, [manifest](../../scripts/reconstruction.json), four source and reference fingerprints, six pins, 174 tests, published arithmetic including the standalone S1 check and six synthetic histories passed. Available space was 33,187,573,760 bytes. |
| HTTPS and Git | Python OpenSSL 3.0.9 and Git 2.51.0.windows.1 with the reviewed Git for Windows trust bundle. Certificate and hostname verification retained. Three fresh restricted [fixture runs](../stage6e2/README.md) at 16:52:03–05 UTC matched the three-commit graph digest, non-shallow status and cleanup checks. |
| API | Mocked handoff before use. Dedicated fine-grained credential, public read only with no added permissions as reported by the author. One non-study quota check returned HTTP 200 and 4,999 of 5,000 core requests available. The response indicated about 28 hours to expiry, longer than the author's one-day estimate. The plan required short life and read access. Quota does not independently establish the full grant. The worker restricted requests and kept the credential out of Git. |

## Resource accounting

The campaign began at 16:56:33 UTC, sealed its receipt at 16:58:21 and recorded the match at 16:58:24. All twelve metadata requests and 36 commit pages returned HTTP 200. No retry, tip discovery or alternative source was used. Fixture runs and the quota probe are non-study checks. The original acquisition ledgers remain separate.

| Resource | Failed 6E.1 | Recovery | Additional limit | Cumulative | Cumulative limit |
| --- | ---: | ---: | ---: | ---: | ---: |
| Campaigns | 1 | 1 | 1 | 2 | 2 |
| Study REST attempts | 4 | 48 | 852 | 52 | 856 |
| Pinned Git cases charged | 1 | 6 | 6 | 7 | 7 |
| Automatic retries | 0 | 0 | 0 | 0 | 0 |

Six graph walks completed. The prior failed fetch still consumes one case. Both campaign authorizations are spent. Unused request capacity permits no further activity.

## Coverage and populations

W1 was [2026-06-01, 2026-07-27) and W2 was [2026-07-27, 2026-09-21), UTC. The six [fixed repository tips](../../scripts/reconstruction.json) and original 100-record pages with limits of 10 or 100 pages per window were retained. Each complete non-shallow parent graph was traversed once. Before exclusion, the independent Git and API window sets agreed, including counts, SHA digests, commit times and parent counts. Cross-window intersection was empty. Retained rows were checked again against the window bounds, snapshot hashes and exclusion accounts.

The table reports **matched published references** from [the prior record](../stage6e1/validation.json), [original coverage](../stage5c/coverage.json), [replication coverage](../stage6b3b/coverage.json) and [analysis populations](../stage6d/results.json). The reviewed driver verified those quantities through the coverage and result comparisons. The additional wrapper stopped before its separate table export. Paired entries give W1 / W2.

| Repository | Reachable | API pages | Before exclusion | Retained | Eligible accounts | Returning |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| pallets/flask | 5566 | 1 / 1 | 1 / 17 | 1 / 17 | 1 / 3 | 1 |
| pytest-dev/pytest | 18027 | 2 / 3 | 171 / 207 | 143 / 177 | 32 / 30 | 10 |
| django/django | 35209 | 2 / 2 | 173 / 136 | 171 / 133 | 54 / 48 | 17 |
| pandas-dev/pandas | 40166 | 5 / 6 | 409 / 576 | 377 / 547 | 62 / 73 | 13 |
| numpy/numpy | 42794 | 4 / 6 | 385 / 518 | 349 / 486 | 63 / 54 | 21 |
| scikit-learn/scikit-learn | 34305 | 2 / 2 | 169 / 142 | 169 / 142 | 52 / 43 | 19 |

Of 2,904 in-window commits before exclusion, 2,712 were retained. One retained commit qualified an account. Counts and matches are repository-local. The joint signature binds retained events, account ranks across both windows, dates, types and parent counts. No discrepancy was detected in the checked repository metadata, attribution diagnostics or signature. Neither the old private pre-exclusion sets nor the old raw responses were opened. Historical reachability and exclusion counts are comparable. The fresh SHA-set comparison is between Git and the API. Rank-preserving relabeling, changes to excluded identities and unobserved account metadata can remain invisible.

## Analytical reconciliation

Fitting used eligible W1 accounts only. W2 used frozen parameters. The original seeds, preprocessing and minimum of ten returning accounts with two members per paired group on both sides were preserved. The [primary results](../stage5c/README.md), [original sensitivities](../stage6a/README.md), [extended replication](../stage6b4/README.md) and [post-hoc comparison](../stage6d/README.md) were checked at their original precision. The last comparison adds B (log-count K-Means) to A (volume threshold) and C (two-coordinate K-Means).

| Matched outputs | Eligible | Intentionally absent |
| --- | ---: | ---: |
| Temporal ARIs, 24 populations × three methods | 47 (A 17, B 17, C 13) | 25 |
| Paired differences | 43 (B−A 17, C−B 13, C−A 13) | 29 |
| W1 seed comparisons against 42, seeds 0–9 | 90 (C 40, B 50) | 30 |

The 24 populations include each original and merge-excluded case plus both assignments restricted to their common returners. No refit on the intersection occurred. Thirteen triples supported all three differences. These repeated populations are dependent. Flask remained inconclusive. Pytest dropped from ten to nine returners after exclusion. The pandas C comparison remained ineligible. A scheduled comparison without a W1 model counts as absent. Seed agreement concerns W1 initialization alone. The result changes no conclusion about temporal agreement, professional expertise or subjective attributes.

## Offline replay and exactness

After the live process released its credential, a fresh credential-free worker ran `python -m scripts.reconstruct replay`. Its process controls denied Python network and DNS operations and allowed only local Git provenance checks with Git transport and lazy fetching disabled. Socket and resolution probes were denied. This was process-level isolation. The reviewed command returned a match. Its printed count of 48 came from the recorded ledger. Replay made zero new requests.

| Evidence layer | Result |
| --- | --- |
| Provenance | The normalized package, recovery sources, protocols and analysis, and reference fingerprints matched the frozen manifest. Receipt inventory and pinned dependencies matched on replay. |
| Sealed reconstruction | Input checksums verified before and after the reviewed replay. A separate inventory confirmed unchanged bytes for all ten private files (570,696 bytes), including the start record, receipt and match. No comparison to the bytes of historical private archives was made. |
| Canonical raw E1 report | Exact SHA-256 match to [the pre-existing constant](../../scripts/stage6d.py) `681caed4faafaf609196d9f5af662699ccfecf3e510a89d8158727d06a40e7eb`. This binds the canonical unfiltered analytical report, distinct from GitHub response bytes. |
| Parsed comparisons | Exact Python structure and numeric equality for both 5C reports, 6A, the disclosure-filtered 6B.4 report and all six S1 case objects. No tolerance adjustment. |
| Extra public byte assertion | After driver success, the local observer serialized the filtered 6B.4 object with sorted keys, two-space indentation and a final LF. Parsed equality passed. Byte equality with [the committed file](../stage6b4/results.json) failed. The enclosing process exited 1. Its checks of regenerated 5C, 6A and 6D file bytes were never reached. |

The committed 6B.4 report has 28 eligible seed ARIs encoded as integer `1`. [The scorer](../../nir_devprofiles/stability.py) returns a float, [seed reporting](../stage6a/sensitivity.py) carries it through and [disclosure filtering](../../scripts/verify_stage6b4.py) leaves those scores intact. Python serializes the float as `1.0`. That distinction suffices for unequal bytes with equal numbers. The checked-in LF file itself matches SHA-256 `573a5e2d6a0dd53b8c964133a4650428b6ba813773cea7273cf010bebb333b47`. The observer did not retain the regenerated text, so an exhaustive byte diff is unavailable. The auxiliary failure was preserved. No retry, reference rewrite or change of acceptance rule followed.

## Review boundary

Run `python -m scripts.verify_stage6e3` at the reporting revision to check the published ledger, matched reference populations, eligible entries and omissions. This command has no access requirement for private observations. It cannot certify operator conduct, historical identities or private file integrity. The simplest empirical check is an authorized [supervised offline replay](../../docs/reproducibility.md#committee-replay) against the protected reconstruction. An external reviewer should record their own result and limitations. No further live reconstruction is authorized.
