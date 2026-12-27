# Source: Snowflake docs: 2026 feature release notes (WAF-related entries)

**Full citation:** Snowflake Inc. "Server release notes and feature updates, earlier in 2026" (new features 2026). Snowflake Documentation, Release Notes. Entries read for 2026-07-13 through 2026-11-22; the first 100,000 characters of the page were read.
**URL:** https://docs.snowflake.com/en/release-notes/new-features-2026
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor release record)
**Research topic area:** T3 Snowflake Well-Architected Framework: dated, status-labelled native features that bear on WAF checks, and whether WAF itself appears in release notes

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Official release record. |
| 2 | Evidence Quality | 7/10 | Dated, status-labelled entries. |
| 3 | Currency | 10/10 | Covers the research window. |
| 4 | Intent | 8/10 | Change record. |
| 5 | Bias & Objectivity | 8/10 | Factual list. |
| 6 | Logic & Coherence | 8/10 | Chronological. |
| 7 | Corroboration | 7/10 | Feature docs pages agree. |
| 8 | Intellectual Honesty | 7/10 | Labels preview versus GA. |
| 9 | Specificity | 9/10 | Exact dates and titles. |
| 10 | Relevance | 8/10 | Dates the native surface. |

**Score notes:**

- Authority: The canonical record of what Snowflake released and when.
- Evidence Quality: Each entry has a date and usually a GA or preview label.
- Currency: Spans most of the window; late November and December entries sit on the current new-features page.
- Intent: A change log.
- Bias & Objectivity: Titles only, no claims of benefit.
- Logic & Coherence: Entries are in date order.
- Corroboration: The Trust Center overview page describes the posture report and AI Security package listed here.
- Intellectual Honesty: Status labels are present on most entries; a few have none.
- Specificity: Exact titles and dates.
- Relevance: Gives the dates and status for native features that the WAF skill reads or that overlap an audit tool.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- No entry in the portion read mentions the Well-Architected Framework, its lenses, the assessment skill or Blueprint Manager. The WAF update was announced by blog and GitHub only, outside the product release process.
- Trust Center entries in the window: AI Security scanner package and tab GA (2026-08-03); violation findings remediation GA (2026-08-14); secure-by-default scanner package enablement (2026-09-08, no status shown); account posture reporting Preview (2026-09-23); programmatic notifications for findings Preview (2026-09-24) then GA (2026-11-11); Organization Trust Center configuration in Command Center Preview (2026-10-08); Data Security scanner package GA (2026-10-26).
- CoCo entries in the window: CoCo Desktop GA (2026-07-21); skill and plugin sharing Public Preview (2026-07-24) then GA (2026-10-22); SNOWFLAKE_COCO_USAGE_HISTORY view GA (2026-08-17); CoCo automations Preview (2026-08-21) then GA (2026-11-02); CoCo in the VS Code extension GA (2026-08-27).
- DCM Projects reached GA on 2026-08-07, four months before the WAF skill's operational excellence controls were updated to prefer it.
- Cost entries: notification integrations for cost anomaly alerts GA (release 10.26, 2026-07-24 to 07-31); anomaly monitors for cost anomalies Preview (release 10.29, 2026-08-15 to 08-19); per-user quotas GA (release 10.29). Backups for Snowflake Storage for Apache Iceberg tables GA (2026-11-04). Data quality monitoring dashboard Public Preview (2026-07-29).

## Verified Quote(s)

**Location reference:** Entry titles in the dated feature-update list: Sep 23, 2026; Aug 3, 2026; Oct 22, 2026; Nov 11, 2026.

> Account posture reporting in the Trust Center

> Trust Center AI Security scanner package and tab

> Skill and plugin sharing in CoCo

> Programmatic notifications for Trust Center findings

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Supplies dates and GA or preview status for the native features this track cites, and the negative finding that WAF tooling is absent from release notes. Coverage gap: entries from 2026-06-11 to about 2026-07-12 fell outside the portion read, and the last 35,000 characters of the page were not read. Edition requirements are not stated on this page.

**Redundancy check:** Other tracks will card individual release notes in depth. This card's distinct contribution is the WAF-specific negative finding and the dates for Trust Center posture reporting and DCM Projects.

**Perspective category:** Institutional
