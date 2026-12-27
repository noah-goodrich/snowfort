# Source: Snowflake docs, Data movement policies

**Full citation:** Snowflake Inc. "Data movement policies." Snowflake Documentation, User Guide. Undated living page, read in its Dec 2026 state. Feature GA Aug 19, 2026.
**URL:** https://docs.snowflake.com/en/user-guide/data-movement-policies
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: data exfiltration controls, enforcement and audit views, Trust Center Data Security linkage

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor spec of the feature |
| 2 | Evidence Quality | 6/10 | Spec, no field results |
| 3 | Currency | 10/10 | GA Aug 2026, read Dec 2026 |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 7/10 | Lists limitations |
| 6 | Logic & Coherence | 8/10 | Rules, policy, attachment |
| 7 | Corroboration | 8/10 | Two release notes agree |
| 8 | Intellectual Honesty | 8/10 | Admits missing records |
| 9 | Specificity | 9/10 | Views and actions named |
| 10 | Relevance | 9/10 | New enforcement surface |

Justification notes:

1. Authority: Vendor documentation defining the policy object and its semantics.
2. Evidence Quality: Defines behaviour; no data on real-world effectiveness against exfiltration.
3. Currency: Reflects the GA release of Aug 19, 2026 and the Trust Center scanner that went GA Dec 3, 2026.
4. Intent: Customer reference for an Enterprise Edition feature.
5. Bias & Objectivity: A limitations section covers unsupported cases.
6. Logic & Coherence: Rule expressions, enforce versus alert, and attachment precedence fit together.
7. Corroboration: The Aug 19 and Dec 3, 2026 release notes match the page.
8. Intellectual Honesty: It says some violation records may be missing and that UI download violations do not appear in the violations view.
9. Specificity: Names four Account Usage views, the MAX_ROWS semantics and the scanner severity rule.
10. Relevance: A new class of control an auditor would now check for, and new views an external tool could read.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Data movement policies (GA Aug 19, 2026, Enterprise Edition or higher) limit, alert on or block supported data movement on tagged objects: COPY INTO external or internal stages, Snowsight data access and result downloads, access by AI agents or MCP-style clients, and programmatic fetches through drivers, connectors, SnowSQL, the CLI, the SQL API or stored procedures.
- Policies attach to tags at column, table, schema or database scope, or to the account as a baseline; only one account-level policy can be active, and the strictest row limit governs a statement.
- Audit data lands in Account Usage views DATA_MOVEMENT_POLICIES, DATA_MOVEMENT_POLICY_RULES, DATA_MOVEMENT_VIOLATIONS and DATA_MOVEMENT_RULE_REFERENCES, also available in ORGANIZATION_USAGE; the views can lag by up to two hours.
- With the Data Security scanner package enabled, the Data Movement Policy Events scanner (GA Dec 3, 2026) reports users whose operations violated policies; severity is High if any event was blocked and Medium if all were only alerted.
- Limits: unloads using PARTITION BY are always blocked when a policy applies; cross-region share protection is unsupported; thresholds are per statement; some violation records may be missing even though enforcement occurred.

## Verified Quote(s)

**Location reference:** Edition callout under the page title; "Supported actions for DMP"; "DATA_MOVEMENT_VIOLATIONS view" under the monitoring section.

> This feature requires Enterprise Edition (or higher).

> Allow with alert: Data movement completes and triggers an alert.

> This Account Usage view displays a row for each query that violated a data movement policy in your account.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Defines a control family that did not exist as GA before the window, with native enforcement, native audit views and a native scanner; it changes both what an auditor checks and what the platform already reports.

**Redundancy check:** Not redundant. The Trust Center overview only names the scanner; this card defines the policies and views behind it.

Perspective category: Institutional
