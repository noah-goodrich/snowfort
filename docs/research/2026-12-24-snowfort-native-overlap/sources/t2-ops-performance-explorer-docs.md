# Source: Snowflake docs, "Performance Explorer" user guide

**Full citation:** Snowflake Inc. "Performance Explorer." Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/performance-explorer). Current as of access.
**URL:** https://docs.snowflake.com/en/user-guide/performance-explorer.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T2 performance: Performance Explorer, aggregate workload health

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party; note 1 |
| 2 | Evidence Quality | 6/10 | Describes charts; note 2 |
| 3 | Currency | 9/10 | Live; baseline feature; note 3 |
| 4 | Intent | 7/10 | Enablement docs; note 4 |
| 5 | Bias & Objectivity | 7/10 | States limits; note 5 |
| 6 | Logic & Coherence | 8/10 | Tab by tab; note 6 |
| 7 | Corroboration | 6/10 | Little third-party; note 7 |
| 8 | Intellectual Honesty | 8/10 | "Not live" admitted; note 8 |
| 9 | Specificity | 8/10 | Named metrics, roles; note 9 |
| 10 | Relevance | 8/10 | Spill, queue, errors; note 10 |

Score justifications:

1. Authority: first-party description of the dashboard, its metrics and access model.
2. Evidence Quality: describes what each chart shows; no evidence about how well it surfaces problems.
3. Currency: live page read Dec 2026; a search-surfaced release-note title dates GA to Nov 4, 2025, so the feature is baseline context, with granular access control added Apr 2026.
4. Intent: enablement documentation with indirect commercial interest.
5. Bias & Objectivity: states the 10-object chart cap, the one-month lookback and the ambiguity of empty charts.
6. Logic & Coherence: organized by Queries, Warehouses and Tables tabs with consistent metric notes.
7. Corroboration: independent write-ups of the dashboard were not found; the metric set is consistent with the query-insights page.
8. Intellectual Honesty: says outright that it is a historical summary and not live monitoring.
9. Specificity: names metrics, privileges and application roles.
10. Relevance: shows the same signals (spillage, overload, queuing, errors) that several Snowfort performance rules compute.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Performance Explorer (Snowsight, Monitoring) charts query failures and retries, overload and blocked percentages, duration, throughput and wait time, plus top warehouses by errors, out-of-memory errors, spillage and overload, and top tables by failures, blocked queries and read or write duration.
- It is a visual, historical summary: default period one week, at most one month back, at most 10 objects per chart, and explicitly not a live monitoring dashboard.
- Guidance is embedded as metric notes (keep the value low, review Query History, adjust warehouse settings, consider search optimization); it does not emit a scored finding list or a pass/fail result.
- Full access needs ACCOUNTADMIN, IMPORTED PRIVILEGES on the SNOWFLAKE database or the SNOWFLAKE.PERFORMANCE_EXPLORER_USER application role; lower-privilege roles see subsets, and an empty chart can mean either no activity or missing privileges.
- The page states no edition requirement or preview label. The feature predates the window (baseline).

## Verified Quote(s)

**Location reference:** Quote 1 under the heading "Reviewing metrics on the Queries tab". Quote 2 under "Reviewing top tables", in the notes for read query throughput.

> Performance Explorer summarizes historical windows for your account; it is not a live monitoring dashboard.

> For example, you might enable search optimization on the table.

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Establishes the native aggregate performance view and its limits (visual, capped, not live, no finding list). Baseline rather than in-window, so Supporting.

**Redundancy check:** Distinct from the query-insights card (per-query flags). Not superseded.

Perspective category: Institutional
