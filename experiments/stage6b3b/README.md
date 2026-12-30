# Stage 6B.3b · Controlled acquisition recovery

**21 December 2026 · [Aggregate JSON](coverage.json) · [Research log](../../docs/research_log.md) · [Offline verifier](../../scripts/verify_stage6b3b.py)**

**All eight windows passed coverage verification.** The four independent cases each reached the minimum of ten returning accounts. Group sizes, fit availability and temporal comparison eligibility remain unknown. No empirical fitting, scoring or sensitivity analysis was performed.

## Authority and preflight

Collection followed the approved amendment [E1.0-R1](../../docs/replication_recovery_r1.md) at [510f93d](https://github.com/HazemDaw/developer-activity-profiles/commit/458d1af6e15d6cd6cfafcbff40ebd1a3f2c015bf) under a separate authorization for one campaign. The [authorization commit](https://github.com/HazemDaw/developer-activity-profiles/commit/aa1bd0adfa2ea4881feb063f75e4cc017a14dafa) preceded study access and was the clean acquisition revision. The reviewed collector, [E1.0](../../docs/extended_empirical_study_design.md) and [v1.0](../../docs/empirical_study_design.md) were unchanged.

- The [original attempt](../stage6b3/README.md) remains a separate failure. All four terminal TLS eligibility calls count toward the ceiling. No original pin or observation was available. All 13 original checks passed on the archive and its separate copy.
- Python 3.11.5, all five pinned packages, Git 2.51.0.windows.1, the ignored paths and 35.57 GiB free space were checked. The reviewed Git helper successfully read a symbolic HEAD from the public non-study fixture over verified HTTPS.
- The [reviewed Git CA bundle](../stage6b3a/README.md#reproduce-the-safe-check) matched the pinned SHA-256 and 150 CA count. Chain and hostname verification were enabled. An authenticated quota probe reported 4,999 of 5,000 core requests available. Five consecutive fresh Python processes using the collector's verified transport returned HTTP 200 on the quota endpoint between 13:34:34 and 13:34:40 UTC. These six non-study calls are outside the acquisition ledger.

## Traffic and independent verification

One invocation of the reviewed driver used the reserved R1 destination and both authorization flags. It began at `2026-12-21T13:35:18.117578Z` and ended at `2026-12-21T13:36:19.772328Z` with exit code 0. Eligibility passed once per project, including the registered repository ID, public non-fork status, archive status, language, purpose, license field and default branch. Each case used a single observed `main` tip for both windows. The private evidence includes the symbolic advertisement, immutable SHA and UTC observation time.

| Repository | Reachable Git commits | Prior REST | R1 eligibility | Window lookups | Page GETs | New REST | Cumulative |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| django/django | 35209 | 1 | 1 | 2 | 4 | 7 | 8 |
| numpy/numpy | 42794 | 1 | 1 | 2 | 10 | 13 | 14 |
| pandas-dev/pandas | 40166 | 1 | 1 | 2 | 11 | 14 | 15 |
| scikit-learn/scikit-learn | 34305 | 1 | 1 | 2 | 4 | 7 | 8 |
| **Traffic** | — | **4** | **4** | **8** | **29** | **41** | **45** |

All 41 new REST requests had HTTP 200, with contiguous ledger IDs 5–45, zero retries and no failed or truncated windows. No case exceeded 405 new requests. The cumulative total is 45 of 1,624. Unused capacity confers no further acquisition permission.

Each repository used one Git HEAD advertisement and one independent history fetch outside the REST budget. During collection the [history checker](../replication/history.py) fetched commit history at the pin without trees, rejected shallow history, and traversed the entire reachable parent graph without date pruning. It checked closure, uniqueness and every retained committer timestamp and parent count against Git. Both Git and the API produced a count and SHA-256 for each complete set of in-window commit SHAs before author exclusions. **Both count and digest agreed in all eight comparisons.** The digests and contributor records stay private. The temporary Git object databases were discarded by the reviewed driver. The offline checks below verify the sealed evidence without fetching again.

## Window statistics

W1 is `[2026-06-01, 2026-07-27)` and W2 is `[2026-07-27, 2026-09-21)` on the UTC committer clock. The API used version `2022-11-28`, one-second query padding and 100 records per page with a cap of 100 pages per window. Every window ended on a short page. Page counts exclude metadata. Git counts include bots and unlinked authors.

| Case | Window | Pages | Received | Git in window | Unlinked | Bot | Retained | Accounts | Single | Repeat | Multi-parent |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Django | W1 | 2 | 173 | 173 | 2 | 0 | 171 | 54 | 33 | 21 | 0 |
| Django | W2 | 2 | 136 | 136 | 3 | 0 | 133 | 48 | 29 | 19 | 0 |
| NumPy | W1 | 4 | 385 | 385 | 4 | 32 | 349 | 63 | 29 | 34 | 76 |
| NumPy | W2 | 6 | 518 | 518 | 0 | 32 | 486 | 54 | 26 | 28 | 80 |
| pandas | W1 | 5 | 409 | 409 | 4 | 28 | 377 | 62 | 48 | 14 | 0 |
| pandas | W2 | 6 | 576 | 576 | 0 | 29 | 547 | 73 | 53 | 20 | 0 |
| scikit-learn | W1 | 2 | 169 | 169 | 0 | 0 | 169 | 52 | 31 | 21 | 0 |
| scikit-learn | W2 | 2 | 142 | 142 | 0 | 0 | 142 | 43 | 25 | 18 | 0 |

Every window had **zero** missing SHAs, duplicates, invalid committer dates, out-of-window rows and malformed records. Unknown retained author types and missing author dates were also zero. The 29 pages across eight windows yielded 2,508 records. Of these, 13 lacked a linked author, 121 were attributed to bots and 2,374 were retained. These are traffic and record totals only. Accounts are counted independently per case. Single and repeat mean exactly one and at least two retained commits respectively. Multi-parent counts retained commits with more than one parent.

## Returning accounts and preliminary feasibility

Within each case the intersection uses numeric linked author IDs. Both percentages use the same returner count and the indicated window's eligible accounts as the denominator. The two percentages answer different questions about W1 persistence and W2 composition.

| Case | W1 only | W2 only | Returning | Returning / W1 | Returning / W2 | Shared retained SHAs | ≥10 returners |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Django | 37 | 31 | 17 | 31.48% | 35.42% | 0 | Met |
| NumPy | 42 | 33 | 21 | 33.33% | 38.89% | 0 | Met |
| pandas | 49 | 60 | 13 | 20.97% | 17.81% | 0 | Met |
| scikit-learn | 33 | 24 | 19 | 36.54% | 44.19% | 0 | Met |

Returning accounts are a minority of both populations in each repository. The paired population excludes entrants and departures. Counts describe dated public GitHub activity and cannot establish expertise, subjective traits or productivity. Linked identities can be incomplete, and automation filters can miss accounts. Later pinned history cannot establish what the branch displayed during the observation windows. These four purposively selected cases remain separate from the original study.

## Reproduce the audit offline

Use the pinned environment at this report revision and the two private directories below. Each archive has a separate, byte-verified copy under ignored `data/extended-e1-backups/20261221/` with the same directory name. A sibling SHA-256 inventory covers every file in each copy. Sizes exclude these extra inventory files.

| Private path | Files | Bytes per copy | Integrity evidence |
| --- | ---: | ---: | --- |
| `data/extended-e1/e1-stage6b3-20261220/` | 14 | 5,790 | Run, four inventories and eight records |
| `data/extended-e1/e1-stage6b3-r1/` | 51 | 504,885 | Run, four inventories, 44 indexed files and the recovery ledger linked to the prior receipt |

Keep the archives, backup inventories and all individual records outside version control. The local copies share a disk. They protect against accidental changes but provide no protection against disk loss.

From the project root run the following command. It reads both private ledgers, checks the exact capture revision and source hashes, validates case evidence and account arithmetic, and compares every aggregate with [coverage.json](coverage.json). It makes no network calls or writes to the archives. A public checkout alone cannot reproduce private observations.

```powershell
python -m scripts.verify_stage6b3b
```

The verifier targets this specific completed, retry-free campaign. A discrepancy stops verification. The original and backup audits reproduced identical aggregate JSON (LF SHA-256 `e6271817305019c009a35e52e0fd32dc31e9d77f35382dd33599dd9eeefd3fb7`). An independent in-memory SQL check of the retained snapshots confirmed the descriptive counts and return percentages. The exclusion counts come from the sealed collector manifests. Discarded raw responses cannot be reclassified offline.

**Scope at the end of collection.** The separately authorized [offline analysis](../stage6b4/README.md) fitted each model on all eligible W1 accounts within each repository. Temporal scores required at least ten returners and at least two in each paired group in each window.
