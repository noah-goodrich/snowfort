# Source: Use app-created Cortex Agents and MCP servers (Snowflake docs, consumer side)

**Full citation:** Snowflake Inc. "Use app-created Cortex Agents and MCP servers." Snowflake Documentation (Native App Framework, consumer guide; Markdown rendition). Undated living page; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/developer-guide/native-apps/ui-consumer-agents-mcp.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: Native Apps and Marketplace as distribution for agent tools; rights model inside apps

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own framework docs. |
| 2 | Evidence Quality | 7/10 | Primary guidance, no data. |
| 3 | Currency | 10/10 | Live; feature GA Aug 2026. |
| 4 | Intent | 7/10 | Guidance for consumers. |
| 5 | Bias & Objectivity | 8/10 | Warns about its own model. |
| 6 | Logic & Coherence | 8/10 | Five consistent practices. |
| 7 | Corroboration | 8/10 | GA release note agrees. |
| 8 | Intellectual Honesty | 8/10 | Names a trust-boundary gap. |
| 9 | Specificity | 8/10 | Names commands and tools. |
| 10 | Relevance | 9/10 | Consumer view of option (d). |

**Score notes:**

- Authority: Snowflake defines the Native App Framework and its consumer controls.
- Evidence Quality: Guidance only; no incident or usage data.
- Currency: Fetched live; describes the feature that went generally available on 2026-08-07.
- Intent: Tells consumer administrators how to review and constrain app-created agents.
- Bias & Objectivity: States that access controls do not separate tools inside one agent invocation.
- Logic & Coherence: The five practices (audit, trust boundary, caller privileges, monitoring, feature policies) fit together.
- Corroboration: The 2026-08-07 release note (card `t4-agent-native-apps-agents-mcp-ga-rn.md`) names the same consumer controls.
- Intellectual Honesty: Says one MCP server's response can influence how the agent uses another server's tools.
- Specificity: Names DESCRIBE AGENT, DESCRIBE MCP SERVER, DESCRIBE CUSTOM MCP SERVER, GRANT CALLER and the sandbox tools `code_execution` and `code_toolset_all`.
- Relevance: Shows what a customer has to do, and is warned about, before an audit tool shipped as a Native App agent can read their objects.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- App-created agents cannot access consumer-owned objects until the consumer explicitly grants caller access; consumers are told to grant only what matches the app's reviewed behavior. Sandbox tools need caller access on the consumer workspace and on the data objects as well.
- Consumers are told to inspect an agent before granting access with `DESCRIBE AGENT` (model, tools, system prompt, referenced objects) and MCP servers with `DESCRIBE MCP SERVER` or `DESCRIBE CUSTOM MCP SERVER`.
- RBAC and restricted caller's rights control object access but do not isolate tools from each other inside one agent invocation: with several MCP servers on one agent, tool descriptions and results share the LLM context, and one server's response can influence use of another's tools.
- A consumer can block apps from creating Cortex Agents or MCP servers with a feature policy, at account level or application level.
- Consumers are told to monitor agent activity (threads, tool invocations, traces); for app-initiated runs Snowflake redacts provider implementation details from the event table. The page notes the feature is not available in the People's Republic of China.

## Verified Quote(s)

**Location reference:** Quotes 1 to 3 are in the section "Best practices for consumers": quote 1 in the bullet whose bold lead-in is "Grant caller privileges based on the app's trust boundary." (first sentence after the lead-in); quote 2 in the bullet whose lead-in begins "Understand the trust boundary of an agent" (second sentence after the lead-in); quote 3 in the bullet whose lead-in begins "Audit agent and MCP server specifications" (last sentence). Quote 4 is the first sentence of the section "Block agent and MCP server creation with feature policies".

> App-created agents are blocked from accessing consumer objects unless you explicitly grant caller access.

> When you connect multiple MCP servers to one Cortex Agent, tool descriptions and tool results share the same LLM context.

> Tool descriptions are visible to the LLM and can influence agent behavior.

> A consumer can prevent apps from creating Cortex Agents or MCP servers by using a feature policy.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Replacement for `t4-agent-native-apps-agents-mcp.md`, which failed verification round 1 on location references. This is the consumer-side companion that the excluded card cited without carding. It directly supports the central point for the Native App route: an app's agent reads consumer objects only after explicit consumer caller grants. The page uses "DESCRIBE AGENT", not "DESC AGENT" as the excluded card wrote. It does not state a requirement that the consumer account have Cortex Agents and Snowflake CoWork enabled; that point from the excluded card is unsupported here. Quotes were read through the fetch tool's rendering of the Markdown rendition; the spans chosen contain no apostrophes or code markup.

**Redundancy check:** Not redundant. The release-note card dates the feature and lists the object kinds; this card gives the consumer obligations and the stated trust-boundary gap.

**Perspective category:** Institutional
