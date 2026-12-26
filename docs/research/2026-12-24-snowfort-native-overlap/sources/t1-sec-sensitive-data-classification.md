# Source: Snowflake docs, Introduction to sensitive data classification

**Full citation:** Snowflake Inc. "Introduction to sensitive data classification." Snowflake Documentation, User Guide. Undated living page, read in its Dec 2026 state.
**URL:** https://docs.snowflake.com/en/user-guide/classify-intro
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: Horizon Catalog data classification and sensitive-data detection (Autopilot, AI mode, auto-tagging)

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor spec of the feature |
| 2 | Evidence Quality | 5/10 | No accuracy figures |
| 3 | Currency | 10/10 | Includes Dec 7 AI mode GA |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 6/10 | Says "can improve" only |
| 6 | Logic & Coherence | 8/10 | Concepts then setup |
| 7 | Corroboration | 7/10 | Release notes agree |
| 8 | Intellectual Honesty | 7/10 | Lists type limits, cost |
| 9 | Specificity | 8/10 | Limits and billing named |
| 10 | Relevance | 9/10 | Native PII detection |

Justification notes:

1. Authority: Vendor documentation defining the classification feature.
2. Evidence Quality: No precision, recall or false-positive data is published for either standard or AI mode classification.
3. Currency: The page describes Autopilot as the default and AI mode as a profile option, matching the Oct 26 and Dec 7, 2026 release notes.
4. Intent: Customer reference; the feature bills serverless credits and, in AI mode, tokens.
5. Bias & Objectivity: Benefits are stated without comparative or negative evidence.
6. Logic & Coherence: Categories, profiles, modes and cost are explained in a consistent order.
7. Corroboration: The Jul 2, Aug 17, Oct 26 and Dec 7, 2026 release notes describe the same capabilities.
8. Intellectual Honesty: It discloses unsupported data types, the column ceiling and added token charges.
9. Specificity: Names unsupported types and the 10,000-column limit; an August 2026 preview note also excluded VARIANT, OBJECT and ARRAY and tables over 300 columns from AI enrichment.
10. Relevance: An auditor's "is sensitive data identified and tagged" check is now a managed platform service on Enterprise Edition.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Sensitive data classification requires Enterprise Edition or higher; classification profiles control which databases are classified and each sensitive column receives a semantic category and a privacy category.
- Autopilot is the default configuration: Snowflake manages classification timing, reclassification and minimum object age (release note: public preview Oct 26, 2026).
- AI mode is an optional profile setting that uses LLMs to find semantic categories beyond standard classification; Snowflake picks the model and the customer cannot choose it (public preview Aug 17, 2026; GA Dec 7, 2026 with models in AWS and Azure regions).
- Cost is serverless compute, plus LLM token charges when AI mode is on; system and user-defined tags are applied to classified columns so tag-based masking can protect newly added data automatically.
- Limits: BINARY, GEOGRAPHY, UUID and VECTOR are unsupported; tables with more than 10,000 columns cannot be auto-classified; monitoring status surfaces in the Trust Center Data Security tab. Metadata-based recommendations (public preview Jul 2, 2026) flag databases that likely hold sensitive data.

## Verified Quote(s)

**Location reference:** Edition callout at the top of the page; "Core concepts" subsections "Autopilot" and "AI mode"; "Cost considerations".

> Sensitive data classification requires Enterprise Edition or higher.

> Autopilot is the default configuration for sensitive data classification.

> When you enable AI mode on a classification profile, you also incur token charges for LLM usage in addition to these compute charges.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary definition of the native capability that replaces an external "find untagged PII" check, with its edition gate and cost model.

**Redundancy check:** Not redundant. The release index card only dates the classification releases; this card describes how they work and where they stop.

Perspective category: Institutional
