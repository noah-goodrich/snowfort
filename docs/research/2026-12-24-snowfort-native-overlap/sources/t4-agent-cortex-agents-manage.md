# Source: Create and manage agents (Snowflake docs)

**Full citation:** Snowflake Inc. "Create and manage agents." Snowflake Documentation, User Guide, Cortex Agents (Markdown rendition). Undated living page; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-manage.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: Cortex Agents tool types and how a third-party tool could plug in

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own product docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Live page, current tools. |
| 4 | Intent | 7/10 | How-to docs for builders. |
| 5 | Bias & Objectivity | 7/10 | Descriptive, no claims. |
| 6 | Logic & Coherence | 8/10 | Tool list is consistent. |
| 7 | Corroboration | 7/10 | Connector card agrees. |
| 8 | Intellectual Honesty | 6/10 | Limits live elsewhere. |
| 9 | Specificity | 8/10 | Names each tool resource. |
| 10 | Relevance | 9/10 | Lists the plug-in points. |

**Score notes:**

- Authority: Snowflake defines the tool types an agent accepts.
- Evidence Quality: Specification only.
- Currency: Fetched live on 2026-12-24; lists agent skills, MCP connectors, agent toolsets and web search.
- Intent: Task documentation for people building agents.
- Bias & Objectivity: Describes configuration; makes no comparative or marketing claim in the section read.
- Logic & Coherence: The bulleted tool list and the table that follows it name the same ten tools.
- Corroboration: The MCP connectors card (`t4-agent-mcp-connectors.md`) describes the same remote-server tool type from its own page.
- Intellectual Honesty: Limits, pricing and regional availability are not on this page; they sit on the overview and pricing pages.
- Specificity: Names the resource each tool needs, for example the warehouse for a custom tool.
- Relevance: Enumerates the ways a third-party capability can be attached to a Cortex Agent.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The "Add tools" section lists ten tool types, in this order: Cortex Analyst (semantic views), Cortex Search, analytical search, code execution (Python in a sandbox), Data to Chart, custom tools, agent skills, MCP connectors, agent toolsets and web search.
- Custom tools are stored procedures or user-defined functions, supplied together with the warehouse that runs them. This is the route by which existing SQL or Python logic becomes an agent tool.
- Agent skills are a tool type on a Cortex Agent in their own right, separate from MCP connectors (a remote MCP server) and from agent toolsets (inheriting another agent's tools at run time).
- Data to Chart is available to agents by default and does not have to be added to the tool list.
- "Analytical search" is the only entry labelled Public Preview in this section. The fetch reported no other preview label on the page.
- Not supported by this page, and so without a verified source after the overview card failed: the "fully managed agentic platform" wording, the billing statements (token-based orchestration charge, extra cost for some tools), the default limit of 1,000 requests per minute, the regional exclusion and the Streamlit limitation. Access roles are covered by `t4-agent-agents-access-control.md` and AI Credits by `t4-agent-ai-pricing.md`.

## Verified Quote(s)

**Location reference:** All three quotes are in the section "Add tools", in the bulleted list of tools that follows the introductory sentences (the list sits inside a blockquote in the Markdown rendition, and comes before the table). Quote 1: fifth bullet, bold lead-in "Data to Chart:", first sentence after the lead-in. Quote 2: sixth bullet, bold lead-in "Custom tools:", opening clause of the sentence after the lead-in, up to the first comma. Quote 3: seventh bullet, bold lead-in "Agent skills:", the sentence after the lead-in.

> Lets the agent generate visualizations from data returned by other tools.

> Provide the stored procedure or user-defined function (UDF) that implements your logic

> Add a packaged agent skill to give the agent repeatable, task-specific capabilities.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Replacement for `t4-agent-cortex-agents-overview.md`, which failed verification round 2 on a wrong section for one quote and a punctuation mismatch in another. That card was the only one that enumerated the Cortex Agents tool types; this page enumerates the same ten from its own text. It does not carry the overview card's billing, limits or availability findings, which are listed in the last Key Finding as unsupported. Quotes were read through the fetch tool's rendering of the Markdown rendition and each was returned identically by two separate fetches; the spans chosen contain no apostrophes or code markup.

**Redundancy check:** Not redundant. The access-control card covers privileges and the pricing card covers AI Credits; with the overview card failed, this is the only card that lists the tool types.

**Perspective category:** Institutional
