# Source: WAF assessment skill controls: Cost Optimization

**Full citation:** Snowflake-Labs. "well-architected-framework-assessment/references/controls/cost_optimization.yaml." GitHub repository Snowflake-Labs/cortex-code-skills (now presented as Snowflake-Labs/coco-skills). Skill first committed 2026-05-28; folder last changed 2026-12-15.
**URL:** https://raw.githubusercontent.com/Snowflake-Labs/cortex-code-skills/main/skills/well-architected-framework-assessment/references/controls/cost_optimization.yaml
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored guidance; primary artifact)
**Research topic area:** T3 Snowflake Well-Architected Framework: what the CoCo skill checks in the Cost Optimization pillar

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Snowflake-Labs repo, staff authors. |
| 2 | Evidence Quality | 7/10 | Executable SQL, checkable. |
| 3 | Currency | 10/10 | Folder changed 2026-12-15. |
| 4 | Intent | 8/10 | Control definitions, no pitch. |
| 5 | Bias & Objectivity | 7/10 | Account-wide ratios only. |
| 6 | Logic & Coherence | 7/10 | COST-4 text vs threshold differ. |
| 7 | Corroboration | 7/10 | DynamicData confirms 11 controls. |
| 8 | Intellectual Honesty | 6/10 | No stated coverage limits. |
| 9 | Specificity | 10/10 | Exact views, windows, IDs. |
| 10 | Relevance | 10/10 | Per-pillar check list itself. |

**Score notes:**

- Authority: Same Snowflake-Labs provenance as the skill file.
- Evidence Quality: Each automated check carries its SQL.
- Currency: Current as of the access date.
- Intent: A machine-read control catalog.
- Bias & Objectivity: The checks are account-level percentages and counts; they do not rank individual warehouses, queries or tables.
- Logic & Coherence: The fetch tool reported that COST-4 remediation text cites a 10% threshold while the thresholds are 0%, 5% and above 5%.
- Corroboration: The DynamicData article gives the same control count for this pillar.
- Intellectual Honesty: No statement of what cost topics are out of scope.
- Specificity: Look-back windows (30 days, 6 weeks, 90 days) and views are explicit.
- Relevance: Answers "exactly what it checks" for this pillar.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The pillar has 11 controls and 12 checks in 3 domains (Compute, Governance, Storage): 11 automated, 1 manual (COST-8, FinOps review cadence).
- Automated controls: compute idle rate (COST-1), statement timeout parameter (COST-2), failed query percentage (COST-3), cloud services overhead (COST-4), credits per 1k queries trend and anomaly count (COST-5), non-default budget count (COST-6), resource monitor count (COST-7), warehouse credit tagging coverage (COST-9), unused storage with no access in 90 days (COST-10), inactive Time Travel and Fail-safe storage (COST-11).
- Data sources: ACCOUNT_USAGE views WAREHOUSE_METERING_HISTORY, QUERY_HISTORY, METERING_DAILY_HISTORY, RESOURCE_MONITORS, TAG_REFERENCES, ACCESS_HISTORY, TABLE_STORAGE_METRICS; `SYSTEM$SHOW_BUDGETS_IN_ACCOUNT()`; SHOW PARAMETERS.
- The file states no edition gating, although COST-10 reads ACCESS_HISTORY.
- Not present: per-warehouse right-sizing, auto-suspend settings per warehouse, per-query or per-user cost attribution, serverless feature cost breakdown, cost anomaly feature state. The checks return single account-level figures.

## Verified Quote(s)

**Location reference:** Question field of manual check COST-8a (control COST-8, FinOps Review Cadence) and SQL field of check COST-2a (control COST-2, Statement Timeout Param).

> Is there a regular FinOps or cost review meeting that includes Engineering, Finance, and business stakeholders?

> SHOW PARAMETERS LIKE 'STATEMENT_TIMEOUT_IN_SECONDS';

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary list of what Snowflake's assessment automates for cost. Totals were produced by the fetch tool reading the YAML and should be confirmed in place.

**Redundancy check:** Not redundant. Only source for the cost checks and their views.

**Perspective category:** Institutional
