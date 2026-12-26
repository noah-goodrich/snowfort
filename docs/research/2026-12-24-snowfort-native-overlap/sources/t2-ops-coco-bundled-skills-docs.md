# Source: Snowflake docs, "CoCo CLI bundled skills" (Cortex Code)

**Full citation:** Snowflake Inc. "CoCo CLI bundled skills" (also titled "Cortex Code CLI bundled skills"). Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/cortex-code/bundled-skills). Current as of access.
**URL:** https://docs.snowflake.com/en/user-guide/cortex-code/bundled-skills.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T2 cost, performance and observability: native agentic analysis skills that overlap audit rules

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party list; note 1 |
| 2 | Evidence Quality | 5/10 | One-line blurbs; note 2 |
| 3 | Currency | 9/10 | Live Dec 2026; note 3 |
| 4 | Intent | 7/10 | Enablement docs; note 4 |
| 5 | Bias & Objectivity | 6/10 | No limits given; note 5 |
| 6 | Logic & Coherence | 8/10 | Grouped table; note 6 |
| 7 | Corroboration | 6/10 | Partly confirmed; note 7 |
| 8 | Intellectual Honesty | 5/10 | No caveats; note 8 |
| 9 | Specificity | 7/10 | Names, not logic; note 9 |
| 10 | Relevance | 10/10 | Core to the question; note 10 |

Score justifications:

1. Authority: first-party list of the skills shipped with the vendor's own coding agent.
2. Evidence Quality: one-line descriptions; the logic, thresholds and output format of each skill are not shown.
3. Currency: live page read Dec 2026; individual skills carry no dates, so which ones are in-window is not established here.
4. Intent: enablement documentation with indirect commercial interest.
5. Bias & Objectivity: descriptive only; no statement of what a skill cannot do.
6. Logic & Coherence: skills are grouped by area in a consistent table.
7. Corroboration: the anomalies UI guide and a Snowflake performance-improvements entry (Feb 2026 query optimizer skill) confirm that such skills exist; behavior is not independently tested.
8. Intellectual Honesty: no limitations, accuracy notes or determinism caveats.
9. Specificity: exact skill names and short descriptions, but no rule-level detail.
10. Relevance: directly answers whether Snowflake ships agentic equivalents of Snowfort's cost, performance and operations checks.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Cortex Code ships a bundled `cost-intelligence` skill that analyzes credits, budgets, warehouse and serverless spend, anomalies and cost breakdowns, and a `warehouse` skill giving information, recommendations and analysis for Gen1, Gen2 or Adaptive warehouses.
- A bundled `workload-performance-analysis` skill analyzes SQL query performance through ACCOUNT_USAGE: spilling, partition pruning, cache hit rates and search optimization or query acceleration eligibility, the same signals as several Snowfort performance rules.
- Operations skills exist for `data-quality` (data metric functions, freshness, row count, SLA alerts), `event-table`, `alert`, `dynamic-tables` (refresh health), `snowflake-tasks` (failed or auto-suspended tasks) and `snowpipe-streaming`.
- `organization-management` covers org-wide spending analysis, security posture and MFA readiness; `trust-center` reviews security findings and CIS benchmarks; `ai-readiness-score` scores an account and produces an HTML report.
- No bundled skill is described as a Well-Architected review, a cross-pillar account audit, a replication or backup posture check, or a scored best-practice assessment; the skills are on-demand analyses invoked in conversation, and the page gives no rule list, thresholds or reproducible scoring.

## Verified Quote(s)

**Location reference:** Skill table: quote 1 is the description cell of the `cost-intelligence` row (platform and cost management group); quote 2 the description cell of the `workload-performance-analysis` row (compute or warehouse group); quote 3 the description cell of the `data-quality` row (data quality and observability group).

> Analyze Snowflake costs end-to-end: credits, budgets, warehouse costs, serverless services

> Analyze SQL query performance via ACCOUNT_USAGE: spilling, partition pruning, cache hit rates

> Monitor data quality using Data Metric Functions (DMFs)

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** The strongest evidence in this track that Snowflake's own agent already covers, conversationally, much of the cost, performance and pipeline-health ground, and equally that it does not present itself as a deterministic, scored WAF audit.

**Redundancy check:** Not redundant within this track. The agentic track may card the same page for a different question; here it backs the overlap mapping.

Perspective category: Institutional
