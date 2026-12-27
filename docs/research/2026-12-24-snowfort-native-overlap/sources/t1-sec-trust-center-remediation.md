# Source: Snowflake docs, Using the Trust Center (remediation, posture, secure by default)

**Full citation:** Snowflake Inc. "Using the Trust Center." Snowflake Documentation, User Guide. Undated living page, read in its Dec 2026 state.
**URL:** https://docs.snowflake.com/en/user-guide/trust-center/using-the-trust-center
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: how Trust Center findings are surfaced, remediated (one-click and Cortex Code), reported and costed

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor operating guide |
| 2 | Evidence Quality | 6/10 | Spec, no outcome data |
| 3 | Currency | 10/10 | Covers Aug-Nov 2026 adds |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 7/10 | Lists considerations |
| 6 | Logic & Coherence | 8/10 | Procedural and clear |
| 7 | Corroboration | 8/10 | Release notes agree |
| 8 | Intellectual Honesty | 8/10 | States narrow coverage |
| 9 | Specificity | 9/10 | Scanner ids, roles, procs |
| 10 | Relevance | 10/10 | Agentic remediation |

Justification notes:

1. Authority: The vendor's own procedure documentation for the feature.
2. Evidence Quality: It defines behaviour precisely but gives no data on how often generated remediation SQL is correct.
3. Currency: It documents one-click remediation (GA Aug 14, 2026), secure by default (Sep 8) and account posture reporting (preview Sep 23).
4. Intent: Customer reference; adoption drives serverless and Cortex consumption, an indirect commercial interest.
5. Bias & Objectivity: Each capability comes with a considerations block describing what it does not do.
6. Logic & Coherence: Steps, privileges and failure behaviour are consistent across sections.
7. Corroboration: The Aug 14, Sep 8, Sep 23 and Nov 11 release notes match it.
8. Intellectual Honesty: It limits one-click remediation to ten named CIS scanners and says detections cannot be lifecycle-managed.
9. Specificity: Names the ten supported scanner ids, the required roles and the stored procedures for secure-by-default.
10. Relevance: Shows Snowflake already pairs findings with an agent (Cortex Code) for remediation, which bears on the agentic-tool question.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- One-click remediation (GA Aug 14, 2026) covers only ten CIS Benchmarks scanners: CIS1_5, CIS1_8, CIS1_9, CIS1_12, CIS4_1, CIS4_2, CIS4_4, CIS4_5, CIS4_6, CIS4_8. It generates SQL, shows the plan and runs it under the user's current role after approval; a failed statement halts the plan and earlier statements stay applied.
- Remediation with CoCo (Cortex Code in Snowsight) handles findings without one-click support: it explains the finding in account context, generates SQL for review and can run it with approval. It needs SNOWFLAKE.TRUST_CENTER_ADMIN and SNOWFLAKE.CORTEX_USER, and it cannot act on steps outside Snowflake.
- Detections have no lifecycle (no mute or reopen) and no direct remediation; violations can be muted, resolved or reopened, and a remediated finding can still show open for up to three hours after a re-run.
- Account posture (preview, Sep 23, 2026) adds widgets and a PDF posture report (default 28 days) covering scanner enablement, configuration changes and violation and detection activity; the report omits some configuration changes such as schedule and notification edits.
- Secure by default applies only to Business Critical or VPS accounts with a capacity contract and auto-enables the AI Security package when AI usage is detected; Trust Center cost is serverless and queryable with service_type = 'TRUST_CENTER'.

## Verified Quote(s)

**Location reference:** Sections "Remediate violation findings with one-click remediation", "Considerations for one-click remediation", "Secure by default", and "View Trust Center detection findings".

> The Trust Center doesn’t change anything in your account on its own.

> If a statement fails, the Trust Center stops that step and doesn’t run the remaining steps in the plan.

> Snowflake automatically enables the AI Security scanner package only if it has never been explicitly disabled.

> Currently, you can’t manage the lifecycle — that is, mute or reopen — a detection finding.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** The only primary source that states exactly how far native remediation reaches (ten CIS scanners one-click, the rest via Cortex Code with approval) and what remains manual.

**Redundancy check:** Not redundant with the overview card, which covers detection scope only. The Snowflake engineering blog on the same topic returned HTTP 403 and could not be read, so this page stands in for it.

Perspective category: Institutional
