# Source: Tools for Cortex AI Gateway, GA release note (2026-12-08)

**Full citation:** Snowflake Inc. "Dec 8, 2026: Tools for Cortex AI Gateway (General availability)." Snowflake Documentation release notes, docs.snowflake.com. 2026-12-08.
**URL:** https://docs.snowflake.com/en/release-notes/2026/other/2026-12-08-cortex-ai-gateway-tools-ga
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor release note; primary for date and release status)
**Research topic area:** T4 Snowflake agentic platform: governed distribution of MCP servers to Snowflake AI clients

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Official vendor release note. |
| 2 | Evidence Quality | 7/10 | Primary for date and status. |
| 3 | Currency | 10/10 | Dated 2026-12-08. |
| 4 | Intent | 7/10 | Announcement, factual tone. |
| 5 | Bias & Objectivity | 6/10 | No limits beyond regions. |
| 6 | Logic & Coherence | 8/10 | Clear GA/preview split. |
| 7 | Corroboration | 8/10 | Tools doc page agrees. |
| 8 | Intellectual Honesty | 7/10 | Discloses paid add-on. |
| 9 | Specificity | 9/10 | Names role, regions, add-on. |
| 10 | Relevance | 7/10 | MCP distribution channel. |

**Score notes:**

- Authority: Release notes are Snowflake's record of what shipped and when.
- Evidence Quality: Authoritative for date and status; says nothing about how well the feature works.
- Currency: Published sixteen days before access.
- Intent: An announcement, but written in specification style.
- Bias & Objectivity: Lists region exclusions; gives no functional limitations.
- Logic & Coherence: It separates what is GA from the integrations still in public preview.
- Corroboration: The "Tools" documentation page gives the same client list and the same admin role.
- Intellectual Honesty: It states that granular access control needs an add-on that costs extra.
- Specificity: Names SNOWFLAKE$OPS.MCP$ADMIN, the excluded regions and the Advanced Governance add-on.
- Relevance: Shows how MCP servers are admitted and governed across Snowflake's AI surfaces, which is the channel a third-party MCP server would pass through.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Tools for Cortex AI Gateway reached general availability on 2026-12-08 (it entered preview on 2026-10-19 per the release-notes index). The integrations with CoCo in Snowsight and with Cortex Agents, including Snowflake CoWork, remain in public preview.
- The feature connects AI clients to third-party business tools over MCP; administrators enable servers and control which servers and tools users reach.
- Per-server and per-tool restriction to roles or users (granular access control) requires the Advanced Governance add-on, which incurs additional charges. No Snowflake edition requirement is stated.
- Administration no longer requires ACCOUNTADMIN; the SNOWFLAKE$OPS.MCP$ADMIN database role can be granted to an account role.
- Available in commercial regions on AWS, Azure and GCP, excluding government regions, Azure Southeast Asia (Singapore) and GCP Middle East Central2 (Dammam).

## Verified Quote(s)

**Location reference:** Opening paragraph (first and second quotes); "Granular access control" item (third quote); "Delegated administration" item (fourth quote).

> Tools for Cortex AI Gateway is now generally available.

> The integrations with CoCo in Snowsight and Cortex Agents, including Snowflake CoWork, are in public preview.

> Granular access control requires the Advanced Governance add-on, which incurs additional charges.

> Administering Tools no longer requires the ACCOUNTADMIN role.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Dated, in-window primary evidence that Snowflake now runs an admin-governed MCP distribution layer, with the agent-facing half still in preview and fine-grained control behind a paid add-on. The quotes were read from the Markdown rendering of this release note (same path with `.md`).

**Redundancy check:** Not redundant. The MCP connectors card covers the SQL objects for one agent; this card covers the account-wide gateway, its release status and its add-on requirement.

**Perspective category:** Institutional
