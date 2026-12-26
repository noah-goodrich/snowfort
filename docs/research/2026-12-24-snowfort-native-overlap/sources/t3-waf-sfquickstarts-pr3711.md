# Source: sfquickstarts PR #3711: WAF pillar guides archived

**Full citation:** sfc-gh-amadan (with snowflake-coco). "Retire duplicate guides superseded by journey topics (DG-242)." Pull request #3711, GitHub repository Snowflake-Labs/sfquickstarts. Opened 2026-11-12; merged 2026-11-13.
**URL:** https://github.com/Snowflake-Labs/sfquickstarts/pull/3711
**Date accessed:** 2026-12-24
**Evidence level:** 4 (primary record: change to the vendor's published guidance source)
**Research topic area:** T3 Snowflake Well-Architected Framework: where the pillar guidance lives and what changed since 2026-06-11

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Snowflake staff PR, merged. |
| 2 | Evidence Quality | 7/10 | Diff plus stated match rates. |
| 3 | Currency | 10/10 | Merged 2026-11-13. |
| 4 | Intent | 8/10 | Maintenance, no persuasion. |
| 5 | Bias & Objectivity | 8/10 | Factual change record. |
| 6 | Logic & Coherence | 8/10 | Rationale is explicit. |
| 7 | Corroboration | 7/10 | Guide files show Archived. |
| 8 | Intellectual Honesty | 8/10 | Reports partial matches. |
| 9 | Specificity | 9/10 | Paths, redirects, percentages. |
| 10 | Relevance | 8/10 | Dates a guidance change. |

**Score notes:**

- Authority: Authored by a Snowflake staff account and merged into the repository that publishes the developer guides.
- Evidence Quality: The file diff is verifiable, and the description gives content-match percentages per guide.
- Currency: Merged six weeks before access.
- Intent: Housekeeping to stop publishing duplicate pages.
- Bias & Objectivity: No promotional content.
- Logic & Coherence: States the problem, the choice and the redirects.
- Corroboration: Each of the five pillar guide files in the repository showed `status: Archived` at access.
- Intellectual Honesty: It reports 87% and 79% matches for two guides instead of claiming all are identical.
- Specificity: Names every file and redirect target.
- Relevance: Shows the canonical WAF guidance moved during the window.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- On 2026-11-13 the five standalone WAF pillar guides (`well-architected-framework-security-and-governance`, `-operational-excellence`, `-reliability`, `-performance`, `-cost-optimization-and-finops`) were set from Published to Archived in the guide source repository.
- They are superseded by "journey topics": pillar pages in a Well-Architected Framework journey sidebar at short URLs under `/en/developers/guides/` (`security-and-governance/`, `operational-excellence/`, `reliability/`, `performance/`, `cost-optimization/`), with site-level 301 redirects planned from the old URLs.
- The PR reports the retired and surviving pages as 100% matching for performance, reliability and security and governance, 87% for operational excellence and 79% for cost optimization, and says no content is lost. The differing portions were not seen.
- The archived guide files were created on 2025-10-28 and last had body edits in November 2025; the only 2026 edits before archiving added a link to the WAF assessment skill on 2026-06-17. Their bodies do not mention lenses, CoCo skills or Blueprint Manager, so the pillar text itself was not rewritten for the 2026 update in that repository.
- The source files for the journey topics and the two lens guides were not found in this repository, so their full text could not be read.

## Verified Quote(s)

**Location reference:** Pull request title at the top of the page; the files-changed view shows a one-line change in each of the five WAF guide files.

> Retire duplicate guides superseded by journey topics (DG-242)

> status: Archived

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** The clearest dated evidence that Snowflake's WAF guidance was restructured inside the window, and the only route found to the pillar guide text, since the snowflake.com guide pages refused the fetch tool. The pillar content findings draw on the archived guide files and their commit log in the same repository.

**Redundancy check:** Not redundant. No other card covers the guidance documents or their relocation.

**Perspective category:** Institutional
