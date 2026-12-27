# Source: GitHub issue #80: SEC-2 MFA check false positive

**Full citation:** sfc-gh-eheilman. "WAF SEC-2 (MFA Enforcement): Check should recognize account-level authentication policies with MFA_ENROLLMENT = REQUIRED." Issue #80, GitHub repository Snowflake-Labs/coco-skills. Opened 2026-08-04; one reply 2026-11-02; open at access.
**URL:** https://github.com/Snowflake-Labs/coco-skills/issues/80
**Date accessed:** 2026-12-24
**Evidence level:** 8 (first-person field report of a defect, specific and checkable)
**Research topic area:** T3 Snowflake Well-Architected Framework: reported failures and limits of the CoCo assessment skill

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 7/10 | sfc-gh handle; maintainer agreed. |
| 2 | Evidence Quality | 5/10 | One report, checkable in YAML. |
| 3 | Currency | 10/10 | Opened Aug 2026, still open. |
| 4 | Intent | 8/10 | Bug report to improve the tool. |
| 5 | Bias & Objectivity | 6/10 | Narrow, factual, one-sided. |
| 6 | Logic & Coherence | 7/10 | Cause and fix follow. |
| 7 | Corroboration | 7/10 | YAML SEC-2c shows the same. |
| 8 | Intellectual Honesty | 6/10 | Scope limited to one control. |
| 9 | Specificity | 9/10 | Names parameter and policy. |
| 10 | Relevance | 9/10 | Direct limit of the checker. |

**Score notes:**

- Authority: The `sfc-gh-` prefix is the convention for Snowflake staff accounts, and a contributor confirmed the gap; identity was not otherwise verified.
- Evidence Quality: A single report, but its claim can be checked against the published SQL.
- Currency: Opened inside the research window and unresolved at access.
- Intent: Filed to get the check corrected.
- Bias & Objectivity: Scored harder under the bias guard; it reports only the defect and not how often it bites.
- Logic & Coherence: Scored harder under the bias guard; the argument is sound but assumes policy-based MFA is the recommended path without citing it in the quoted text.
- Corroboration: The security YAML's SEC-2c check reads the `ENABLE_MFA_BY_DEFAULT` parameter, as the issue says.
- Intellectual Honesty: Scored harder under the bias guard; it does not claim more than one control is affected.
- Specificity: Exact parameter, exact policy setting, exact expected grade.
- Relevance: A concrete accuracy defect in Snowflake's own checker.

**Score band:** keep

## Bias Guard Check

- [x] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [ ] Neutral / no strong reaction

## Key Findings

- SEC-2 grades an account as needing improvement when the `ENABLE_MFA_BY_DEFAULT` parameter is not TRUE, and does not look for an account-level authentication policy that requires MFA enrollment, so accounts enforcing MFA by policy get a false positive.
- The issue was opened on 2026-08-04 and was still open on 2026-12-24, with no linked branch or pull request; that is over four months without a fix.
- The only reply, on 2026-11-02, agreed the gap is real and asked the reporter to submit a pull request, which indicates fixes depend on contribution, not on a staffed maintenance queue.
- It is the only issue matching "WAF" in the repository's issue list at access, so there is little public defect reporting on the skill either way.

## Verified Quote(s)

**Location reference:** Issue title, and the problem description paragraph in the opening post.

> WAF SEC-2 (MFA Enforcement): Check should recognize account-level authentication policies with MFA_ENROLLMENT = REQUIRED

> does not check whether an authentication policy with `MFA_ENROLLMENT = REQUIRED` is attached at the account level

> should also check for an account-level authentication policy with `MFA_ENROLLMENT = REQUIRED`

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** The one concrete, dated failure report found for the assessment skill. It is a single control and the reporter appears to be Snowflake staff, so it is a field report from inside the vendor, not independent user testimony; the secondary category is Contrarian. It narrowly clears the keep bar.

**Redundancy check:** Not redundant. No other source documents a wrong result or the time-to-fix.

**Perspective category:** Boots-on-the-ground
