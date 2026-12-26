# Source: WAF assessment skill controls: Performance

**Full citation:** Snowflake-Labs. "well-architected-framework-assessment/references/controls/performance.yaml." GitHub repository Snowflake-Labs/cortex-code-skills (now presented as Snowflake-Labs/coco-skills). Skill first committed 2026-05-28; folder last changed 2026-12-15.
**URL:** https://raw.githubusercontent.com/Snowflake-Labs/cortex-code-skills/main/skills/well-architected-framework-assessment/references/controls/performance.yaml
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored guidance; primary artifact)
**Research topic area:** T3 Snowflake Well-Architected Framework: what the CoCo skill checks in the Performance pillar

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Snowflake-Labs repo, staff authors. |
| 2 | Evidence Quality | 7/10 | Executable SQL, checkable. |
| 3 | Currency | 10/10 | Folder changed 2026-12-15. |
| 4 | Intent | 8/10 | Control definitions, no pitch. |
| 5 | Bias & Objectivity | 7/10 | Account-wide ratios only. |
| 6 | Logic & Coherence | 8/10 | Simple, consistent ratios. |
| 7 | Corroboration | 7/10 | DynamicData confirms 8 controls. |
| 8 | Intellectual Honesty | 6/10 | No stated coverage limits. |
| 9 | Specificity | 10/10 | Exact views and windows. |
| 10 | Relevance | 10/10 | Per-pillar check list itself. |

**Score notes:**

- Authority: Same Snowflake-Labs provenance as the skill file.
- Evidence Quality: Every check carries its SQL.
- Currency: Current as of the access date.
- Intent: A machine-read control catalog.
- Bias & Objectivity: The checks compute one account-wide percentage each and do not name the offending warehouses, tables or queries.
- Logic & Coherence: Eight controls, eight checks, all 30-day percentages except storage churn.
- Corroboration: The DynamicData article gives the same control count and "fully automated" status.
- Intellectual Honesty: No statement of what performance topics are out of scope.
- Specificity: Named views including QUERY_INSIGHTS and TABLE_QUERY_PRUNING_HISTORY.
- Relevance: Answers "exactly what it checks" for this pillar.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The pillar has 8 controls and 8 checks in 4 domains (Compute, Storage, Clustering, SQL Optimization); all automated, none manual. It is the smallest pillar.
- Controls: queueing percentage (PERF-1), spilling percentage (PERF-2), timeout failures (PERF-3), slow compilation (PERF-4), micropartition churn as a share of storage (PERF-5), partition pruning effectiveness (PERF-6), exploding joins (PERF-7), redundant aggregates (PERF-8).
- Data sources: ACCOUNT_USAGE views QUERY_HISTORY, TABLE_STORAGE_METRICS, TABLE_QUERY_PRUNING_HISTORY and QUERY_INSIGHTS. PERF-7 and PERF-8 reuse Snowflake's own Query Insights output instead of detecting the patterns themselves.
- All checks are read-only SELECT statements over a 30-day window; the file states no edition gating.
- Not present: warehouse sizing or multi-cluster configuration, clustering key or search optimization candidates per table, caching, per-query or per-warehouse drill-down.

## Verified Quote(s)

**Location reference:** SQL field of check PERF-1a (control PERF-1, Queueing %) and SQL field of check PERF-7a (control PERF-7, Exploding Joins %).

> FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY

> WHERE insight_topic = 'JOIN'

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary list of what Snowflake's assessment automates for performance, and evidence that it leans on the native Query Insights view. Totals were produced by the fetch tool reading the YAML and should be confirmed in place.

**Redundancy check:** Not redundant. Only source for the performance checks and their views.

**Perspective category:** Institutional
