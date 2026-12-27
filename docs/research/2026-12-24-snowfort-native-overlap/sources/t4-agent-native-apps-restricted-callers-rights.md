# Source: Use owner's rights and restricted caller's rights in an app (Snowflake docs)

**Full citation:** Snowflake Inc. "Use owner's rights and restricted caller's rights in an app." Snowflake Documentation (Native App Framework; Markdown rendition). Undated living page; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/developer-guide/native-apps/restricted-callers-rights.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: Native Apps and Marketplace as distribution for agent tools; rights model inside apps

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own framework docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 8/10 | Live; mechanism GA 2025. |
| 4 | Intent | 7/10 | Reference docs for providers. |
| 5 | Bias & Objectivity | 7/10 | Has a Limitations section. |
| 6 | Logic & Coherence | 8/10 | Two rights modes, clear. |
| 7 | Corroboration | 8/10 | Consumer page agrees. |
| 8 | Intellectual Honesty | 7/10 | States unsupported modes. |
| 9 | Specificity | 8/10 | Names command and manifest. |
| 10 | Relevance | 7/10 | Mechanism, not agents. |

**Score notes:**

- Authority: Snowflake defines the rights model for executables in a Native App.
- Evidence Quality: Specification only.
- Currency: Fetched live; restricted caller's rights in Native Apps went generally available on 2025-08-29 per a release-note title seen in search results, which is before the research window.
- Intent: Documentation for app providers.
- Bias & Objectivity: Lists limitations, including that unrestricted caller's rights are unsupported.
- Logic & Coherence: Owner's rights as the default and restricted caller's rights as the opt-in are described consistently.
- Corroboration: The consumer-side agents page (card `t4-agent-native-apps-consumer-agents-mcp.md`) says app-created agents need explicit caller access to consumer objects.
- Intellectual Honesty: States what cannot be done from a restricted-caller executable, for example calling billing functions.
- Specificity: Names GRANT CALLER, the `restricted_callers_rights` manifest property and EXECUTE AS RESTRICTED CALLER.
- Relevance: Describes the general executable rights model. The page does not contain the word "agent", so it supports agent claims only by way of the mechanism.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- By default, executables inside a Native App use owner's rights and run with the privileges of the app itself.
- Under restricted caller's rights, an app-owned executable cannot use a given privilege unless a consumer-account administrator allows it with GRANT CALLER.
- Native Apps do not support unrestricted caller's rights for executables.
- An app that creates restricted-caller executables must declare the `restricted_callers_rights` property in its manifest.
- The page does not discuss Cortex Agents, MCP servers or ACCOUNT_USAGE access. Whether an app's owner's-rights procedure can read account metadata depends on privileges granted to the app, which this page does not enumerate.

## Verified Quote(s)

**Location reference:** Both quotes are in the section "About owner's rights and restricted caller's rights in an app". Quote 1 is the tail of the sentence that begins "By default, executables within an app use owner's rights,". Quote 2 is the middle of the sentence that begins "With restricted caller's rights," and ends with a link to GRANT CALLER followed by the word "command."; the quoted span stops before the link.

> which means that they run with the privileges granted to the owner of the executable, which is the app itself.

> an executable owned by an app cannot run with a specific privilege unless an administrator in the consumer account explicitly allows it by using the

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Partial replacement for `t4-agent-native-apps-agents-mcp.md`, which failed verification round 1 on location references. It backs the mechanism behind two of that card's findings: owner's-rights executables run as the app, and restricted-caller access needs a consumer GRANT CALLER. It does not back the agent-specific statements (owner's-rights agents unsupported; restricted-caller restrictions not applying inside an owner's-rights tool; intersection across chained tools). Both quotes are sub-sentence spans chosen to avoid apostrophes and link markup, which render inconsistently between the HTML and Markdown renditions.

**Redundancy check:** Not redundant. The agents access-control card covers rights for Cortex Agents in general; this card covers the Native App executable rights model.

**Perspective category:** Institutional
