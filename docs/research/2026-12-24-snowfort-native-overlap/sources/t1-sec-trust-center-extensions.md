# Source: Snowflake docs, Using Trust Center extensions

**Full citation:** Snowflake Inc. "Using Trust Center extensions." Snowflake Documentation, User Guide. Undated living page, read in its Dec 2026 state. Feature GA Mar 20, 2026 per the release-note title (baseline, before the window).
**URL:** https://docs.snowflake.com/en/user-guide/trust-center/trust-center-extensions
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: how third-party or customer-built scanners plug into the Trust Center (labelled baseline context)

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor spec of the feature |
| 2 | Evidence Quality | 6/10 | Spec, no adoption data |
| 3 | Currency | 9/10 | Current page; GA Mar 2026 |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 7/10 | Limits are listed |
| 6 | Logic & Coherence | 8/10 | Build, install, manage |
| 7 | Corroboration | 6/10 | Release-note title only |
| 8 | Intellectual Honesty | 7/10 | States hard constraints |
| 9 | Specificity | 9/10 | Manifest and proc contract |
| 10 | Relevance | 8/10 | Integration path |

Justification notes:

1. Authority: Vendor documentation defining the extension contract.
2. Evidence Quality: Defines the interface; no evidence on how many extensions exist or how they perform.
3. Currency: A living page read in December 2026; the feature itself predates the window.
4. Intent: Customer and partner reference that encourages building on the platform.
5. Bias & Objectivity: Constraints on scanner type, callback and entity count are disclosed.
6. Logic & Coherence: Development, testing, installation and management follow in order.
7. Corroboration: Only the Mar 20, 2026 release-note title (seen in search results) corroborates GA status; the page itself does not state GA or preview.
8. Intellectual Honesty: It states the single supported scanner type and the cap on reported entities.
9. Specificity: Names the manifest file, the stored-procedure return fields, required roles and the findings view.
10. Relevance: Shows a sanctioned route for an external rule set to surface inside the native findings experience.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Trust Center extensions are Snowflake Native Apps that add one or more scanner packages to the Trust Center; security partners and customers can build them, share them privately or within an organization, or publish them on the Snowflake Marketplace.
- Each scanner is a stored procedure in a versioned schema, declared in a tc_extension_manifest.yml file, returning risk id, risk name, at-risk count, severity and at-risk entities; results appear in SNOWFLAKE.TRUST_CENTER.FINDINGS, filterable by extension_id.
- Hard constraints: the only supported scanner type is VULNERABILITY, the only supported callback is scan version 1.0, and a scanner can report at most 1,000 at-risk entities.
- Newly installed scanner packages are disabled by default; private extensions must be registered manually and trigger no notification.
- Managing extensions needs the SNOWFLAKE.TRUST_CENTER_ADMIN application role plus CREATE APPLICATION PACKAGE and CREATE APPLICATION privileges. Status on the page is not stated; the GA date of Mar 20, 2026 comes from the release-note title and is baseline context.

## Verified Quote(s)

**Location reference:** Introductory section under the page title; "Develop a Trust Center extension > Create scanners"; "Install Trust Center extensions > Manage the new scanner packages".

> You can create Trust Center extensions to tailor security, privacy, governance, and compliance solutions

> Verify that the stored procedure returns exactly one row for each severity and risk ID combination.

> By default, newly installed scanner packages are disabled.

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Baseline, not a window release, but it is the documented mechanism by which an external audit rule set can coexist with the native feature, and its constraints (one scanner type, 1,000 entities) bound what that integration could carry.

**Redundancy check:** Not redundant. The overview card only links to this topic and carries none of the interface detail.

Perspective category: Institutional
