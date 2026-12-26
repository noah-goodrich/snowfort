# Source: Snowflake docs, Cortex AI Guardrails

**Full citation:** Snowflake Inc. "Cortex AI Guardrails." Snowflake Documentation, User Guide (Snowflake Cortex). Undated living page, read in its Dec 2026 state.
**URL:** https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-ai-guardrails
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation)
**Research topic area:** T1 Security and Governance: governance for AI, prompt-injection guardrails, their configuration and audit view

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor spec of the feature |
| 2 | Evidence Quality | 5/10 | No detection-rate data |
| 3 | Currency | 10/10 | Includes Nov 18 LOG mode |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 6/10 | Efficacy asserted only |
| 6 | Logic & Coherence | 8/10 | Config and modes clear |
| 7 | Corroboration | 6/10 | No independent test found |
| 8 | Intellectual Honesty | 7/10 | Admits false positives |
| 9 | Specificity | 8/10 | Parameter, view, regions |
| 10 | Relevance | 9/10 | AI governance check |

Justification notes:

1. Authority: Vendor documentation for the guardrail feature and its account parameter.
2. Evidence Quality: No published detection or bypass rates; protection claims are unquantified.
3. Currency: Documents the LOG mode added on Nov 18, 2026 and the regions added Sep 4, 2026.
4. Intent: Customer reference for a token-billed Enterprise Edition feature.
5. Bias & Objectivity: Describes protection in the vendor's terms with one considerations note.
6. Logic & Coherence: Enablement, modes and monitoring are consistent with one another.
7. Corroboration: Release notes agree on mechanics, but my search found no independent red-team or evaluation of the guardrails.
8. Intellectual Honesty: It concedes that legitimate prompts can be flagged and that LOG mode costs the same as BLOCK.
9. Specificity: Names the AI_SETTINGS parameter, the advanced_prompt_injection key, cross-region prerequisites and the usage-history view.
10. Relevance: Whether guardrails are enabled is itself a Trust Center AI Security scanner check, and an obvious external audit rule.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Cortex AI Guardrails give run-time protection against prompt injection and jailbreak attacks for CoCo (Cortex Code), Snowflake CoWork and Cortex Agents; the feature requires Enterprise Edition or higher (baseline: GA Apr 20, 2026; agents and CoWork coverage GA May 14, 2026).
- They are configured by ACCOUNTADMIN through the account-level AI_SETTINGS parameter (ALTER ACCOUNT SET AI_SETTINGS) and are not on until configured; the page does not state a default-on behaviour.
- Mode BLOCK is the default when mode is omitted; mode LOG (added Nov 18, 2026) records detections without changing responses and is billed the same as BLOCK.
- Detections and token and credit use are recorded in ACCOUNT_USAGE.CORTEX_AI_GUARDRAILS_USAGE_HISTORY (view added Jun 16, 2026).
- Availability is limited to commercial accounts with cross-region inference enabled for specific region groups; the page concedes occasional false positives.

## Verified Quote(s)

**Location reference:** Enterprise Edition callout under the page title; "Set the guardrail mode"; "Considerations".

> This feature requires Enterprise Edition (or higher).

> You’re charged for scans in `LOG` mode the same as in `BLOCK` mode.

> some legitimate prompts may occasionally be flagged.

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary definition of the AI governance control an auditor would check, including the audit view that makes the check queryable.

**Redundancy check:** Not redundant with the AI Governance page card, which covers usage visibility and agent audit, not the guardrail control.

Perspective category: Institutional
