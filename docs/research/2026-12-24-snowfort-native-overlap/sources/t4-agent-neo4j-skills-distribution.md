# Source: Neo4j's Cortex Code skill and how it is distributed (Neo4j docs)

**Full citation:** Neo4j, Inc. "Skills for Cortex Code." Neo4j Graph Analytics for Snowflake documentation (current), neo4j.com/docs. Undated living page; read 2026-12-24.
**URL:** https://neo4j.com/docs/snowflake-graph-analytics/current/skills/
**Date accessed:** 2026-12-24
**Evidence level:** 5 (a tool vendor's documented practice: one concrete case of shipping a skill alongside a Marketplace product)
**Research topic area:** T4 Snowflake agentic platform: how a third-party tool vendor actually publishes a Cortex Code skill

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Vendor describing its own skill. |
| 2 | Evidence Quality | 6/10 | One documented case. |
| 3 | Currency | 9/10 | "Current" docs, CoCo-era UI. |
| 4 | Intent | 6/10 | Product docs, adoption interest. |
| 5 | Bias & Objectivity | 6/10 | Neutral how-to; one vendor. |
| 6 | Logic & Coherence | 8/10 | Install steps are consistent. |
| 7 | Corroboration | 7/10 | Matches Snowflake sharing docs. |
| 8 | Intellectual Honesty | 7/10 | States the Marketplace gap. |
| 9 | Specificity | 8/10 | Exact repo URL and commands. |
| 10 | Relevance | 8/10 | Same position as Snowfort. |

**Score notes:**

- Authority: Neo4j is the authority on how Neo4j ships its own skill; it is not an authority on Snowflake policy.
- Evidence Quality: A single vendor's practice, with no adoption numbers.
- Currency: Describes the Agent Settings > Skills > Add from GitHub flow of the current Desktop client.
- Intent: Product documentation that also promotes Neo4j's Snowflake offering.
- Bias & Objectivity: A how-to with no claims about quality.
- Logic & Coherence: Desktop, CLI and verification steps agree.
- Corroboration: Snowflake's sharing docs state same-account-only sharing and mention no Marketplace route, which fits Neo4j's statement.
- Intellectual Honesty: It says plainly that Marketplace distribution of skills is not supported.
- Specificity: Gives the GitHub path, `/skill add`, the skill directories and the `$skill-name` invocation.
- Relevance: Neo4j is an outside vendor with a Snowflake Marketplace product that also wants agent reach, which is the situation under study.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Neo4j publishes one Agent Skill for Cortex Code (`neo4j-snowflake-graph-analytics-skill`) made of SKILL.md, README.md and a `references/` folder; it teaches a coding agent how to use Neo4j Graph Analytics for Snowflake.
- The skill is distributed from a public GitHub repository (neo4j-contrib/neo4j-skills), not through the Snowflake Marketplace, and the page states that Marketplace distribution of skills is not currently supported.
- Users install it in CoCo Desktop with "Add from GitHub", or in the CLI with `/skill add <path>` or by placing the folder in `.cortex/skills/` or `~/.snowflake/cortex/skills/`.
- Once added, Cortex Code invokes the skill automatically when a prompt matches its description; it can also be invoked explicitly.
- The page treats the skill as separate from Neo4j's Cortex Agent integration; the product itself is installed from the Snowflake Marketplace. The page is undated, so when this practice began is not established.

## Verified Quote(s)

**Location reference:** Callout under the "Skills for Cortex Code" heading (first and second quotes); "Verify and use the skill" section (third quote).

> The skill is distributed through the public neo4j-skills repository, not the Snowflake Marketplace.

> Distributing skills through the Marketplace is not currently supported.

> Once it is added, Cortex Code invokes the skill automatically when your prompt matches its description

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** The only located example of an independent tool vendor's actual distribution practice for a Cortex Code skill, and an independent statement that the Marketplace is not a skill channel. Secondary category: Institutional (vendor documentation). It is one case and undated.

**Redundancy check:** Not redundant. Snowflake's own pages describe the mechanisms; this is the only card showing what an outside vendor does with them.

**Perspective category:** Practitioner
