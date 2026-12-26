# Source: Share skills and plugins in CoCo (Snowflake docs)

**Full citation:** Snowflake Inc. "Share skills and plugins." Snowflake Documentation (Snowflake CoCo > CoCo CLI), docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-skill-plugin-sharing
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: skill and plugin distribution, catalog, scanning and governance

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own product docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Reflects Oct 2026 GA scope. |
| 4 | Intent | 7/10 | Reference docs for admins. |
| 5 | Bias & Objectivity | 7/10 | Has a limitations section. |
| 6 | Logic & Coherence | 8/10 | Access vs discovery is clear. |
| 7 | Corroboration | 8/10 | GA release note agrees. |
| 8 | Intellectual Honesty | 8/10 | Warns of grant side effects. |
| 9 | Specificity | 9/10 | URIs, limits, privileges named. |
| 10 | Relevance | 10/10 | Decides skill distribution reach. |

**Score notes:**

- Authority: Snowflake defines the Cortex Extension object and the catalog.
- Evidence Quality: Specification only; the scanner's detection quality is not evidenced.
- Currency: Includes bulk import and delegated governance, which arrived with the October 2026 GA.
- Intent: Documentation for users sharing skills and admins governing them.
- Bias & Objectivity: An explicit Limitations section states what the feature cannot do.
- Logic & Coherence: Access and discoverability are treated as separate settings throughout.
- Corroboration: The 2026-10-22 GA release note lists the same scanning limits and governance model.
- Intellectual Honesty: It warns that some governance grants reach beyond skills and that one tag setting cannot be reverted.
- Specificity: Gives the `snow://skill_catalog/` URI form, the 100-file / 2 MiB / 10 MiB scan limits and the named privileges.
- Relevance: Determines whether a vendor can ship a skill to many customers through Snowflake.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Shared skills and plugins are stored as Cortex Extension objects (files plus metadata), created by default in the owner's personal database, and addressed by `snow://skill_catalog/DB.SCHEMA.NAME` links. Release status: public preview 2026-07-24, general availability 2026-10-22 (release notes, not this page).
- Sharing is same-account only: cross-account sharing is not supported, agents that reference a Cortex Extension cannot currently be shared to another account, and the page mentions no Marketplace or listing route.
- Every share is security-scanned in the background; an item that fails or is pending cannot be installed by others. Limits are 100 files, 2 MiB per file, 10 MiB total; publishing is consent to cross-region transfer for scanning.
- Governance (certify, categorize, change access, override scans) is delegable from ACCOUNTADMIN through per-action privileges; install and usage counts are shown over 28 days.
- In-session skill recommendations cannot be turned off by users or at the account level. Snowflake CoWork users cannot browse the catalog; an administrator must attach an extension to a Cortex Agent.

## Verified Quote(s)

**Location reference:** Overview paragraph (first quote); "Limitations" section (second quote); "Security scanning > What happens when you share" (third quote); "Discover skills and plugins > Skill recommendations in your sessions" (fourth quote).

> Skill and plugin sharing lets you share, discover, and govern skills and plugins across your Snowflake account.

> Sharing only works within the same Snowflake account.

> Sharing doesn’t wait for the scan to finish.

> Recommendations can’t be turned off, either by users or at the account level.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Establishes that Snowflake's native skill catalog is an intra-account sharing and governance mechanism, not a cross-customer registry. That fact shapes the distribution analysis for a third-party skill. The GA date comes from the release note at docs.snowflake.com/en/release-notes/2026/other/2026-10-22-skill-plugin-sharing-ga, whose body states "Skill and plugin sharing in CoCo is now generally available and is no longer in Preview."; a search result also showed an entry of the same title dated 2026-10-08 that returned HTTP 404 when fetched.

**Redundancy check:** Not redundant. The plugins card covers package format and Git install; this card covers the in-account catalog, scanning and its limits.

**Perspective category:** Institutional
