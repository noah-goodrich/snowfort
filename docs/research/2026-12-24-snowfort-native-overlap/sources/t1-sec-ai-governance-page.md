# Source: Snowflake docs, AI Governance (Preview)

**Full citation:** Snowflake Inc. "AI Governance." Snowflake Documentation, User Guide. Undated living page marked Preview Feature, read in its Dec 2026 state. Preview announced Nov 19, 2026.
**URL:** https://docs.snowflake.com/en/user-guide/ai-governance
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: governance for AI, account-wide audit of Cortex Code and Cortex Agents usage and data exposure

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor spec of the feature |
| 2 | Evidence Quality | 5/10 | Preview spec only |
| 3 | Currency | 10/10 | Preview since Nov 19, 2026 |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 7/10 | Scope limits disclosed |
| 6 | Logic & Coherence | 8/10 | Tabs and access clear |
| 7 | Corroboration | 7/10 | Release note agrees |
| 8 | Intellectual Honesty | 8/10 | States what is excluded |
| 9 | Specificity | 8/10 | Roles, windows, sources |
| 10 | Relevance | 9/10 | Native AI audit surface |

Justification notes:

1. Authority: Vendor documentation for a Snowsight governance page.
2. Evidence Quality: A preview description; no evidence of completeness or accuracy of the metrics.
3. Currency: Announced Nov 19, 2026 and read five weeks later.
4. Intent: Customer reference; described as available to all accounts.
5. Bias & Objectivity: A considerations section narrows the claims.
6. Logic & Coherence: Dashboard, Activity and Changelog are described consistently with their data sources.
7. Corroboration: The Nov 19, 2026 release note matches; the Aug 3, 2026 agents_info release explains where agent attribution comes from.
8. Intellectual Honesty: It says only Cortex Code and Cortex Agents are covered and that metrics refresh at least daily.
9. Specificity: Names the required database roles, the 7, 30 and 90 day windows and the Access History source for the changelog.
10. Relevance: A native answer to "who is using AI, on what data, and what changed", which an external auditor would otherwise assemble from ACCOUNT_USAGE.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- AI Governance (Preview since Nov 19, 2026; no edition requirement stated, described as available to all accounts) is an account-wide Snowsight page under Governance and security for governing and auditing AI usage.
- The Dashboard shows Cortex Code and Cortex Agents usage over 7, 30 or 90 days, including active users, invocations, billed credits, agents missing tags and agents touching sensitive data.
- The Agents tab lists every agent with a data-exposure summary (objects accessed and how many are sensitive) and a Changelog of create, alter and replace events sourced from Access History.
- Access needs ACCOUNTADMIN, or a warehouse plus IMPORTED PRIVILEGES on the SNOWFLAKE database, or the USAGE_VIEWER and GOVERNANCE_VIEWER database roles; the sensitive-data and missing-tag cards depend on tagging and classification already being applied.
- Limits: only Cortex Code and Cortex Agents are covered; metrics come from precomputed views refreshed at least daily; page queries consume warehouse credits.

## Verified Quote(s)

**Location reference:** Introductory paragraph under the page title "AI Governance"; "Considerations" section.

> AI Governance is an account-wide Snowsight page that lets you govern and audit AI usage in your account.

> Only Cortex Code and Cortex Agents are covered.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** The newest native governance surface in the window and the one closest to an "AI lens" audit; preview status and narrow scope are both material to the overlap question.

**Redundancy check:** Not redundant. The guardrails card covers a control; this card covers visibility and audit.

Perspective category: Institutional
