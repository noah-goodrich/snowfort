# Source: Release note, Sep 14 2026: User-managed Restricted Session Scope in CoCo (GA)

**Full citation:** Snowflake Inc. "Sep 14, 2026: User-managed Restricted Session Scope in CoCo (General availability)." Snowflake Documentation, Release Notes (Markdown rendition). 2026-09-14.
**URL:** https://docs.snowflake.com/en/release-notes/2026/other/2026-09-14-restricted-session-scope-coco.md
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
| 6 | Logic & Coherence | 8/10 | Three sentences, consistent. |
| 7 | Corroboration | 7/10 | CLI page agrees; date varies. |
| 8 | Intellectual Honesty | 6/10 | No caveats given. |
| 9 | Specificity | 7/10 | Names the three clients. |
| 10 | Relevance | 8/10 | Per-chat read-only for CoCo. |

**Score notes:**

- Authority: Snowflake is the only source for the release status of its own control.
- Evidence Quality: A three-sentence announcement.
- Currency: Dated 2026-09-14, inside the research window.
- Intent: States a status change and links to the reference topics.
- Bias & Objectivity: No limitations are stated.
- Logic & Coherence: Nothing to contradict.
- Corroboration: The CoCo CLI docs section "Restrict a session" (card `t4-agent-coco-cli-restrict-session.md`) describes the same per-session restriction. A search summary of the CoCo in Snowsight changelog gave 2026-09-09 for the Snowsight chat restriction; that changelog was not opened, so the date difference is unresolved.
- Intellectual Honesty: None of the control's gaps appear here.
- Specificity: Names CoCo CLI, CoCo Desktop and CoCo in Snowsight, and the two restriction kinds.
- Relevance: A skill-based audit runs inside a CoCo chat; this is the user-side way to hold that chat to read-only.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- User-managed Restricted Session Scope reached general availability on 2026-09-14 in CoCo CLI, CoCo Desktop and CoCo in Snowsight. No edition requirement is stated.
- A user can restrict an individual CoCo chat to read-only access or to selected roles.
- A user-managed RSS can only narrow. It sits under both the user's roles and any admin-managed RSS that applies to the session.
- The note gives no detail on predefined scopes, YAML, or what happens to a restriction during a session; it links to the RSS reference page and to each client's page for that.

## Verified Quote(s)

**Location reference:** The page has no subheadings. Quote 1 is the first paragraph (one sentence). Quotes 2 and 3 are the first and second sentences of the second paragraph, which comes immediately before "For more information, see:".

> With this release, user-managed Restricted Session Scope (RSS) is generally available in CoCo CLI, CoCo Desktop, and CoCo in Snowsight.

> You can restrict an individual CoCo chat to read-only access or selected roles.

> The user-managed RSS can only narrow the privileges available through your roles and any admin-managed RSS that applies to the session.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Replacement for `t4-agent-restricted-session-scope.md`, which failed verification round 1 on a location reference. It carries the user-managed release date, the per-chat mechanism and the narrow-only rule. Quotes were read through the fetch tool's rendering of the Markdown rendition; quotes 1 and 3 were returned in two fragments each and are joined here with a single space.

**Redundancy check:** Partly overlaps `t4-agent-coco-cli-restrict-session.md`, which describes the CLI mechanics. This card's distinct contribution is the GA date and the coverage of all three CoCo clients.

**Perspective category:** Institutional
