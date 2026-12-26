# Source: Snowflake 10.29 release notes (per-user quotas GA; anomaly monitors preview)

**Full citation:** Snowflake Inc. "10.29 Release Notes: Aug 15, 2026 - Aug 19, 2026." Snowflake Documentation, server release notes (Markdown rendition). August 2026.
**URL:** https://docs.snowflake.com/en/release-notes/2026/10_29.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor release note)
**Research topic area:** T2 cost governance: budgets, per-user quotas, cost anomaly detection

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | First-party note; note 1 |
| 2 | Evidence Quality | 5/10 | Announcement only; note 2 |
| 3 | Currency | 10/10 | Aug 2026, in window; note 3 |
| 4 | Intent | 7/10 | Change record; note 4 |
| 5 | Bias & Objectivity | 6/10 | Factual, few caveats; note 5 |
| 6 | Logic & Coherence | 8/10 | Two clear items; note 6 |
| 7 | Corroboration | 8/10 | Matches user guide; note 7 |
| 8 | Intellectual Honesty | 6/10 | Preview label shown; note 8 |
| 9 | Specificity | 8/10 | Methods, limits; note 9 |
| 10 | Relevance | 8/10 | Spend guardrails; note 10 |

Score justifications:

1. Authority: first-party release note, authoritative on status and date.
2. Evidence Quality: announces capabilities; offers no data on detection quality or enforcement latency.
3. Currency: dated Aug 15 to 19, 2026, inside the research window.
4. Intent: customer-facing change record with indirect commercial interest.
5. Bias & Objectivity: factual; mentions limits (20 monitors, one credit family per monitor) but no weaknesses.
6. Logic & Coherence: two clearly separated items with distinct status labels.
7. Corroboration: consistent with the cost-anomalies user guide and the per-user quota release notes of Sep 16, Oct 28 and Nov 11, 2026.
8. Intellectual Honesty: labels the monitor feature as Preview and lists removed preview-era methods.
9. Specificity: names methods, views and numeric limits.
10. Relevance: bears on Snowfort's resource-monitor and spend-guardrail checks.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Per-user quotas reached general availability in release 10.29 (Aug 15 to 19, 2026): monthly and daily credit limits per user, threshold notifications, scope of all users or a tag-filtered subset, covering warehouse compute and AI features.
- Automatic blocking at the limit is described for AI access only; the block lifts when the cycle resets. A new ACCOUNT_USAGE.QUOTA_ACCESS_BLOCK_HISTORY view records blocks.
- Anomaly monitors for cost anomalies entered Preview in the same release: a custom scope built from object tags and service types, so a team, cost center or project is watched separately from the account or organization.
- Monitors are capped at 20 per account, each tracks either credits or AI credits, attribution is recomputed daily, and a scope can be previewed before saving and recalculated after retagging.
- Monitors are managed in the Anomalies tab of Cost management or through the ANOMALY_INSIGHTS class. The page states no edition requirement for either item.

## Verified Quote(s)

**Location reference:** Section "Cost management updates", item headed "Anomaly monitors for cost anomalies (Preview)"; all three quotes are in that item's body paragraphs.

> Each account can have up to 20 monitors, and each monitor tracks either credits or AI credits.

> Snowflake attributes consumption to each monitor daily

> You can review the anomalies a scope produces before you save it

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Fixes the date and status of the two cost-governance additions most relevant to an audit tool: per-user spend guardrails (GA) and tag-scoped anomaly detection (Preview).

**Redundancy check:** Partly overlaps the cost-anomalies user-guide card, which carries the detection limits; this card alone carries the dates and the per-user quota GA.

Perspective category: Institutional
