# Source: Snowflake docs, "Backups for disaster recovery and immutable storage"

**Full citation:** Snowflake Inc. "Backups for disaster recovery and immutable storage." Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/backups). Current as of access; Iceberg coverage GA announced Nov 4, 2026.
**URL:** https://docs.snowflake.com/en/user-guide/backups.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T2 reliability: backups and immutable snapshots

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party; note 1 |
| 2 | Evidence Quality | 6/10 | Normative; note 2 |
| 3 | Currency | 10/10 | Has Nov 2026 Iceberg; note 3 |
| 4 | Intent | 7/10 | Enablement docs; note 4 |
| 5 | Bias & Objectivity | 7/10 | Many restrictions; note 5 |
| 6 | Logic & Coherence | 8/10 | Consistent; note 6 |
| 7 | Corroboration | 7/10 | Release notes agree; note 7 |
| 8 | Intellectual Honesty | 8/10 | Irreversibility warned; note 8 |
| 9 | Specificity | 9/10 | Objects, views; note 9 |
| 10 | Relevance | 8/10 | Retention rules; note 10 |

Score justifications:

1. Authority: first-party definition of backup sets, policies, retention lock and supported objects.
2. Evidence Quality: normative documentation; no recovery-time data.
3. Currency: includes Iceberg table backups made generally available on AWS on Nov 4, 2026.
4. Intent: enablement documentation with indirect commercial interest.
5. Bias & Objectivity: lists unsupported object types and restrictions at length.
6. Logic & Coherence: concepts, restrictions and views are consistent.
7. Corroboration: matches the Sep 18 and Nov 4, 2026 release notes on database roles and Iceberg coverage.
8. Intellectual Honesty: warns that a retention lock cannot be revoked, even by Snowflake Support.
9. Specificity: enumerates supported and unsupported objects and the monitoring views.
10. Relevance: bears on Snowfort's retention-safety and Time Travel adequacy checks.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Backups (formerly called snapshots) are zero-copy point-in-time copies of a table, schema or database, grouped in backup sets and scheduled by backup policies; they are available on all editions.
- Retention lock and legal hold require Business Critical Edition or higher; a locked backup cannot be deleted by any role and the lock cannot be revoked.
- In-window additions: database roles are included in backups (Sep 18, 2026) and backups for Snowflake Storage Iceberg tables and dynamic Iceberg tables are generally available on AWS only (Nov 4, 2026).
- Not covered: transient, temporary, external and hybrid tables, materialized views, stages, pipes, streams, and account-level objects such as users and roles; the minimum schedule interval is 60 minutes.
- Backup state is queryable (BACKUP_POLICIES, BACKUP_SETS, BACKUPS, BACKUP_OPERATION_HISTORY, BACKUP_STORAGE_USAGE in ACCOUNT_USAGE, with ORGANIZATION_USAGE equivalents), but the page describes no native check that flags databases lacking a backup policy.

## Verified Quote(s)

**Location reference:** Quotes 1 and 2 at the top of the page under the title. Quote 3 under the heading "Restrictions for backups".

> Backups are available for all Snowflake editions.

> Backups with retention lock and backups with legal holds are available for Business Critical Edition (or higher).

> The minimum schedule interval for scheduled backups is one hour (60 minutes).

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary source for native backup and immutability coverage and its edition split; the new ACCOUNT_USAGE backup views are inputs an audit could use for a "no backup policy" finding that Snowflake itself does not raise.

**Redundancy check:** The release-note index card supplies the in-window dates; this card supplies scope and limits.

Perspective category: Institutional
