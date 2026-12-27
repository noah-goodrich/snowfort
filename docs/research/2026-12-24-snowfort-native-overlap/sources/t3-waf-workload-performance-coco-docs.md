# Source: Snowflake docs: Analyze Workload Performance with CoCo

**Full citation:** Snowflake Inc. "Analyze Workload Performance with CoCo." Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/analyze-workload-performance-coco). No page date shown; read as current on the access date.
**URL:** https://docs.snowflake.com/en/user-guide/analyze-workload-performance-coco.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor product documentation)
**Research topic area:** T3 Snowflake Well-Architected Framework: other native best-practice checkers shipped with CoCo

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Official product documentation. |
| 2 | Evidence Quality | 6/10 | Describes scope, no results. |
| 3 | Currency | 10/10 | Live docs at access. |
| 4 | Intent | 7/10 | Reference documentation. |
| 5 | Bias & Objectivity | 7/10 | Has a Limitations section. |
| 6 | Logic & Coherence | 8/10 | Clear scope and non-scope. |
| 7 | Corroboration | 7/10 | Bundled-skills page agrees. |
| 8 | Intellectual Honesty | 7/10 | States lag and no guarantee. |
| 9 | Specificity | 8/10 | Names role, views, lag. |
| 10 | Relevance | 7/10 | One pillar of native overlap. |

**Score notes:**

- Authority: Snowflake's own documentation of a skill it ships.
- Evidence Quality: Says what the skill does and needs; no accuracy or coverage data.
- Currency: Fetched live on the access date.
- Intent: Reference material for users of the skill.
- Bias & Objectivity: Lists four limitations and a "not for" table that sends other topics to other skills.
- Logic & Coherence: Scope, depth, entry points, prerequisites and limits are laid out in order.
- Corroboration: The CoCo bundled-skills catalog lists `workload-performance-analysis` with a matching one-line description (cards `t4-agent-coco-bundled-skills.md` and `t2-ops-coco-bundled-skills-docs.md`).
- Intellectual Honesty: States ACCOUNT_USAGE lag and that savings estimates are not guaranteed.
- Specificity: Names the `SNOWFLAKE.USAGE_VIEWER` database role, the GRANT statement and an approximate 45-minute lag for query history.
- Relevance: Covers the performance pillar only; it says nothing about a cross-pillar or Well-Architected assessment.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- `workload-performance-analysis` is a bundled CoCo skill; it needs no separate install or configuration. It answers natural-language questions by querying historical performance data in ACCOUNT_USAGE views.
- Access requirement: privileges to read the ACCOUNT_USAGE views the skill queries; many analyses need the `SNOWFLAKE.USAGE_VIEWER` database role or related usage or governance roles. No edition requirement and no preview label appear on the page.
- Stated limits: historical data only (no prediction), ACCOUNT_USAGE latency (about 45 minutes for query history, longer for some pruning views), limited visibility for hybrid tables, and no guaranteed savings figure for search optimization or clustering candidates.
- The page scopes the skill to performance. Cost questions are sent to the `cost-intelligence` skill and access-audit or governance questions to the `data-governance` skill. The page does not mention the Well-Architected Framework or a scored assessment.
- The skill is reachable from Query Details, Query History, Performance Explorer and the CoCo clients (CLI, Desktop, Snowsight panel).

## Verified Quote(s)

**Location reference:** Quote 1: introduction under the page title, before the first subheading ("Overview"), last paragraph of that introduction. Quote 2: section "What this skill is not for", the sentence that introduces the table. Quote 3: section "Prerequisites and access", second item of the "You need:" list. Quote 4: section "Limitations", the bullet that begins "Historical data only:", closing clause after the semicolon.

> The skill is built into CoCo.

> Use other CoCo skills for the following topics:

> Privileges to read the ACCOUNT_USAGE views the skill queries.

> it does not predict future performance.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Replacement for the last Key Finding of `t3-waf-bundled-skills-docs.md`, which failed verification round 1 on a location reference. That card described this page without carding it; this card gives the page its own quotes. It supports only the workload performance claims. It does not support the excluded card's statement about `organization-management` reviewing org-wide security posture or its list of preview-labelled skills. Quotes were read through the fetch tool's rendering of the Markdown rendition; the spans chosen contain no link or code markup.

**Redundancy check:** Not redundant. `t2-ops-coco-bundled-skills-docs.md` quotes the one-line catalog entry for this skill; this card adds the prerequisites, the limits and the explicit non-scope.

**Perspective category:** Institutional
