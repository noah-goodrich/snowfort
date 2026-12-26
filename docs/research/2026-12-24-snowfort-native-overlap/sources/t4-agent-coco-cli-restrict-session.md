# Source: CoCo CLI docs, section "Restrict a session" (Snowflake docs)

**Full citation:** Snowflake Inc. "CoCo CLI." Snowflake Documentation, User Guide, Cortex Code (Markdown rendition), section "Restrict a session". Undated living page; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-cli.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: least-privilege controls for agents and agent tools

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own CLI docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Live; feature GA Sep 2026. |
| 4 | Intent | 7/10 | How-to for CLI users. |
| 5 | Bias & Objectivity | 7/10 | States what cannot be done. |
| 6 | Logic & Coherence | 8/10 | Steps and rules are clear. |
| 7 | Corroboration | 7/10 | GA note agrees; one nuance. |
| 8 | Intellectual Honesty | 7/10 | States the in-session limit. |
| 9 | Specificity | 9/10 | Exact commands and flag. |
| 10 | Relevance | 8/10 | How a skill run is held RO. |

**Score notes:**

- Authority: Snowflake documents its own CLI.
- Evidence Quality: Specification only; no independent test that the restriction holds.
- Currency: Fetched live; user-managed RSS went generally available on 2026-09-14.
- Intent: Task documentation.
- Bias & Objectivity: Says the restriction cannot be removed or relaxed in the session.
- Logic & Coherence: Four numbered steps, a startup flag and one rule about in-session changes.
- Corroboration: The 2026-09-14 release note (card `t4-agent-rss-user-managed-coco-ga-rn.md`) states the same narrow-only rule. See the nuance under Key Findings.
- Intellectual Honesty: States that a new session is needed to run without the restriction.
- Specificity: Names `/guardrails`, `/guardrails status`, the `--with-restricted-session-scope` startup flag and the `USER$<username>.RSS` storage location.
- Relevance: A WAF or audit skill runs inside a CoCo CLI session; this is how a user holds that session to read-only.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- In CoCo CLI a user can restrict the current session with a Restricted Session Scope in three ways: read-only access, allow only selected roles, or block selected roles.
- The restriction is narrow-only: it sits under the user's roles and any administrator-enforced scope.
- Mechanics: run `/guardrails`, choose "Restrict this session", then apply an existing RSS or read-only access; a reusable scope can be created and is stored in `USER$<username>.RSS`; `/guardrails status` shows the active restriction; a named scope can be applied at startup with `cortex --with-restricted-session-scope=<name>`.
- Once an RSS is active, the page says the user can switch to another RSS but cannot remove or relax the restriction in the current session; a new session is needed to run without it.
- Nuance against the excluded card: that card reported the RSS reference page as saying an activated RSS cannot be changed, unset or escalated within the session. This page says switching to another RSS is allowed. The two statements may describe different cases (agent-activated admin scope versus user-managed CLI scope); this was not resolved.

## Verified Quote(s)

**Location reference:** All three quotes are in the section headed "Restrict a session". Quotes 1 and 2 are the second and third sentences of that section, before the line "To restrict the current session:". Quote 3 comes after the `cortex --with-restricted-session-scope=READONLY_PM` example near the end of the section; it is the sentence that directly follows the one beginning "After an RSS is active,".

> You can apply read-only access, allow only selected roles, or block selected roles.

> An RSS only narrows the privileges available through your roles and any administrator-enforced scope.

> Start a new session to run without the user-managed RSS.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Replacement for `t4-agent-restricted-session-scope.md`, which failed verification round 1 on a location reference. It supports, for the CoCo CLI case, the excluded card's findings on per-chat restriction and on persistence of a restriction within a session, and it qualifies the second one (switching is allowed). The sentence beginning "After an RSS is active," is summarized under Key Findings and not quoted, because it contains an apostrophe that may render differently between renditions. Quotes were read through the fetch tool's rendering of the Markdown rendition.

**Redundancy check:** Not redundant. The release-note cards give dates and definitions; this card gives the session-level mechanics and the in-session rule.

**Perspective category:** Institutional
