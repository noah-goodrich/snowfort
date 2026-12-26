# Source: Snowflake-Labs/coco-skills community skill repository (README)

**Full citation:** Snowflake-Labs. "coco-skills" (README: curated collection of Agent Skills for Cortex Code). GitHub repository Snowflake-Labs/coco-skills (formerly presented as cortex-code-skills). 235 commits on main, 72 stars, 57 forks at access; read 2026-12-24.
**URL:** https://github.com/Snowflake-Labs/coco-skills
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-hosted repository README; primary for the contribution channel and its terms)
**Research topic area:** T4 Snowflake agentic platform: how third parties publish and install Cortex Code skills; trust terms

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 7/10 | Snowflake-Labs org, community content. |
| 2 | Evidence Quality | 6/10 | Primary artifact, no usage data. |
| 3 | Currency | 10/10 | Active repo at access date. |
| 4 | Intent | 7/10 | Open-source collection. |
| 5 | Bias & Objectivity | 7/10 | Carries a plain disclaimer. |
| 6 | Logic & Coherence | 7/10 | README index lags the folders. |
| 7 | Corroboration | 8/10 | Docs and skills.sh point here. |
| 8 | Intellectual Honesty | 8/10 | Disclaims correctness, security. |
| 9 | Specificity | 8/10 | Layout, license, rules stated. |
| 10 | Relevance | 9/10 | The third-party skill channel. |

**Score notes:**

- Authority: Hosted in the Snowflake-Labs GitHub organization, but the README itself labels the content community-contributed.
- Evidence Quality: It is the channel itself; it carries no install or usage figures beyond stars and forks.
- Currency: 235 commits on main and open pull requests at the access date.
- Intent: An open collection under Apache 2.0, with an indirect interest in CoCo adoption.
- Bias & Objectivity: The disclaimer limits what Snowflake vouches for.
- Logic & Coherence: The README catalog lists eleven skills while the `skills/` folder listing shows thirty-three, so the index is incomplete.
- Corroboration: The bundled-skills docs page points to this repository; the skills.sh registry lists skills sourced from it.
- Intellectual Honesty: It states that Snowflake cannot guarantee correctness, completeness or security.
- Specificity: Gives the folder layout, the per-skill LICENSE requirement and the excluded content categories.
- Relevance: It is the one Snowflake-run public place where an outside party can publish a CoCo skill.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Third parties publish by pull request; each skill is a folder with a required SKILL.md and Apache 2.0 LICENSE, with `references/` and `scripts/` described as first-class. Users install by asking CoCo to install the repository or a single skill path; CoCo clones, caches and registers it.
- Snowflake reviews pull requests before merging but does not guarantee correctness, completeness or security, and labels the skills as community contributions for educational and reference use.
- The repository's `skills/` folder (github.com/Snowflake-Labs/coco-skills/tree/main/skills) listed 33 skills at access, including `well-architected-framework-assessment`; the README's own catalog table did not list that skill. The skills.sh registry page for it showed "First seen Jun 1, 2026" and 29 installs (a pre-window baseline date and a small install count; both from skills.sh, not this page).
- The contribution rules exclude some high-risk categories; the fetch summary reported "automated security checking or exploitation of code" among them. How that rule applies to a read-only configuration audit skill is not stated.
- Repository traction at access: 72 stars, 57 forks, 2 open issues, 2 open pull requests.

## Verified Quote(s)

**Location reference:** README "Install these skills" section (first quote); "Contributing / Authoring a skill" guidance (second quote); "Disclaimer" section (third and fourth quotes).

> CoCo will clone, cache, and register every skill in this repo.

> Apache 2.0 for all skills and plugins.

> These skills are contributed by the community for educational and reference use.

> Snowflake reviews PRs before merging but cannot guarantee correctness, completeness, or security.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Shows the actual public distribution channel for CoCo skills, its acceptance terms and its level of traction, and confirms that a Well-Architected assessment skill already sits in it. The deep content of that skill is carded by track T3 (t3-waf-skill-skillmd.md and the t3-waf-controls cards); this card does not repeat it.

**Redundancy check:** Not redundant with the T3 cards, which describe what the WAF skill does. This card covers the channel: who can publish, on what terms, with what vouching.

**Perspective category:** Institutional
