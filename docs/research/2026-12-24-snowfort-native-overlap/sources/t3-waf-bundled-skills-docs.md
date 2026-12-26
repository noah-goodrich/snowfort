# Source: Snowflake docs: CoCo CLI bundled skills

**Full citation:** Snowflake Inc. "CoCo CLI bundled skills." Snowflake Documentation, User Guide, Cortex Code. No page date shown; read as current on the access date.
**URL:** https://docs.snowflake.com/en/user-guide/cortex-code/bundled-skills
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor product documentation)
**Research topic area:** T3 Snowflake Well-Architected Framework: other native best-practice checkers shipped with CoCo

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Official product documentation. |
| 2 | Evidence Quality | 6/10 | Feature list, no results. |
| 3 | Currency | 10/10 | Live docs at access. |
| 4 | Intent | 7/10 | Reference documentation. |
| 5 | Bias & Objectivity | 6/10 | Lists features, not limits. |
| 6 | Logic & Coherence | 8/10 | Grouped by domain. |
| 7 | Corroboration | 7/10 | Skill doc pages agree. |
| 8 | Intellectual Honesty | 6/10 | Preview labels only. |
| 9 | Specificity | 7/10 | One line per skill. |
| 10 | Relevance | 8/10 | Maps native checker surface. |

**Score notes:**

- Authority: Snowflake's own documentation of what ships in the CLI.
- Evidence Quality: A catalog; it says what each skill is for, not how well it works.
- Currency: Fetched live on the access date.
- Intent: Reference material.
- Bias & Objectivity: Limits are not listed here; they sit on individual skill pages.
- Logic & Coherence: Skills are grouped under clear headings.
- Corroboration: The workload performance skill's own docs page confirms it is built in and reads ACCOUNT_USAGE.
- Intellectual Honesty: Preview skills are labelled; nothing else is qualified.
- Specificity: One short description per skill.
- Relevance: Shows which audit-like functions are bundled and that the WAF assessment is not among them.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- No Well-Architected Framework skill is listed among the bundled skills. The WAF assessment is a separately installed skill from the Snowflake-Labs repository.
- Bundled skills that overlap an audit tool's ground by pillar: security (`trust-center`, `network-security`, `manage-authentication-policy`, `key-and-secret-management`, `access-troubleshooter`, `data-governance`), cost (`cost-intelligence`, `storage-lifecycle-policy`), performance (`workload-performance-analysis`, `warehouse`, `search-optimization`), operations (`alert`, `notification`, `event-table`, `dcm`, `ci-cd`, `data-quality`, `lineage`), organization (`organization-management`, which reviews org-wide security posture).
- These are task and analysis skills invoked on demand; the page does not describe any of them as producing a scored, cross-pillar assessment. `ai-readiness-score` is the one bundled skill described as producing a scored HTML report, and it scores data readiness for AI, not WAF posture.
- Preview labels on this page: `intent-driven-governance` (preview), `business-ontology` (private preview), `metadata-connections` (preview), `bi-migration` and `tableau-to-streamlit-in-snowflake` (preview). All other skills carry no label, and the page does not use the term GA.
- The related workload performance docs page says that skill is built in, needs read access to ACCOUNT_USAGE (often through the `SNOWFLAKE.USAGE_VIEWER` database role), analyzes past runs only, and is subject to ACCOUNT_USAGE latency.

## Verified Quote(s)

**Location reference:** Skill tables under the headings "Data governance and security" (rows `trust-center` and `organization-management` security line) and "Platform and cost management" (row `cost-intelligence`). Each quote is the leading portion of the skill's description cell.

> Use Snowflake Trust Center: review security findings, manage scanners, check CIS benchmarks

> Analyze Snowflake costs end-to-end: credits, budgets, warehouse costs, serverless services

> Review the org-wide security posture: MFA adoption, login failures, and auth settings

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Maps the supported, in-product checker surface that sits beside the community WAF skill. The last finding comes from a sibling docs page on the same host (`/en/user-guide/analyze-workload-performance-coco`), which was read but not carded separately.

**Redundancy check:** Not redundant within this track. Other tracks may hold deeper cards on individual skills; this card's distinct point is that the WAF assessment is absent from the bundled set.

**Perspective category:** Institutional
