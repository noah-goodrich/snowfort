# Source: Cortex Agents overview (Snowflake docs)

**Full citation:** Snowflake Inc. "Cortex Agents." Snowflake Documentation, docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation; primary for product behavior)
**Research topic area:** T4 Snowflake agentic platform: Cortex Agents status, orchestration, tool types, billing

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own product docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Live page, reflects Dec 2026. |
| 4 | Intent | 7/10 | Reference docs, not sales copy. |
| 5 | Bias & Objectivity | 6/10 | Vendor view; lists limits. |
| 6 | Logic & Coherence | 8/10 | Consistent, well structured. |
| 7 | Corroboration | 8/10 | Matches setup and pricing docs. |
| 8 | Intellectual Honesty | 7/10 | States limits and extra costs. |
| 9 | Specificity | 9/10 | Names tools, limits, roles. |
| 10 | Relevance | 9/10 | Defines the agent tool surface. |

**Score notes:**

- Authority: Snowflake is the only authoritative source for what its own agent platform supports.
- Evidence Quality: The page is a specification of behavior, not a measurement; it carries no accuracy or reliability data.
- Currency: The page uses the post-June-2026 product names (Snowflake CoWork) and lists tools that shipped in the window.
- Intent: Reference documentation written to let customers build, with an indirect commercial interest.
- Bias & Objectivity: It lists rate limits, regional gaps and a Streamlit limitation, but offers no comparison with alternatives.
- Logic & Coherence: Tool list, orchestration loop, access control and cost sections agree with each other.
- Corroboration: The access-control page and the AI pricing page state the same roles and token billing.
- Intellectual Honesty: It says several tools "can add cost beyond orchestration" and that regional availability does not imply FedRAMP assessment.
- Specificity: Gives the 1,000 requests-per-minute default limit and the exact database role names.
- Relevance: Directly answers which tool types an external audit tool could plug into.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Cortex Agents is described as a fully managed agentic platform; the page carries no preview label on the product itself (GA is pre-window baseline). Only "Analytical search" is labelled Public Preview on this page.
- Tool types listed: Cortex Analyst (semantic views), Cortex Search, analytical search (preview), code execution (Python sandbox), Data to Chart, custom tools (stored procedures and UDFs), agent skills, MCP connectors (remote MCP servers), agent toolsets (other agents), and web search (account-level enablement).
- Billing: orchestration is charged on tokens; custom tools incur warehouse cost; code execution, MCP connectors, web search and skills can add cost. Controls named are an orchestration budget on an agent, resource budgets and per-user quotas.
- Access: callers need the SNOWFLAKE.CORTEX_USER or SNOWFLAKE.CORTEX_AGENT_USER database role plus privileges on the agent and on each tool's objects; a run can continue with whichever tools remain accessible.
- Limits: default 1,000 requests per minute per account; not available in Azure US Gov Virginia (non-FedRAMP High); the Agents API is not supported from a warehouse-runtime Streamlit in Snowflake app. No edition requirement is stated on the page.

## Verified Quote(s)

**Location reference:** Overview paragraph (first quote); "Access control" discussion (second and third quotes); "Cost" section (fourth quote); "Tools" list, Data to Chart entry (fifth quote).

> a fully managed agentic platform

> Cortex Agents determines permissions from the Snowflake context of the request.

> Data access is governed by Snowflake privileges and the execution context of each configured tool.

> Orchestration is charged based on the tokens used.

> Generates visualizations from data returned by other tools.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary definition of the platform an "agentic Snowfort" would plug into: it fixes the tool types, the billing model and the access model. Quotes were returned by the fetch tool as short passages; a verifier should re-check them in place.

**Redundancy check:** Not redundant. The access-control card covers privileges in depth and the pricing card covers AI Credits; this card is the only one that enumerates the tool types.

**Perspective category:** Institutional
