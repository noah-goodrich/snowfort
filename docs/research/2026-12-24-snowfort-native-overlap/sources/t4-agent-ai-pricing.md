# Source: Snowflake AI pricing (Snowflake docs)

**Full citation:** Snowflake Inc. "Snowflake AI pricing." Snowflake Documentation (Snowflake AI & ML), docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/snowflake-cortex/pricing
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored pricing documentation)
**Research topic area:** T4 Snowflake agentic platform: pricing and billing of Cortex Agents and Cortex Code (CoCo)

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own pricing docs. |
| 2 | Evidence Quality | 7/10 | Primary for the billing model. |
| 3 | Currency | 10/10 | Live page, CoWork naming. |
| 4 | Intent | 6/10 | Explains what customers pay. |
| 5 | Bias & Objectivity | 6/10 | "Simplified" is vendor framing. |
| 6 | Logic & Coherence | 7/10 | Analyst API listed two ways. |
| 7 | Corroboration | 8/10 | Cost-governance doc, Keyrus. |
| 8 | Intellectual Honesty | 7/10 | Notes discounts do not apply. |
| 9 | Specificity | 7/10 | Unit prices, not token rates. |
| 10 | Relevance | 9/10 | Cost side of every agent option. |

**Score notes:**

- Authority: Snowflake sets its own prices.
- Evidence Quality: Authoritative for the model; per-model token rates are in the Service Consumption Table, which this page only references.
- Currency: Uses current product names and the AI Credit unit.
- Intent: Informational with a commercial purpose.
- Bias & Objectivity: Describes the model as "flat, simplified"; gives no worked cost examples.
- Logic & Coherence: The Cortex Analyst API appears both as per-1,000-message billing and as a legacy Platform Credit item, which is not fully reconciled on the page.
- Corroboration: The AI cost management page names the same usage views; Keyrus (Snowflake partner) independently states that CoCo is billed on every surface.
- Intellectual Honesty: It states that capacity discounts do not apply to AI Credits.
- Specificity: Gives $2.00 and $2.20 per AI Credit; no per-token rates.
- Relevance: Any agentic packaging of an audit tool shifts cost onto this meter.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- AI features are billed in AI Credits, a unit separate from Platform Credits, priced the same regardless of Snowflake edition and with no per-seat fee: $2.00 per AI Credit with global cross-region routing, $2.20 with regional routing. The page gives no effective date (secondary sources say 2026-04-01, pre-window baseline).
- AI Credit features listed include Cortex Code (CoCo), Cortex Agents, Snowflake CoWork, Cortex REST API, Cortex AI Gateway, AI Functions and Cortex Search. Cortex Agents are billed per million tokens, and costs add up across the services an agent calls.
- Capacity discounts do not apply to AI Credits. Warehouses, storage and data transfer stay on Platform Credit pricing, so SQL run by an agent or skill still incurs warehouse cost.
- The page does not state a price for the Snowflake-managed MCP server itself.
- Usage views named: CORTEX_AGENT_USAGE_HISTORY and SNOWFLAKE_COWORK_USAGE_HISTORY. The companion AI cost management page (not quoted here) adds SNOWFLAKE_COCO_USAGE_HISTORY and the CLI and Snowsight Cortex Code usage views, says Snowsight Cortex Code billing began 2026-04-01, and says per-user quotas are the only AI cost control with built-in enforcement.

## Verified Quote(s)

**Location reference:** Opening paragraph (first quote); AI Credits description (second quote); Cortex Agents pricing paragraph (third quote); discounts note (fourth quote).

> Snowflake AI features use AI Credit pricing, a flat, simplified pricing model for AI services.

> AI Credits are separate from Platform Credits and provide consistent pricing regardless of your Snowflake edition.

> Cortex Agents are billed in AI Credits per million tokens processed.

> Note that capacity discounts don't apply to AI Credits.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary source for the cost implication of every agentic packaging route: the end customer pays token-metered AI Credits on top of warehouse compute, whereas a standalone CLI running SQL incurs warehouse compute only. Per-model token rates were not retrieved; that gap is recorded in the track return.

**Redundancy check:** Not redundant. No other card in this track covers billing units and prices.

**Perspective category:** Institutional
