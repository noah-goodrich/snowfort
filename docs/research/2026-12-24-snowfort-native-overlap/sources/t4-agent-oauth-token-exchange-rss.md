# Source: OAuth token exchange for agent delegation (Snowflake docs)

**Full citation:** Snowflake Inc. "OAuth token exchange for agent delegation." Snowflake Documentation, User Guide (Markdown rendition). Undated living page; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/oauth-token-exchange.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: least-privilege controls for agents and agent tools

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own security docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Live; covers 2026 RSS. |
| 4 | Intent | 7/10 | Reference docs for builders. |
| 5 | Bias & Objectivity | 8/10 | Has a "doesn't cover" part. |
| 6 | Logic & Coherence | 8/10 | Ceiling rules line up. |
| 7 | Corroboration | 8/10 | RSS release notes agree. |
| 8 | Intellectual Honesty | 8/10 | States ceiling gaps. |
| 9 | Specificity | 9/10 | Names scopes and fields. |
| 10 | Relevance | 8/10 | Read-only ceiling for tools. |

**Score notes:**

- Authority: Snowflake defines how delegated tokens and their ceilings work.
- Evidence Quality: Specification only.
- Currency: Fetched live on 2026-12-24; describes Restricted Session Scope, generally available since September 2026.
- Intent: Documentation for application builders who delegate a user's access to an agent.
- Bias & Objectivity: Has a subsection on what the ceiling does not cover and a section on protecting the subject token.
- Logic & Coherence: The ceiling, the user's roles and the admin-managed scope combine by intersection throughout.
- Corroboration: The 2026-09-03 release note (card `t4-agent-rss-admin-managed-ga-rn.md`) and the agent identity page (card `t4-agent-agent-identity-rss.md`) give the same ceiling rule and the same token-bound route.
- Intellectual Honesty: States that a scope does not limit how much data is read or where results are sent, and that the scope gives no protection if the agent can read the subject token.
- Specificity: Names the three predefined scopes, the `authorization_details` parameter and the `snowflake-rss.v1` entry type.
- Relevance: Names the predefined read-only scopes an agent-run audit could be held to, and says where that ceiling stops.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- An application can exchange a user's token for a delegated token that carries a Restricted Session Scope (RSS). The scope applies only to sessions created from that token; the user's role grants and other sessions are unchanged.
- The scope is a ceiling and never a grant: an action succeeds only if the user's roles allow it and the scope allows it. If a session policy also sets an admin-managed scope and the session is agentic, Snowflake enforces the intersection of both.
- Three predefined scopes are named in the table under "Set the privilege ceiling", in the row "Use a Snowflake-defined scope": `SNOWFLAKE$DATA_READ`, `SNOWFLAKE$DATA_READ_PROGRAM_USAGE` and `SNOWFLAKE$DATA_READ_WITH_AI`. The other two rows allow a named restricted session scope object or an inline YAML definition. The page gives one behaviour of the first scope: under `SNOWFLAKE$DATA_READ` an agent cannot call a stored procedure even when it is granted to PUBLIC, because that scope does not allow procedure usage. These sentences are summarized, not quoted, because they contain code markup.
- Stated gaps: a scope limits which privileges a session can use, not how much data the agent reads within them or where it sends results; `SNOWFLAKE$DATA_READ` allows reading every object the session's role can read; anyone who holds a valid subject token can exchange it, including for a token with no scope.
- A token is bound to the named scope object itself, so a later ALTER, including one that loosens the scope, applies at once to tokens and sessions already issued. The page carries no GA or preview label.
- Not supported by this page, and so still without a verified source after `t4-agent-restricted-session-scope.md` failed: that an owner's-rights stored procedure can still modify objects under `SNOWFLAKE$DATA_READ_PROGRAM_USAGE`, that role blocklists match names exactly, that an agent inherits the user's full privileges by default, and that an activated scope cannot be changed, unset or escalated within the session. The contents of the second and third predefined scopes are also not described here, only their names.

## Verified Quote(s)

**Location reference:** Quote 1: section "How delegation works", the paragraph that follows the numbered list, second sentence. Quote 2: section "Set the privilege ceiling", first sentence of the paragraph that comes immediately before the paragraph beginning "Use the following table to choose how to specify the scope:". Quotes 3 and 4: section "What the ceiling doesn't cover" (a subsection of "Set the privilege ceiling"), which has one paragraph; quote 3 is its first sentence and quote 4 is its fourth and last sentence.

> The RSS applies only to sessions that are created from the exchanged token.

> An RSS is a ceiling, not a grant.

> An RSS limits which privileges a session can use.

> To limit an agent to specific databases, schemas, or objects, use a named or inline RSS.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Replacement for `t4-agent-restricted-session-scope.md`, which failed verification rounds 1 and 2 on a location reference. Earlier replacement cards (`t4-agent-rss-admin-managed-ga-rn.md`, `t4-agent-agent-identity-rss.md`) recorded that the list of predefined scopes had lost its verified source; this page names all three and adds the vendor's own statement of what the ceiling does not cover. The points it does not restore are listed in the last Key Finding. Quotes were read through the fetch tool's rendering of the Markdown rendition and each was returned identically by two separate fetches; the sentences chosen contain no apostrophes, link markup or code markup.

**Redundancy check:** Partly overlaps `t4-agent-agent-identity-rss.md`, which mentions the token-bound route in one sentence. This card's distinct contribution is the three predefined scope names, the procedure-usage behaviour of the read scope and the stated gaps.

**Perspective category:** Institutional
