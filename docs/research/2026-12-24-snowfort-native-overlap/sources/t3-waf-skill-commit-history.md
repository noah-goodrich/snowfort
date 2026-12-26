# Source: Commit history of the WAF assessment skill folder

**Full citation:** Snowflake-Labs. "History for skills/well-architected-framework-assessment" (commit log). GitHub repository Snowflake-Labs/cortex-code-skills (now presented as Snowflake-Labs/coco-skills). Four commits, 2026-05-28 to 2026-12-15.
**URL:** https://github.com/Snowflake-Labs/cortex-code-skills/commits/main/skills/well-architected-framework-assessment
**Date accessed:** 2026-12-24
**Evidence level:** 4 (primary record: version-control log of the vendor artifact)
**Research topic area:** T3 Snowflake Well-Architected Framework: versioning of the assessment skill and what changed since 2026-06-11

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Git log of the owning repo. |
| 2 | Evidence Quality | 8/10 | Timestamped, immutable record. |
| 3 | Currency | 10/10 | Latest entry 2026-12-15. |
| 4 | Intent | 9/10 | Record keeping, no persuasion. |
| 5 | Bias & Objectivity | 9/10 | Factual log. |
| 6 | Logic & Coherence | 8/10 | Ordered, self-consistent. |
| 7 | Corroboration | 8/10 | PR #140 and README agree. |
| 8 | Intellectual Honesty | 7/10 | Terse; no rationale given. |
| 9 | Specificity | 8/10 | Dates, PR numbers, authors. |
| 10 | Relevance | 9/10 | Dates the in-window changes. |

**Score notes:**

- Authority: The log belongs to the repository that ships the skill.
- Evidence Quality: Commit records are dated and attributable.
- Currency: Covers the whole research window to nine days before access.
- Intent: A log has no argument to make.
- Bias & Objectivity: Messages are descriptive.
- Logic & Coherence: Four entries in date order.
- Corroboration: PR #140's page and the README's Apache 2.0 line match two of the entries.
- Intellectual Honesty: Messages do not explain why the relicense happened or what the prior licence was.
- Specificity: Each entry has a date, message and author handle.
- Relevance: It is the only dated record of how the skill evolved.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- The skill was added on 2026-05-28 (PR #41), which is before the research window; it is baseline, not a new in-window release.
- In-window changes are three: a publish trigger on 2026-07-08, a relicense of all skills and plugins to Apache 2.0 on 2026-12-02 (PR #135), and an update of OPEX-10, OPEX-11 and OPEX-15 for DCM Projects on 2026-12-15 (PR #140).
- The skill has had only one content change to its controls in roughly seven months; there are no version tags, so the commit date is the only version identifier.
- Commits are authored by `sfc-gh-` accounts with `snowflake-coco` as co-author on two, which indicates Snowflake staff maintain it and that the agent itself is used to write it.
- The log does not state what licence applied before 2026-12-02.

## Verified Quote(s)

**Location reference:** Commit list for the folder, entries dated May 28, 2026; Dec 2, 2026; and Dec 15, 2026.

> Add well-architected-framework-assessment skill (#41)

> Relicense all skills and plugins to Apache 2.0 (#135)

> WAF assessment: update OPEX-10/11/15 for DCM Projects (#140)

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Supplies the dates the window analysis depends on and shows the pace of change of Snowflake's own checker.

**Redundancy check:** Not redundant. No other card dates the skill's creation, relicense and control change. PR #140's page was read for detail but not carded separately, since this log plus the operational excellence YAML card cover it.

**Perspective category:** Institutional
