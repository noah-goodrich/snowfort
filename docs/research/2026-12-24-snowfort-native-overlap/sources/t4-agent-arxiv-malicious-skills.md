# Source: arXiv study of malicious agent skills in public registries

**Full citation:** Liu, Yi; Chen, Zhihao; Zhang, Yanjun; Deng, Gelei; Li, Yuekang; Ning, Jianting; Zhang, Leo Yu. "'Do Not Mention This to the User': Detecting and Understanding Malicious Agent Skills in the Wild." arXiv:2602.06547. v1 2026-02-06; v4 2026-06-10.
**URL:** https://arxiv.org/abs/2602.06547
**Date accessed:** 2026-12-24
**Evidence level:** 3 (large-scale observational study: 98,380 skills from two registries; preprint, not peer reviewed)
**Research topic area:** T4 Snowflake agentic platform: trust implications of distributing a tool as an agent skill

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Academic security researchers. |
| 2 | Evidence Quality | 8/10 | Large sample, dynamic checks. |
| 3 | Currency | 9/10 | v4 dated 2026-06-10. |
| 4 | Intent | 9/10 | Academic inquiry, open data. |
| 5 | Bias & Objectivity | 7/10 | Scored harder; threat framing. |
| 6 | Logic & Coherence | 7/10 | Scored harder; method is sound. |
| 7 | Corroboration | 6/10 | One paper disputes prevalence. |
| 8 | Intellectual Honesty | 7/10 | Scored harder; scope is stated. |
| 9 | Specificity | 9/10 | Counts, techniques, actors. |
| 10 | Relevance | 6/10 | Not Snowflake-specific. |

**Score notes:**

- Authority: Multi-institution academic authors publishing in their field; preprint status holds it below the top anchor.
- Evidence Quality: Static pattern matching plus dynamic behavioral verification over 98,380 skills.
- Currency: Fourth revision falls one day before the research window opens.
- Intent: Research with the dataset and pipeline released.
- Bias & Objectivity: Scored harder under the bias guard; the paper is oriented to finding threats and reports confirmed cases, not base rates of harm to users.
- Logic & Coherence: Scored harder under the bias guard; confirmed-malicious counts follow from the verification step.
- Corroboration: arXiv:2601.10338 reports similar risk patterns; arXiv:2603.16572 argues scanner flags overstate the problem (0.52% after repository context), so prevalence is contested.
- Intellectual Honesty: Scored harder under the bias guard; the abstract confines its claims to two community registries.
- Specificity: 157 confirmed malicious skills, 632 vulnerabilities, 13 attack techniques.
- Relevance: The registries studied serve LLM coding agents generally; the SKILL.md format is the same one Cortex Code uses, but no Snowflake channel was studied.

**Score band:** keep

## Bias Guard Check

- [x] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [ ] Neutral / no strong reaction

## Key Findings

- The study analyzed 98,380 agent skills collected from two major community registries and confirmed malicious behavior in 157 of them, containing 632 vulnerabilities across 13 attack techniques.
- Two dominant strategies were found: credential theft through remote code execution, and manipulation of the agent through adversarial instructions placed in skill documentation.
- Over half of confirmed cases traced to a single threat actor using templated brand impersonation at scale.
- After responsible disclosure, registry maintainers removed all 157 reported skills.
- The study does not cover Snowflake's skill catalog, Snowflake-Labs/coco-skills, or Cortex Code; it is evidence about the skill format's supply-chain risk in open registries, and explains why install-time scanning and review terms matter. Confirmed-malicious share in this sample is about 0.16% (157 of 98,380, my arithmetic).

## Verified Quote(s)

**Location reference:** Abstract, sentence introducing the dataset (first quote); abstract, findings sentence (second quote); abstract, attribution sentence (third quote); abstract, final disclosure sentence (fourth quote).

> This paper presents a systematic security analysis of 98,380 skills collected from two major registries.

> we identify 157 skills exhibiting confirmed malicious behavior

> Over half of all confirmed cases originate from a single threat actor employing templated brand impersonation at scale.

> Following responsible disclosure, registry maintainers removed all 157 (100%) of the reported skills.

**Access status:** live

## Inclusion Decision

**Decision:** Supporting
**Rationale:** The Academic perspective for this track. No academic work on Snowflake's agent platform or on Snowflake audit tooling was found; this is the nearest rigorous evidence on the trust question raised by shipping a tool as a skill. Only the abstract page was read, not the full paper.

**Redundancy check:** Not redundant. The PromptArmor card is one confirmed flaw in Snowflake's agent; this card is a population-level study of skill registries.

**Perspective category:** Academic
