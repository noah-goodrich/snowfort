# Source: CoCo CLI bundled skills (Snowflake docs)

**Full citation:** Snowflake Inc. "CoCo CLI bundled skills." Snowflake Documentation, docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/cortex-code/bundled-skills
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: skills that ship with Cortex Code and overlap an audit tool's ground

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own skill catalog. |
| 2 | Evidence Quality | 6/10 | One-line claims, no test data. |
| 3 | Currency | 10/10 | Lists Dec 2026 preview skills. |
| 4 | Intent | 7/10 | Reference list, not sales copy. |
| 5 | Bias & Objectivity | 6/10 | Describes scope, not quality. |
| 6 | Logic & Coherence | 8/10 | Grouped by clear categories. |
| 7 | Corroboration | 8/10 | Governance and cost docs agree. |
| 8 | Intellectual Honesty | 6/10 | No limits or accuracy stated. |
| 9 | Specificity | 8/10 | Every skill named, described. |
| 10 | Relevance | 10/10 | Shows native overlap directly. |

**Score notes:**

- Authority: Snowflake is the only source for what ships inside its CLI.
- Evidence Quality: Each skill gets a one-line description; nothing shows how thorough or accurate a skill is.
- Currency: Includes skills marked preview and private preview and the App Runtime and Restricted Session Scope skills from late 2026.
- Intent: A reference catalog.
- Bias & Objectivity: It states what each skill covers and makes no claim about depth of coverage.
- Logic & Coherence: Categories are consistent and each skill appears once.
- Corroboration: The data governance skills page and the AI cost management page name the same governance and cost-intelligence skills.
- Intellectual Honesty: No limitations, prerequisites or failure modes are given per skill.
- Specificity: About eighty named skills (my count from the fetched list) plus an Airflow plugin group.
- Relevance: This is the list an audit tool's rule set has to be compared against.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Bundled skills need no install and are available in every CoCo CLI session. The page gives no per-skill GA date; a few skills are marked preview or private preview.
- Security and governance skills that ship in the box include `trust-center` (security findings, scanners, CIS benchmarks, remediation tracking), `data-governance`, `network-security`, `access-troubleshooter`, `key-and-secret-management`, `manage-authentication-policy`, `ingress-policy` and `guardrails-guide`.
- Cost and performance skills that ship in the box include `cost-intelligence` (credits, budgets, warehouse and serverless costs, anomalies), `storage-lifecycle-policy`, `warehouse`, `workload-performance-analysis` and `organization-management`.
- Reliability and operations skills include `alert`, `snowflake-tasks`, `dynamic-tables`, `error-tables-ops`, `event-table` and `data-quality`.
- No bundled skill on this page is named for or described as a Well-Architected Framework assessment; the page points to Snowflake-Labs/coco-skills for community-contributed skills that are not installed by default (the WAF assessment skill lives there).

## Verified Quote(s)

**Location reference:** "Platform and cost management" group, `cost-intelligence` entry (first quote); "Data governance and security" group, `trust-center` entry (second quote), `network-security` entry (third quote), `data-governance` entry (fourth quote).

> Analyze Snowflake costs end-to-end: credits, budgets, warehouse costs, serverless services, anomaly detection

> Use Snowflake Trust Center: review security findings, manage scanners, check CIS benchmarks

> Recommend, evaluate, and migrate Snowflake network policies

> Implement data governance: dynamic masking, row access policies, automated PII classification

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Direct evidence of which audit-adjacent capabilities already ship inside Cortex Code across the security, cost, performance and reliability pillars. The quotes are the leading clauses of each skill's description as returned by the fetch tool; the full description lines continue beyond the quoted text.

**Redundancy check:** Not redundant. No other card in this track enumerates the bundled skills. Track T3 cards cover the separate WAF assessment skill and its controls.

**Perspective category:** Institutional
