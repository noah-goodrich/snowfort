# Source: Snowflake docs, "Using query insights to improve performance"

**Full citation:** Snowflake Inc. "Using query insights to improve performance." Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/query-insights). Current as of access.
**URL:** https://docs.snowflake.com/en/user-guide/query-insights.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T2 performance: query insights and recommendations, Optima

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party catalogue; note 1 |
| 2 | Evidence Quality | 6/10 | Definitions only; note 2 |
| 3 | Currency | 9/10 | Live; Optima types; note 3 |
| 4 | Intent | 7/10 | Enablement docs; note 4 |
| 5 | Bias & Objectivity | 7/10 | Limitations listed; note 5 |
| 6 | Logic & Coherence | 8/10 | Tabulated; note 6 |
| 7 | Corroboration | 8/10 | FinOps paper cites it; note 7 |
| 8 | Intellectual Honesty | 7/10 | Explicit exclusions; note 8 |
| 9 | Specificity | 9/10 | 18 type ids; note 9 |
| 10 | Relevance | 9/10 | Maps to perf rules; note 10 |

Score justifications:

1. Authority: first-party catalogue of the conditions the engine flags per query.
2. Evidence Quality: defines each insight and the suggested action; no detection-rate data.
3. Currency: live page includes Optima Planning insight types tied to Gen2 and Adaptive warehouses; the base feature predates the window.
4. Intent: enablement documentation with indirect commercial interest.
5. Bias & Objectivity: carries a Limitations section listing query classes that get no insights.
6. Logic & Coherence: topic, type id and name are tabulated consistently.
7. Corroboration: the FinOps Foundation paper recommends the QUERY_INSIGHTS view for full scans, join explosions and spills.
8. Intellectual Honesty: explicit about exclusions (multi-step plans, secure objects, hybrid tables, result reuse, interactive tables).
9. Specificity: eighteen insight type identifiers are named.
10. Relevance: maps onto Snowfort's spillage, queuing, pruning and clustering checks.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Snowflake attaches per-query insights, shown in Query Profile and stored in the ACCOUNT_USAGE QUERY_INSIGHTS view, each with a message, the responsible part of the query and a suggested next step.
- Warehouse-topic insights include QUERY_INSIGHT_REMOTE_SPILLING and QUERY_INSIGHT_QUEUED_OVERLOAD, the same conditions Snowfort's remote-spillage and query-queuing rules detect.
- Table-scan insights cover no filter, inapplicable filter, unselective filter, leading-wildcard LIKE and clustering-key use; join insights cover missing or inefficient join conditions and exploding joins.
- Optima-related insight types report when a query benefited from, or could benefit from, Snowflake Optima and Optima Planning; Optima Planning is limited to generation 2 standard warehouses and Adaptive Warehouses.
- Insights are per query, not account-level posture: none for multi-step plans, queries on secure objects, hybrid tables, Native App queries, EXPLAIN, result reuse or interactive tables. The page states no edition requirement or preview label; the base feature is pre-window baseline.

## Verified Quote(s)

**Location reference:** Quote 1 in the page introduction before "List of insight types". Quote 2 under the heading "No filter on table scan". Quote 3 under the heading "Query could benefit from Snowflake Optima Planning" (link markup removed).

> If conditions exist that affect query performance, Snowflake provides insights about these conditions.

> To improve performance, add a WHERE clause to reduce the amount of data scanned.

> Optima Planning is available on Snowflake generation 2 standard warehouses and Adaptive Warehouses.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary evidence that the engine now flags, per query, several conditions Snowfort derives from ACCOUNT_USAGE aggregates. Baseline feature with in-window Optima additions.

**Redundancy check:** Not redundant. Performance Explorer (separate card) is the aggregate view; this is the per-query flagging layer.

Perspective category: Institutional
