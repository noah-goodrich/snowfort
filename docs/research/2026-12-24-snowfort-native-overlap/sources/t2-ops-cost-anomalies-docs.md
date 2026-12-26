# Source: Snowflake docs, "Introduction to cost anomalies"

**Full citation:** Snowflake Inc. "Introduction to cost anomalies." Snowflake Documentation, User Guide (Markdown rendition of /en/user-guide/cost-anomalies). Current as of access.
**URL:** https://docs.snowflake.com/en/user-guide/cost-anomalies.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T2 cost governance: cost anomaly detection, notifications, programmatic access

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party; note 1 |
| 2 | Evidence Quality | 6/10 | Rules, no accuracy data; note 2 |
| 3 | Currency | 10/10 | Has Aug 2026 monitors; note 3 |
| 4 | Intent | 7/10 | Enablement docs; note 4 |
| 5 | Bias & Objectivity | 7/10 | Long limits list; note 5 |
| 6 | Logic & Coherence | 8/10 | Consistent; note 6 |
| 7 | Corroboration | 8/10 | FinOps paper agrees; note 7 |
| 8 | Intellectual Honesty | 7/10 | Admits blind spots; note 8 |
| 9 | Specificity | 9/10 | Thresholds, views; note 9 |
| 10 | Relevance | 8/10 | Native spend flagging; note 10 |

Score justifications:

1. Authority: first-party description of the detection scope, thresholds and access model.
2. Evidence Quality: documents rules and thresholds; gives no accuracy, false-positive or latency data.
3. Currency: includes anomaly monitors, which entered preview in Aug 2026.
4. Intent: enablement documentation with indirect commercial interest.
5. Bias & Objectivity: lists a long set of monitor limitations and the conditions under which nothing is flagged.
6. Logic & Coherence: scope levels, notifications and views are laid out consistently.
7. Corroboration: the 30-day baseline is repeated by the FinOps Foundation paper; the monitor limits match the 10.29 release note.
8. Intellectual Honesty: states that offsetting spikes and dips at organization level can produce no flag, and that retagging is not detected.
9. Specificity: numeric thresholds, view names, class methods and privilege names.
10. Relevance: defines what Snowflake flags natively for unexpected spend, the baseline any Snowfort cost-spike rule is compared with.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Account-level and organization-level cost anomaly detection is always on and needs no configuration; an anomaly is a day whose consumption falls above or below the expected range. This always-on detection predates the research window (baseline context).
- Detection needs at least 30 days of consumption history and does not flag changes when the last seven days totalled under 10 credits; granularity is daily and notifications go out once a day.
- Anomaly monitors (tag and service-type scoped) are labelled a preview feature; limits are 20 tag/value pairs, 20 service types and 20 monitors per account, single-account only, one credit family per monitor, credits not currency, email-only notifications, and no automatic detection of retagging.
- Results are queryable: ANOMALIES_DAILY in ACCOUNT_USAGE (credits) and ANOMALIES_IN_CURRENCY_DAILY in ORGANIZATION_USAGE; monitor results are not in those views and are read through ANOMALY_INSIGHTS methods.
- The page states no edition requirement. Viewing cost in currency needs ACCOUNTADMIN, GLOBALORGADMIN or a billing-viewer application role.

## Verified Quote(s)

**Location reference:** Quotes 1 and 2 under the heading "Introduction to cost anomalies" (opening paragraphs). Quote 3 under "Cost anomaly monitoring scope", in the anomaly monitors definition.

> A cost anomaly occurs when daily consumption is above or below the expected range of consumption for the day.

> The algorithm that detects cost anomalies requires at least 30 days of consumption before it can identify anomalies.

> Anomaly monitors are a preview feature.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Authoritative statement of what native anomaly detection does and, by its own limitations list, what it does not do (daily grain, nothing below 10 credits a week, no configuration-level root cause).

**Redundancy check:** Complements the 10.29 release-note card (dates) and the FinOps Foundation card (independent restatement). Not superseded.

Perspective category: Institutional
