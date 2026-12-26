# Source: Use Cortex Agents and MCP servers in a Native App (Snowflake docs)

**Full citation:** Snowflake Inc. "Use Cortex Agents and MCP servers in an app." Snowflake Documentation (Native App Framework), docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/developer-guide/native-apps/agents-mcp-servers
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: Native Apps and Marketplace as distribution for agent tools; rights model inside apps

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own framework docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Reflects Aug-Oct 2026 changes. |
| 4 | Intent | 7/10 | Reference docs for providers. |
| 5 | Bias & Objectivity | 7/10 | Lists hard restrictions. |
| 6 | Logic & Coherence | 8/10 | Rights rules are consistent. |
| 7 | Corroboration | 8/10 | GA note and consumer page agree. |
| 8 | Intellectual Honesty | 8/10 | States what is unsupported. |
| 9 | Specificity | 9/10 | Exact grants and commands. |
| 10 | Relevance | 9/10 | Is packaging option (d). |

**Score notes:**

- Authority: Snowflake defines the Native App Framework.
- Evidence Quality: Specification only; no provider experience data.
- Currency: Covers sandbox tools and SPCS-hosted MCP servers added in the second half of 2026.
- Intent: Documentation for app providers.
- Bias & Objectivity: States several unsupported cases outright.
- Logic & Coherence: The restricted-caller's-rights rules for agents and tools compose without contradiction.
- Corroboration: The 2026-08-07 GA release note and the consumer-side page describe the same objects and grants.
- Intellectual Honesty: It says OAuth is not yet supported on the direct ingress path for SPCS-hosted MCP servers.
- Specificity: Names GRANT CALLER, CREATE MCP SERVER, CREATE CUSTOM MCP SERVER and the unsupported SYSTEM_EXECUTE_SQL tool.
- Relevance: Describes exactly what an audit tool shipped as a Native App could and could not do with agents.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- A Native App can create three kinds of AI objects: Cortex Agents, Snowflake-managed MCP servers, and SPCS-hosted MCP servers (CREATE CUSTOM MCP SERVER). Release status: general availability 2026-08-07 (release note, not this page); no edition requirement stated.
- App-created agents run under restricted caller's rights; owner's-rights agents are not supported. The app gets implicit caller grants only on objects it owns, so reading consumer-owned objects requires the consumer admin to issue explicit caller grants (for example GRANT CALLER USAGE / SELECT).
- A tool that runs as an owner's-rights procedure switches to the owner's identity and the restricted-caller restrictions do not apply inside it; chained restricted-caller tools combine by intersection.
- App-created Snowflake-managed MCP servers can expose only app-owned tools, and the SYSTEM_EXECUTE_SQL tool is not supported there.
- Consumers are told to review the agent with DESC AGENT before granting access; the consumer account needs Cortex Agents and Snowflake CoWork enabled. The companion consumer page (docs.snowflake.com/en/developer-guide/native-apps/ui-consumer-agents-mcp) adds that RBAC and restricted caller's rights do not isolate tools from each other inside one agent run, and that feature policies can block apps from creating agents or MCP servers.

## Verified Quote(s)

**Location reference:** Opening list of AI objects (first quote); section on agent execution rights (second quote); Snowflake-managed MCP server limitations (third quote); caller grants section (fourth quote).

> A Snowflake Native App can include three kinds of AI objects:

> Owner's rights agents aren't supported.

> Snowflake-managed MCP servers created by an app are restricted to app-owned tools.

> The app gets implicit caller grants on objects that it owns.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary source for the Native App route. It shows that the route is GA and Marketplace-distributable but that an app reading account metadata on the consumer's behalf depends on explicit consumer caller grants. The page does not address ACCOUNT_USAGE access specifically; that gap is recorded in the track return.

**Redundancy check:** Not redundant. The App Runtime card covers the UI packaging announced in December 2026; this card covers agents, MCP servers and rights inside an app.

**Perspective category:** Institutional
