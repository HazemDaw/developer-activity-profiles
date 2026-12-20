# Proposed E1.0-R1 · One controlled acquisition recovery

**20 December 2026 · Pending student approval and separate collection authorization.** No new access is authorized by this document, the implementation, CI or a PR merge. [Protocol v1.0](empirical_study_design.md) and [E1.0](extended_empirical_study_design.md) remain frozen. This proposed operational exception applies only to the extended study. No supervisor approval is implied.

## Decision and prior access

The [Stage 6B.3 capture](../experiments/stage6b3/README.md) at `28096083cbd2d0d521ed5c1b8267e64b526b9638` ended with four terminal eligibility TLS failures on 20 December, one for each selected project. The failures remain terminal under E1.0. No retries, HTTP statuses, tips, histories, pages or window outcomes were obtained. The earlier selection metadata and original two-case results were already known. **No additional empirical outcomes were observed before recovery planning.** Stage 6B.3a used only non-study API diagnostics and the sealed failure receipts.

The [diagnostic evidence](../experiments/stage6b3a/README.md) supports a verified, explicit trust profile for this Windows installation. The original TLS causes are uncertain. R1 would allow **one new campaign with one final eligibility call per original case** despite the previous terminal stop. It would not reclassify any old failure as transient. It changes no other retry category. Keep both campaigns distinguishable in all subsequent reporting. A later observation can see a different default branch and reachable history. The first attempt produced no historical pin to reconstruct.

## Cumulative limits

| Request class | E1.0 ceiling | Spent in Stage 6B.3 | Available under R1 |
| --- | ---: | ---: | ---: |
| Eligibility, four cases | 8 | 4 | 4 |
| Window metadata, eight windows with at most two attempts each | 16 | 0 | 16 |
| Commit pages, at most 100 per window attempt | 1,600 | 0 | 1,600 |
| **Acquisition REST total** | **1,624** | **4** | **1,620** |

The per-case remainder is `1 + 2 × 2 × (1 + 100) = 405` of the original 406. The first pass of R1 could use up to 812 new requests. A final eligibility failure of any kind ends that case, even if transient. Do not spend one case's unused allowance on another. Count every issued attempt, including failures, irrespective of GitHub quota accounting. The non-study quota checks are separate. One Git HEAD advertisement and one independent pinned history fetch per case remain unused and outside the REST budget.

## Preconditions and stopping rules

1. **Before any study access**, record the student's decision on this exact revision, date, scope and explicit collection authorization in the [research log](research_log.md). Use a clean, reviewed revision. Recheck dependencies, available storage, ignored paths, credential handling, quota and verified connectivity. Confirm the five consecutive [non-study checks](../experiments/stage6b3a/README.md#reproduce-the-safe-check) in the intended environment. Stop for review on trust drift, unknown failure, missing authorization or inadequate preflight evidence.
2. Preserve the ignored original `data/extended-e1/e1-stage6b3-20261220/` and a separate private checksum backup. The [preparation check](../experiments/replication/recovery.py) matches the original source fingerprint, E1.0 revision, protocol and dependency pins, sealed inventories, four failed receipts and request IDs 1–4. The older failure report's embedded reproduction uses its acquisition revision because source hashes are revision-specific. Do not regenerate the original checksums.
3. Only after approval, use the [capture driver](../experiments/replication/__main__.py) once with the reserved name `e1-stage6b3-r1` and both operator acknowledgements `--collection-authorized` and `--recovery-authorized`. It uses authenticated direct verified HTTPS with the reviewed `git-windows` profile. No automatic fallback, proxy switch, verification override or credential rotation. The new directory under ignored `data/extended-e1/` is created exclusively. Preserve any partial directory. If interrupted, stop for review. Never rename, erase, resume or restart to gain an attempt. Local checks guard this checkout and cannot police a separate copy or replace operator authorization.
4. The [collector](../experiments/replication/acquire.py) saves a private recovery receipt before acquisition. The ledger starts at four and new request IDs begin at five. Each new case numbers its local eligibility directory from one. The final run records new requests separately from prior requests. Reconcile their sum and event sequence with [offline validation](../experiments/replication/verify.py). Keep both archives together. Back up the new receipts privately and verify all checksums before and after the audit.
5. Apply [E1.0 collection and stopping rules](extended_empirical_study_design.md#proposed-collection-budget) in full to each window. Count the metadata lookup and at most 100 pages of 100 records per attempt. A full final page is inconclusive. Retry a whole window only once for a permitted transient interruption, 5xx or confirmed throttle, from page one at the same pin. Wait at least 60 seconds and honor the latest required server deadline. Stop on unknown cause or unknown required wait. No retry for certificate, unclassified TLS, permission, redirect, integrity or structural failures. Never combine partial attempts.
6. Retain every failure and inconclusive case. Verify full pinned Git history, pre-exclusion SHA sets, parent counts, timestamps, pagination, exclusions and zero cross-window overlap. Report only reviewed non-identifying aggregates, cumulative traffic and limitations. **Stop after collection and coverage validation.** No model fitting, ARI or sensitivity work is included.

## Scientific invariants

Keep `django/django`, `pandas-dev/pandas`, `numpy/numpy` and `scikit-learn/scikit-learn` independent, without substitution. Verify the original IDs and metadata, then observe one immutable main tip per eligible case for both windows. Keep UTC committer windows W1 `[2026-06-01, 2026-07-27)` and W2 `[2026-07-27, 2026-09-21)`, API bounds, exclusions, account identities and eligibility unchanged. All W1-only fitting, frozen W2 rules and feasibility gates remain as specified in E1.0, including ten returners and at least two in each paired group per window for temporal scores. Sample sizes remain unknown. No inference about expertise or productivity follows from transport or activity data.
