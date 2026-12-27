# Source: Cortex Agents access control and authentication (Snowflake docs)

**Full citation:** Snowflake Inc. "Access control and authentication" (Cortex Agents section). Snowflake Documentation, docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-setup
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: security model for agent tools (caller's vs owner's rights, least privilege)

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own security docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Live page, Dec 2026 naming. |
| 4 | Intent | 7/10 | Reference docs for admins. |
| 5 | Bias & Objectivity | 7/10 | Warns of its own broad defaults. |
| 6 | Logic & Coherence | 8/10 | Privileges map cleanly to tools. |
| 7 | Corroboration | 8/10 | Matches overview and BCR note. |
| 8 | Intellectual Honesty | 8/10 | Flags secondary-role widening. |
| 9 | Specificity | 9/10 | Names roles, params, settings. |
| 10 | Relevance | 9/10 | Decides custom-tool trust model. |

**Score notes:**

- Authority: Snowflake defines how its own authorization works.
- Evidence Quality: Specification only; no audit of how the model behaves in practice.
- Currency: Describes the `orchestration.tool_not_accessible` setting, which arrived with a 2026 behavior change.
- Intent: Written for administrators configuring access.
- Bias & Objectivity: It states plainly that default secondary roles can make an agent's access broader than the selected role.
- Logic & Coherence: Each tool type has a stated privilege and the fallback behavior is explicit.
- Corroboration: The Cortex Agents overview and the Native Apps agent page describe the same role and rights model.
- Intellectual Honesty: It notes that revoking IMPORTED PRIVILEGES on the SNOWFLAKE database also removes ACCOUNT_USAGE access.
- Specificity: Names DEFAULT_SECONDARY_ROLES, X-Snowflake-Role, IS_ROLE_IN_SESSION and the three tool_not_accessible values.
- Relevance: An audit tool exposed as a custom tool inherits exactly this model.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- A custom tool needs only USAGE on the function or procedure for the calling role; whether a stored-procedure tool runs with owner's or caller's rights is whatever the procedure itself declares. The page does not say how UDF tools are treated.
- The authorizing role is the X-Snowflake-Role header for REST calls, else the user's default role; Snowsight and CoWork use the role selected in the UI.
- With the default DEFAULT_SECONDARY_ROLES = ('ALL'), every role granted to the user is active for agent queries, so an agent's effective access can exceed the selected role. A role-restricted programmatic access token does not activate secondary roles.
- By default a missing privilege on a configured tool does not reject the run (`accept`); the setting can be changed to `reject` or `legacy`.
- Least-privilege guidance on the page: revoke CORTEX_USER from PUBLIC and grant CORTEX_AGENT_USER only where needed; a role that also holds CORTEX_USER keeps access to all covered AI features.

## Verified Quote(s)

**Location reference:** Opening paragraph (first quote); custom tools row/paragraph in the privileges-by-tool section (second quote); the caution about CORTEX_USER in the role section (third quote).

> Access to Cortex Agents is governed by Snowflake’s role-based access control.

> Stored procedures run with owner’s rights or caller’s rights as defined on the procedure.

> A role that also has the CORTEX_USER database role retains access to all Covered AI Features.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** The only primary source in this track that states the rights model for stored-procedure custom tools and the default-secondary-roles widening, both of which bear directly on whether an audit tool can be exposed as an agent tool with least privilege. Quotes were returned by the fetch tool; apostrophes may be typographic (’) on the page.

**Redundancy check:** Not redundant. The overview card lists tool types; the Restricted Session Scope card covers the privilege ceiling; this card covers the base RBAC and rights model.

**Perspective category:** Institutional
