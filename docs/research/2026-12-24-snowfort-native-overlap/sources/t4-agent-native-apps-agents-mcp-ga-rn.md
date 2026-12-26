# Source: Release note, Aug 7 2026: Native Apps Cortex Agents and MCP servers (GA)

**Full citation:** Snowflake Inc. "Aug 7, 2026: Snowflake Native Apps: Cortex Agents and MCP servers (General availability)." Snowflake Documentation, Release Notes (Markdown rendition). 2026-08-07.
**URL:** https://docs.snowflake.com/en/release-notes/2026/other/2026-08-07-native-apps-agents-mcp-ga.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored release note)
**Research topic area:** T4 Snowflake agentic platform: Native Apps and Marketplace as distribution for agent tools; rights model inside apps

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own release note. |
| 2 | Evidence Quality | 6/10 | Announcement, no test data. |
| 3 | Currency | 10/10 | Dated inside the window. |
| 4 | Intent | 7/10 | Announces a status change. |
| 5 | Bias & Objectivity | 6/10 | No limits are listed. |
| 6 | Logic & Coherence | 8/10 | Short and consistent. |
| 7 | Corroboration | 8/10 | Consumer page agrees. |
| 8 | Intellectual Honesty | 6/10 | No caveats given. |
| 9 | Specificity | 7/10 | Names three object kinds. |
| 10 | Relevance | 9/10 | Dates the Native App route. |

**Score notes:**

- Authority: Snowflake is the only source for the release status of its own feature.
- Evidence Quality: A short announcement; nothing on provider or consumer experience.
- Currency: Dated 2026-08-07, inside the research window.
- Intent: States a status change and links to the reference topics.
- Bias & Objectivity: Lists what providers can do; restrictions sit on the linked reference pages.
- Logic & Coherence: Six short paragraphs and one list, no contradiction.
- Corroboration: The consumer-side docs page (card `t4-agent-native-apps-consumer-agents-mcp.md`) describes the same objects, caller access and feature policies.
- Intellectual Honesty: No unsupported cases or prerequisites are stated here.
- Specificity: Names the Cortex Agent, the Snowflake-managed MCP server and the SPCS-hosted MCP server, and the consumer controls.
- Relevance: Establishes that the Native App packaging route for agents and MCP servers is generally available.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Cortex Agents and MCP servers in Snowflake Native Apps reached general availability on 2026-08-07. The page title and its first sentence both say so. In the Markdown rendition the product name appears as the literal placeholder `%native-apps%`, so that sentence is not used as a quote below. No edition requirement is stated.
- Providers can create three kinds of objects in an app's setup script: a Cortex Agent, a Snowflake-managed MCP server, and an SPCS-hosted MCP server.
- The Snowflake-managed MCP server in an app is described as exposing app-owned objects (Cortex Search services, semantic views, procedures, UDFs) as MCP tools.
- Consumers control app-created agents and MCP servers with caller grants and feature policies, and can delegate agent access to specific user roles.
- Apps can use inter-app communication, so one app's agent can call another app's agent or MCP server, only through tools that providers expose and consumers approve.

## Verified Quote(s)

**Location reference:** The page has no subheadings. Quotes 1 and 2 are the second and third items of the bulleted list that follows the sentence beginning "Providers can create the following objects". Quote 3 is the single-sentence paragraph that follows the inter-app paragraphs and comes immediately before "For more information, see the following topics:".

> A Snowflake-managed MCP server, which exposes app-owned objects such as Cortex Search services, semantic views, procedures, and UDFs as MCP tools.

> An SPCS-hosted MCP server, which registers an existing Snowpark Container Services endpoint as an MCP server.

> Consumers control app-created agents and MCP servers with caller grants and feature policies, and can delegate agent access to specific user roles.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Replacement for `t4-agent-native-apps-agents-mcp.md`, which failed verification round 1 on location references. This note carries the release status, the three object kinds, the app-owned scope of the managed MCP server and the consumer-control model. It does not carry these points from the excluded card, which are now without a verified source: that owner's-rights agents are unsupported, that the SYSTEM_EXECUTE_SQL tool is unsupported in app-created managed MCP servers, that chained restricted-caller tools combine by intersection, and that the app holds implicit caller grants on objects it owns. Quotes were read through the fetch tool's rendering of the Markdown rendition; any link markup inside these sentences is not reproduced.

**Redundancy check:** Not redundant. The App Runtime card covers UI packaging announced in December 2026; this card dates and scopes agents and MCP servers inside an app.

**Perspective category:** Institutional
