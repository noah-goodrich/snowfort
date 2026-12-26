# Source: SELECT, "Adaptive vs Gen1: where does Snowflake's new warehouse actually save you money" (benchmark)

**Full citation:** Jeff Skoldberg (SELECT). "Adaptive vs Gen1: Where does Snowflake's new warehouse actually save you money?" SELECT blog. May 29, 2026.
**URL:** https://select.dev/posts/adaptive-vs-gen1-where-does-snowflake-s-new-warehouse-actually-save-you-money
**Date accessed:** 2026-12-24
**Evidence level:** 5 (practitioner case study with data)
**Research topic area:** T2 performance and cost governance: adaptive warehouses, per-query cost visibility

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 6/10 | Known practitioner; note 1 |
| 2 | Evidence Quality | 6/10 | Own benchmark; note 2 |
| 3 | Currency | 8/10 | Pre-GA by 18 days; note 3 |
| 4 | Intent | 4/10 | Vendor blog; note 4 |
| 5 | Bias & Objectivity | 6/10 | Reports wins too; note 5 |
| 6 | Logic & Coherence | 6/10 | One scale mismatch; note 6 |
| 7 | Corroboration | 7/10 | Others agree; note 7 |
| 8 | Intellectual Honesty | 6/10 | Says test your own; note 8 |
| 9 | Specificity | 9/10 | Five workloads; note 9 |
| 10 | Relevance | 8/10 | Sizing rules; note 10 |

Score justifications:

1. Authority: a named, experienced Snowflake practitioner writing for a Snowflake cost-tooling company.
2. Evidence Quality: an original benchmark across five workload shapes and five sizes on TPC-H data, on fresh warehouses to isolate billing; synthetic data, single runs not stated as repeated.
3. Currency: published May 29, 2026 during public preview, 18 days before the AWS GA; pre-window baseline.
4. Intent: content marketing for a product that optimizes Snowflake spend.
5. Bias & Objectivity: scored harder under the bias guard; even so it reports cases where Adaptive was cheaper as well as dearer.
6. Logic & Coherence: scored harder under the bias guard; conclusions follow the data, but the intro says SF100 while the benchmark section says SF1000.
7. Corroboration: workload-dependence is echoed by the Revefi critique, the dev.to revert report and an Espresso AI benchmark that was triaged out.
8. Intellectual Honesty: scored harder under the bias guard; recommends benchmarking one's own workload, though the scale-factor mismatch is not acknowledged.
9. Specificity: named workloads, sizes and settings, with cost and timing per case.
10. Relevance: tests exactly the question an audit rule about warehouse type and sizing would have to answer.

**Score band:** borderline

## Bias Guard Check

- [x] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [ ] Neutral / no strong reaction

## Key Findings

- In the author's tests Adaptive was generally cheaper and faster for a single query, for tightly pruned delete-and-insert refreshes and for CTAS, while Gen1 was usually cheaper and about as fast for a sequential 66-query run, except at the smallest size.
- Under 22 concurrent queries Adaptive was faster at every size, but cost depended on size and on QUERY_THROUGHPUT_MULTIPLIER; a high multiplier mostly raised the bill.
- The author calls the billing opaque: Snowflake publishes no formula for how per-query charges add up, and a per-query cost breakdown was not available in public preview (planned for GA).
- The author's summary is that Adaptive is optimized for performance rather than cost and is not a drop-in cost reduction; the dials act as performance ceilings, so generous settings can increase cost.
- Caveat for use: written before GA; Snowflake's post-GA documentation lists a per-query metering view, so the visibility criticism describes the preview state.

## Verified Quote(s)

**Location reference:** Quotes 1 and 4 under the heading "Frequently asked questions". Quotes 2 and 3 under "How Adaptive Warehouses Are Priced". Bold markers in the page source are ignored.

> Adaptive is optimized for performance, not cost.

> The billing is, frankly, quite opaque.

> Per query cost breakdown is planned for GA, but is not available in Public Preview.

> Adaptive is not a drop-in cost reduction.

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Borderline band; included as the only practitioner benchmark with original data on when adaptive warehouses cost more or less. Pre-window by 18 days, labelled baseline. Evidence that "convert to adaptive" cannot be a blanket audit recommendation.

**Redundancy check:** The Espresso AI benchmark (April 2026) reached similar conclusions and was cut as redundant and older.

Perspective category: Practitioner
