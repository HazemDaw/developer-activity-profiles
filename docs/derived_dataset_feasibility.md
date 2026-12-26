# Private feasibility of replay from account measures

**Stage 6E · 22 December 2026 · Reproducibility check only**

**Numerical feasibility was demonstrated for the six existing cases. Public release has not been justified.** The private validation recreated only the previously reported calculations. No case, time window, scientific comparison or empirical outcome was added.

## Candidate and trust boundary

The [verifier](../scripts/verify_derived.py) creates a temporary data structure in process memory, independently for each repository. It writes no candidate file, key map or assignment table. The code creates a fresh random 128-bit key per account within a case and checks uniqueness. It uses the same key across its two windows and inclusion rules. Keys are independent between projects and executions. They are never used as features.

| Element | Purpose |
| --- | --- |
| Repository and window containers | Prevent cross-project linkage and retain the correct W1/W2 time direction. |
| Random local key | Match a returning account and distinguish departures and entrants without releasing a GitHub identifier. |
| C, D and M | Original retained commit count, distinct UTC committer dates and number of multi-parent commits. Derive C/D from the integers at full precision. |
| D′ | Independently count dates containing at least one retained commit with at most one parent. This quantity cannot generally be recovered from C, D and M. |
| Row sequence | Preserve the original numeric account order in each list. Filtering preserves the sequence of surviving rows. Never sort training rows by the new random key. |

The primary rows include all eligible accounts and singletons. After merge exclusion, C′ = C − M and M′ = 0. A zero C′ removes the row for that variant alone. Otherwise use D′ and C′/D′. Absence is never encoded as an activity vector of zeroes. The candidate contains no names, logins, GitHub IDs, email addresses, URLs, commit hashes, timestamps, calendar dates or text. The implicit order still carries information about the original identifiers.

## What was validated

The [execution revision](https://github.com/HazemDaw/developer-activity-profiles/commit/2c62e9c9e2008f818c6ffb584b038fe02324358a) includes the validator. A custodian with the original protected evidence can use `python -m scripts.verify_derived --private-validation` in the pinned environment when authorized. A reviewer without that evidence should use the [clone-only checks](reproducibility.md#reviewer-quick-start).

1. Validate source fingerprints, original private inventories, recovery linkage, coverage and the historical results. Reconstruct the unmodified reference rules and compare against Stage 5C, 6A, 6B.4 and 6D.
2. Build the candidate in memory. Recreate measures from those fields alone, fit each rule on the complete W1 population, then assign W2. The model path receives neither original commit rows nor GitHub identifiers. Only the validation harness has access to both representations.
3. Compare row order, measurements, full assignments, original model parameters, reported B summaries, transitions, eligibility, omissions, exact scores, all contrasts, seed results, attrition and common-population reassignment. Recheck original inventory integrity on exit.

**Observed result.** All six cases matched, including original and merge-excluded populations, common returners and inconclusive outcomes. This covers the 47 eligible temporal entries in the supplementary report and the 40 original and 50 supplementary eligible initialization entries. Reused populations are counted repeatedly. The original, replication and supplementary outputs remain unchanged. No discrepancy was accepted. This result is local computational equivalence under the pinned environment. An independent operator has yet to confirm it.

## Disclosure assessment

These rows are **pseudonymized**. A random key removes a direct identifier while preserving a linked two-period trajectory. An observer can derive counts, date totals and merge patterns from known public projects and intervals. Rare trajectories, filtering changes, rank order and absence patterns can substantially narrow possible matches. The known projects and exact intervals also reduce any protection from removing project labels.

Flask has a single W1 account. In pandas an original W1 cluster has one member. Exact records, complementary statistics or differences between inclusion rules could undo existing suppression. Even a table with frequencies of identical trajectories can contain unique rows. Removing row order could change seeded initialization. Generalizing dates, rounding ratios, adding noise, merging rare groups or suppressing rows could alter fits, paired eligibility and transitions. Equivalence of the tested representation does not carry over to such modifications.

The [reconstruction manifest](../scripts/reconstruction.json) uses one joint consistency checksum and no key map. A checksum can still act as an equality test for a party with extensive auxiliary information. Review it alongside the entire release, including public pins and earlier aggregate tables. The evaluation did not attempt to identify anyone, contact contributors or quantify a re-identification probability.

## Recommendation

Keep the candidate private. Prefer an independent reviewer operating the verified snapshot workflow within a controlled environment, with read-only inputs, restricted export and explicit retention limits. If feature-only access is required, seek permission for a separate, reviewed delivery mechanism. Confirm applicable permissions, rights and data-handling obligations before any transfer. Require a disclosure review, a clean independent reproduction and explicit acceptance of the residual risk.

The proposed feature route starts **after** identity linkage, exclusion and coverage checks. It cannot verify retrieval completeness, original associations, time boundaries or the correctness of the raw-to-feature transformation. The [comparison of review routes](reproducibility.md#what-the-evidence-can-establish) makes those limits explicit.
