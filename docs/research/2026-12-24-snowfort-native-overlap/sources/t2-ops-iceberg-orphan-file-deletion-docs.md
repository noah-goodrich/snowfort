# Source: Snowflake docs, "Orphan file deletion for Snowflake-managed Iceberg tables"

**Full citation:** Snowflake Inc. "Orphan file deletion for Snowflake-managed Iceberg tables." Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/tables-iceberg-orphan-file-deletion). Current as of access; Preview announced Nov 30, 2026.
**URL:** https://docs.snowflake.com/en/user-guide/tables-iceberg-orphan-file-deletion.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T2 reliability: Iceberg table maintenance

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party; note 1 |
| 2 | Evidence Quality | 6/10 | Normative; note 2 |
| 3 | Currency | 10/10 | Nov 30, 2026 preview; note 3 |
| 4 | Intent | 7/10 | Enablement docs; note 4 |
| 5 | Bias & Objectivity | 7/10 | Limits up front; note 5 |
| 6 | Logic & Coherence | 8/10 | Stepwise; note 6 |
| 7 | Corroboration | 7/10 | Release note agrees; note 7 |
| 8 | Intellectual Honesty | 8/10 | Warns on data loss; note 8 |
| 9 | Specificity | 9/10 | Defaults, views; note 9 |
| 10 | Relevance | 6/10 | No matching rule; note 10 |

Score justifications:

1. Authority: first-party description of the detection, tagging and deletion flow.
2. Evidence Quality: normative documentation; no data on volumes reclaimed.
3. Currency: documents a preview announced Nov 30, 2026.
4. Intent: enablement documentation with indirect commercial interest.
5. Bias & Objectivity: states the S3-only, Parquet-only and versioning requirements plainly.
6. Logic & Coherence: enablement steps, settings and billing follow in order.
7. Corroboration: consistent with the Nov 30, 2026 release note.
8. Intellectual Honesty: warns not to keep unrelated files under a managed table location and that one failing volume blocks deletion account-wide.
9. Specificity: default cooling period, minimum file age, parameter name and two history views.
10. Relevance: Iceberg storage hygiene; Snowfort has no rule here today, so the bearing is on possible new coverage rather than duplication.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Orphan file deletion for Snowflake-managed Iceberg tables is in Preview (announced Nov 30, 2026) and must be enabled by Snowflake Support, then switched on with the account parameter ENABLE_MANAGED_ICEBERG_ORPHAN_FILE_DELETION.
- By default Snowflake only tags orphan files; the DELETE action removes them after a cooling period (default 30 days, 7 to 30 configurable) once they pass a minimum file age (default 14 days).
- Scope is narrow: external volumes on Amazon S3 that the customer owns, Parquet data files only, bucket versioning required on every relevant volume; orphaned Iceberg metadata files are not handled.
- Two ACCOUNT_USAGE views, ICEBERG_ORPHAN_FILE_CANDIDATES_HISTORY and ICEBERG_ORPHAN_FILE_DETECTION_HISTORY, expose per-file status and per-run counts and sizes.
- There is no Snowflake charge during the preview; after GA it bills as compute under Table Optimization. The page states no edition requirement.

## Verified Quote(s)

**Location reference:** Quote 1 under the heading "How orphan file deletion works". Quote 2 under "Requirements and limitations" (Storage). Quote 3 under "Billing".

> By default, Snowflake only tags files and doesn't delete them.

> Orphan file deletion supports Snowflake-managed Iceberg tables that use an external volume on Amazon S3 that you own.

> Snowflake doesn't bill for orphan file deletion during the preview.

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Named in the track brief; documents a preview-only, Support-gated maintenance feature. Useful mainly as evidence that Iceberg storage hygiene is being absorbed natively, slowly and with a narrow scope.

**Redundancy check:** Supersedes the Nov 30, 2026 release note, which carries less detail.

Perspective category: Institutional
