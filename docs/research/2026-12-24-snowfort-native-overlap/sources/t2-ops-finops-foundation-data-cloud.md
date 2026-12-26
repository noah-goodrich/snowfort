# Source: FinOps Foundation, "FinOps for Data Cloud Platforms: Practical Scenarios"

**Full citation:** FinOps Foundation working group (17 named contributors, including two from Snowflake and one from Espresso AI). "FinOps for Data Cloud Platforms: Practical Scenarios." FinOps Foundation working-group paper. Last updated December 6, 2026.
**URL:** https://www.finops.org/wg/finops-for-data-cloud-platforms-practical-scenarios/
**Date accessed:** 2026-12-24
**Evidence level:** 4 (expert consensus / professional body guidance)
**Research topic area:** T2 cost governance: independent view of native Snowflake cost tooling and its limits

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Professional body; note 1 |
| 2 | Evidence Quality | 6/10 | Consensus guidance; note 2 |
| 3 | Currency | 10/10 | Updated Dec 6, 2026; note 3 |
| 4 | Intent | 8/10 | Field advancement; note 4 |
| 5 | Bias & Objectivity | 6/10 | Mixed authorship; note 5 |
| 6 | Logic & Coherence | 6/10 | Scenario based; note 6 |
| 7 | Corroboration | 8/10 | Matches docs; note 7 |
| 8 | Intellectual Honesty | 6/10 | Risks listed; note 8 |
| 9 | Specificity | 8/10 | Views, settings; note 9 |
| 10 | Relevance | 8/10 | Native limits; note 10 |

Score justifications:

1. Authority: a recognized practitioner body, with contributors from end-user companies, Snowflake and a tooling vendor.
2. Evidence Quality: structured consensus guidance and scenarios; no underlying dataset.
3. Currency: page states it was last updated December 6, 2026.
4. Intent: written to advance practice across platforms rather than to sell a product.
5. Bias & Objectivity: scored harder under the bias guard; two Snowflake employees and a vendor employee are among the contributors, which could tilt it either way.
6. Logic & Coherence: scored harder under the bias guard; scenario-by-scenario reasoning is sound but thresholds are stated without derivation.
7. Corroboration: its description of anomaly detection, usage views and latency matches Snowflake's documentation.
8. Intellectual Honesty: scored harder under the bias guard; each scenario has a "risks to mitigate" list, though uncertainty in its numbers is not discussed.
9. Specificity: names views, roles, latencies and recommended parameter values.
10. Relevance: an independent statement of which native tools to use and where they fall short.

**Score band:** keep

## Bias Guard Check

- [x] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [ ] Neutral / no strong reaction

## Key Findings

- The paper treats Snowflake's native Cost Management interface, anomaly detection, ACCOUNT_USAGE and ORGANIZATION_USAGE views, object tags and QUERY_ATTRIBUTION_HISTORY as the starting point ("crawl") for FinOps on Snowflake.
- Limits it names: enabling the Cost Management interface requires elevated roles; usage-view latency of roughly 45 minutes to 3 hours; queries under about 100 ms are missing from per-query attribution; anomaly detection flags account-level credit deviations rather than query-level root causes.
- It recommends configuration practices that are not native findings: auto-suspend of about 60 seconds for development and 120 to 300 seconds for production, X-Small as the default size, warehouse creation restricted through RBAC and enforced with infrastructure-as-code, a standard tag taxonomy, and STATEMENT_TIMEOUT_IN_SECONDS scoped by warehouse or role.
- It recommends the QUERY_INSIGHTS view for finding full-table scans, join explosions and disk spills, and tracking Cortex AI spend through dedicated usage views.
- These recommended checks (auto-suspend values, default size, timeouts, tagging discipline, IaC enforcement) are the kind an audit tool encodes; the paper does not say Snowflake flags them natively.

## Verified Quote(s)

**Location reference:** Quote 1 in the section "Account Level Anomaly Detection and Response (Understand Usage & Cost)", under "High-Level Solution". Quote 2 in "Platform-Native Cost Management Setup (Understand Usage & Cost)", under "Challenge" (the sentence continues with the role names).

> builds a rolling 30-day baseline to determine expected credit usage

> enabling the Cost Management interface specifically requires the

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** The only non-vendor institutional source in the track and in-window by its update date. It both confirms the native baseline and lists configuration practices that native tooling does not flag. The page is long (about 136k characters); contributor names and the update date are in the final third.

**Redundancy check:** Not redundant; the Snowflake docs cards cannot supply an outside view of the native tools' limits.

Perspective category: Institutional
