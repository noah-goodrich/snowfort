# Source: coco-skills repository README (distribution, licence, support stance)

**Full citation:** Snowflake-Labs. "README.md." GitHub repository Snowflake-Labs/cortex-code-skills (the README's own install links use the name Snowflake-Labs/coco-skills). 235 commits on main at access; no dated release.
**URL:** https://raw.githubusercontent.com/Snowflake-Labs/cortex-code-skills/main/README.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored guidance; primary artifact)
**Research topic area:** T3 Snowflake Well-Architected Framework: how the WAF assessment skill is distributed, versioned, licensed and supported

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Snowflake-Labs repo README. |
| 2 | Evidence Quality | 5/10 | Statements of policy only. |
| 3 | Currency | 9/10 | Reflects Dec 2026 relicense. |
| 4 | Intent | 7/10 | Open tool docs, mild promotion. |
| 5 | Bias & Objectivity | 7/10 | Discloses no guarantee. |
| 6 | Logic & Coherence | 8/10 | Clear install and sync steps. |
| 7 | Corroboration | 8/10 | Commit log confirms relicense. |
| 8 | Intellectual Honesty | 8/10 | Disclaims correctness. |
| 9 | Specificity | 7/10 | Exact prompts; no versions. |
| 10 | Relevance | 8/10 | Distribution and support facts. |

**Score notes:**

- Authority: Repository owner's own description of the collection.
- Evidence Quality: It asserts policy (licence, review, support stance); nothing is measured.
- Currency: The Apache 2.0 statement matches a 2026-12-02 commit.
- Intent: Documentation for an open repository, with links to the product page.
- Bias & Objectivity: It states plainly that correctness, completeness and security are not guaranteed.
- Logic & Coherence: Install, sync and invoke steps are consistent.
- Corroboration: The folder commit log shows "Relicense all skills and plugins to Apache 2.0 (#135)" on 2026-12-02.
- Intellectual Honesty: The disclaimer is prominent.
- Specificity: Gives the exact natural-language install and sync prompts but no version numbers.
- Relevance: Establishes that the WAF skill is not a supported product feature.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The repository describes itself as a curated collection of Agent Skills for Cortex Code, labels the skills community-contributed "for educational and reference use", and says Snowflake reviews pull requests but cannot guarantee correctness, completeness or security.
- Licence is Apache 2.0 for all skills and plugins, with the licence file inside each skill folder, not at the repository root.
- Distribution is by asking CoCo to install from the GitHub URL (whole repository or one skill path); updates come from the prompt "Sync my skills". There is no package registry, release tag or version number in the README.
- The README's featured list does not name `well-architected-framework-assessment`, though the skill folder exists in `skills/`. The skill is not in the CoCo bundled-skills list in the product docs either, so it must be installed separately.
- Most skills need an active Snowflake connection set through `cortex connections set <name>`.

## Verified Quote(s)

**Location reference:** Disclaimer section ("## Disclaimer", near the end of the README); the licence line in the authoring/contributing section; the install instructions section.

> These skills are contributed by the community for educational and reference use.

> Snowflake reviews PRs before merging but cannot guarantee correctness, completeness, or security.

> Apache 2.0 for all skills and plugins.

> Sync my skills

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Settles the open-source, distribution and support questions for the WAF skill from the owner's own text. It also shows a tension with the marketing blog, which presents the skill as a framework feature.

**Redundancy check:** Not redundant. The SKILL.md card has no licence or support statement; this card supplies both.

**Perspective category:** Institutional
