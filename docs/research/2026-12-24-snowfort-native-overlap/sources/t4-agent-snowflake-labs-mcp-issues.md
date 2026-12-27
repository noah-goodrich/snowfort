# Source: Snowflake-Labs/mcp issue tracker (self-hosted Snowflake MCP server, archived)

**Full citation:** Snowflake-Labs/mcp contributors and users. "Issues · Snowflake-Labs/mcp" (open issues list for the open-source MCP Server for Snowflake). GitHub. Issues dated 2025-09-04 to 2026-10-12; repository archived by its owner 2026-11-17; read 2026-12-24.
**URL:** https://github.com/Snowflake-Labs/mcp/issues
**Date accessed:** 2026-12-24
**Evidence level:** 8 (user-reported issues: first-hand, anecdotal)
**Research topic area:** T4 Snowflake agentic platform: practitioner experience of running a self-hosted MCP server against Snowflake

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 4/10 | Mixed users and some staff. |
| 2 | Evidence Quality | 4/10 | Individual reports, unverified. |
| 3 | Currency | 8/10 | Latest issue 2026-10-12. |
| 4 | Intent | 8/10 | Users seeking fixes. |
| 5 | Bias & Objectivity | 7/10 | Complaint-skewed by nature. |
| 6 | Logic & Coherence | 6/10 | Titles only; bodies unread. |
| 7 | Corroboration | 6/10 | README deprecation agrees. |
| 8 | Intellectual Honesty | 7/10 | Plain problem statements. |
| 9 | Specificity | 8/10 | Concrete, numbered issues. |
| 10 | Relevance | 7/10 | Self-hosted MCP route. |

**Score notes:**

- Authority: GitHub users of unknown standing, plus a few `sfc-gh-` Snowflake staff accounts.
- Evidence Quality: Each issue is one person's report; none was reproduced for this research.
- Currency: Issues run to October 2026 and the archive notice is dated November 2026.
- Intent: People file issues to get problems fixed, not to persuade.
- Bias & Objectivity: An issue tracker only shows what went wrong.
- Logic & Coherence: Only titles, dates and authors were read, not the discussion threads.
- Corroboration: The repository README marks the project deprecated and points users to the Snowflake-managed MCP server.
- Intellectual Honesty: Titles describe specific failures without overclaiming.
- Specificity: Twenty-one numbered open issues with dates.
- Relevance: Shows the operating burden of the self-hosted MCP route that an external tool would otherwise take.

**Score band:** borderline

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Snowflake's own open-source, self-hosted MCP server (Snowflake-Labs/mcp; 302 stars, 112 forks) was archived by its owner on 2026-11-17 with 21 issues still open; its README marks it deprecated and directs users to the Snowflake-managed MCP server. Status: deprecation of a community tool, not a product release.
- Open issues show recurring operating problems for a self-hosted server: authentication token expiry breaking all tool calls until restart (#176, 2026-03-20), PEM private key configuration not working (#177), a request to disable or pin SECONDARY_ROLES to avoid inheriting all permissions (#165, 2026-02-03), and semantic-view tools bypassing permission middleware (#166).
- Two late issues are about security hygiene of the project itself: a request for a private security disclosure channel (#195, 2026-10-12) and dependency floors allowing vulnerable connector versions (#194, 2026-10-09).
- An issue by a Snowflake staff account (#158, 2025-12-18) concerned working toward archiving the project, so the deprecation was signalled about eleven months before the archive.
- Limits of this source: issue bodies and resolutions were not read, closed issues were not reviewed, and the sample says nothing about the Snowflake-managed server's reliability.

## Verified Quote(s)

**Location reference:** Open issues list; issue #176 title (first quote); issue #165 title (second quote); issue #184 title (third quote); issue #188 title (fourth quote).

> Authentication token expiry causes all tool calls to fail until server restart (no auto-reconnect on expired token)

> Option to disable or specify SECONDARY_ROLES (Avoid inheriting all permissions)

> ImportError: cannot import name 'FakeConnection' from 'fakeredis.aioredis' on startup

> Extract SHOW command as a new sql_statement_permissions

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Borderline band and the lowest-scoring source that cleared the bar in this track. Included as gap-fill: Reddit and Stack Overflow were not reachable by the research tools, and this is the only first-hand user evidence located for the self-hosted MCP route. It also carries a dated, in-window fact (the 2026-11-17 archive) that bears on whether a self-hosted MCP server is a direction Snowflake itself is sustaining.

**Redundancy check:** Not redundant. The managed-MCP and MCP-connectors cards are vendor specifications; this is the only user-experience evidence on MCP in the track.

**Perspective category:** Boots-on-the-ground
