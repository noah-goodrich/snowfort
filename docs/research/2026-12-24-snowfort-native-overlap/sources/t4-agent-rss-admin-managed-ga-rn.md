# Source: Release note, Sep 3 2026: Restricted Session Scope for agents (GA)

**Full citation:** Snowflake Inc. "Sep 3, 2026: Restricted Session Scope for agents (General availability)." Snowflake Documentation, Release Notes (Markdown rendition). 2026-09-03.
**URL:** https://docs.snowflake.com/en/release-notes/2026/other/2026-09-03-restricted-session-scope.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored release note)
**Research topic area:** T4 Snowflake agentic platform: least-privilege controls for agents and agent tools

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own release note. |
| 2 | Evidence Quality | 6/10 | Announcement, no test data. |
| 3 | Currency | 10/10 | Dated inside the window. |
| 4 | Intent | 7/10 | Announces a status change. |
| 5 | Bias & Objectivity | 6/10 | No gaps are listed. |
| 6 | Logic & Coherence | 8/10 | Short and consistent. |
| 7 | Corroboration | 8/10 | Agent identity page agrees. |
| 8 | Intellectual Honesty | 6/10 | No caveats given. |
| 9 | Specificity | 8/10 | Names the policy property. |
| 10 | Relevance | 8/10 | Read-only ceiling for audits. |

**Score notes:**

- Authority: Snowflake is the only source for the release status of its own control.
- Evidence Quality: A short announcement; no independent test of the ceiling.
- Currency: Dated 2026-09-03, inside the research window.
- Intent: States a status change and links to the reference topic.
- Bias & Objectivity: Says what the control does; the cases it does not cover are on the reference page, not here.
- Logic & Coherence: Four short paragraphs, no contradiction.
- Corroboration: The Agent identity docs page (card `t4-agent-agent-identity-rss.md`) describes the same ceiling, the same session-policy property and the same intersection rule.
- Intellectual Honesty: No limitations are stated in the note itself.
- Specificity: Names `AGENT_RESTRICTED_SESSION_SCOPE` and the three ways to supply a scope to a session policy.
- Relevance: An audit skill or agent is a read-only workload; this is the first-party way to enforce that from the admin side.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Restricted Session Scope (RSS) reached general availability on 2026-09-03. This note covers admin-managed RSS, which administrators apply through session policies. No edition requirement is stated.
- An RSS is a ceiling on what an agent can do for a user. It intersects with RBAC and never adds privileges the user's roles do not already give.
- To apply it, an administrator sets `AGENT_RESTRICTED_SESSION_SCOPE` on a session policy and attaches the policy to the account or to specific users. The property takes effect only while an agent is active.
- The session policy can reference a Snowflake predefined scope, a restricted session scope object, or inline RSS YAML. The note does not name the predefined scopes.
- The note points to a separate 2026-09-14 announcement for user-managed RSS in CoCo clients.

## Verified Quote(s)

**Location reference:** The page has no subheadings. Quotes 1 and 2 are the first and second sentences of the first paragraph. Quote 3 is the first sentence of the second paragraph. Quote 4 is the second sentence of the third paragraph, the paragraph that begins "To apply an RSS, set".

> With this release, Restricted Session Scope (RSS) is generally available.

> An RSS is a privilege ceiling that limits what an agent can do on behalf of a user.

> This announcement covers admin-managed RSS, which administrators apply with session policies.

> The property applies only when an agent is active.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Replacement for `t4-agent-restricted-session-scope.md`, which failed verification round 1 on a location reference. It carries the release status, the ceiling definition, the intersection with RBAC and the session-policy mechanism. It does not carry these points from the excluded card, which are now without a verified source: the names and contents of the three predefined scopes, that owner's-rights stored procedures can still modify objects under one predefined scope, that role blocklists match names exactly, and that an agent inherits the user's full privileges by default. Quotes were read through the fetch tool's rendering of the Markdown rendition; the sentences chosen contain no apostrophes or code markup.

**Redundancy check:** Not redundant. The access-control card covers base RBAC and rights; this card dates and defines the agent-specific ceiling.

**Perspective category:** Institutional
