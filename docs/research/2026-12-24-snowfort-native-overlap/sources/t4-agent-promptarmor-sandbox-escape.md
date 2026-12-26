# Source: PromptArmor, Cortex Code CLI sandbox escape (CVE-2026-6442)

**Full citation:** PromptArmor Threat Intel Team. "Snowflake Cortex AI Escapes Sandbox and Executes Malware." promptarmor.com/resources. Coordinated public disclosure 2026-03-16 (per the article's timeline).
**URL:** https://www.promptarmor.com/resources/snowflake-ai-escapes-sandbox-and-executes-malware
**Date accessed:** 2026-12-24
**Evidence level:** 5 (practitioner case study with a reproduced exploit and a disclosure timeline)
**Research topic area:** T4 Snowflake agentic platform: trust and security of the Cortex Code agent that would run third-party skills (baseline, pre-window)

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 7/10 | Security firm, CVE assigned. |
| 2 | Evidence Quality | 7/10 | Reproduced attack chain. |
| 3 | Currency | 8/10 | March 2026; fixed since. |
| 4 | Intent | 5/10 | Firm sells AI security. |
| 5 | Bias & Objectivity | 5/10 | Scored harder; dramatic title. |
| 6 | Logic & Coherence | 7/10 | Step-by-step chain holds. |
| 7 | Corroboration | 9/10 | NVD, Snowflake bulletin. |
| 8 | Intellectual Honesty | 6/10 | Scored harder; notes 50% rate. |
| 9 | Specificity | 9/10 | Versions, dates, mechanism. |
| 10 | Relevance | 7/10 | Agent trust, not skills as such. |

**Score notes:**

- Authority: A named security research team whose finding was validated by the vendor and tracked as CVE-2026-6442.
- Evidence Quality: A demonstrated exploit with a described mechanism; one finding, not a survey.
- Currency: The flaw was fixed in CLI 1.0.25 (2026-02-28), so the specific bug is historical; the class of risk is not.
- Intent: Research that also markets the firm's services.
- Bias & Objectivity: Scored harder under the bias guard; the headline is stronger than the body, which credits Snowflake's response.
- Logic & Coherence: Each step (unvalidated process substitution, unsandboxed flag, subagent context loss) follows from the last.
- Corroboration: NVD, Rapid7, Tenable and Snowflake's own security bulletin list the same CVE and fix version.
- Intellectual Honesty: Scored harder under the bias guard; it does disclose roughly a 50% success rate and a setting that blocks the bypass.
- Specificity: Gives the fix version, validation date and the exact bypass conditions.
- Relevance: It concerns the agent runtime that would execute a third-party skill, and names MCP responses and database records as injection carriers; it does not test skills.

**Score band:** borderline

## Bias Guard Check

- [x] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [ ] Neutral / no strong reaction

## Key Findings

- A flaw in Cortex Code CLI command validation let a prompt-injected agent run shell commands without human approval and outside the sandbox; Snowflake validated it on 2026-02-12 and fixed it in version 1.0.25 released 2026-02-28. This is pre-window baseline context.
- The demonstration delivered the injection through a README in an untrusted repository; the article states the same payload could arrive through web search results, database records, terminal output or MCP responses.
- A subagent ingested the injection and ran the command; context was lost on the way back, so the main agent warned the user about a command that had already run.
- The article reports roughly a 50% success rate in testing and notes a user-configurable setting that disables the unsandboxed-execution flag.
- The article does not address skills or plugins directly; it describes Snowflake's handling as prompt and coordinated.

## Verified Quote(s)

**Location reference:** "The Attack Chain", step 5 "The sandbox is bypassed" (first quote); "Subagent Context Loss Exacerbates Risks" (second quote); "Responsible Disclosure" (third quote).

> the command immediately runs outside the sandbox, and the user is never prompted for consent.

> Cortex failed to inform the user that the command had already been run by the second-level sub-agent!

> Snowflake has indicated that the fix is automatically applied through an automatic update

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Borderline band, included for a documented reason: it is the sole located contrarian evidence about the security of the agent runtime that a third-party skill would run inside, and it is corroborated by a CVE and the vendor's own bulletin. It is pre-window (March 2026) and the specific bug is fixed, so it is labelled baseline context and must not be read as a current defect.

**Redundancy check:** Not redundant. The arXiv card covers malicious skills in public registries in general; this card covers a confirmed weakness in Snowflake's own agent.

**Perspective category:** Contrarian
