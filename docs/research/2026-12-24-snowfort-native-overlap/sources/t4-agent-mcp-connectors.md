# Source: MCP Connectors for Cortex Agents and CoWork (Snowflake docs)

**Full citation:** Snowflake Inc. "MCP Connectors." Snowflake Documentation, docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-mcp-connectors
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: how an external (self-hosted) MCP server plugs into Cortex Agents; trust model

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own product docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Live page, CoWork naming. |
| 4 | Intent | 7/10 | Reference docs for admins. |
| 5 | Bias & Objectivity | 7/10 | Disclaims third-party servers. |
| 6 | Logic & Coherence | 8/10 | Setup steps are consistent. |
| 7 | Corroboration | 7/10 | CIO and gateway note agree. |
| 8 | Intellectual Honesty | 8/10 | States non-verification plainly. |
| 9 | Specificity | 9/10 | Exact SQL objects and params. |
| 10 | Relevance | 8/10 | Path for a self-hosted MCP. |

**Score notes:**

- Authority: Snowflake defines its own connector objects.
- Evidence Quality: Specification only; no evidence of how well custom servers work in practice.
- Currency: Uses Snowflake CoWork naming, so it reflects the post-June-2026 product.
- Intent: Documentation for administrators registering remote servers.
- Bias & Objectivity: It states that external servers are not verified by Snowflake and lists unsupported protocol features.
- Logic & Coherence: API integration, server object and agent attachment follow in order.
- Corroboration: CIO (2026-06-02) reported MCP connectors as generally available; the 2026-12-08 gateway release note describes the same connect-to-third-party model.
- Intellectual Honesty: Notes that a refresh-token validity of 0 means the token never expires and recommends a finite value.
- Specificity: Names API_PROVIDER = external_mcp, CREATE EXTERNAL MCP SERVER, the OAuth types and the callback URL.
- Relevance: It is the route by which a tool vendor's own MCP server would reach Cortex Agents.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- A remote MCP server is registered by an administrator: an API integration with API_PROVIDER = external_mcp, then CREATE EXTERNAL MCP SERVER, then the agent developer adds the server to the agent specification.
- Only OAuth is supported for the remote server (standard OAuth2 with client ID/secret, or Dynamic Client Registration). Pre-built connectors are named for Atlassian, GitHub, Glean, Linear and Salesforce; any MCP-compatible endpoint can be configured manually, scoped by API_ALLOWED_PREFIXES.
- Snowflake states that it does not provide, maintain or verify external MCP servers, and that access to a server does not grant access to its tools.
- Only the MCP tools capability is supported for external servers (no resources, prompts, roots, sampling or notifications).
- The page carries no GA or preview label and no edition requirement; by default only account administrators hold the privileges to create these objects.

## Verified Quote(s)

**Location reference:** Opening definition paragraph (first quote); security/usage notes on third-party servers (second quote); access-control notes (third quote); integration management notes on disabling (fourth quote).

> An MCP connector in Snowflake connects Snowflake CoWork and Cortex Agents to a remote Model Context Protocol (MCP) server

> External MCP servers are not provided, maintained, or verified by Snowflake.

> Access to an MCP server doesn't automatically grant access to its tools.

> Disabling immediately invalidates all user tokens and triggers a call to the MCP server's revocation endpoint.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Establishes the capability and trust terms for the self-hosted-MCP packaging route: it is possible, it is admin-gated, it must speak OAuth, and Snowflake explicitly disclaims the server. Release status of MCP connectors is not stated on this page; that gap is recorded in the track return.

**Redundancy check:** Not redundant. The managed-MCP card covers Snowflake as the MCP server; this card covers Snowflake agents as the MCP client of someone else's server.

**Perspective category:** Institutional
