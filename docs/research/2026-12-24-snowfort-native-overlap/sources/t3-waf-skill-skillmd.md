# Source: WAF assessment skill definition (SKILL.md)

**Full citation:** Snowflake-Labs. "well-architected-framework-assessment/SKILL.md" (skill title: WAF Assessment). GitHub repository Snowflake-Labs/cortex-code-skills (the repository now presents itself as Snowflake-Labs/coco-skills). Folder first committed 2026-05-28; latest commit 2026-12-15.
**URL:** https://raw.githubusercontent.com/Snowflake-Labs/cortex-code-skills/main/skills/well-architected-framework-assessment/SKILL.md
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored guidance; this is the primary artifact itself, not a description of it)
**Research topic area:** T3 Snowflake Well-Architected Framework: the CoCo assessment skill (how it runs, privileges, output, limits)

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Snowflake-Labs repo, staff authors. |
| 2 | Evidence Quality | 6/10 | Primary artifact, no test data. |
| 3 | Currency | 10/10 | Last commit 2026-12-15. |
| 4 | Intent | 7/10 | Tool instructions, not sales copy. |
| 5 | Bias & Objectivity | 6/10 | Softens severity by design. |
| 6 | Logic & Coherence | 8/10 | Workflow is explicit and ordered. |
| 7 | Corroboration | 8/10 | Matches YAMLs and DynamicData. |
| 8 | Intellectual Honesty | 8/10 | Says it is not a full audit. |
| 9 | Specificity | 9/10 | Names roles, files, SQL, scoring. |
| 10 | Relevance | 10/10 | Is the thing under study. |

**Score notes:**

- Authority: The file lives in the Snowflake-Labs GitHub organization and its commits are by `sfc-gh-` accounts, though the repository README labels the collection community-contributed.
- Evidence Quality: It is the executable definition of the skill, so it is the best evidence of what the skill is told to do, but it carries no accuracy or reproducibility data.
- Currency: The folder was changed on 2026-12-15, nine days before access.
- Intent: The text instructs an agent; it does not argue for adoption.
- Bias & Objectivity: The wording rules forbid severity words and red indicators, which is a deliberate framing choice that tilts how findings read.
- Logic & Coherence: Connection check, edition detection, pillar selection, parallel subagents, merge, present, optional export follow in order.
- Corroboration: The five control YAML files and the DynamicData write-up agree on roles, pillar split and the 67-control total.
- Intellectual Honesty: A mandatory disclaimer states the limits and that model choice changes results.
- Specificity: Exact function call for edition detection, exact file paths, exact scoring formula.
- Relevance: Directly answers how the native WAF assessment runs.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The skill needs an active connection as ACCOUNTADMIN or a role that can read SNOWFLAKE.ACCOUNT_USAGE; the file names no narrower database role and does not mention the "built-in Snowflake Database Roles" that the June 2026 blog describes.
- All five pillars are active. Security & Governance and Performance are fully automated; Operational Excellence, Reliability and Cost Optimization mix automated SQL checks with manual questions put to the user.
- Scoring is per control, not per check, on a three-tier scale (On Track / Needs Improvement / Needs Attention); overall score is controls on track divided by total controls. An LLM subagent per pillar runs the SQL and grades each control "holistically" against YAML thresholds.
- Output is an inline CoCo report (metric cards, bar charts, tables) plus an optional single self-contained HTML file built from `assets/waf_report_template.html`.
- Stated limits: the required disclaimer says the report is not a comprehensive audit and that results may vary with the model. The file has no version field, no read-only guarantee, and no mention of lenses, AI governance, Iceberg or Blueprint Manager. Edition is detected with `SYSTEM$BOOTSTRAP_DATA_REQUEST('ACCOUNT')`, falling back to asking the user.

## Verified Quote(s)

**Location reference:** "Prerequisites" section (first bullet); Workflow > Step 2 > 2b, the Current state note under Manual question details; 3c. Overall Score (metric card), Scoring note block; the required disclaimer text in the presentation step; "Output" section (second bullet); wording rules in the presentation rules.

> Active Snowflake connection with `ACCOUNTADMIN` role (or role with access to `SNOWFLAKE.ACCOUNT_USAGE`)

> Security & Governance and Performance have no manual checks (all type: automated).

> The overall score = controls on track / total controls.

> it is not a comprehensive audit. Results may vary based on the model chosen by the user.

> Single self-contained HTML report file (no sibling files)

> Never use "critical", "high-risk", "danger", "failure", "violation", or "urgent" in any user-facing text

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary artifact for the central question of this track. It establishes privileges, run mechanics, scoring, output and self-declared limits without relying on any marketing description. Quotes were returned by the fetch tool in short passages; the raw file was not viewed unmediated, so a verifier should re-check them in place.

**Redundancy check:** Not redundant. The control YAML cards give the per-pillar checks; this card gives the orchestration, privileges, scoring and disclaimer that the YAMLs do not.

**Perspective category:** Institutional
