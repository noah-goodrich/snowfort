# Source: Snowflake docs, Premium views in the organization account

**Full citation:** Snowflake Inc. "Premium views in the organization account." Snowflake Documentation, User Guide. Undated living page, read in its Dec 2026 state.
**URL:** https://docs.snowflake.com/en/user-guide/organization-accounts-premium-views
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: organization-level security and governance views (ORGANIZATION_USAGE premium views), access and cost

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor spec of the feature |
| 2 | Evidence Quality | 6/10 | Billing rule, no rates |
| 3 | Currency | 9/10 | Current page, undated |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 7/10 | Cost stated up front |
| 6 | Logic & Coherence | 8/10 | Short and consistent |
| 7 | Corroboration | 6/10 | Cost wording varies |
| 8 | Intellectual Honesty | 7/10 | No per-view breakdown |
| 9 | Specificity | 7/10 | Rule yes, rate elsewhere |
| 10 | Relevance | 8/10 | Multi-account audit path |

Justification notes:

1. Authority: Vendor documentation for the organization account's premium views.
2. Evidence Quality: States the billing basis but defers the actual rate to the Service Consumption Table.
3. Currency: A living page with no revision date; it matched the Sep 8 and Dec 9, 2026 release notes.
4. Intent: Customer reference for a separately charged capability.
5. Bias & Objectivity: The extra cost and the capacity-contract gate are stated plainly.
6. Logic & Coherence: Definition, cost and access sections agree.
7. Corroboration: Release notes confirm the views; however a search-engine summary of another rendering of this page described cost as storage plus serverless tasks with a 2 percent daily cap, which the page as fetched does not say.
8. Intellectual Honesty: It admits the monthly record count is not broken down by view.
9. Specificity: Billing rule and the METERING_HISTORY query path are concrete; the page names only TAG_REFERENCES as an example view.
10. Relevance: Determines whether an organization-wide audit can run from one place and what it costs.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Premium views are organization-wide versions of ACCOUNT_USAGE views held in the ORGANIZATION_USAGE schema of the organization account; they aggregate usage and object data from all accounts.
- They cost extra, charged on the number of records processed to generate the views, metered once per month for the organization and visible in ORGANIZATION_USAGE.METERING_HISTORY where SERVICE_TYPE is ORGANIZATION_USAGE; the count is not broken down by view.
- By default they are available only to organizations with a capacity contract; on-demand organizations must ask Snowflake Support.
- Companion release notes on the same host: 26 new premium views on Sep 8, 2026, including AGGREGATION_POLICIES, JOIN_POLICIES, PROJECTION_POLICIES, PRIVACY_POLICIES, DATA_CLASSIFICATION_HISTORY, DATA_CLASSIFICATION_LATEST and OBJECT_ACCESS_REQUEST_HISTORY; an INTEGRATIONS premium view in preview on Dec 9, 2026; improved freshness for premium views on Aug 24 and for selected history views on Sep 22, 2026.
- Unresolved: a search summary of a different rendering described premium-view cost as storage plus serverless task compute with a daily cap of 2 percent of net spend from Oct 1, 2025. The English page as fetched on 2026-12-24 does not contain that text, so the current billing rule should be confirmed against the Service Consumption Table.

## Verified Quote(s)

**Location reference:** Section "Costs associated with premium views" (first sentence and the sentence on the monthly count); section "Organizations without a capacity contract" (first sentence).

> Premium views incur additional costs based on how many records were processed to generate the views.

> It isn’t broken down by view.

> By default, premium views are only available in organizations that have a capacity contract.

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Establishes the access gate and cost basis for organization-level security views, which decides whether "use ORGANIZATION_USAGE" is a realistic native alternative to a per-account external audit. The list of new views comes from the linked release notes, not this page.

**Redundancy check:** Not redundant. The release index card dates the new views; only this card states who can use them and how they are billed.

Perspective category: Institutional
