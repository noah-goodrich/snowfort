# Source: Snowflake release note, inverse functions for UDFs and external functions (GA)

**Full citation:** Snowflake Inc. "Dec 10, 2026: Inverse functions for UDFs and external functions (General availability)." Snowflake Documentation, feature updates (Markdown rendition). December 10, 2026.
**URL:** https://docs.snowflake.com/en/release-notes/2026/other/2026-12-10-alter-function-inverse-function-ga.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor release note)
**Research topic area:** T2 performance: optimizer features, inverse functions

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party note; note 1 |
| 2 | Evidence Quality | 5/10 | Announcement only; note 2 |
| 3 | Currency | 10/10 | Dec 10, 2026; note 3 |
| 4 | Intent | 7/10 | Change record; note 4 |
| 5 | Bias & Objectivity | 6/10 | Benefits only; note 5 |
| 6 | Logic & Coherence | 8/10 | Clear example; note 6 |
| 7 | Corroboration | 5/10 | Single source; note 7 |
| 8 | Intellectual Honesty | 6/10 | RELY caveat implied; note 8 |
| 9 | Specificity | 8/10 | Concrete rewrite; note 9 |
| 10 | Relevance | 5/10 | Tangential to audit; note 10 |

Score justifications:

1. Authority: first-party release note, authoritative on status.
2. Evidence Quality: describes the rewrite; gives no measurements.
3. Currency: dated Dec 10, 2026, two weeks before access.
4. Intent: customer-facing change record with indirect commercial interest.
5. Bias & Objectivity: lists benefits; does not discuss the risk of declaring an inverse that is not truly one.
6. Logic & Coherence: the predicate-rewrite example makes the mechanism clear.
7. Corroboration: no independent coverage found; consistent only with the linked reference pages.
8. Intellectual Honesty: the RELY option signals that correctness rests on the user's declaration, but the note does not dwell on it.
9. Specificity: names ALTER FUNCTION, RELY and a concrete predicate rewrite.
10. Relevance: a performance feature for tokenization or decryption UDFs; no Snowfort rule checks this today.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Inverse functions for user-defined functions and external functions became generally available on Dec 10, 2026.
- ALTER FUNCTION links an inverse function (for example a tokenization function for a detokenization function); with RELY the optimizer may rewrite a predicate on the function result into a predicate on the raw column.
- The stated benefit is micro-partition pruning and fewer calls to the original function, including external-function calls.
- The note states no edition requirement.
- Nothing in the note recommends or flags where an inverse should be declared; it is a capability, not a native recommendation, and it does not duplicate any current Snowfort check.

## Verified Quote(s)

**Location reference:** Quote 1 in paragraph 1 (the opening sentence). Quotes 2 and 3 in paragraph 3, which describes the RELY option and the rewrite.

> we are pleased to announce the general availability of inverse functions for user-defined functions (UDFs) and

> When you specify the RELY option, the query optimizer can rewrite

> This rewrite allows Snowflake to prune micro-partitions and to reduce the number of calls to the original function

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Named in the track brief; carded to fix its date and status. Low relevance to the overlap question, which is itself a finding (no overlap, a possible new-rule opening for tokenized-column predicates).

**Redundancy check:** Not covered by any other card.

Perspective category: Institutional
