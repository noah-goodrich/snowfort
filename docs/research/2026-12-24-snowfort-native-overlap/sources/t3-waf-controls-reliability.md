# Source: WAF assessment skill controls: Reliability

**Full citation:** Snowflake-Labs. "well-architected-framework-assessment/references/controls/reliability.yaml." GitHub repository Snowflake-Labs/cortex-code-skills (now presented as Snowflake-Labs/coco-skills). Skill first committed 2026-05-28; folder last changed 2026-12-15.
**URL:** https://raw.githubusercontent.com/Snowflake-Labs/cortex-code-skills/main/skills/well-architected-framework-assessment/references/controls/reliability.yaml
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored guidance; primary artifact)
**Research topic area:** T3 Snowflake Well-Architected Framework: what the CoCo skill checks in the Reliability pillar

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Snowflake-Labs repo, staff authors. |
| 2 | Evidence Quality | 6/10 | SQL plus self-reported answers. |
| 3 | Currency | 10/10 | Folder changed 2026-12-15. |
| 4 | Intent | 7/10 | Rewards higher-edition features. |
| 5 | Bias & Objectivity | 6/10 | BC edition is a pass condition. |
| 6 | Logic & Coherence | 8/10 | Thresholds are explicit. |
| 7 | Corroboration | 7/10 | DynamicData confirms 19 controls. |
| 8 | Intellectual Honesty | 6/10 | No stated coverage limits. |
| 9 | Specificity | 9/10 | Exact views and thresholds. |
| 10 | Relevance | 10/10 | Per-pillar check list itself. |

**Score notes:**

- Authority: Same Snowflake-Labs provenance as the skill file.
- Evidence Quality: Thirteen checks carry SQL; eight depend on user answers about drills and release process.
- Currency: Current as of the access date.
- Intent: Several controls can only be On Track with paid higher-edition features.
- Bias & Objectivity: REL-1 grades the account edition itself, with Business Critical or above as the On Track threshold.
- Logic & Coherence: Each control has a stated threshold, for example a 70% Time Travel coverage bar.
- Corroboration: The DynamicData article gives the same control count and calls this the largest pillar.
- Intellectual Honesty: No statement of what reliability topics are out of scope.
- Specificity: Named backup views, SHOW commands and thresholds.
- Relevance: Answers "exactly what it checks" for this pillar.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The pillar has 19 controls and 21 checks in 3 domains (BCDR Readiness, Data Protection, Release Readiness): 13 automated, 8 manual. It is the largest pillar.
- Automated: account edition (REL-1), failover group count and cross-region groups (REL-2, REL-3a), connection objects for client redirect (REL-4), Time Travel retention coverage (REL-6), permanent versus transient composition (REL-7b), backup policy inventory, backup set coverage, retention lock, expiration, operation health, storage usage (REL-8 to REL-13), legal hold privilege (REL-14).
- Manual: cross-region DR confirmation (REL-3b), DR drill frequency (REL-5), curated environment identification (REL-7a), backup replication status (REL-15), and all four behavior-change-release controls: bundle tracking, release owner, non-production testing, retrospective (REL-16 to REL-19).
- Data sources: ACCOUNT_USAGE views TABLES, BACKUP_POLICIES, BACKUP_SETS, BACKUP_OPERATION_HISTORY, BACKUP_STORAGE_USAGE, GRANTS_TO_ROLES; SHOW FAILOVER GROUPS and SHOW CONNECTIONS with RESULT_SCAN; `SYSTEM$BOOTSTRAP_DATA_REQUEST`.
- REL-6 is tagged Enterprise or higher; REL-1's On Track threshold requires Business Critical or above. Not present: pipeline health (dynamic table or Snowpipe failures), replication lag, data quality or freshness checks.

## Verified Quote(s)

**Location reference:** On-track threshold text of control REL-6 (Time Travel Retention on Permanent Tables) and on-track threshold text of control REL-2 (Failover Group Configured).

> 70% or more of permanent tables have RETENTION_TIME greater than 1

> At least one PRIMARY and one SECONDARY failover group is configured

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary list of what is automated versus asked for reliability. It shows that most process-level reliability guidance (drills, release testing) is a questionnaire, not a query. Totals were produced by the fetch tool reading the YAML and should be confirmed in place.

**Redundancy check:** Not redundant. Only source for the reliability checks and their views.

**Perspective category:** Institutional
