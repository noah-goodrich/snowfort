Generated: 2026-12-24

# Location audit B (t3-waf and t4-agent cards)

STATUS: FINDINGS ONLY. No pre-existing card was modified by this audit. The auditing agent's standing instructions forbid editing existing files, so the exclusions and in-place fixes below are still to be applied by a step that is allowed to edit cards. Only the three "replacement written" cards are new files. Do not report any other line as a change that was made.

Method: every card URL was fetched live on 2026-12-24. The fetch tool answers through a summarising model that caps excerpts at about 125 characters, so long quotes were confirmed in consecutive fragments and each location was read from a heading list returned by the same fetch. Raw page text could not be diffed. Apostrophe findings (straight versus curly) rest on what the fetch tool reported for the HTML pages.

## New cards (written)

- t4-agent-coco-desktop-plugins.md: replacement written (for t4-agent-coco-cli-plugins.md; different page, CoCo Desktop plugins).
- t4-agent-cortex-agents-manage.md: replacement written (for t4-agent-cortex-agents-overview.md; different page, "Create and manage agents").
- t4-agent-oauth-token-exchange-rss.md: replacement written (for t4-agent-restricted-session-scope.md; different page, names the three predefined scopes).

## Round-2 failed cards (not modified; exclusion still to apply)

- t3-waf-bundled-skills-docs.md: not modified. Needs Decision "Excluded — failed verification round 2". No replacement written: the same page is carded by t4-agent-coco-bundled-skills.md (verified round 1) and the workload-performance finding by t3-waf-workload-performance-coco-docs.md. Left without a verified source: the `organization-management` security-posture claim and the list of preview-labelled skills.
- t3-waf-trust-center-overview.md: not modified. Needs Decision "Excluded — failed verification round 2". No replacement written: the same page is carded by t1-sec-trust-center-overview.md (verified rounds 1 and 2). Whether that card carries the PDF posture report and the "does not evaluate whether the measure achieves its objective" limit was not checked; it is outside this audit's card set.
- t4-agent-coco-cli-plugins.md: not modified. Needs Decision "Excluded — failed verification round 2". Replacement: t4-agent-coco-desktop-plugins.md. Left without a verified source: the three `cortex plugin install` source types, the "official CoCo plugin marketplace", manifest path precedence, plugins shipped through a connection profile, `areUserMcpServersAllowed`.
- t4-agent-cortex-agents-overview.md: not modified. Needs Decision "Excluded — failed verification round 2". Replacement: t4-agent-cortex-agents-manage.md (tool types only). Left without a verified source: "fully managed agentic platform" wording, billing statements, the 1,000 requests per minute limit, regional and Streamlit limits.
- t4-agent-restricted-session-scope.md: not modified. Needs Decision "Excluded — failed verification round 2". Replacements: four from round 1 plus t4-agent-oauth-token-exchange-rss.md. Still without a verified source: owner's-rights procedures modifying objects under `SNOWFLAKE$DATA_READ_PROGRAM_USAGE`, exact-name role blocklists, "inherits the user's full privileges by default", and "can't be changed, unset, or escalated".

## Round-1 failed card not on the round-2 list (not modified; needs a ruling)

- t4-agent-native-apps-agents-mcp.md: not modified. It failed round 1, was not sampled in round 2, and still reads Decision Core, while its replacement cards call it excluded. By the rule that a corrected card may never count as verified it should read "Excluded — failed verification round 1", not be fixed in place. Findings if it is fixed instead: all four quotes are on the page. Quote 1: "Overview", paragraph 1. Quote 2: "Security model" (subsection of Overview), "Key points:" list, bullet 5. Quote 3: "Security model", final paragraph after the list. Quote 4: "Security model", "Key points:" list, bullet 1. Quote 2 uses curly apostrophes on the page ("Owner’s rights agents aren’t supported.").

## Unverified cards: location fix needed (not applied)

