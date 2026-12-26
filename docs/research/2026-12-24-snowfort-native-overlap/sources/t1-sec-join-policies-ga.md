# Source: Snowflake release note, Join policies (General availability), Dec 9, 2026

**Full citation:** Snowflake Inc. "Dec 9, 2026: Join policies (General availability)." Snowflake Documentation, release notes. Dec 9, 2026.
**URL:** https://docs.snowflake.com/en/release-notes/2026/other/2026-12-09-join-policies-ga
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: Horizon governance policies (join, aggregation, projection, row access) and their tag-based forms

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor release note |
| 2 | Evidence Quality | 6/10 | Availability statement |
| 3 | Currency | 10/10 | Dated Dec 9, 2026 |
| 4 | Intent | 7/10 | Product announcement |
| 5 | Bias & Objectivity | 6/10 | No limits discussed |
| 6 | Logic & Coherence | 8/10 | Short and consistent |
| 7 | Corroboration | 8/10 | Index and Dec 10 note |
| 8 | Intellectual Honesty | 6/10 | Brief, no caveats |
| 9 | Specificity | 8/10 | Date and edition given |
| 10 | Relevance | 8/10 | New GA policy type |

Justification notes:

1. Authority: Snowflake's own dated release note is the controlling record of GA status.
2. Evidence Quality: It establishes availability and edition; it says nothing about adoption or behaviour under load.
3. Currency: Published fifteen days before access.
4. Intent: An announcement to customers; mildly promotional by nature.
5. Bias & Objectivity: The note states the benefit to data providers and no drawbacks.
6. Logic & Coherence: Four sentences, internally consistent.
7. Corroboration: The 2026 feature-updates index lists the same entry, and the Dec 10, 2026 note extends GA to tag-based join policies.
8. Intellectual Honesty: Too short to overclaim, but it offers no limitations.
9. Specificity: Exact date, GA status and edition requirement are all present.
10. Relevance: Confirms the orchestrator's expected GA date and adds a policy type an auditor can now expect on shared data.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Join policies became generally available on Dec 9, 2026 for accounts on Enterprise Edition or higher.
- A join policy is a schema-level object that controls whether a query must join a table or view to another, and can restrict which columns may be used as join keys.
- The stated purpose is protecting shared data by stopping consumers from selecting records from a single table.
- Companion release (separate note, Dec 10, 2026, same host): tag-based aggregation, row access, projection and join policies went GA, while multiple tag-based row access policies on one table or view remain in preview (Nov 23, 2026).
- Companion release (Sep 8, 2026, same host): ORGANIZATION_USAGE gained JOIN_POLICIES, AGGREGATION_POLICIES, PROJECTION_POLICIES and PRIVACY_POLICIES premium views, so policy inventory is queryable across accounts.

## Verified Quote(s)

**Location reference:** Page title (H1) and the first, second and third sentences of the single body paragraph.

> Dec 9, 2026: Join policies (General availability)

> With this release, join policies are now generally available for accounts that are Enterprise Edition or higher.

> Join policies help data providers protect shared data by preventing consumers from selecting records

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Fixes date, status and edition for the governance-policy cluster named in the brief. The companion Dec 10 and Sep 8 notes were read on the same host and are cited in Key Findings as context, not quoted here.

**Redundancy check:** Partly overlaps the release index card, which lists the entry; this card adds the edition requirement and the definition, which the index does not carry.

Perspective category: Institutional
