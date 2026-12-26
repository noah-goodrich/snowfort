# Source: Snowflake docs, "Using Optimization insights to save" (cost insights)

**Full citation:** Snowflake Inc. "Using Optimization insights to save." Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/cost-insights). Current as of access.
**URL:** https://docs.snowflake.com/en/user-guide/cost-insights.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T2 cost governance: cost management UI, native optimization recommendations

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party list; note 1 |
| 2 | Evidence Quality | 6/10 | Triggers, no outcomes; note 2 |
| 3 | Currency | 9/10 | Live; baseline feature; note 3 |
| 4 | Intent | 7/10 | Helps cut spend; note 4 |
| 5 | Bias & Objectivity | 7/10 | Notes exceptions; note 5 |
| 6 | Logic & Coherence | 8/10 | One section each; note 6 |
| 7 | Corroboration | 7/10 | Partly contested; note 7 |
| 8 | Intellectual Honesty | 7/10 | States cadence, scope; note 8 |
| 9 | Specificity | 9/10 | Nine named insights; note 9 |
| 10 | Relevance | 10/10 | Maps to rules; note 10 |

Score justifications:

1. Authority: first-party list of the recommendations Snowflake itself generates.
2. Evidence Quality: describes each insight and its trigger; no data on precision or realized savings.
3. Currency: live page read in Dec 2026; the feature itself predates the window, so it is baseline context.
4. Intent: enablement documentation that helps customers spend less, against the vendor's short-term revenue.
5. Bias & Objectivity: explains when an apparently wasteful object may still be justified.
6. Logic & Coherence: one section per insight with a consistent structure.
7. Corroboration: the FinOps Foundation paper refers to native "quick win" optimizations; the SELECT comparison page disputes how far they go.
8. Intellectual Honesty: states the weekly refresh cadence and the account-specific scope.
9. Specificity: nine named insights with thresholds such as 100 GB and query counts.
10. Relevance: each insight maps onto a named Snowfort cost rule.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Snowsight (Admin, Cost management, Account Overview, Optimization insights tile) shows Snowflake-generated savings recommendations per account, each with estimated credits or terabytes saved, recalculated weekly.
- Nine insights are named: rarely used tables with automatic clustering; rarely used materialized views; rarely used search optimization paths; large tables that are never queried; tables over 100 GB written but not read; short-lived permanent tables; active warehouses with large gaps between successive queries; inefficient usage of multi-cluster warehouses; tables with significant cold file storage.
- These correspond closely to Snowfort checks for unused materialized views, automatic clustering and search optimization cost-benefit, stale tables, high-churn permanent tables, idle or underutilized warehouses and multi-cluster safeguards.
- The page lists no insight for statement timeouts, runaway queries, cloud-services ratio, data-transfer cost, resource-monitor coverage or tagging coverage.
- The page states neither an edition requirement nor a GA or preview label; the feature predates the 2026-06-11 window and counts as baseline.

## Verified Quote(s)

**Location reference:** Quotes 1 and 2 in the introduction under the page title "Using Optimization insights to save". Quote 3 under the heading "Insight: Active warehouses with large gaps between successive queries".

> Each insight indicates how many credits or terabytes could be saved by optimizing Snowflake.

> These insights are calculated and refreshed weekly.

> An active warehouse consumes credits even if it isn't executing any queries.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** The most direct evidence of rule-for-rule overlap between native recommendations and Snowfort's cost pillar. Included although the feature is pre-window, and labelled baseline.

**Redundancy check:** Not redundant; no other card enumerates the native insight list.

Perspective category: Institutional
