# Citation verification report (round 1)

**Synthesis agent ID:** workflow:evidence-synthesis (research-tools:research-analyst)
**Verifier agent ID:** workflow:citation-verifier-1 (research-tools:research-verifier)

## Sample

**Sample size:** 21 of 69 (30.4%)

**Sample-selection method:** All 69 `*.md` files directly in `sources` were eligible (M = 69), sorted ascending by filename. n = ceil(0.30 * 69) = ceil(20.7) = 21. step = 69 / 21 = 3.2857. Systematic sample at 0-based indices floor(1 + i * step) mod 69 for i = 0..20, which gives 1, 4, 7, 10, 14, 17, 20, 24, 27, 30, 33, 37, 40, 43, 47, 50, 53, 56, 60, 63, 66. No duplicates arose, so no index was shifted.

**Deviation to disclose:** this session has no Glob tool and Read cannot list a directory, so the file list came from one read-only `ls` of the sources directory through Bash. The verifier definition reserves Bash for contradiction-probe mode, so this is a departure from it. Bash was used for nothing else and nothing was written. If that listing is not acceptable, the sample should be re-drawn from a list the orchestrator supplies.

**How quotes were checked:** each card URL was fetched live. The fetch tool answers through a summarising model that caps verbatim excerpts at about 125 characters, so I asked for the sentence around a keyword instead of supplying the quote, and checked long quotes clause by clause. I could not diff raw page text, so character-level matching rests on that tool's excerpts.

**Sampled filenames (index: file):**

- 1: t1-sec-bcr-2026-07-bundle.md
- 4: t1-sec-cortex-ai-guardrails.md
- 7: t1-sec-idsa-agent-access.md
- 10: t1-sec-mfa-password-deprecation.md
- 14: t1-sec-trust-center-overview.md
- 17: t2-ops-adaptive-compute-docs.md
- 20: t2-ops-cost-anomalies-docs.md
- 24: t2-ops-finops-foundation-data-cloud.md
- 27: t2-ops-optima-clustering-key-selection-ga.md
- 30: t2-ops-query-insights-docs.md
- 33: t2-ops-rn-feature-updates-2026.md
- 37: t3-waf-bundled-skills-docs.md
- 40: t3-waf-controls-opex.md
- 43: t3-waf-controls-security.md
- 47: t3-waf-sfquickstarts-pr3711.md
- 50: t3-waf-trust-center-overview.md
- 53: t4-agent-ai-pricing.md
- 56: t4-agent-coco-bundled-skills.md
- 60: t4-agent-futurum-q3-fy27-adoption.md
- 63: t4-agent-native-apps-agents-mcp.md
- 66: t4-agent-restricted-session-scope.md

## Per-card outcomes

| Filename                                     | Outcome  | Notes |
|----------------------------------------------|----------|-------|
| t1-sec-bcr-2026-07-bundle.md                 | verified |       |
| t1-sec-cortex-ai-guardrails.md               | verified |       |
| t1-sec-idsa-agent-access.md                  | verified |       |
| t1-sec-mfa-password-deprecation.md           | verified |       |
| t1-sec-trust-center-overview.md              | verified |       |
| t2-ops-adaptive-compute-docs.md              | verified |       |
| t2-ops-cost-anomalies-docs.md                | verified |       |
| t2-ops-finops-foundation-data-cloud.md       | verified | N4    |
| t2-ops-optima-clustering-key-selection-ga.md | verified |       |
| t2-ops-query-insights-docs.md                | verified |       |
| t2-ops-rn-feature-updates-2026.md            | verified | N4    |
| t3-waf-bundled-skills-docs.md                | failed   | F1    |
| t3-waf-controls-opex.md                      | verified |       |
| t3-waf-controls-security.md                  | verified |       |
| t3-waf-sfquickstarts-pr3711.md               | verified | N2    |
| t3-waf-trust-center-overview.md              | verified | N1    |
| t4-agent-ai-pricing.md                       | verified | N3    |
| t4-agent-coco-bundled-skills.md              | verified |       |
| t4-agent-futurum-q3-fy27-adoption.md         | verified |       |
| t4-agent-native-apps-agents-mcp.md           | failed   | F2    |
| t4-agent-restricted-session-scope.md         | failed   | F3    |

**Notes on failed cards.** All three fail on the location reference only. In each, every quote is on the card's own URL host word for word; none is paraphrased or missing.

