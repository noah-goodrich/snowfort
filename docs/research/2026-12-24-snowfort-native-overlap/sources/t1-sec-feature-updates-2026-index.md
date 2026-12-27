# Source: Snowflake docs, "Feature updates earlier in 2026" (dated release index)

**Full citation:** Snowflake Inc. "Feature updates earlier in 2026." Snowflake Documentation, release notes. Entries read through Dec 15, 2026.
**URL:** https://docs.snowflake.com/en/release-notes/feature-releases-2026
**Date accessed:** 2026-12-24
**Evidence level:** 4 (official vendor documentation; primary record of what shipped and when)
**Research topic area:** T1 Security and Governance: master timeline of security, governance, authentication, network, Trust Center, AI governance and ORGANIZATION_USAGE releases, 2026-06-11 to 2026-12-24

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 9/10 | Vendor's own release log |
| 2 | Evidence Quality | 6/10 | Authoritative, not empirical |
| 3 | Currency | 10/10 | Entries to Dec 15, 2026 |
| 4 | Intent | 7/10 | Product documentation |
| 5 | Bias & Objectivity | 6/10 | States status, no critique |
| 6 | Logic & Coherence | 8/10 | Plain dated list |
| 7 | Corroboration | 8/10 | Matches linked notes |
| 8 | Intellectual Honesty | 7/10 | Preview vs GA labelled |
| 9 | Specificity | 9/10 | Date and status per entry |
| 10 | Relevance | 10/10 | Defines the window |

Justification notes:

1. Authority: Snowflake is the only party that can state authoritatively what it released and on which date.
2. Evidence Quality: A release index is a definitive record of availability, but it carries no evidence about how well a feature works.
3. Currency: The list ran from January 2026 to Dec 15, 2026 when read; nothing dated Dec 16 to Dec 24 appeared.
4. Intent: Reference documentation written for customers; it also serves the vendor's interest in showing momentum.
5. Bias & Objectivity: Entries announce availability and never discuss shortcomings; limits appear only on the linked feature pages.
6. Logic & Coherence: A flat chronological list with one link per entry; no argument to assess.
7. Corroboration: Every entry I opened (about 25 linked release notes on the same host) matched the index title, date and status.
8. Intellectual Honesty: Preview, Public Preview and General availability are labelled per entry, though several entries carry no status label at all.
9. Specificity: Exact dates and titles; edition requirements are not on the index and must be read from each linked note.
10. Relevance: This is the primary source for the run's release window.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Trust Center shipped eight dated changes in the window: AI Security scanner package and tab GA (Aug 3), AI Agents Inventory preview (Aug 3), violation findings remediation GA (Aug 14), secure-by-default enablement (Sep 8), account posture reporting preview (Sep 23), programmatic notifications preview (Sep 24) then GA (Nov 11), Organization Trust Center Configuration preview (Oct 8), Data Security scanner package GA (Oct 26), Data Movement Policy Events scanner GA (Dec 3).
- Governance policy releases: tag-based aggregation, row access, projection and join policies went public preview Jul 21 and GA Dec 10; join policies GA Dec 9; data movement policies GA Aug 19; feature policy rules GA Aug 16; tokenization policies GA Dec 10; multiple tag-based row access policies preview Nov 23.
- Classification and reporting: metadata-based classification recommendations public preview Jul 2; AI mode public preview Aug 17 and GA Dec 7; Autopilot public preview Oct 26; Sensitive Data Entitlement and Access reports GA Oct 20; Snowflake-provided tags GA Oct 20.
- Authentication and network: WIF for outbound Snowflake workloads GA Jul 1; named key pair management Jul 15; OIDC federated authentication public preview Jul 20; SERVICE_AGENT user type GA Jul 23; named workload identity management Oct 12; ingress policies preview Oct 22; HTTP rules for external access integrations preview Dec 8. No MFA, PAT or authentication-policy release note appears in the window.
- AI governance and audit: CORTEX_AI_GUARDRAILS_USAGE_HISTORY view Jun 16; ACCESS_HISTORY agents_info column Aug 3; Restricted Session Scope for agents GA Sep 3; Cortex AI Gateway GA Nov 3; log mode for prompt injection guardrails Nov 18; AI Governance page preview Nov 19; new ORGANIZATION_USAGE premium views Sep 8; INTEGRATIONS view in ORGANIZATION_USAGE preview Dec 9.

## Verified Quote(s)

**Location reference:** Dated entry list on the page (link text of each entry), under the page title "Feature updates earlier in 2026"; entries sit in reverse chronological order, December 2026 first.

> Dec 9, 2026 - Join policies (General availability)

> Dec 10, 2026 - Tag-based data protection policies (General availability)

> Aug 14, 2026 - Trust Center violation findings remediation (General availability)

> Oct 22, 2026 - Ingress policies (Preview)

> Nov 19, 2026 - AI Governance (Preview)

Access status: live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary, authoritative and complete for the window; every dated claim in this track traces to it. Edition requirements and behavioural detail were read from the linked release-note pages on the same host, not from the index itself.

**Redundancy check:** Not redundant. The feature cards (Trust Center, classification, policies, guardrails) describe behaviour; only this card fixes the dates and statuses across the whole track.

Perspective category: Institutional
