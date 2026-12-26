# Source: WAF assessment skill controls: Operational Excellence

**Full citation:** Snowflake-Labs. "well-architected-framework-assessment/references/controls/operational_excellence.yaml." GitHub repository Snowflake-Labs/cortex-code-skills (now presented as Snowflake-Labs/coco-skills). Skill first committed 2026-05-28; this pillar last changed 2026-12-15 (PR #140).
**URL:** https://raw.githubusercontent.com/Snowflake-Labs/cortex-code-skills/main/skills/well-architected-framework-assessment/references/controls/operational_excellence.yaml
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored guidance; primary artifact)
**Research topic area:** T3 Snowflake Well-Architected Framework: what the CoCo skill checks in the Operational Excellence pillar

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Snowflake-Labs repo, staff authors. |
| 2 | Evidence Quality | 6/10 | SQL plus self-reported answers. |
| 3 | Currency | 10/10 | Changed 2026-12-15. |
| 4 | Intent | 7/10 | Controls steer to native tools. |
| 5 | Bias & Objectivity | 6/10 | Favors DCM over other IaC. |
| 6 | Logic & Coherence | 7/10 | Header count is stale. |
| 7 | Corroboration | 8/10 | PR #140 and commit log agree. |
| 8 | Intellectual Honesty | 6/10 | No stated coverage limits. |
| 9 | Specificity | 9/10 | Exact commands and views. |
| 10 | Relevance | 10/10 | Per-pillar check list itself. |

**Score notes:**

- Authority: Same Snowflake-Labs provenance as the skill file.
- Evidence Quality: Thirteen checks carry SQL; six rely on what the user says about their process.
- Currency: Updated nine days before access.
- Intent: Controls measure adoption of Snowflake features such as serverless, DCM Projects and GLOBALORGADMIN.
- Bias & Objectivity: The December change makes DCM Projects the default answer for supported objects, per PR #140.
- Logic & Coherence: The fetch tool reported the metadata header says 18 checks while 19 are defined.
- Corroboration: The folder commit log and PR #140 confirm the DCM change and its date.
- Intellectual Honesty: No statement of what is out of scope.
- Specificity: Named SHOW commands, views and dependencies between controls.
- Relevance: Answers "exactly what it checks" for this pillar.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The pillar has 16 controls and 19 checks in 5 domains (Governance & FinOps, Automation, Observability, Collaboration, BCR): 13 automated, 6 manual.
- Automated: resource monitor coverage (OPEX-1), GLOBALORGADMIN use and query share (OPEX-2, OPEX-3), tag existence and coverage (OPEX-6), lineage events in 30 days (OPEX-7), serverless credit share (OPEX-8), task and stream usage (OPEX-9), Git repository integrations and DCM Projects configured (OPEX-10a, OPEX-10c), notification integrations and delivery history (OPEX-12), alert inventory and health (OPEX-13), task error rate (OPEX-14).
- Manual (question to the user): account creation strategy (OPEX-4), account management maturity (OPEX-5), IaC tool adoption (OPEX-10b), CI/CD pipeline maturity (OPEX-11), SDLC process maturity (OPEX-15), admin contact notification coverage for behavior change releases (OPEX-16).
- Data sources: ACCOUNT_USAGE views QUERY_HISTORY, TAGS, TAG_REFERENCES, TABLES, COLUMNS, SCHEMATA, DATABASES, ACCESS_HISTORY, METERING_HISTORY, WAREHOUSE_METERING_HISTORY, TASK_HISTORY, ALERT_HISTORY; INFORMATION_SCHEMA.NOTIFICATION_HISTORY table function; SHOW WAREHOUSES, RESOURCE MONITORS, GIT REPOSITORIES, DCM PROJECTS, NOTIFICATION INTEGRATIONS, ALERTS.
- Only OPEX-7 (lineage) is edition-gated, to Enterprise or higher. OPEX-3, OPEX-4 and OPEX-5 run only if OPEX-2 is not Needs Attention.

## Verified Quote(s)

**Location reference:** SQL field of check OPEX-2a (control OPEX-2, GLOBALORGADMIN in Use (Org 2.0)) and SQL field of check OPEX-14a (control OPEX-14, Low Task Error Rate).

> WHERE ROLE_NAME = 'GLOBALORGADMIN'

> AND STATE IN ('SUCCEEDED', 'FAILED');

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary list of what is automated versus asked for operational excellence, and the one pillar file that changed inside the research window. Totals were produced by the fetch tool reading the YAML and should be confirmed in place.

**Redundancy check:** Not redundant. Only source for the operational excellence checks; also the evidence that OPEX-10c (DCM Projects) exists after the 2026-12-15 change.

**Perspective category:** Institutional
