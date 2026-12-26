# Source: Plugins in CoCo Desktop (Snowflake docs)

**Full citation:** Snowflake Inc. "Plugins in CoCo Desktop." Snowflake Documentation, User Guide (Markdown rendition). Undated living page; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-desktop/plugins.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: Cortex Code (CoCo) plugin and skill format, install sources, third-party distribution

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own product docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Live page, CoCo naming. |
| 4 | Intent | 7/10 | Reference docs for users. |
| 5 | Bias & Objectivity | 7/10 | Carries a trust warning. |
| 6 | Logic & Coherence | 8/10 | Import routes are clear. |
| 7 | Corroboration | 7/10 | Neo4j page agrees on Git. |
| 8 | Intellectual Honesty | 7/10 | Says plugins are unsigned. |
| 9 | Specificity | 8/10 | Exact paths and formats. |
| 10 | Relevance | 9/10 | Packaging route and trust. |

**Score notes:**

- Authority: Snowflake defines how CoCo Desktop loads plugins.
- Evidence Quality: Specification only.
- Currency: Fetched live on 2026-12-24; uses the CoCo name.
- Intent: Documentation for people installing and publishing plugins in the desktop client.
- Bias & Objectivity: The page states that plugins are not signed or verified and tells the reader to review them first.
- Logic & Coherence: Local import, GitHub import, catalog publishing and storage locations are described consistently.
- Corroboration: Neo4j's skill docs (card `t4-agent-neo4j-skills-distribution.md`) describe the same "Add from GitHub" route. The CLI plugins page, whose card failed verification, describes the same clone location.
- Intellectual Honesty: It discloses the absence of signing and the workspace-trust condition for project-scoped plugins.
- Specificity: Gives the clone path, the workspace paths scanned and the repository format accepted.
- Relevance: Describes how a third-party tool packaged as a plugin reaches a CoCo Desktop user and what vouching it gets.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- A plugin can bundle any combination of skills, MCP servers, hooks and subagents; the components table under "What plugins contain" has those four rows.
- Plugins are not cryptographically signed or verified by Snowflake. The page tells the reader to treat each plugin source like running code from that author and to review the manifest, the bundled skills and the MCP servers and hooks it registers before installing. Project-scoped plugins need workspace trust before they auto-activate.
- CoCo Desktop accepts both the native Cortex plugin format and the Claude plugin format. It also scans `<workspace>/.claude/plugins/`. Older Claude Code plugins that keep slash commands under `commands/` need an interactive conversion to skills.
- "Add from GitHub" takes a repository as `owner/repo`, with an optional subpath and branch. The repository is cloned into `~/.snowflake/cortex/plugins/` and can be synced later. These sentences are summarized, not quoted, because they contain code markup.
- A locally created plugin can be published to the Plugins Catalog so others in the same organization can import it. The page does not use the word "marketplace" and carries no GA or preview label.
- Not supported by this page, and so without a verified source after the CLI plugins card failed: the three source types of `cortex plugin install`, the "official CoCo plugin marketplace", manifest path precedence between `.cortex-plugin` and `.claude-plugin`, shipping plugins through a connection profile, and the `areUserMcpServersAllowed` setting.

## Verified Quote(s)

**Location reference:** Quote 1: section "What plugins contain", first paragraph (before the components table), closing clause of the second sentence. Quote 2: section "Claude plugin format compatibility" (a subsection of "Importing plugins"), first sentence, the opening clause up to the first comma. Quote 3: section "Publish a plugin to the catalog" (a subsection of "Plugins Catalog"), first sentence. Quote 4: section "Plugin storage locations", first sentence after the table.

> letting you install an entire workflow in one step.

> CoCo Desktop recognizes both the native Cortex format and the Claude plugin format

> You can publish any locally created plugin to the Plugins Catalog so others in your organization can import it.

> Plugins are not cryptographically signed or verified by Snowflake.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Replacement for `t4-agent-coco-cli-plugins.md`, which failed verification round 2 on a punctuation mismatch in one quote. This is the sibling page that card described without carding. It supports the failed card's findings on what a plugin bundles, on acceptance of the Claude plugin format, on Git-based install and on the lack of signing. It does not support the CLI-specific findings listed in the last Key Finding. It is rated Supporting, not Core, because it covers the desktop client and not the CLI command set. Quotes were read through the fetch tool's rendering of the Markdown rendition; the spans chosen contain no apostrophes, bold markers or code markup.

**Redundancy check:** Not redundant. The sharing card covers the in-account catalog for skills and plugins; the community-repo card covers the Snowflake-Labs channel; this card is the only one with the vendor's statement that plugins are unsigned and unverified.

**Perspective category:** Institutional
