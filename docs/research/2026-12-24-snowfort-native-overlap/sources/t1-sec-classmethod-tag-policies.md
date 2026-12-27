# Source: Classmethod DevelopersIO, hands-on test of tag-based aggregation, row access, projection and join policies

**Full citation:** Kawabata (Classmethod, Inc.). "I tried all four types together since Snowflake's tag-based policies now support aggregation, row access, projection, and join policies (Public Preview)." DevelopersIO (English edition). August 6, 2026.
**URL:** https://dev.classmethod.jp/en/articles/snowflake-tag-based-policies-aggregation-row-access-projection-join/
**Date accessed:** 2026-12-24
**Evidence level:** 5 (practitioner case study with reproducible test steps)
**Research topic area:** T1 Security and Governance: Horizon governance policies, tag-based ABAC behaviour and constraints observed in practice

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 6/10 | Consultancy engineer |
| 2 | Evidence Quality | 5/10 | One trial-account test |
| 3 | Currency | 9/10 | Aug 2026, preview state |
| 4 | Intent | 6/10 | Partner tech blog |
| 5 | Bias & Objectivity | 7/10 | Reports failures too |
| 6 | Logic & Coherence | 7/10 | Test then observation |
| 7 | Corroboration | 7/10 | Docs match constraints |
| 8 | Intellectual Honesty | 8/10 | Admits unexplained fault |
| 9 | Specificity | 9/10 | SQL and error cases shown |
| 10 | Relevance | 8/10 | Field check on policies |

Justification notes:

1. Authority: Classmethod is an established consultancy and Snowflake partner with a named author; the author's individual credentials are not stated.
2. Evidence Quality: A single hands-on run on a trial Enterprise Edition account, with steps that could be reproduced.
3. Currency: Written Aug 6, 2026 during public preview; the feature went GA on Dec 10, 2026, so some behaviour may have changed.
4. Intent: Technical content that also builds the firm's reputation with Snowflake customers.
5. Bias & Objectivity: The piece is positive overall but documents blocked operations and an unexplained failure.
6. Logic & Coherence: Each claim follows from a shown test; the English text is a translation and a little rough.
7. Corroboration: The one-policy-per-type-per-tag constraint and the Enterprise requirement agree with Snowflake's tag-based policy documentation.
8. Intellectual Honesty: The author reports that tag-based control did not work in a July 24 run, did not reproduce on August 4, and that the cause is unknown.
9. Specificity: Concrete policies, roles, statements and error conditions are shown.
10. Relevance: The only independent field test found for the tag-based policy cluster in the window.

**Score band:** borderline

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- On a trial Enterprise Edition account during public preview, all four tag-based policy types enforced as documented: aggregation minimum group size, row filtering with signature aliases, join-key requirements and non-projectable columns.
- A tag set on a schema protected existing tables and tables created later, including tables recreated with CREATE OR REPLACE, which is the pattern dbt runs produce.
- Constraints observed: one policy per type on a tag; different policy types cannot share a tag (masking is the exception, one per data type); tags, policies and their schema cannot be dropped while associations exist.
- A directly attached policy took precedence over the tag-based one, and ALTER TAG with FORCE replaced a tag's policy in one statement.
- The author reports an unexplained failure: in a July 24, 2026 run, tag-based control for tables and views did not take effect; it did not reproduce on August 4, 2026.

## Verified Quote(s)

**Location reference:** Section "Prerequisites" (edition statement); section "Verifying Restrictions with Actual Hardware" (drop restriction and tag coexistence statements). English edition of the article.

> available on Enterprise Edition or higher

> Tags with policies set cannot be dropped.

> coexistence of different types of policies on the same tag is not possible

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Borderline on score (single trial-account test, vendor-partner author) and included for a documented reason: it is the only independent hands-on evidence for the tag-based policy cluster, and it records a transient failure the vendor notes do not mention. It predates GA, so it cannot speak to GA behaviour.

**Redundancy check:** Not redundant. The join-policies card gives status and edition from the vendor; this card adds observed behaviour and constraints.

Perspective category: Practitioner