- t3-waf-skill-skillmd.md: not modified. All six quotes verbatim. Location fix needed for quotes 2, 3, 4 and 6. Quote 1: "Prerequisites", first bullet (already correct). Quote 2: "2b. Dispatch Subagents FIRST, Then Ask Manual Questions While They Run", the blockquote beginning "Current state:", first sentence. Quote 3: "3c. Overall Score (metric card)", the "Scoring note" blockquote, third line. Quote 4: "Step 3: Merge & Present Results Inline in CoCo", TONE & SEVERITY RULES blockquote (directly under that heading, before "3a. Merge Results"), third bullet (Disclaimer), italic text. Quote 5: "Output", second bullet (already correct). Quote 6: same TONE & SEVERITY RULES blockquote, second bullet ("Prohibited words in output").
- t3-waf-coco-skills-readme.md: not modified. All four quotes verbatim. Location fix needed: the card says the disclaimer is near the top; it is the last section. Quotes 1 and 2: "Disclaimer", paragraph 1, first and second sentences. Quote 3: "Authoring a skill", numbered item 4 ("Pick a license"), text after the dash. Quote 4: "Install these skills", second code block.
- t3-waf-issue-80-sec2-false-positive.md: not modified. All three quotes verbatim. Location fix needed. Quote 1: issue title. Quote 2: opening post, "Summary", its only paragraph, the sentence beginning "However, it", up to the dash. Quote 3: opening post, "Expected Behavior", lead-in paragraph before the bullet list.
- t3-waf-blueprint-manager-repo.md: not modified. All four quotes verbatim. Location fix needed; the card cites a README "Output" section that does not hold quote 3. Quote 1: repository About description, first sentence. Quote 2: README "How does it work?", second block (the "Cortex Code Skills" entry). Quote 3: README "5. Execute the generated code", second sentence of its only paragraph. Quote 4: README "License", second sentence of the paragraph after the copyright line.
- t3-waf-dynamicdata-acid-test.md: not modified. All three quotes verbatim. Location fix needed; the card lists four vague locations for three quotes and places quote 3 in an advice section. Quote 1: "What a Snowflake WAF Assessment Run Looks Like", paragraph 6. Quote 2: "The Part That Needs a Human", paragraph 2. Quote 3: "Reading the Output Honestly", paragraph 4.
- t4-agent-mcp-connectors.md: not modified. All four quotes verbatim in wording. Location fix needed for all four; quote 3 is cited under the wrong section. Quote 1: "Overview", first paragraph, opening clause. Quote 2: "Access control" (subsection of Overview), the Important callout at the end. Quote 3: "Key considerations and best practices", second bullet ("Least-privilege access"), second sentence. Quote 4: "Disable and enable MCP servers" (subsection of "Manage MCP servers"), first paragraph, second sentence. Punctuation fix needed: the page has curly apostrophes in quote 3 ("doesn’t") and quote 4 ("server’s").
- t4-agent-coco-skills-community-repo.md: not modified. All four quotes verbatim. Location fix needed for quote 2: the heading is "Authoring a skill" (numbered item 4), not "Contributing / Authoring a skill". Quote 1: "Install these skills", paragraph 2. Quotes 3 and 4: "Disclaimer", paragraph 1, first and second sentences.
- t4-agent-ai-gateway-tools-ga.md: not modified. All four quotes verbatim. Location refinement needed: the page has one heading, "Dec 8, 2026: Tools for Cortex AI Gateway (General availability)"; "Granular access control." and "Delegated administration." are bold bullet labels, not headings. Quotes 1 and 2: paragraph 1, sentences 1 and 2. Quote 3: bullet 2, sentence 4. Quote 4: bullet 3, sentence 1.
- t4-agent-arxiv-malicious-skills.md: not modified. All four quotes verbatim. Location refinement needed: abstract sentences 3, 4, 7 and 9; quote 4 is the second-to-last sentence, not the final one.

## Unverified cards: punctuation fix needed (not applied)

- t4-agent-managed-mcp-server.md: not modified. All six quotes verbatim in wording and all six section names correct. Punctuation fix needed: the page has curly apostrophes in quote 5 ("It doesn’t support") and quote 6 ("doesn’t support dynamic client registration").

## Unverified cards: unreachable

- t3-waf-blog-2026-update.md: unreachable (HTTP 403 on 2026-12-24). Not modified; Access status left as cached/partial. None of its five quotes could be checked in place.

## Unverified cards: checked, no change needed

- t3-waf-controls-cost.md: no change needed. Both quotes verbatim under the stated checks (COST-8a question, COST-2a sql).
- t3-waf-controls-reliability.md: no change needed. Both quotes verbatim as the on_track thresholds of REL-6 and REL-2.
- t3-waf-controls-performance.md: no change needed. Both quotes verbatim in the sql of PERF-1a and PERF-7a.
- t3-waf-skill-commit-history.md: no change needed. Three commit titles verbatim under the stated dates.
- t3-waf-workload-performance-coco-docs.md: no change needed. Four quotes verbatim at the stated headings and positions.
- t4-agent-neo4j-skills-distribution.md: no change needed. Three quotes verbatim at the stated headings.
- t4-agent-promptarmor-sandbox-escape.md: no change needed. Three quotes verbatim at the stated headings.
- t4-agent-snowflake-labs-mcp-issues.md: no change needed. Four issue titles verbatim in the open issues list.
- t4-agent-native-apps-consumer-agents-mcp.md: no change needed. Four quotes verbatim at the stated bullets.
- t4-agent-rss-admin-managed-ga-rn.md: no change needed. Four quotes verbatim at the stated sentences.
- t4-agent-rss-user-managed-coco-ga-rn.md: no change needed. Three quotes verbatim at the stated sentences.
- t4-agent-agent-identity-rss.md: no change needed. Four quotes verbatim under the stated heading.
- t4-agent-coco-cli-restrict-session.md: no change needed. Three quotes verbatim under the stated heading.

## Counts

- Pre-existing cards modified: 0
- Replacement written: 3
- Excluded (applied): 0; exclusion still to apply: 5, plus 1 round-1 failure needing a ruling
- Location fixed (applied): 0; location fix needed: 9, plus the round-1 failure
- Punctuation fixed (applied): 0; punctuation fix needed: 2 cards (managed-mcp-server, mcp-connectors), plus the round-1 failure
- Quote replaced: 0
- Claim dropped: 0
- Unreachable: 1
- Checked, no change needed: 13
