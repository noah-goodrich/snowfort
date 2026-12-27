# Source: Snowflake docs, "Adaptive Compute" user guide

**Full citation:** Snowflake Inc. "Adaptive Compute." Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/warehouses-adaptive). Current as of access; GA announced in the Jun 16, 2026 release note "Adaptive Compute (General availability)".
**URL:** https://docs.snowflake.com/en/user-guide/warehouses-adaptive.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T2 performance and cost governance: warehouse generations, adaptive and auto-sizing warehouses, per-query cost

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party reference; note 1 |
| 2 | Evidence Quality | 6/10 | Normative, no data; note 2 |
| 3 | Currency | 10/10 | Post-GA state; note 3 |
| 4 | Intent | 7/10 | Enablement docs; note 4 |
| 5 | Bias & Objectivity | 6/10 | Limits stated; note 5 |
| 6 | Logic & Coherence | 8/10 | Consistent; note 6 |
| 7 | Corroboration | 7/10 | Mechanics confirmed; note 7 |
| 8 | Intellectual Honesty | 7/10 | Limitations section; note 8 |
| 9 | Specificity | 9/10 | Exact parameters; note 9 |
| 10 | Relevance | 9/10 | Hits sizing rules; note 10 |

Score justifications:

1. Authority: first-party reference for the feature's parameters, billing model and limits.
2. Evidence Quality: normative documentation; no performance or cost data is presented on the page.
3. Currency: reflects the post-GA state, including Azure and GCP regions added after the June AWS GA.
4. Intent: documentation written to enable use, with an indirect commercial interest in adoption.
5. Bias & Objectivity: states limitations (edition, unsupported conversions) but frames the feature positively.
6. Logic & Coherence: parameters, billing and monitoring views are described consistently.
7. Corroboration: parameter and billing descriptions match the SELECT and Revefi write-ups; cost outcomes are contested by those same sources.
8. Intellectual Honesty: has an explicit Limitations section and tells readers to govern spend with budgets and resource monitors.
9. Specificity: names exact parameters, defaults, views and unsupported conversions.
10. Relevance: directly bears on Snowfort's warehouse sizing, auto-suspend, multi-cluster and QAS rules.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Adaptive Warehouses require Enterprise Edition or higher and are generally available in select AWS, Azure and GCP regions (AWS GA Jun 16, 2026; not available in the People's Republic of China).
- On an Adaptive Warehouse the customer no longer manages warehouse size, multi-cluster settings, Query Acceleration Service settings, or suspend and resume policies; WAREHOUSE_SIZE, MIN_CLUSTER_COUNT, MAX_CLUSTER_COUNT and SCALING_POLICY cannot be set on one.
- Two new dials replace them: MAX_QUERY_PERFORMANCE_LEVEL (default XLARGE) and QUERY_THROUGHPUT_MULTIPLIER (default 2; 0 means unlimited).
- Billing is query-based and starts at the first query; QAS usage is folded into compute credits. Per-query credits are exposed in a QUERY_METERING_HISTORY view, alongside WAREHOUSE_METERING_HISTORY, QUERY_HISTORY and WAREHOUSE_LOAD_HISTORY; an organization-level view is listed as coming.
- Spend governance is explicitly left to existing controls: the page tells users to use budgets and resource monitors. Conversions to or from X5Large, X6Large, Snowpark-optimized and interactive warehouses are unsupported.

## Verified Quote(s)

**Location reference:** Quote 1 under the heading "Limitations". Quote 2 in the Guidance paragraph under "MAX_QUERY_PERFORMANCE_LEVEL" within "Managing performance and throughput" (link markup around "budgets" and "resource monitors" removed). Quote 3 under "Account and organization usage views".

> Adaptive Warehouses require Enterprise Edition (or higher).

> Use budgets and resource monitors to govern total spend over time.

> For Adaptive Warehouses, QAS usage is included in compute credits and doesn't appear as a separate credit column.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary source for the single largest change in the window to what a warehouse-configuration audit can check. High authority and specificity; the vendor's price-performance claims are not taken from this page.

**Redundancy check:** Not redundant. The third-party cards (Revefi, SELECT, the dev.to revert report) test or dispute outcomes; this card fixes the documented behavior they are judged against.

Perspective category: Institutional
