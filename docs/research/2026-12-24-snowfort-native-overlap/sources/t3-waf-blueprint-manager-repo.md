# Source: Blueprint Manager repository

**Full citation:** Snowflake-Labs. "blueprint-manager" (repository README and tree). GitHub. Initial "blueprint-manager 1.0" commit 2026-02-27; latest visible commit 2026-11-04. Copyright (c) 2026 Snowflake Inc.
**URL:** https://github.com/Snowflake-Labs/blueprint-manager
**Date accessed:** 2026-12-24
**Evidence level:** 4 (vendor-authored guidance; primary artifact)
**Research topic area:** T3 Snowflake Well-Architected Framework: Blueprint Manager, what it generates and for which scenarios

## Credibility Scores

| # | Dimension | Score | Justification |
|---|-----------|-------|---------------|
| 1 | Authority | 8/10 | Snowflake-Labs repo, Snowflake Inc. |
| 2 | Evidence Quality | 6/10 | Primary artifact, no outcomes. |
| 3 | Currency | 9/10 | Content update 2026-11-04. |
| 4 | Intent | 6/10 | Tool docs with adoption aim. |
| 5 | Bias & Objectivity | 6/10 | No trade-offs discussed. |
| 6 | Logic & Coherence | 8/10 | Clear command workflow. |
| 7 | Corroboration | 7/10 | Blog and event page agree. |
| 8 | Intellectual Honesty | 5/10 | No limits or support terms. |
| 9 | Specificity | 8/10 | Commands, paths, outputs. |
| 10 | Relevance | 9/10 | Is the tool under study. |

**Score notes:**

- Authority: Owned by Snowflake Inc. under the Snowflake-Labs organization.
- Evidence Quality: Shows what the tool does but gives no evidence of results in real accounts.
- Currency: Four content updates fall inside the research window (2026-07-01, 2026-07-21, 2026-08-27, 2026-11-04).
- Intent: Documentation that also promotes the guided approach.
- Bias & Objectivity: The README does not discuss when a blueprint is the wrong fit.
- Logic & Coherence: List, describe, build, validate, render is a coherent flow.
- Corroboration: The June 2026 blog and a May 2026 Snowflake session page describe the same SQL-plus-documentation output.
- Intellectual Honesty: No support statement and no limits; the licence file disclaims warranty.
- Specificity: Slash commands, output paths and the QUERY_TAG wrapping are stated.
- Relevance: Directly answers what Blueprint Manager generates.

**Score band:** keep

## Bias Guard Check

- [ ] I agree with this source's conclusions → scored harder on dims 5, 6, 8
- [ ] I disagree with this source's conclusions → scored more generously on dims 5, 6, 8
- [x] Neutral / no strong reaction

## Key Findings

- Blueprint Manager generates ready-to-run SQL or Terraform plus Markdown documentation of the decisions made (optional PDF), from a guided question-and-answer flow run inside Cortex Code through the `$blueprint-builder` and best-practices skills. It builds and configures; it is not an assessment or scoring tool.
- Blueprint folders visible in the repository tree at access: `account-creation`, `data-product-setup`, `disaster-recovery`, `platform-foundation-setup`, `rbac-hardening`. The README itself names only `platform-foundation-setup`. The tree listing ended with "View all files", so the list may be incomplete.
- The `rbac-hardening` blueprint (its `meta.yaml`, a sub-page of this repository) is a repeatable workflow whose first task is a read-only RBAC assessment: audit role hierarchy, audit privilege grants, audit stale access; later tasks harden privileges and create monitoring views, alerts and an access review report. It needs SECURITYADMIN or ACCOUNTADMIN and IMPORTED PRIVILEGES on the SNOWFLAKE database.
- The repository is source-available, not open source. Its LICENSE file (sub-page) ties use to the Snowflake service agreement and prohibits copying, derivative works and redistribution of the skills.
- The README does not mention the Well-Architected Framework or assessment findings; the link between WAF findings and blueprints is made only in the marketing blog. Generated SQL is described as idempotent and is wrapped in QUERY_TAG set and unset pairs.

## Verified Quote(s)

**Location reference:** Repository description line (About); README "How does it work?" section; README "5. Execute the generated code" section; README "License" section.

> Build your Snowflake environment with confidence using expert-backed, guided blueprints.

> Blueprints run inside Cortex Code via the $blueprint-builder skill and the $best-practices-skill.

> The SQL is idempotent — safe to run multiple times.

> This repo is source-available and licensed under these terms.

**Access status:** live

## Inclusion Decision

**Decision:** Core
**Rationale:** Primary source for what Blueprint Manager is and is not. Findings three and four draw on two sub-pages of the same repository (`blueprints/rbac-hardening/meta.yaml` and `LICENSE`) and on the commits page for dates; the verbatim quotes above are from the repository front page and README only.

**Redundancy check:** Not redundant. The blog describes Blueprint Manager in one paragraph; this is the artifact.

**Perspective category:** Institutional
