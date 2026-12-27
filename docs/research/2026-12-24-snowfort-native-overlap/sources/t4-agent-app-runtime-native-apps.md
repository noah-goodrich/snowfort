# Source: Snowflake App Runtime in Native Apps, preview release note (2026-12-04)

**Full citation:** Snowflake Inc. "Dec 4, 2026: Snowflake App Runtime in Snowflake Native Apps (Preview)." Snowflake Documentation release notes, docs.snowflake.com. 2026-12-04.
**URL:** https://docs.snowflake.com/en/release-notes/2026/other/2026-12-04-snowflake-app-runtime-in-native-apps-preview
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor release note; primary for date and release status)
**Research topic area:** T4 Snowflake agentic platform: Snowflake App Runtime and Native Apps as distribution

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Official vendor release note. |
| 2 | Evidence Quality | 7/10 | Primary for date and status. |
| 3 | Currency | 10/10 | Dated 2026-12-04. |
| 4 | Intent | 7/10 | Announcement, factual tone. |
| 5 | Bias & Objectivity | 6/10 | No limits in the note itself. |
| 6 | Logic & Coherence | 8/10 | Short and unambiguous. |
| 7 | Corroboration | 8/10 | How-to page and GA note agree. |
| 8 | Intellectual Honesty | 7/10 | Labels it preview plainly. |
| 9 | Specificity | 7/10 | Brief; defers to how-to page. |
| 10 | Relevance | 7/10 | UI layer for option (d). |

**Score notes:**

- Authority: Snowflake's record of what shipped.
- Evidence Quality: Authoritative for date and status only.
- Currency: Twenty days old at access.
- Intent: Announcement in specification style.
- Bias & Objectivity: The note lists no limitations; those sit on the how-to page.
- Logic & Coherence: One capability, one status, one availability condition.
- Corroboration: The how-to page "Add Snowflake App Runtime to a Snowflake Native App (Preview)" and the 2026-09-01 App Runtime GA note are consistent with it.
- Intellectual Honesty: Preview status is in the title and the first sentence.
- Specificity: Gives the packaging idea and the region condition, not the mechanics.
- Relevance: Bears on whether a Native App could carry a full web UI for an audit product.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Snowflake App Runtime in Snowflake Native Apps entered public preview on 2026-12-04: a provider can package a serverless App Runtime app with a Native App and use it as the app's default UI. No edition requirement is stated.
- Distribution to consumers in other regions works only where both the Native App Framework and App Runtime on serverless compute are available.
- Baseline from the separate 2026-09-01 release note: Snowflake App Runtime itself became generally available on that date for Node.js web apps (Next.js focus), with Python support described as planned; it is not available in government regions or on trial accounts.
- From the how-to page (not quoted here): Application Services created from a manifest-declared package require serverless compute, PrivateLink is not supported for serverless App Runtime apps, and only one of `default_web_endpoint` and `default_streamlit` can be set.
- The release note does not discuss cost.

## Verified Quote(s)

**Location reference:** Release note body, first sentence (first quote); second sentence (second quote, split across two fragments by the fetch tool and joined here only where contiguous).

> Snowflake App Runtime in Snowflake Native Apps is now available in public preview.

> As a provider, you can package a serverless Snowflake App Runtime app with your Native App

> and use it as the Native App’s default UI.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Dated in-window evidence that the Native App route gained a first-party web UI runtime, still in preview. It affects the capability side of packaging option (d) only; it says nothing about agents.

**Redundancy check:** Not redundant. The Native Apps agents card covers agents, MCP and rights; this card covers the UI runtime and its preview status.

**Perspective category:** Institutional
