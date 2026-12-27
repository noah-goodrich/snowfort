# Source: Snowflake behavior change bundle 2026_07

**Full citation:** Snowflake Inc. "2026_07 Bundle (Enabled by default)." Snowflake Documentation, behavior change release notes. Introduced in release 10.32 (Sep 5-9, 2026); enabled by default in release 10.37 (Oct 8-16, 2026).
**URL:** https://docs.snowflake.com/en/release-notes/bcr-bundles/2026_07_bundle
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: access history and audit views, grants semantics; behavior changes that can break or silently alter SQL-based audit rules

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor change notice |
| 2 | Evidence Quality | 6/10 | Change list, no impact data |
| 3 | Currency | 10/10 | Enabled Oct 2026 |
| 4 | Intent | 8/10 | Customer warning notice |
| 5 | Bias & Objectivity | 8/10 | Impact rated per change |
| 6 | Logic & Coherence | 8/10 | Grouped by area |
| 7 | Corroboration | 7/10 | Aug 3 note matches one |
| 8 | Intellectual Honesty | 8/10 | Notes a rollback |
| 9 | Specificity | 9/10 | BCR number per change |
| 10 | Relevance | 8/10 | Conflict risk for rules |

Justification notes:

1. Authority: Snowflake's own notice of changes to existing behaviour.
2. Evidence Quality: A list of changes with impact ratings; no data on how many customers are affected.
3. Currency: The bundle became enabled by default in the Oct 8-16, 2026 release, inside the window.
4. Intent: Published so customers can test and opt out; little promotional content.
5. Bias & Objectivity: Each change carries a Low, Medium or High impact rating.
6. Logic & Coherence: Changes are grouped by Security, SQL, Usage Views and so on.
7. Corroboration: The Aug 3, 2026 release note on the ACCESS_HISTORY agents_info column corroborates BCR-2420; the others were not cross-checked.
8. Intellectual Honesty: One change in the bundle is marked rolled back.
9. Specificity: Every change has a BCR number and a linked detail page.
10. Relevance: An audit tool that reads ACCESS_HISTORY, INFORMATION_SCHEMA or grants metadata is directly exposed to several of these.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- BCR-2420: the ACCESS_HISTORY view in Account Usage replaces the invoker_identity column with agents_info; any query selecting invoker_identity changes behaviour once the bundle is on.
- BCR-2416: Information Schema views now honour the MANAGE GRANTS privilege, caller grants and inherited grants, so the rows an audit role sees can differ from before.
- BCR-2390: sessions close when the backing security integration is disabled or dropped; BCR-2421: an expired JWT returns OAUTH_ACCESS_TOKEN_EXPIRED.
- BCR-2395 (rated High) adds role requirements when transferring ownership of owner-executed objects; BCR-2378 (rated High) removes model access control from CORTEX_MODELS_ALLOWLIST, which invalidates a governance check keyed on that parameter.
- Companion bundle 2026_08 (introduced Oct 8-16, 2026, disabled by default, same host) lists BCR-2438, user grants apply regardless of secondary roles (High), and BCR-2429, a new ALL_USER_DETAILS function returning name and email to all sessions (High). Bundles 2026_05 and 2026_06 showed no authentication, MFA, network policy or Trust Center changes.

## Verified Quote(s)

**Location reference:** Page title (H1); status line under the title; link text of entries under "Security Changes" and under "SQL Changes - Usage Views & Information Schema Views".

> 2026_07 Bundle (Enabled by default)

> ACCESS_HISTORY view (Account Usage): invoker_identity column replaced by agents_info (Enabled by default)

> Information Schema views: Now honor MANAGE GRANTS privilege, caller grants, and inherited grants (Enabled by default)

> Security integrations: Sessions close when the backing integration is disabled or dropped (Enabled by default)

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** The only source in this track that speaks to conflict rather than duplication: platform changes that alter the metadata an external SQL audit reads. Detail pages for individual BCRs were not opened, so impact descriptions rest on titles and ratings.

**Redundancy check:** Not redundant. No other card covers behavior changes.

Perspective category: Institutional
