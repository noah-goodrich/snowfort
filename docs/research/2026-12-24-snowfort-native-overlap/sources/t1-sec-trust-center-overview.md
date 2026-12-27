# Source: Snowflake docs, Trust Center overview

**Full citation:** Snowflake Inc. "Trust Center overview." Snowflake Documentation, User Guide. Undated living page, read in its Dec 2026 state.
**URL:** https://docs.snowflake.com/en/user-guide/trust-center/overview
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: Trust Center scanner packages, CIS benchmark coverage, violation and detection findings

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor spec of the feature |
| 2 | Evidence Quality | 6/10 | Spec, no efficacy data |
| 3 | Currency | 10/10 | Reflects Dec 2026 scanners |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 7/10 | States own limits |
| 6 | Logic & Coherence | 8/10 | Clear structure |
| 7 | Corroboration | 8/10 | Release notes agree |
| 8 | Intellectual Honesty | 8/10 | Admits partial CIS checks |
| 9 | Specificity | 9/10 | Names every scanner |
| 10 | Relevance | 10/10 | Direct overlap target |

Justification notes:

1. Authority: The defining documentation for the feature, written by the vendor that builds it.
2. Evidence Quality: It specifies what scanners check; it offers no measurement of detection accuracy or false-positive rate.
3. Currency: The page lists the Data Movement Policy Events scanner, which went GA on Dec 3, 2026.
4. Intent: Customer reference material with an indirect interest in adoption of a serverless-billed feature.
5. Bias & Objectivity: It includes a limitations section and a note that some CIS checks only test for the presence of a control.
6. Logic & Coherence: Packages, scanners, finding types and limits are laid out consistently.
7. Corroboration: The Aug 3, Oct 26 and Dec 3 release notes describe the same packages and scanners.
8. Intellectual Honesty: It says outright that no violation does not mean the control is effective.
9. Specificity: Ten Threat Intelligence, four AI Security and three Data Security scanners are named individually.
10. Relevance: This is the native feature that most directly duplicates an external WAF security audit.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Five scanner packages exist: Security Essentials (always on, cannot be deactivated; checks MFA for password-using human users, an account-level network policy, and event-table setup for native-app event sharing), CIS Benchmarks, Threat Intelligence, AI Security and Data Security. All but Security Essentials are off by default.
- Threat Intelligence names ten scanners, including password-only sign-in for human and legacy service users, high authentication-failure volume, authentication policy changes, dormant user sign-ins, users with administrator privileges, sensitive parameter protection and unusual applications in sessions.
- AI Security names four scanners: Cortex Search Service Privileged Roles; Cortex Code CLI PAT Usage Without Role Restriction and Network Policy; Sensitive Data Accessed by Agent; Cortex AI Guardrails (Advanced Prompt Injection Guardrail) not enabled. Data Security names three: Data Movement Policy Events and anomalous unloads to external and internal stages.
- Findings split into violations (persistent configuration gaps, with remediation suggestions and a lifecycle) and detections (one-time events, investigatory only). An Organization tab in the organization account shows violation counts across accounts but not detections, and cannot resolve or reopen violations.
- Stated limits: reader accounts unsupported; CIS section 2 scanners only check that a related scanner is enabled and has produced findings in 90 days; CIS 3.1, 4.3, 4.10 and 4.11 test only for presence of a control. The page does not say which CIS benchmark version the package evaluates.

## Verified Quote(s)

**Location reference:** Sections "Scanner packages", "Account-level findings" (Violations and Detections), the Note inside "CIS Benchmarks scanner package", and "Limitations".

> Scanner packages are deactivated by default, except for the Security Essentials scanner package.

> A violation persists over time and represents a configuration that doesn’t conform with a scanner’s requirements.

> A detection occurs one time and represents a unique event.

> the absence of a violation does not guarantee that the security measure is implemented in an effective manner.

> Snowflake reader accounts aren’t supported.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Highest-authority description of the native feature that overlaps an external security audit, and it documents its own coverage limits, which is where unique external value would sit.

**Redundancy check:** Not redundant. The remediation card covers what happens after a finding; this card covers what is detected.

Perspective category: Institutional
