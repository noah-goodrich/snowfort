# Source: Restricted Session Scope for agents (Snowflake docs)

**Full citation:** Snowflake Inc. "Restricted Session Scope for agents." Snowflake Documentation (Security), docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/restricted-session-scope
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: least-privilege controls for agents and agent tools

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own security docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Feature GA 2026-09-03. |
| 4 | Intent | 7/10 | Reference docs for admins. |
| 5 | Bias & Objectivity | 7/10 | Lists gaps in its own control. |
| 6 | Logic & Coherence | 8/10 | Intersection model is clear. |
| 7 | Corroboration | 8/10 | Two GA release notes agree. |
| 8 | Intellectual Honesty | 8/10 | States where it does not apply. |
| 9 | Specificity | 9/10 | Scope names, YAML, params. |
| 10 | Relevance | 8/10 | Read-only ceiling for audits. |

**Score notes:**

- Authority: Snowflake defines the control.
- Evidence Quality: Specification only; no independent test of the ceiling.
- Currency: The control became generally available inside the research window.
- Intent: Documentation for security administrators.
- Bias & Objectivity: It lists cases the control does not cover.
- Logic & Coherence: Effective privilege is the intersection of RBAC and the scope, stated consistently.
- Corroboration: Release notes of 2026-09-03 (admin-managed) and 2026-09-14 (user-managed in CoCo) match the page.
- Intellectual Honesty: It says owner's-rights procedures can still modify objects under one predefined scope, and that some third-party connections never activate the agent context.
- Specificity: Names the three predefined scopes, the session-policy property and the YAML keys.
- Relevance: An audit skill or agent is a read-only workload; this is the native way to enforce that.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- By default an agent acting for a user inherits the user's full privileges. A Restricted Session Scope (RSS) is a ceiling that intersects with RBAC and cannot add privileges. Admin-managed RSS reached general availability on 2026-09-03 and user-managed RSS in CoCo clients on 2026-09-14 (release notes); no edition requirement is stated.
- Predefined scopes: SNOWFLAKE$DATA_READ (read-only data objects), SNOWFLAKE$DATA_READ_WITH_AI (adds discovery and USAGE on agents, UDFs and Cortex Agent MCP servers; excludes stored procedures), SNOWFLAKE$DATA_READ_PROGRAM_USAGE (adds UDFs and stored procedures).
- Applied three ways: a session policy property (AGENT_RESTRICTED_SESSION_SCOPE), a per-chat restriction in CoCo CLI, Desktop or Snowsight, or bound to a delegated OAuth token.
- Stated gaps: owner's-rights stored procedures can still modify objects under SNOWFLAKE$DATA_READ_PROGRAM_USAGE; role blocklists match names exactly and do not walk the hierarchy; standard key-pair or PAT connections through REST APIs or SDKs do not activate the agent context unless the session uses a SERVICE_AGENT user.
- Once active for agent activity in a session, an RSS cannot be changed, unset or escalated within that session.

## Verified Quote(s)

**Location reference:** Opening section, first paragraph (first and second quotes); paragraph on the relationship to RBAC (third quote); "Limitations and considerations" (fourth quote).

> When an agent acts on behalf of a user, it inherits the user's full privileges by default.

> A Restricted Session Scope (RSS) is a privilege ceiling that limits what an agent can do on behalf of a user.

> An RSS doesn't replace RBAC and can't grant privileges the user doesn't already have through their roles.

> After an RSS is activated for agent activity in a session, it can't be changed, unset, or escalated from within that session.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** New in the window and directly relevant to the least-privilege question: it is the first-party mechanism for holding an agent-run audit to read-only, and the page itself names where that ceiling leaks (owner's-rights procedures, non-agent connections).

**Redundancy check:** Not redundant. The access-control card covers base RBAC and rights; this card covers the agent-specific ceiling added in September 2026.

**Perspective category:** Institutional
