# Source: DynamicData: "Snowflake Well-Architected Framework: The Acid Test"

**Full citation:** Florencia Rottoli (Project Manager, DynamicData). "Snowflake Well-Architected Framework: The Acid Test." DynamicData blog. 2026-10-28.
**URL:** https://dynamicdata.com/blog/snowflake-well-architected-framework-assessment/
**Date accessed:** 2026-12-24
**Evidence level:** 7 (expert opinion from a consultancy; no reported run data)
**Research topic area:** T3 Snowflake Well-Architected Framework: independent practitioner reading of the CoCo assessment skill and its limits

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 5/10 | Consultancy PM, named byline. |
| 2 | Evidence Quality | 4/10 | No real run scores reported. |
| 3 | Currency | 10/10 | Published 2026-10-28. |
| 4 | Intent | 4/10 | Content marketing for services. |
| 5 | Bias & Objectivity | 5/10 | Critical, but sells remediation. |
| 6 | Logic & Coherence | 6/10 | Sound, partly asserted. |
| 7 | Corroboration | 8/10 | Counts match the skill files. |
| 8 | Intellectual Honesty | 6/10 | Uses an illustrative scorecard. |
| 9 | Specificity | 8/10 | Control counts, roles, wording. |
| 10 | Relevance | 10/10 | Directly on the assessment. |

**Score notes:**

- Authority: A named author at a Snowflake services firm; role is project manager, not architect.
- Evidence Quality: The article describes the output format and uses an illustrative scorecard; it reports no actual scores from a run.
- Currency: Published inside the research window.
- Intent: The firm sells the remediation work the article says the tool leaves undone.
- Bias & Objectivity: Scored harder under the bias guard; it is balanced on the tool but has a commercial reason to stress the gap between run and remediation.
- Logic & Coherence: Scored harder under the bias guard; the critiques follow from the skill's design, though severity claims are asserted, not measured.
- Corroboration: Its 67-control total and per-pillar counts (13, 8, 19, 16, 11) match the control YAML files; its role requirement matches SKILL.md.
- Intellectual Honesty: Scored harder under the bias guard; it does not flag that its scorecard is illustrative as clearly as it could.
- Specificity: Gives control counts, forbidden words and the disclaimer.
- Relevance: The only independent write-up found on the skill.

**Score band:** borderline

## Bias Guard Check

- [x] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [ ] Neutral / no strong reaction

## Key Findings

- The assessment covers 67 controls: Security & Governance 13 and Performance 8 fully automated; Reliability 19, Operational Excellence 16 and Cost Optimization 11 include questions a query cannot answer. It runs one subagent per pillar and is quick to run.
- Criticism of the output: findings come back unordered and in one even tone, so a missing resource monitor and an untested DR plan look the same; the skill's wording rules remove severity language.
- Criticism of scope: a single-pillar run can read like a clean bill of health; the assessment reflects the account on the day it runs and says nothing about drift; it does not cover data quality, business definitions held in BI tools, or the context behind the data.
- The two lenses do not appear as separate scores in the assessment; the author treats them as a way to read the results.
- Advice: start with the two automated pillars, run the other three with the owners present, and rerun periodically to compare.

## Verified Quote(s)

**Location reference:** Body of the article: the paragraph on how long a run takes; the paragraph on the neutral tone of findings; the paragraph on prioritising ("findings come back unordered"); the advice section on single-pillar runs.

> The run is a coffee, not a project. The remediation is not, and that distinction gets lost in every demo.

> A missing resource monitor and a DR drill nobody has ever run both show up as an orange dot.

> A Security-only run says nothing about the other four, and it reads a lot like a clean bill of health if you forget that.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** Borderline band, included for a documented reason: it is the only independent practitioner account of the assessment skill found, and its factual claims check out against the primary files. It is the lowest-scoring source that cleared the bar in this track. Its critiques are opinion; it reports no measured error rate. Secondary category: Contrarian.

**Redundancy check:** Adds the user-experience critique (unordered findings, even tone, point-in-time, lens not scored) that no primary source states.

**Perspective category:** Practitioner
