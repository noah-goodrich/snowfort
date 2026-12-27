# Source: Snowflake docs, "Optimized Refresh and RPO Assurance"

**Full citation:** Snowflake Inc. "Optimized Refresh and RPO Assurance." Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/account-replication-optimized-refresh). Current as of access; GA announced in the Sep 30, 2026 release note.
**URL:** https://docs.snowflake.com/en/user-guide/account-replication-optimized-refresh.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T2 reliability: replication and failover groups

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party; note 1 |
| 2 | Evidence Quality | 6/10 | Terms, not results; note 2 |
| 3 | Currency | 10/10 | Post-GA page; note 3 |
| 4 | Intent | 7/10 | Enablement docs; note 4 |
| 5 | Bias & Objectivity | 7/10 | SLA exclusions shown; note 5 |
| 6 | Logic & Coherence | 7/10 | One access tension; note 6 |
| 7 | Corroboration | 7/10 | Release note agrees; note 7 |
| 8 | Intellectual Honesty | 7/10 | Excluded minutes; note 8 |
| 9 | Specificity | 9/10 | Properties, numbers; note 9 |
| 10 | Relevance | 8/10 | Replication rules; note 10 |

Score justifications:

1. Authority: first-party description of the properties, SLA terms and monitoring objects.
2. Evidence Quality: sets out terms and mechanics; no measured refresh times.
3. Currency: reflects the state after the Sep 30, 2026 GA.
4. Intent: enablement documentation with indirect commercial interest.
5. Bias & Objectivity: spells out SLA coverage conditions and excluded minutes rather than only the headline target.
6. Logic & Coherence: coherent, with one tension: the release note calls RPO Assurance generally available while this page says access is requested through the account team.
7. Corroboration: the Sep 30, 2026 release note and ALTER FAILOVER GROUP reference agree on the properties.
8. Intellectual Honesty: lists the first refresh after enabling, failover and very large change volumes as outside the SLA.
9. Specificity: property names, a 30-minute target, 99.9% of covered minutes, schedule limits.
10. Relevance: bears on Snowfort's replication, failover-group completeness and replication-lag checks.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Optimized Refresh is opt-in per failover group (OPTIMIZED_REFRESH = TRUE on the primary); existing groups stay on Replication Classic. Each refresh applies only metadata changes since the last one, so duration tracks rate of change, not object count. It needs a replication schedule of 6 hours or less; 10 minutes is recommended.
- RPO Assurance (RPO_ASSURANCE = TRUE) has Snowflake run continuous refreshes toward a default 30-minute recovery point target, with an SLA of at least 99.9% of covered minutes per calendar month for covered replication pairs; it is mutually exclusive with a manual replication schedule and applies to failover groups only.
- Both require Business Critical Edition or higher. The page says RPO Assurance access is requested through the Snowflake account team, even though the Sep 30, 2026 release note labels both features generally available.
- Lag and mode are observable: INFORMATION_SCHEMA.REPLICATION_GROUP_LAG_HISTORY, ACCOUNT_USAGE.REPLICATION_GROUP_REFRESH_HISTORY, and SHOW FAILOVER GROUPS columns is_optimized_refresh_enabled and rpo_assurance.
- Nothing on the page flags an account that has no failover group, an incomplete group, or a group left on Replication Classic; the features manage lag for groups that already exist and opt in.

## Verified Quote(s)

**Location reference:** Quote 1 under the heading "Optimized Refresh". Quote 2 under "RPO Assurance", subsection "Prerequisites". Quotes 3 and 4 in the opening lines of the "RPO Assurance" section.

> Each refresh scans and applies only the metadata changes since the previous refresh.

> RPO Assurance and manual replication schedules are mutually exclusive.

> Requires Business Critical Edition (or higher).

> To request access, contact your Snowflake account team.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary source for the main in-window reliability change. Shows that Snowflake now manages and guarantees replication lag for opted-in groups, and exposes new SHOW columns an audit can read.

**Redundancy check:** The release-note index card supplies the date; this card supplies the terms, edition and the access caveat.

Perspective category: Institutional
