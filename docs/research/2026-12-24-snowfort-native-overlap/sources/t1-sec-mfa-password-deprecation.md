# Source: Snowflake docs, Planning for the deprecation of single-factor password sign-ins

**Full citation:** Snowflake Inc. "Planning for the deprecation of single-factor password sign-ins." Snowflake Documentation, User Guide. Undated living page, read in its Dec 2026 state.
**URL:** https://docs.snowflake.com/en/user-guide/security-mfa-rollout
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: MFA and single-factor-password deprecation timeline; LEGACY_SERVICE retirement

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor enforcement plan |
| 2 | Evidence Quality | 6/10 | Policy, not outcome data |
| 3 | Currency | 8/10 | Not updated post-October |
| 4 | Intent | 8/10 | Customer migration notice |
| 5 | Bias & Objectivity | 7/10 | Notes dates may change |
| 6 | Logic & Coherence | 8/10 | Three clear phases |
| 7 | Corroboration | 7/10 | Vendor FAQs repeat dates |
| 8 | Intellectual Honesty | 7/10 | Flags estimates |
| 9 | Specificity | 8/10 | Month ranges per phase |
| 10 | Relevance | 9/10 | Changes audit baseline |

Justification notes:

1. Authority: Snowflake sets and enforces this timeline, so its own page is the controlling source.
2. Evidence Quality: A statement of planned enforcement; it does not report how many accounts were actually enforced.
3. Currency: The page still describes Phase 3 as beginning August 2026 with no after-the-fact confirmation, which is a small staleness risk on Dec 24, 2026.
4. Intent: Written to help customers avoid lockout; little commercial motive.
5. Bias & Objectivity: It states exemptions and that dates are subject to change.
6. Logic & Coherence: Phases build on each other without contradiction.
7. Corroboration: Third-party integration FAQs (for example Amplitude) repeat the May to July and August to October windows.
8. Intellectual Honesty: It labels Phase 1 dates as estimates tied to a behaviour change bundle and says extensions exist.
9. Specificity: Month ranges and per-user-type effects are given, but exact per-account dates are only in the Strong Authentication Hub.
10. Relevance: Once enforced, several classic audit checks (password-only users, LEGACY_SERVICE) become platform-enforced.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Phase 1 (estimated September 2025 to January 2026) made MFA mandatory for human users signing in to Snowsight with a password; it affected Snowsight only. This is baseline context before the run's window.
- Phase 2 (May to July 2026, rolling per account) requires MFA for password sign-ins by newly created human users on any surface and stops LEGACY_SERVICE being used for new or altered user objects.
- Phase 3 (rolling from August 2026, documented window August to October 2026) blocks password-only sign-in for all human users, blocks password authentication for all non-human users, and migrates existing LEGACY_SERVICE users to TYPE=SERVICE.
- Reader accounts, trial accounts and Snowflake Postgres are exempt; enforcement dates vary by account, are shown in the Strong Authentication Hub, and may be extended for complex workloads.
- The page does not confirm that Phase 3 completed; an account can therefore still hold password-only users on Dec 24, 2026 if it received an extension or is exempt.

## Verified Quote(s)

**Location reference:** Introductory section under the page title; "Phase 2: Strong authentication for new users"; "Phase 3: Strong authentication for all users" and its footnote on enforcement dates.

> The phases described in this topic don’t apply to reader accounts, trial accounts, or Snowflake Postgres.

> Phase 2 will be enforced in accounts on a rolling basis during a three-month period.

> Phase 3 will be enforced in accounts on a rolling basis beginning August 2026.

> Enforcement dates vary by account, and may be extended where additional time is required to migrate complex workloads.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Controlling source for the authentication baseline; it shows which audit checks the platform now enforces and where exemptions and extensions leave residual exposure.

**Redundancy check:** Not redundant. No other carded source covers the password deprecation timeline; the Trust Center overview only lists the scanners that flag password-only users.

Perspective category: Institutional