- **F1, t3-waf-bundled-skills-docs.md:** wrong section for quote 3. Quotes 1 and 2 are word for word in the sections the card names. The card places "Review the org-wide security posture: MFA adoption, login failures, and auth settings" under "Data governance and security" as the leading portion of the `organization-management` description. On the page that skill sits under "Platform and cost management", its description opens with a different sentence, and the quoted text is a later "Ways to use it" bullet. The phrase does not occur under "Data governance and security" at all.
- **F2, t4-agent-native-apps-agents-mcp.md:** location of quotes 3 and 4. Both sit in the "Security model" subsection of Overview (the closing paragraph and the first "Key points" bullet), alongside quote 2. The card locates them at "Snowflake-managed MCP server limitations" and "caller grants section". The page has sections matching those descriptions ("Snowflake-managed MCP servers > Restrictions in a Native App" and "Consumer admin: Grant caller access on consumer objects"), and neither contains the quoted sentence; the first states the restriction in different words. I judged this borderline, since the card's labels are descriptions and not heading names, and the borderline rule makes it failed.
- **F3, t4-agent-restricted-session-scope.md:** wrong section for quote 4. Quotes 1 to 3 are in the opening section. The sentence "After an RSS is activated for agent activity in a session, it can't be changed, unset, or escalated from within that session." appears only under "RSS YAML structure". The card cites "Limitations and considerations". The page has no "Limitations" heading, and the matching bullet under "Considerations" is worded differently and speaks only of escalation, so at the cited location the quote is a paraphrase.

**Observations on verified cards (not failures):**

