# Source: CoCo CLI plugins (Snowflake docs)

**Full citation:** Snowflake Inc. "CoCo CLI plugins." Snowflake Documentation, docs.snowflake.com. Undated living page, © 2026; read 2026-12-24.
**URL:** https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-plugins
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored product documentation)
**Research topic area:** T4 Snowflake agentic platform: Cortex Code (CoCo) plugin and skill format, install sources, third-party distribution

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor's own product docs. |
| 2 | Evidence Quality | 7/10 | Primary spec, no test data. |
| 3 | Currency | 10/10 | Live page, CoCo naming. |
| 4 | Intent | 7/10 | Reference docs for builders. |
| 5 | Bias & Objectivity | 6/10 | No trust warning on this page. |
| 6 | Logic & Coherence | 8/10 | Layout and precedence clear. |
| 7 | Corroboration | 8/10 | Desktop and Neo4j pages agree. |
| 8 | Intellectual Honesty | 6/10 | Marketplace listing unexplained. |
| 9 | Specificity | 9/10 | Exact paths, fields, commands. |
| 10 | Relevance | 10/10 | Is packaging option (a). |

**Score notes:**

- Authority: Snowflake defines the CoCo plugin format.
- Evidence Quality: Specification only.
- Currency: Uses the CoCo name adopted in June 2026 and the current `cortex plugin` commands.
- Intent: Documentation for people building and installing plugins.
- Bias & Objectivity: The page explains what plugins can add (hooks, MCP servers) without a warning about installing third-party code; that warning sits on the Desktop plugins page.
- Logic & Coherence: Manifest, auto-discovery and source precedence are described consistently.
- Corroboration: The CoCo Desktop plugins page and Neo4j's skill docs describe the same Git-based install route.
- Intellectual Honesty: It names an "official CoCo plugin marketplace" but does not say how a third party gets listed.
- Specificity: Gives the manifest path, required fields, registry location and install source forms.
- Relevance: Directly describes how an external tool would be packaged for CoCo.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- A CoCo plugin is a directory with a manifest that can bundle skills (SKILL.md), subagents, slash commands, hooks and MCP servers. The manifest may live at `.cortex-plugin/plugin.json` or `.claude-plugin/plugin.json`; the Cortex path wins if both exist.
- `cortex plugin install` takes three source types: a marketplace name resolved through the official CoCo plugin marketplace, a GitHub shorthand (`owner/repo`), or a full Git URL. Installed plugins are cloned under `~/.snowflake/cortex/plugins/`.
- The page does not explain how a third party gets a plugin into the official marketplace. No GA or preview label and no edition requirement appear on the page.
- Administrators can ship plugins through a Snowflake connection profile and can disable plugin-declared MCP servers with the managed setting `areUserMcpServersAllowed`.
- Sibling page, not quoted here: the CoCo Desktop plugins page (docs.snowflake.com/en/user-guide/cortex-code/cortex-code-desktop/plugins) states that plugins are not cryptographically signed or verified by Snowflake and should be treated like running code from the author; and the Snowsight skills page states that CoCo in Snowsight supports skills only, not plugins.

## Verified Quote(s)

**Location reference:** "What a plugin contributes" (first quote); "Plugin layout" (second quote); "Install sources", marketplace-name entry (third quote); "Administrator controls" (fourth quote).

> A plugin can contribute any combination of the following:

> CoCo accepts manifests at either `.cortex-plugin/plugin.json` or `.claude-plugin/plugin.json`.

> Resolves the name through the official CoCo plugin marketplace.

> Administrators can ship plugins as part of a Snowflake connection profile.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary source for the plugin format and the install channels available to a third party. It also shows that the Claude Code plugin manifest is accepted as is, which bears on packaging effort.

**Redundancy check:** Not redundant. The sharing card covers the in-account catalog; the community-repo card covers the Snowflake-Labs channel; this card covers the package format and Git/marketplace install.

**Perspective category:** Institutional
