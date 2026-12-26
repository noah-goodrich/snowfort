# Source: Snowflake release note, data quality dashboard public preview improvements (Dec 14, 2026)

**Full citation:** Snowflake Inc. "Dec 14, 2026: Significant improvements to the data quality dashboard public preview." Snowflake Documentation, feature updates. December 14, 2026.
**URL:** https://docs.snowflake.com/en/release-notes/2026/other/2026-12-14-data-quality-dashboard-rbac
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor release note)
**Research topic area:** T2 data quality and observability: data metric functions, data quality monitoring dashboard

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party note; note 1 |
| 2 | Evidence Quality | 5/10 | Announcement only; note 2 |
| 3 | Currency | 10/10 | Dec 14, 2026; note 3 |
| 4 | Intent | 7/10 | Change record; note 4 |
| 5 | Bias & Objectivity | 6/10 | Positive framing; note 5 |
| 6 | Logic & Coherence | 8/10 | Four clear items; note 6 |
| 7 | Corroboration | 7/10 | Matches user guide; note 7 |
| 8 | Intellectual Honesty | 7/10 | Still says preview; note 8 |
| 9 | Specificity | 8/10 | Multipliers, pages; note 9 |
| 10 | Relevance | 9/10 | DMF coverage rule; note 10 |

Score justifications:

1. Authority: first-party release note, authoritative on status and edition.
2. Evidence Quality: lists improvements; no evidence on detection quality.
3. Currency: dated Dec 14, 2026, ten days before access.
4. Intent: customer-facing change record with indirect commercial interest.
5. Bias & Objectivity: titled "significant improvements"; limitations are left to the user guide.
6. Logic & Coherence: four numbered improvements, each self-contained.
7. Corroboration: consistent with the dashboard user guide and with the Jul 29 and Dec 1, 2026 release notes.
8. Intellectual Honesty: keeps the public-preview label rather than implying GA.
9. Specificity: names dashboard pages, setup paths and the credit multiplier change from 2.0 to 0.9.
10. Relevance: bears directly on Snowfort's data-metric-function coverage check.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- On Dec 14, 2026 the data quality monitoring dashboard in Snowsight, still in public preview, was opened to all users in Enterprise Edition or higher accounts (the first public preview was Jul 29, 2026 for Enterprise Edition accounts).
- The redesigned dashboard has Monitors, Results and Metric library pages; external data quality ingestion, including dbt test results and checks sent through OpenLineage, is also in public preview.
- Quick setup adds freshness and volume anomaly detection across a whole schema; advanced setup attaches system or custom metrics to tables or columns, including tables linked by lineage.
- With default grants any account role can add system data metric functions to supported objects it owns; role-based access control still governs which monitors and results a user sees.
- Scheduled FRESHNESS checks without a column on eligible tables drop from a 2.0 to a 0.9 credit multiplier once the billing update reaches the account. Related: violation actions for data quality checks (skip downstream dynamic table refreshes, trigger a task) entered Preview on Dec 1, 2026 for Enterprise Edition or higher.

## Verified Quote(s)

**Location reference:** Quote 1 in the opening paragraph before "Key improvements". Quote 2 under Key improvements, item 2 (new setup workflows). Quote 3 under Key improvements, item 1 (updated dashboard).

> open to all users in Enterprise Edition or higher accounts

> Use Quick setup to add freshness and volume anomaly detection across a schema.

> External data quality ingestion is now in public preview.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary, in-window evidence on the native data quality surface: status (public preview, not GA), edition (Enterprise or higher) and the schema-level quick setup that changes how much coverage auditing is needed.

**Redundancy check:** The dashboard user guide was read for limitations (single account, skips views and external tables) but not carded separately; this note is the dated record.

Perspective category: Institutional
