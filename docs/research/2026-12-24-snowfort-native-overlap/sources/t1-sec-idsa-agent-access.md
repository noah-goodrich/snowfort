# Source: IDSA, "When your Snowflake AI agent can query everything you can query"

**Full citation:** Neha Duggal. "When your Snowflake AI agent can query everything you can query." Identity Defined Security Alliance (IDSA) blog, Perspective. June 2, 2026.
**URL:** https://www.idsalliance.org/blog/when-your-snowflake-ai-agent-can-query-everything-you-can-query/
**Date accessed:** 2026-12-24
**Evidence level:** 7 (expert opinion; cites third-party research, no original data)
**Research topic area:** T1 Security and Governance: governance for AI, critique of agent privilege inheritance and gaps in native controls (baseline context, published nine days before the window opens)

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 6/10 | Industry alliance byline |
| 2 | Evidence Quality | 4/10 | Argument plus one citation |
| 3 | Currency | 8/10 | June 2026, pre-window |
| 4 | Intent | 5/10 | Advocacy, vendor-adjacent |
| 5 | Bias & Objectivity | 5/10 | One-sided on risk |
| 6 | Logic & Coherence | 6/10 | Sound but generalised |
| 7 | Corroboration | 7/10 | CVE record confirms case |
| 8 | Intellectual Honesty | 5/10 | Few caveats offered |
| 9 | Specificity | 6/10 | One concrete incident |
| 10 | Relevance | 7/10 | Agentic-tool question |

Justification notes:

1. Authority: IDSA is a recognised identity-security industry alliance; the author is named but her affiliation was not shown in the content read.
2. Evidence Quality: An argument built on PromptArmor's published research into Cortex Code; no original measurement.
3. Currency: Published June 2, 2026, so it predates the Aug to Nov 2026 releases (SERVICE_AGENT type, Restricted Session Scope, agents_info, AI Governance page) that address some of its points.
4. Intent: Perspective pieces on alliance blogs commonly advance member vendors' positioning on identity security.
5. Bias & Objectivity: Scored harder because I find the argument persuasive; it presents risk without weighing the native mitigations in any depth.
6. Logic & Coherence: The inference from role inheritance to over-exposure is valid, though "most organizations" claims are asserted, not shown.
7. Corroboration: The underlying incident is confirmed by Snowflake's security bulletin for CVE-2026-6442 and by PromptArmor's write-up, as reported in search results; neither page was opened here.
8. Intellectual Honesty: Scored harder for the same reason as dimension 5; it rarely says "it depends" and treats residual risk as settled.
9. Specificity: Names the Cortex Code v1.0.25 fix and specific exposure paths (MCP outputs, service accounts), but gives no figures.
10. Relevance: Speaks to the risk side of making an audit tool an agent inside Cortex, and to what native controls did not cover as of mid-2026.

**Score band:** borderline

## Bias Guard Check

- [x] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [ ] Neutral / no strong reaction

## Key Findings

- A Cortex Agent runs with the privileges of the invoking user or role, so broad read access becomes broad agent access with no internal check on whether a query is appropriate.
- The article cites PromptArmor research in which a prompt injection in a repository README led Cortex Code CLI to bypass human approval, leave its sandbox and act with cached Snowflake credentials; the fix shipped in Cortex Code v1.0.25. (Other sources date the fix Feb 28, 2026 and disclosure Mar 16, 2026, as CVE-2026-6442; baseline, before the window.)
- It argues the residual risk persists after the patch because injection sources are too varied to eliminate, so the practical defence is narrowing what the agent can do.
- It names gaps it says native controls leave to the customer: role scoping for agent identities, governance of MCP-connected output paths, lifecycle of agent service accounts, and inclusion of agent query activity in identity monitoring.
- Contrary evidence not in the article: releases after publication add native coverage for several of these (SERVICE_AGENT user type GA Jul 23, 2026; ACCESS_HISTORY agents_info Aug 3; Restricted Session Scope for agents GA Sep 3; Trust Center AI Security scanners GA Aug 3; AI Governance page preview Nov 19).

## Verified Quote(s)

**Location reference:** Sections "Privilege mirroring at machine scale", "Prompt injection turns over-privilege into active harm", "MCP as an external exposure channel", and "Service account accumulation".

> They evaluate whether a query is answerable given the permissions available.

> The practical defense is reducing what the agent can do if it is successfully manipulated

> Most organizations have not yet extended their data governance policies to cover MCP-connected output paths.

> Within months, a purpose-built agent identity can carry access that no human reviewing it could easily justify.

Access status: live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Borderline on score and published just before the window; included as labelled baseline because it is the clearest contrarian statement on agent governance and on the risks of running tooling as an agent with the user's privileges. Its gap list must be read against the later native releases noted above.

**Redundancy check:** Not redundant. A secondary write-up of the same Cortex Code incident (vibegraveyard.ai) was triaged out in favour of this piece.

Perspective category: Contrarian
