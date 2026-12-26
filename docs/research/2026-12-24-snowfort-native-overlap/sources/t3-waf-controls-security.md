# Source: WAF assessment skill controls: Security & Governance

**Full citation:** Snowflake-Labs. "well-architected-framework-assessment/references/controls/security_governance.yaml." GitHub repository Snowflake-Labs/cortex-code-skills (now presented as Snowflake-Labs/coco-skills). Skill first committed 2026-05-28; folder last changed 2026-12-15.
**URL:** https://raw.githubusercontent.com/Snowflake-Labs/cortex-code-skills/main/skills/well-architected-framework-assessment/references/controls/security_governance.yaml
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored guidance; primary artifact)
**Research topic area:** T3 Snowflake Well-Architected Framework: what the CoCo skill checks in the Security & Governance pillar

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Snowflake-Labs repo, staff authors. |
| 2 | Evidence Quality | 7/10 | Executable SQL, checkable. |
| 3 | Currency | 10/10 | Folder changed 2026-12-15. |
| 4 | Intent | 8/10 | Control definitions, no pitch. |
| 5 | Bias & Objectivity | 7/10 | Favors Snowflake features only. |
| 6 | Logic & Coherence | 7/10 | One function-name mismatch. |
| 7 | Corroboration | 8/10 | Issue #80 confirms SEC-2 logic. |
| 8 | Intellectual Honesty | 6/10 | No caveats on check coverage. |
| 9 | Specificity | 10/10 | Exact views, functions, IDs. |
| 10 | Relevance | 10/10 | Per-pillar check list itself. |

**Score notes:**

- Authority: Same Snowflake-Labs provenance as the skill file.
- Evidence Quality: Each automated check carries its SQL, so anyone can run and verify it.
- Currency: Current as of the access date.
- Intent: A machine-read control catalog with remediation text.
- Bias & Objectivity: Controls measure adoption of Snowflake-native features; it does not weigh alternatives.
- Logic & Coherence: SEC-9a calls `SYSTEM$GET_CMK_INFO()` while SEC-9 remediation text refers to `SYSTEM$REGISTER_CMK_INFO`, as reported by the fetch tool.
- Corroboration: GitHub issue #80 independently describes SEC-2 relying on the `ENABLE_MFA_BY_DEFAULT` parameter.
- Intellectual Honesty: The file does not say what it leaves out (for example RBAC depth, masking, classification).
- Specificity: Control IDs, check IDs, views and thresholds are all explicit.
- Relevance: Answers "exactly what it checks" for this pillar.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The pillar has 13 controls (SEC-1 to SEC-13) and 22 checks across 7 domains; every check is automated, none manual.
- Controls: network policies (SEC-1), MFA enforcement (SEC-2), SSO for human users (SEC-3), service account strong auth (SEC-4), legacy service passwordless auth (SEC-5), SCIM password unset (SEC-6), SCIM integration (SEC-7), Trust Center scanners (SEC-8), Tri-Secret Secure (SEC-9), inbound Private Link (SEC-10), outbound Private Link (SEC-11), admin ownership of tasks and procedures (SEC-12), driver hygiene (SEC-13).
- Data sources: ACCOUNT_USAGE views USERS, CREDENTIALS, LOGIN_HISTORY, NETWORK_POLICIES, POLICY_REFERENCES, NETWORK_RULES, NETWORK_RULE_REFERENCES, GRANTS_TO_ROLES, SESSIONS, OUTBOUND_PRIVATELINK_ENDPOINTS; `SNOWFLAKE.TRUST_CENTER` SCANNERS; SHOW PARAMETERS and SHOW SECURITY INTEGRATIONS with RESULT_SCAN; system functions for CMK, Private Link and client version info.
- Edition gating: SEC-9, SEC-10 and SEC-11 require Business Critical or higher; no other control is gated.
- Not present in this pillar file: masking or row access policy coverage, classification and tagging of sensitive data, role hierarchy or least-privilege analysis beyond admin-owned tasks and procedures, AI governance controls. SEC-8 checks only that Trust Center scanners are active; it does not re-run CIS checks.

## Verified Quote(s)

**Location reference:** SQL field of check SEC-10a (under control SEC-10, Private Link Inbound) and SQL field of check SEC-2c (under control SEC-2, MFA Enforcement).

> SELECT SYSTEM$GET_PRIVATELINK_CONFIG();

> SHOW PARAMETERS LIKE '%ENABLE_MFA_BY_DEFAULT%' IN ACCOUNT;

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary, checkable list of what Snowflake's own assessment automates for security. Counts and the control table were produced by the fetch tool reading the YAML; a verifier should confirm the totals against the file header.

**Redundancy check:** Not redundant. No other source lists the security checks and their views.

**Perspective category:** Institutional
