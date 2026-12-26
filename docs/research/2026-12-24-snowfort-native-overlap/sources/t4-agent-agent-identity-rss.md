# Source: Agent identity (Snowflake docs)

**Full citation:** Snowflake Inc. "Agent identity." Snowflake Documentation, User Guide (Markdown rendition). Undated living page; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/agent-identity.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: least-privilege controls for agents and agent tools

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own security docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Live; covers Sep 2026 RSS. |
| 4 | Intent | 7/10 | Reference docs for admins. |
| 5 | Bias & Objectivity | 7/10 | Says what is not agentic. |
| 6 | Logic & Coherence | 8/10 | Paths and controls line up. |
| 7 | Corroboration | 8/10 | RSS release note agrees. |
| 8 | Intellectual Honesty | 7/10 | States an identity gap. |
| 9 | Specificity | 9/10 | Names params and functions. |
| 10 | Relevance | 8/10 | When the ceiling applies. |

**Score notes:**

- Authority: Snowflake defines how it identifies agent sessions.
- Evidence Quality: Specification only.
- Currency: Fetched live; describes Restricted Session Scope, generally available since September 2026.
- Intent: Documentation for security administrators and application builders.
- Bias & Objectivity: States that some delegated sessions are not treated as agentic.
- Logic & Coherence: Identification paths, audit columns and the session ceiling are tied together consistently.
- Corroboration: The 2026-09-03 release note (card `t4-agent-rss-admin-managed-ga-rn.md`) gives the same ceiling definition, intersection rule and session-policy property.
- Intellectual Honesty: The identification-path table says programmatic access tokens alone do not make a session agentic.
- Specificity: Names `AGENT_RESTRICTED_SESSION_SCOPE`, `IS_AGENT_ACTIVATED`, `IS_AGENTIC = TRUE`, the `SERVICE_AGENT` user type and the `SNOWFLAKE$DATA_READ_WITH_AI` scope.
- Relevance: Shows when the read-only ceiling actually applies to a tool that connects to Snowflake, which decides whether an external CLI is covered by it.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- A Restricted Session Scope is a privilege ceiling that intersects with the user's privileges and never adds any. It is set through `AGENT_RESTRICTED_SESSION_SCOPE` on a session policy and applies only when an agent is active (`IS_AGENT_ACTIVATED` returns TRUE).
- There are three ways to apply an RSS: the session policy, a delegated access token for one agent task (the ceiling then applies to every session from that token, agent active or not), and an individual chat in CoCo CLI, CoCo Desktop or CoCo in Snowsight.
- Identification gap: in the "Choose an identification path" table, the delegated OAuth rows say Snowflake does not treat sessions that use other delegated methods, such as programmatic access tokens alone, as agentic unless a supported agent identity path is also used. An autonomous agent is identified by a `SERVICE_AGENT` user. A session-policy RSS therefore does not bind a tool that connects by ordinary key-pair or token without one of those paths.
- One predefined scope is named here, `SNOWFLAKE$DATA_READ_WITH_AI`, as a read-only ceiling that still allows AI-related objects. The other predefined scopes are not named on this page.
- RSS and agent-aware data protection policies are described as complementary: RSS limits which databases and operations the agent can reach, masking and related policies limit which column values are visible. Audit columns named on the page: `agent_type` in query history and `agents_info` in access history.

## Verified Quote(s)

**Location reference:** All four quotes are in the section "Control agent access in a user session". Quotes 1 and 2 are consecutive sentences in the prose before the list introduced by "Typical ways to use RSS include:"; they come after the sentence that mentions `IS_AGENT_ACTIVATED`. Quote 3 is also before that list; one short "For details, see" sentence separates it from quote 2. Quote 4 is the first sentence of the prose that follows the list.

> An application can also attach an RSS directly to a delegated access token for one agent task.

> A token-bound RSS applies to every session created from the token, whether or not an agent is active.

> Users can also apply an RSS to an individual chat in CoCo CLI, CoCo Desktop, or CoCo in Snowsight.

> RSS and agent-aware data protection policies are complementary.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Replacement for `t4-agent-restricted-session-scope.md`, which failed verification round 1 on a location reference. It supports that card's findings on the three ways to apply an RSS and, in part, its finding that non-agent connections do not activate the ceiling. The table sentence about programmatic access tokens is summarized under Key Findings and not quoted because it contains an apostrophe that may render differently between renditions. This page does not support the excluded card's statements on owner's-rights stored procedures, role blocklist matching, or the full list of predefined scopes. Quotes were read through the fetch tool's raw-Markdown rendering; the sentences chosen contain no link or code markup.

**Redundancy check:** Not redundant. The release-note cards date the control; this card ties the ceiling to agent identification, which determines when it applies.

**Perspective category:** Institutional
