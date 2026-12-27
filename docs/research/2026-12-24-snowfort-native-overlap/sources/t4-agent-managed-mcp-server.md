# Source: Snowflake-managed MCP server (Snowflake docs)

**Full citation:** Snowflake Inc. "Snowflake-managed MCP server." Snowflake Documentation, docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/user-guide/snowflake-cortex/cortex-agents-mcp
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: Snowflake-managed MCP server (status, tools exposed, auth, RBAC)

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own product docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Includes Nov-Dec 2026 changes. |
| 4 | Intent | 7/10 | Reference docs for builders. |
| 5 | Bias & Objectivity | 7/10 | Lists unsupported MCP parts. |
| 6 | Logic & Coherence | 8/10 | Privileges and limits consistent. |
| 7 | Corroboration | 8/10 | Matches three release notes. |
| 8 | Intellectual Honesty | 8/10 | Warns results leave Snowflake. |
| 9 | Specificity | 9/10 | Exact tool types and limits. |
| 10 | Relevance | 9/10 | Is packaging option (c). |

**Score notes:**

- Authority: Snowflake defines its own MCP server object.
- Evidence Quality: Specification of behavior; no interoperability or reliability data.
- Currency: Describes automatic backgrounding of agent calls, announced 2026-12-08, and the background argument announced 2026-11-04.
- Intent: Documentation for developers exposing Snowflake objects to MCP clients.
- Bias & Objectivity: States that resources, prompts, roots and sampling are unsupported and that dynamic client registration is not supported.
- Logic & Coherence: Tool types, per-tool privileges and limits form a consistent model.
- Corroboration: Release notes of 2026-07-22, 2026-11-04 and 2026-12-08 describe the same server and tool names.
- Intellectual Honesty: The security section says tool results leave Snowflake and that each tool needs its own grant.
- Specificity: 50-tool cap, 15-minute call timeout, 250 KB truncation, recursion depth 10, protocol revision 2025-11-25.
- Relevance: This is the object an audit tool's stored procedures would be exposed through.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The server is a schema-level object made with CREATE MCP SERVER from a YAML specification. Tool types: CORTEX_AGENT_RUN, CODING_AGENT, CORTEX_SEARCH_SERVICE_QUERY, CORTEX_ANALYST_MESSAGE (semantic views only), SYSTEM_EXECUTE_SQL, and GENERIC (UDFs and stored procedures). There is no ALTER; changes need CREATE OR REPLACE, which drops grants.
- Authentication is OAuth (Snowflake OAuth by default, External OAuth optional) or a programmatic access token; dynamic client registration is not supported. Key-pair authentication is not mentioned.
- RBAC is two-layer: USAGE on the MCP server lets a role connect and list tools, but each tool also needs its own privilege (USAGE on the procedure/UDF, agent or search service; SELECT on the semantic view). SQL execution runs with the caller's role.
- Limits: 50 tools per server; only the MCP "tools" capability; 15-minute tools/call timeout; responses truncated at 250 KB for generic and SQL tools; MCP server objects are not replicated in failover groups.
- The page carries no preview label (GA 2025-11-04 is pre-window baseline) and states no edition requirement. It does not state pricing for the server itself and does not use the terms owner's rights or caller's rights for procedure tools.

## Verified Quote(s)

**Location reference:** "MCP server security recommendations" (first and second quotes); "Create an MCP server object" (third quote); "Limitations" (fourth and fifth quotes); "Set up OAuth authentication" (sixth quote).

> Access to the MCP Server does not give access to the tools. Permission needs to be granted for each tool.

> Tool results leave Snowflake.

> Snowflake recommends exposing a Cortex Agent as the client-facing MCP tool.

> Each MCP server supports a maximum of 50 tools.

> It doesn't support the following constructs in the MCP protocol: resources, prompts, roots, and sampling.

> The Snowflake-managed MCP server doesn't support dynamic client registration.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary source for packaging option (c) in its Snowflake-managed form: it shows that stored procedures and UDFs can be published as GENERIC MCP tools under Snowflake RBAC, and what the server cannot do. In-window changes (External OAuth GA 2026-07-22; background runs 2026-11-04; auto-backgrounding 2026-12-08) were confirmed from the release-note pages, not from this page.

**Redundancy check:** Not redundant. The MCP connectors card covers the opposite direction (agents calling an external MCP server); this card covers Snowflake serving tools to MCP clients.

**Perspective category:** Institutional