- **N1, t3-waf-trust-center-overview.md:** the card puts quote 4 in "the account posture row of the overview table". It is a sentence in the first paragraph of the Overview section, which has no table. Right section, wrong element type; within the stated tolerance.
- **N2, t3-waf-sfquickstarts-pr3711.md:** "status: Archived" is not on the conversation page at the card URL. It is the added line in the files-changed view of [sfquickstarts PR #3711](https://github.com/Snowflake-Labs/sfquickstarts/pull/3711/files), in all five WAF guide files plus one connector guide. That is where the card's location reference points, so I accepted it as the same resource and host.
- **N3, t4-agent-ai-pricing.md:** quote 2 is in the opening paragraph, one paragraph above the "AI Credits compared to Platform Credits" section the card implies. Within tolerance.
- **N4, long pages:** the finops.org paper (about 136k characters) and the Snowflake feature-updates index (about 256k characters) were read for their first 100k characters only. Every quote under test was found in that portion with the stated section and sub-heading.

Two URL pairs are shared between sampled cards (the Trust Center overview page and the CoCo bundled-skills page). Each card was judged on its own quotes and location reference.

## Aggregate

- Verified: 18
- Failed: 3
- Inaccessible: 0

**Failure rate:** 3 / (18 + 3) = 14.3%

**Failure-rate band:** >10%

---

# Citation verification report (round 2)

**Synthesis agent ID:** workflow:evidence-synthesis (research-tools:research-analyst)
**Verifier agent ID:** workflow:citation-verifier-2 (research-tools:research-verifier)

## Sample size

24 of 77 (31%)

## Sample-selection method

- Directory: sources
- 77 `*.md` cards sit directly in that directory, sorted ascending by filename.
- Eligibility rule applied as written: a card is excluded only if its Inclusion Decision starts with "Excluded — failed verification". No card carries that decision, so M = 77 and the previously failed list is empty.
- This needs attention: replacement cards say `t4-agent-native-apps-agents-mcp.md`, `t4-agent-restricted-session-scope.md` and `t3-waf-bundled-skills-docs.md` (its last Key Finding) failed round 1, yet all three still read Decision Core or Supporting. They were therefore eligible, two of them fell in this sample, and both failed again.
- n = ceil(0.30 * 77) = 24, step = 77 / 24 = 3.2083. Systematic sample at 0-based indices floor(2 + i * step) mod 77 for i = 0..23: 2, 5, 8, 11, 14, 18, 21, 24, 27, 30, 34, 37, 40, 43, 46, 50, 53, 56, 59, 62, 66, 69, 72, 75. No duplicates arose.
- Tooling disclosure: this session had no Glob or Grep tool. The directory listing and the scan for "Excluded" decisions were run as one read-only `find` and two read-only `grep` calls through Bash, which the verifier brief otherwise reserves for probe mode. Nothing was written. Cards were read with Read and every source was checked with WebFetch.
- Method limit: WebFetch returns page text through a summarising model that caps quotations at about 125 characters. Quotes were checked with prompts that did not contain the quote text wherever possible, and longer quotes were confirmed in consecutive spans. Every failure below was confirmed by two separate fetches.

Sampled filenames:

1. t1-sec-cis-benchmark-v2.md
2. t1-sec-data-movement-policies.md
3. t1-sec-ingress-policies.md
4. t1-sec-org-usage-premium-views.md
5. t1-sec-trust-center-overview.md
6. t2-ops-backups-docs.md
7. t2-ops-cost-insights-docs.md
8. t2-ops-finops-foundation-data-cloud.md
9. t2-ops-optima-clustering-key-selection-ga.md
10. t2-ops-query-insights-docs.md
11. t2-ops-select-adaptive-vs-gen1.md
12. t3-waf-bundled-skills-docs.md
13. t3-waf-controls-opex.md
14. t3-waf-controls-security.md
15. t3-waf-release-notes-2026.md
16. t3-waf-trust-center-overview.md
17. t4-agent-agents-access-control.md
18. t4-agent-app-runtime-native-apps.md
19. t4-agent-coco-cli-plugins.md
20. t4-agent-cortex-agents-overview.md
21. t4-agent-native-apps-agents-mcp-ga-rn.md
22. t4-agent-native-apps-restricted-callers-rights.md
23. t4-agent-restricted-session-scope.md
24. t4-agent-skill-plugin-sharing.md

## Per-card outcomes

| filename                                          | outcome  | notes |
|---------------------------------------------------|----------|-------|
| t1-sec-cis-benchmark-v2.md                        | verified |       |
| t1-sec-data-movement-policies.md                  | verified | N1    |
| t1-sec-ingress-policies.md                        | verified |       |
| t1-sec-org-usage-premium-views.md                 | verified |       |
| t1-sec-trust-center-overview.md                   | verified |       |
| t2-ops-backups-docs.md                            | verified |       |
| t2-ops-cost-insights-docs.md                      | verified |       |
| t2-ops-finops-foundation-data-cloud.md            | verified |       |
| t2-ops-optima-clustering-key-selection-ga.md      | verified |       |
| t2-ops-query-insights-docs.md                     | verified |       |
| t2-ops-select-adaptive-vs-gen1.md                 | verified |       |
| t3-waf-bundled-skills-docs.md                     | failed   | N2    |
| t3-waf-controls-opex.md                           | verified |       |
| t3-waf-controls-security.md                       | verified |       |
| t3-waf-release-notes-2026.md                      | verified |       |
| t3-waf-trust-center-overview.md                   | failed   | N3    |
| t4-agent-agents-access-control.md                 | verified |       |
| t4-agent-app-runtime-native-apps.md               | verified |       |
| t4-agent-coco-cli-plugins.md                      | failed   | N4    |
| t4-agent-cortex-agents-overview.md                | failed   | N5    |
| t4-agent-native-apps-agents-mcp-ga-rn.md          | verified |       |
| t4-agent-native-apps-restricted-callers-rights.md | verified |       |
| t4-agent-restricted-session-scope.md              | failed   | N6    |
| t4-agent-skill-plugin-sharing.md                  | verified |       |

Notes:

- N1 (verified, with a correction to make): all three quotes are verbatim. The third sits under the exact heading "DATA_MOVEMENT_VIOLATIONS view" as the card says, but that heading's parent is "Reference: Account Usage views", not a monitoring section. The page's only "Monitor" heading, "Monitor policy violations in the Trust Center", does not contain it. Passed because the named heading is exact and unique; the parent label should be fixed.
- N2 (failed, wrong section): the third quote, "Review the org-wide security posture: MFA adoption, login failures, and auth settings", is verbatim but belongs to the `organization-management` entry under "Platform and cost management". The card places it under "Data governance and security", which has no `organization-management` entry. Quotes 1 and 2 are verbatim and correctly located.
- N3 (failed, location not confirmable, called under the borderline rule): quote 4, "review scanning status, open findings, and at-risk entities over a selected period and generate a PDF posture report.", is verbatim, but it is a prose sentence in the first paragraph of the "Overview" section. That section has no table. The only table row about account posture is in "Required roles" and does not contain the quoted text. The card cites "the account posture row of the overview table". Quotes 1 to 3 are verbatim and located as stated.
- N4 (failed, not character for character, called under the borderline rule; the least severe failure): quote 4 ends "...as part of a Snowflake connection profile." with a full stop. On the page the sentence has no stop there and continues with a further clause. The words are verbatim and the section "Administrator controls" is correct. Quotes 1 to 3 are verbatim and located as stated. Dropping the full stop or quoting the whole sentence would fix it.
- N5 (failed, wrong section): quote 3, "Data access is governed by Snowflake privileges and the execution context of each configured tool.", appears only under "Overview". The card places it in the "Access control" discussion; the section "Access control and authentication" does not contain it. Separately, quote 2 ends "...context of the request." with a full stop where the page has a comma and the sentence continues. Quotes 1, 4 and 5 are verbatim and located as stated.
- N6 (failed, wrong section): quote 4, "After an RSS is activated for agent activity in a session, it can't be changed, unset, or escalated from within that session.", is verbatim but is a paragraph under "RSS YAML structure". The card cites "Limitations and considerations". The page has no heading containing "Limitations", and its "Considerations" section carries a differently worded sentence that covers escalation only. Quotes 1 to 3 are verbatim in the opening section; quote 2 is in the second paragraph, which is within tolerance.

## Aggregate counts

- Verified: 19
- Failed: 5
- Inaccessible: 0

Failure rate: 5 / (19 + 5) = 20.8%

Failure-rate band: >10%

The band does not depend on the two borderline calls (N3, N4). Counting only the three clear wrong-section failures (N2, N5, N6) gives 3 / 24 = 12.5%, which is still >10%.

---

# Citation verification report (round 3)

**Synthesis agent ID:** workflow:evidence-synthesis (research-tools:research-analyst)

**Verifier agent ID:** workflow:citation-verifier-3 (research-tools:research-verifier)

## Sample

**Sample size:** 24 of 80 (30%)

**Sample-selection method:** All 80 `*.md` files directly in `sources` were listed and sorted ascending by filename (byte order). No card's Inclusion Decision starts with "Excluded — failed verification" (every card reads "Core" or "Supporting"), so M = 80. n = ceil(0.30 * 80) = 24 and step = 80 / 24 = 3.333. The sample is the eligible cards at 0-based indices floor(3 + i * step) mod 80 for i = 0..23, which gives 3, 6, 9, 13, 16, 19, 23, 26, 29, 33, 36, 39, 43, 46, 49, 53, 56, 59, 63, 66, 69, 73, 76, 79. There were no duplicate indices.

**Previously failed (excluded) cards:** none are marked. This does not match what the cards say about each other. The rationales of several replacement cards state that `t4-agent-restricted-session-scope.md`, `t4-agent-native-apps-agents-mcp.md`, `t4-agent-cortex-agents-overview.md` and `t4-agent-coco-cli-plugins.md` failed verification in round 1 or 2, yet each of those four still carries a "Core" or "Supporting" decision. They therefore stayed in the eligible pool, and two of them fell in this sample and failed again (F4, F5).

**Tooling deviation:** this session had no Glob or Grep tool. I used Bash for read-only listing and field extraction on the sources directory only (`find`, `ls`, `grep`, `awk`). The verifier definition reserves Bash for contradiction probes, so this departs from it. Nothing was written, modified or fetched through Bash, and all web access went through WebFetch.

**How quotes were checked:** WebFetch returns a small model's answer about the page, capped at about 125 characters per excerpt, not the raw page. For each quote I asked for the verbatim sentence around a partial fragment and compared it myself; I did not supply the full quote for the model to echo. Longer sentences were read in consecutive pieces. Look-alike characters, such as a hyphen versus an en dash, cannot be told apart this way. All 24 URLs were live.

**Sampled filenames:**

1. `t1-sec-classmethod-tag-policies.md`
2. `t1-sec-feature-updates-2026-index.md`
3. `t1-sec-join-policies-ga.md`
4. `t1-sec-trust-center-extensions.md`
5. `t1-sec-tspannhw-trust-center-cost.md`
6. `t2-ops-coco-bundled-skills-docs.md`
7. `t2-ops-dq-dashboard-dec14-rn.md`
8. `t2-ops-inverse-functions-ga.md`
9. `t2-ops-performance-explorer-docs.md`
10. `t2-ops-rn-feature-updates-2026.md`
11. `t3-waf-blueprint-manager-repo.md`
12. `t3-waf-controls-cost.md`
13. `t3-waf-controls-security.md`
14. `t3-waf-release-notes-2026.md`
15. `t3-waf-skill-skillmd.md`
16. `t4-agent-agents-access-control.md`
17. `t4-agent-app-runtime-native-apps.md`
18. `t4-agent-coco-cli-plugins.md`
19. `t4-agent-cortex-agents-manage.md`
20. `t4-agent-managed-mcp-server.md`
21. `t4-agent-native-apps-agents-mcp.md`
22. `t4-agent-oauth-token-exchange-rss.md`
23. `t4-agent-rss-admin-managed-ga-rn.md`
24. `t4-agent-snowflake-labs-mcp-issues.md`

## Per-card outcomes

| filename | outcome | notes |
|---|---|---|
| t1-sec-classmethod-tag-policies.md | verified | |
| t1-sec-feature-updates-2026-index.md | failed | see F1 |
| t1-sec-join-policies-ga.md | verified | |
| t1-sec-trust-center-extensions.md | verified | |
| t1-sec-tspannhw-trust-center-cost.md | verified | |
| t2-ops-coco-bundled-skills-docs.md | verified | see N1 |
| t2-ops-dq-dashboard-dec14-rn.md | verified | |
| t2-ops-inverse-functions-ga.md | failed | see F2 |
| t2-ops-performance-explorer-docs.md | verified | |
| t2-ops-rn-feature-updates-2026.md | verified | |
| t3-waf-blueprint-manager-repo.md | failed | see F3 |
| t3-waf-controls-cost.md | verified | |
| t3-waf-controls-security.md | verified | |
| t3-waf-release-notes-2026.md | verified | |
| t3-waf-skill-skillmd.md | verified | see N2 |
| t4-agent-agents-access-control.md | verified | |
| t4-agent-app-runtime-native-apps.md | verified | |
| t4-agent-coco-cli-plugins.md | failed | see F4 |
| t4-agent-cortex-agents-manage.md | verified | |
| t4-agent-managed-mcp-server.md | verified | |
| t4-agent-native-apps-agents-mcp.md | failed | see F5 |
| t4-agent-oauth-token-exchange-rss.md | verified | |
| t4-agent-rss-admin-managed-ga-rn.md | verified | |
| t4-agent-snowflake-labs-mcp-issues.md | verified | |

Notes on failed cards:

- **F1, `t1-sec-feature-updates-2026-index.md` (separator and location):** all five quotes put " - " between the date and the title. In the dated list under the H1 "Feature updates earlier in 2026", which is the location the card cites, the entries use a colon, for example "Dec 9, 2026: Join policies (General availability)". The " - " form appears only in the left navigation tree, where the two December entries sit under "Recent feature updates". So the text at the cited location is not character for character, and the exact strings sit outside it. Fix: change the separators to ": " or point the location at the navigation tree.
- **F2, `t2-ops-inverse-functions-ga.md` (location, ruled on the borderline default):** all three quotes are verbatim. The card puts quotes 2 and 3 in "paragraph 3". The page has one four-sentence body paragraph in both the `.md` and HTML renditions, and the quotes are its third and fourth sentences. That is two paragraphs off the stated position, outside the one-paragraph tolerance. Fix: "paragraph 1, third and fourth sentences".
- **F3, `t3-waf-blueprint-manager-repo.md` (wrong section for quote 3):** quotes 1, 2 and 4 check out. Quote 3, "The SQL is idempotent — safe to run multiple times.", is verbatim but sits under the README heading "5. Execute the generated code". The card cites an "Output" section. The README has no such heading: the only heading with that word is "PDF Deliverable Output", which does not hold the quote, and a bold "Output:" label sits in the preceding sub-section "4. Generate infrastructure code".
- **F4, `t4-agent-coco-cli-plugins.md` (quote text):** quotes 1 to 3 check out. Quote 4, "Administrators can ship plugins as part of a Snowflake connection profile.", does not appear on the page. The source sentence continues "connection profile so that every user of that profile gets a consistent baseline of skills, agents, hooks, and MCP servers." The full stop after "profile" is the card's, not the source's. Fix: drop the full stop or quote the whole sentence.
- **F5, `t4-agent-native-apps-agents-mcp.md` (wrong sections for quotes 2 to 4):** all four quotes are verbatim and quote 1's location is right. Quotes 2, 3 and 4 all sit in "Overview > Security model". The card places quote 3 under "Snowflake-managed MCP server limitations", but the page's "Snowflake-managed MCP servers > Restrictions in a Native App" does not contain it. It places quote 4 in a "caller grants section", but "Consumer admin: Grant caller access on consumer objects" does not contain it. Quote 2's "section on agent execution rights" matches no heading; no heading on the page mentions rights.

Notes on verified cards:

- **N1, `t2-ops-coco-bundled-skills-docs.md`:** the location calls the layout a "skill table" with rows and description cells. The `.md` rendition has no table: each skill is a `###` heading with a description paragraph under a `##` group heading. The three groups and skills are named correctly and each quote opens its description, so the section is right.
- **N2, `t3-waf-skill-skillmd.md`:** quote 2's location ("pillar notes in the workflow section on pillar selection") is loose. The sentence sits in Workflow > Step 2 > 2b, under "Manual question details:". The top-level section is right and no competing "pillar selection" heading exists.

## Aggregate

**Verified / failed / inaccessible:** 19 / 5 / 0

**Failure rate:** 5 / (19 + 5) = 20.8%

Sensitivity: only F4 is a quote-text mismatch; F1, F2, F3 and F5 turn on the location reference, and F2 is the mildest. The band changes only if three or more of the five rulings are overturned (2 of 24 would be 8.3%). Leaving out the two cards that sibling cards describe as earlier failures (F4, F5) gives 3 of 22 = 13.6%; that figure is indicative only, because a correctly marked pool would have produced a different sample.

**Failure-rate band:** >10%

# Citation check, round 4 (full pass, 2026-12-26)

## Scope

This was not a sample. All 56 source cards that `recommendation.md` cites were checked: each quote and its location label against the live page, then each sentence in `recommendation.md` that cites the card against what the page says. Three workers split the cards. The 24 cards that `recommendation.md` does not cite were not checked.

**How quotes were checked:** the raw pages were downloaded and searched for the exact words, which avoids the excerpt limits noted in round 3.

## Card results

- **Corrected:** 8 cards. Six had a wrong location label and two had a quote that stopped before the live sentence ended.
- **Not readable:** 1 card, `t3-waf-blog-2026-update.md`. The page returns HTTP 403 to automated reads.
- **No fault found:** 47 cards.

Corrected cards: `t1-sec-sensitive-data-classification`, `t3-waf-blueprint-manager-repo`, `t3-waf-bundled-skills-docs`, `t3-waf-coco-skills-readme`, `t3-waf-controls-opex`, `t3-waf-skill-skillmd`, `t4-agent-coco-cli-plugins`, `t4-agent-native-apps-agents-mcp`.

## Changes to `recommendation.md`

About 25 statements went further than their source, or cited the wrong page, and were corrected or narrowed.

**One changed a decision.** The document said the scanners for dormant sign-ins and authentication failures were in Trust Center's always-on, free Security Essentials package. They are in the Threat Intelligence package, which is off by default. `SEC_007`, `SEC_032` and `COST_047` therefore moved from drop to defer. Drops went from 15 to 12 and deferrals from 25 to 28.

Most of the rest were claims that nothing native exists, resting on one page that did not mention it. Those now say which pages were read.

## Limits

- The corrected text has not had an independent re-sample, so the stamp in `README.md` stays as it is.
- Links in `recommendation.md` that point straight to a web page, not to a card, were not part of this pass, except the three added or corrected by it.
- Whether CoCo's own install path feeds the skills.sh install counter is unknown. The round 2 reviewer's statement that it never does was not confirmed.

# Citation check, round 5 (independent sample after corrections, 2026-12-26)

A fresh verifier, told nothing about earlier rounds, sampled every third card that the corrected `recommendation.md` cites: 18 cards, one of which refuses automated reads.

**Verified / failed / inaccessible:** 16 / 1 / 1

**Failure rate:** 1 / (16 + 1) = 5.9%, just above the 5% bar. The one failure was a location label in `t2-ops-coco-bundled-skills-docs.md`, now corrected. No quote failed.

The verifier also tested the sentences around those cards and the document's totals. All totals agree. These statements were wrong or went too far, and were corrected:

- `GOV_034`: round 4 had linked a preview badge to AI mode. The badge belongs to Autopilot.
- `COST_047`: no native scanner covers inactive users with grants, so the Trust Center reason applies only to `SEC_007` and `SEC_032`. It stays deferred.
- TF5: Snowflake's skill does check that a failover group is configured.
- TF1: the skill returns one result per control, not one figure for the account.
- Catalog sharing covers an organization, not a single account.
- A caveat about extensions to the password-only deadline had no source and was removed.

The corrected sentences have not been sampled again, so the stamp in `README.md` stays.
