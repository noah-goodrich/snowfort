Generated: 2026-12-24

# Snowfort and Snowflake's native features: what to drop, what to keep, and whether to go agentic

## Glossary

- **WAF (Well-Architected Framework)**: Snowflake's published checklist for running an account well. It has five pillars: security and governance, operational excellence, reliability, performance, and cost.
- **Snowfort**: the open-source tool under review. It connects to a Snowflake account, runs 164 checks, and prints a 0-100 score with an A-F grade.
- **Rule**: one Snowfort check with an ID such as `SEC_002` or `COST_013`.
- **Deterministic**: the same account state always gives the same answer. A Python rule is deterministic. An AI model reading query results and deciding a grade is not.
- **CI gate**: an automated step that blocks a code change when a check fails.
- **CoCo (Cortex Code)**: Snowflake's AI coding agent. It runs in a terminal (CLI), a desktop app, and inside Snowsight (the Snowflake web UI).
- **Skill**: a folder of instructions (`SKILL.md`) plus optional SQL and scripts that teaches CoCo how to do one job.
- **Plugin**: a bundle for CoCo CLI and Desktop that can carry skills, commands and MCP servers. Snowsight does not support plugins.
- **MCP server**: a small service that offers tools to an AI agent over a standard protocol (Model Context Protocol).
- **Native App**: a packaged application a customer installs inside their own Snowflake account, usually from the Marketplace.
- **Trust Center**: Snowflake's built-in security scanner and findings list.
- **ACCOUNT_USAGE**: Snowflake's built-in views of account history and settings. Most audit checks read them.

## Recommendation

Blind review: design-reviewed: contested. Two rounds ran. Both returned "revise".

Blind review did not uphold this recommendation after one revision; treat it as contested.

**Round 1. Verdict: revise.** Strongest objection (from the reviewer's strongest_objection field):

> Step 2 is sold as a cheap test of the agent question, but as scoped it cannot return an answer. Snowflake's plugin docs describe no install count that an author can see for a GitHub-installed plugin, the trigger "real installs" has no number, instrument or date, and the closest comparable, Snowflake's own blog-promoted WAF skill, shows 29 installs on skills.sh about seven months after it first appeared. Snowfort also already has an agent door: three CoCo skills that shell out to the CLI, one of which already runs `scan --manifest` and emits remediation SQL, and nobody looked at whether those are used. The proposed MCP tools (run a scan, list findings, explain a rule, return remediation SQL) map one-to-one onto existing CLI commands, and the wrapper breaks two documented CoCo limits out of the box: a 60-second default tool timeout against a 2-5 minute cold scan, and a 50 KB tool-result cap against a full manifest. Take the unmeasurable experiment away and D is option A. The same "ship as a CoCo MCP Skill" decision was recorded on 2026-06-12, and neither the tier field nor the MCP server was built. The direction is right; step 2 has to become a test that can fail, or the choice should be named A.

How the recommendation responds: the current text does not give the Phase 2 test a demand metric, threshold or date, but it already defers any MCP server until a scan is shown to fit inside a tool call, folds the three loose skills into one plugin, states that D stops at Option A if the test fails, and records the 2026-06-12 decision that was never built (Prior Work).

**Round 2. Verdict: revise.** Strongest objection (from the reviewer's strongest_objection field):

> The step 2 experiment has swapped one failure for its mirror image: round 1's test could not fail, and this one, by its own text, is expected to miss, on a threshold anchored to a number that does not measure what it is compared with. The "29 installs" for Snowflake's WAF skill is the skills.sh counter, which skills.sh says is "powered by anonymous telemetry data from the skills CLI" (`npx skills add`). CoCo's own install path (ask CoCo to install the repo, which it clones and registers) never touches that counter, and the same repo shows about 72 stars and 57 forks. Against that anchor the plan measures unique GitHub cloners (bot-inflated, double-counted when 14-day windows are added up, and unproven to move at all on a `cortex plugin install`) plus reactions on a pinned discussion (which need no run), names no promotion step, and then makes a miss binding and closes agent work. A result predicted in advance, read off an uncalibrated instrument, and blind to whether anyone was told the plugin exists cannot decide between D and A. Meanwhile the one falsifiable question about the door is answerable today and is left as an open gap: CoCo's documented bash tool timeout is 2 minutes by default and 10 minutes at most, and Snowfort's own skill docs put a cold scan at 2 to 5 minutes.

How the recommendation responds: the current text does not answer this; it still cites the 29-install skills.sh figure as its only demand datum (Honest limits, TF8) and names no calibrated instrument or promotion step, although its Phase 2 test does check that a scan returns before the tool call times out, and it already lists the `--persist` read-only Snowsight skill as the first follow-up if users ask.

**Recommended: Option D, "One engine, two doors", with a scope constraint.**

In plain words: keep Snowfort's Python rule engine as the only thing that decides a grade, cut the rules Snowflake now does well itself, fix the rules that are broken or about to break, and add a second way in so a person using CoCo can ask for the same grade the CI job gets. Do not rewrite Snowfort as an AI-graded skill, and do not build a Native App in this round.

**Answer to question 1 (drop, defer, fix, keep).** 12 of 164 rules should be dropped (11 because Snowflake now covers them, 1 because the view it reads is going away), 28 should be demoted to "informational" until a native feature finishes rolling out or is confirmed switched on, about 7 are internal duplicates to merge, and the rest stay. A fix list of roughly 25 items applies whichever option is chosen. The table and bullets below give the detail.

**Answer to question 2 (agentic tool for Cortex).** In addition to the CLI, not instead of it. The one thing Snowflake's own WAF skill cannot do is give the same answer twice: its own text says results "may vary based on the model chosen by the user" ([t3-waf-skill-skillmd](sources/t3-waf-skill-skillmd.md)). If Snowfort became a skill that lets the model grade, it would give up its only clear difference and compete with Snowflake's free skill on Snowflake's home ground.

**Scope constraint.**

- The Python engine is the only grader. The model may explain and rank findings. It never decides pass or fail.
- Phase 1 is pruning and fixes only. No new agent code until Phase 1 is merged.
- Phase 2 is one CoCo plugin for CLI and Desktop that wraps the existing `snowfort` command through skills. It replaces the three loose skill folders that exist today.
- An MCP server is built only after a measured test shows a scan fits inside an agent tool call. The current skill notes say a cold scan takes 2 to 5 minutes (inventory note 13).
- Out of scope this round: Native App, Trust Center extension, Snowflake-managed MCP server, any Snowsight skill, and any auto-fix command.

**What changes, before and after (counts are approximate, from reading the source cards, not from a code change):**

| Measure           | Today          | After (D, scoped)    |
|-------------------|----------------|----------------------|
| Registered rules  | 164            | about 145            |
| Scored rules      | 164            | about 117            |
| Informational     | 0              | 28                   |
| Ways to run it    | CLI            | CLI, CI, CoCo plugin |
| Who grades        | Python engine  | Python engine        |
| Agent pieces      | 3 loose skills | 1 plugin, 2 skills   |

**A concrete example.** Today an engineer runs `snowfort audit scan` and gets a grade. A second engineer who lives in CoCo has to know Snowfort exists, install it with pip, and find one of three skill folders. After the change, that second engineer installs one plugin, types "grade this account against the Well-Architected Framework" in CoCo, and the plugin's skill runs the same `snowfort audit scan --manifest` the CI job runs. Both people see the same score, because the same engine produced it. CoCo then explains the top findings in plain language.

### Capability disposition

The per-rule verdicts come from the capability map in [README.md](README.md), section 3. The two files use different words for different things: a README verdict says how much Snowflake overlaps a rule, and a disposition here says what to do with the rule.

**Reconciled on 2026-12-26.** This document was first drafted without the README and listed about 31 drops and 13 deferrals. Its lists now follow the README map. Both blind reviews ran before this change and did not see the new counts.

**Fact-checked and corrected on 2026-12-26.** All 56 source cards this document cited at the time were checked against their live pages, except one that refuses automated reads. About 25 statements were corrected or narrowed. One changed a decision: `SEC_007`, `SEC_032` and `COST_047` moved from drop to defer. See rounds 4 and 5 in [verification-report](verification-report.md).

| README verdict  | Rules | What this document does               |
|-----------------|-------|--------------------------------------|
| DUPLICATE-DROP  | 14    | Drop 11; defer 3                     |
| DUPLICATE-DEFER | 54    | Defer 25; keep or fix 29             |
| CONFLICT        | 4     | Fix 4                                |
| COMPLEMENT      | 71    | Keep or fix 70; drop 1 (`COST_020`)  |
| UNIQUE          | 21    | Keep 21                              |

The 29 DUPLICATE-DEFER rules that stay scored are ones where the native feature is weaker or gives only an account-wide number: `SEC_003`, `SEC_017`, `SEC_030`, `GOV_033`, `COST_002`, `COST_034`-`COST_036`, `PERF_001`-`PERF_008` plus `PERF_003_SMART`, `PERF_011`, `PERF_013`, `PERF_020`, `PERF_021`, `OPS_001`-`OPS_003`, `OPS_005`-`OPS_007`, `CORTEX_001`, `CORTEX_004`.

| Rule group                 | Native verdict | Disposition |
|----------------------------|----------------|-------------|
| MFA, service passwords     | Covered well   | Drop        |
| Dormant users, brute force | Opt-in package | Defer       |
| Storage and MV waste       | Covered well   | Drop        |
| AISQL view check           | View retiring  | Drop        |
| Large exports              | Covered Ent+   | Defer       |
| Thin network check         | Unproven       | Defer       |
| PII content sampling       | Covered Ent+   | Defer       |
| Cortex spend alarms        | Partial        | Defer       |
| Cortex text-match rules    | Opt-in, preview| Defer       |
| CIS-style presence checks  | Covered if on  | Defer       |
| Name-based PII tagging     | Covered Ent+   | Defer       |
| Data-quality coverage      | Preview        | Defer       |
| Adaptive Warehouse clashes | Conflict       | Fix         |
| QAS eligibility            | Conflict       | Fix         |
| Warehouse sizing           | Partial        | Fix         |
| Spill, queue, pruning      | Partial        | Fix         |
| Cluster keys               | Partial        | Fix         |
| Cortex function names      | Breaking       | Fix         |
| IaC drift                  | Partial        | Fix         |
| Pillar names               | Conflict       | Fix         |
| RBAC shape                 | Not covered    | Keep        |
| Masking and row policies   | Not covered    | Keep        |
| Reliability                | Thin, manual   | Keep        |
| Operations per object      | Account-only   | Keep        |
| Offline static checks      | Not covered    | Keep        |
| "Is the control on" checks | Not covered    | Keep        |

**Drop (12 rules). Snowflake does it, or the rule can no longer work.** Retire the 11 native-covered rules only after a side-by-side run on one account: the native features exist, but nobody has measured how well they detect.

- `SEC_002`, `SEC_006`, `SEC_011`, `SEC_016` (MFA, service-user passwords, password-only users). Snowflake is blocking password-only sign-in for human users, in a rollout documented for August to October 2026 (completion not confirmed), and the always-on, free Security Essentials package checks MFA ([t1-sec-mfa-password-deprecation](sources/t1-sec-mfa-password-deprecation.md), [t1-sec-trust-center-overview](sources/t1-sec-trust-center-overview.md)).
- `COST_007`, `COST_012`, `COST_013`, `COST_014`, `COST_015`, `COST_039`, `COST_040` (unused tables, short-lived permanent tables, unused materialized views, clustering and search-optimization cost, cold storage). Snowsight's Cost Insights names nine insights that match these closely and adds an estimated saving ([t2-ops-cost-insights-docs](sources/t2-ops-cost-insights-docs.md)).
- `COST_020` (AISQL adoption). This is the one drop that does not rest on native cover. The rule fires when `CORTEX_AISQL_USAGE_HISTORY` cannot be read, and Snowflake lists that view as slated for deprecation on 2027-01-15 ([AI cost management](https://docs.snowflake.com/en/user-guide/snowflake-cortex/governance-and-availability/ai-cost-management-and-governance), checked 2026-12-26). Once the view is gone, the rule would fire on every account. Its replacement view is already read by `COST_016`-`COST_019`.

**Defer (28 rules, demote to informational, revisit by mid-2027).**

- Cortex spend alarms: `COST_016`, `COST_019`, `COST_021`, `COST_023`, `COST_025`, `COST_027`, `COST_031`, `COST_033`, `COST_042`, `COST_044`. Per-user quotas are GA and can be set to block AI access at the limit, cost anomaly detection is always on, and budgets now cover more AI services ([t2-ops-rn-10-29-quotas-anomaly-monitors](sources/t2-ops-rn-10-29-quotas-anomaly-monitors.md), [t2-ops-cost-anomalies-docs](sources/t2-ops-cost-anomalies-docs.md), [t2-ops-rn-feature-updates-2026](sources/t2-ops-rn-feature-updates-2026.md)). Not a drop yet: blocking is described for AI access only, the edition is not stated, and tag-scoped anomaly monitors are in preview.
- `CORTEX_002`, `CORTEX_003`, `CORTEX_005`, `CORTEX_006` (guess at AI usage by matching query text). Snowflake now records an `agent_type` column in query history and has an AI Governance page listing every agent ([t2-ops-rn-feature-updates-2026](sources/t2-ops-rn-feature-updates-2026.md), [t1-sec-ai-governance-page](sources/t1-sec-ai-governance-page.md)). The text-matching is fragile, but the page is still in preview and the AI Security package is opt-in and billed.
- `SEC_007`, `SEC_032`, `COST_047` (dormant users, brute force, inactive users with grants). For the first two, the matching scanners (dormant sign-ins and authentication failures) are in the Threat Intelligence package, which is off by default ([t1-sec-trust-center-overview](sources/t1-sec-trust-center-overview.md)). No native scanner was found for `COST_047`; it overlaps the dormant sign-in scanner only in part. Their thresholds were not compared with Snowfort's. These three were listed as drops until the 2026-12-26 fact-check found the package was wrongly named as Security Essentials.
- `SEC_034` (large exports). The Data Security package (GA 2026-10-26) flags anomalous unloads and data movement policies (GA 2026-08-19) can block them, but the package is opt-in and billed and the policies need Enterprise Edition ([t1-sec-trust-center-overview](sources/t1-sec-trust-center-overview.md), [t1-sec-data-movement-policies](sources/t1-sec-data-movement-policies.md)).
- `SEC_014` (thin private-connectivity check). Security Essentials checks for an account network policy, but no card shows it testing for open address ranges.
- `GOV_034` (samples column values for PII; off by default). Native sensitive data classification has an AI mode that the release index lists as GA on 2026-12-07. It needs Enterprise Edition, and the docs page does not say whether it samples values the way this rule does ([t1-sec-sensitive-data-classification](sources/t1-sec-sensitive-data-classification.md)). It is also the only Snowfort rule that reads customer rows.
- `SEC_012`, `SEC_013`, `SEC_015`, `SEC_031` (presence checks, most of which the CIS scanner package also runs). The CIS package is off by default and costs serverless credits; one practitioner recommends turning it off for that reason ([t1-sec-tspannhw-trust-center-cost](sources/t1-sec-tspannhw-trust-center-cost.md)). Rule of thumb: when the package is on, show the rule as a pointer to Trust Center; when it is off, keep scoring it.
- `GOV_004`, `GOV_031` (guess sensitive columns from their names). Native classification reads the data instead of the name, but needs Enterprise Edition, and no accuracy figures are published.
- `OPS_011` (data metric function coverage). The native data quality dashboard is in preview ([t2-ops-dq-dashboard-dec14-rn](sources/t2-ops-dq-dashboard-dec14-rn.md)).
- `COST_006` (underused warehouse). Partly covered by Cost Insights and by Adaptive Warehouses.
- All Snowflake-hosted packaging (Native App, Trust Center extension, managed MCP server). See Option C.

**Fix (needed whichever option is chosen).**

- The `--cortex` summary still calls `SNOWFLAKE.CORTEX.COMPLETE`, and `COST_043` checks six legacy function signatures. Move both to the `AI_*` names (inventory notes 5 and 6).
- Check every rule that reads `ACCESS_HISTORY` for the `invoker_identity` column, which a behavior change replaces with `agents_info`. That change is in the 2026_07 bundle ([t1-sec-bcr-2026-07-bundle](sources/t1-sec-bcr-2026-07-bundle.md)). Re-test the RBAC rules against BCR-2438, which applies user grants regardless of secondary roles; it is in the [2026_08 bundle](https://docs.snowflake.com/en/release-notes/bcr-bundles/2026_08_bundle), disabled by default.
- Make the four conflicting rules (`COST_001`, `COST_005`, `COST_010`, `PERF_023`) and the sizing rules (`COST_034`-`COST_036`, `PERF_006`-`PERF_008`, `PERF_020`) skip Adaptive Warehouses, where size, clusters and suspend can no longer be set, and add one new check for `QUERY_THROUGHPUT_MULTIPLIER = 0`, which means uncapped ([t2-ops-adaptive-compute-docs](sources/t2-ops-adaptive-compute-docs.md), [t2-ops-revefi-adaptive-review](sources/t2-ops-revefi-adaptive-review.md)). Do not tell users to move to Adaptive: three practitioner write-ups found it is not always cheaper ([t2-ops-select-adaptive-vs-gen1](sources/t2-ops-select-adaptive-vs-gen1.md), [t2-ops-devto-adaptive-etl-revert](sources/t2-ops-devto-adaptive-etl-revert.md)).
- Rebase `PERF_002`-`PERF_005` on the `QUERY_INSIGHTS` view where it exists, and keep Snowfort's value as the account-level roll-up with a pass or fail ([t2-ops-query-insights-docs](sources/t2-ops-query-insights-docs.md)).
- Make `PERF_001` and `PERF_011` skip tables using `CLUSTER BY AUTO` ([t2-ops-optima-clustering-key-selection-ga](sources/t2-ops-optima-clustering-key-selection-ga.md)).
- Teach `OPS_009`, `OPS_015`, `OPS_016` about DCM Projects, which Snowflake's own skill now calls the "native declarative option" ([t3-waf-skill-commit-history](sources/t3-waf-skill-commit-history.md)). Teach `REL_005` about Optimized Refresh and RPO Assurance; RPO Assurance needs Business Critical Edition and the account team to turn it on ([t2-ops-optimized-refresh-rpo-docs](sources/t2-ops-optimized-refresh-rpo-docs.md)).
- Pillar names conflict with Snowflake's. Snowfort scores six pillars plus a stray "Other" for `CORTEX_*`; Snowflake has five pillars and two lenses ([t3-waf-blog-2026-update](sources/t3-waf-blog-2026-update.md); the page refuses automated reads, so this rests on search excerpts). Fold Governance into Security and Governance and tag the Cortex rules as the AI governance lens.
- Merge internal duplicates (candidate groups are in inventory note 10; the count of about 7 is an estimate, not a final list), add a `native_equivalent` and `tier` field to rule metadata (none exists in code), and fix the stale docs that still say 116 rules and "Snowarch".
- Revisit the `COST_001` default of a 1-second auto-suspend. The FinOps Foundation paper recommends about 60 seconds for non-production and ad hoc work and 120 to 300 for production ([t2-ops-finops-foundation-data-cloud](sources/t2-ops-finops-foundation-data-cloud.md)).
- Optional new rule: databases with no backup policy. The backup docs and the Trust Center overview describe no such check ([t2-ops-backups-docs](sources/t2-ops-backups-docs.md)).

**Keep (no native feature does it, or native only gives one account-wide number).**

- RBAC shape: `SEC_001a`-`SEC_001d`, `SEC_004`, `SEC_005`, `SEC_007_ROLE` and `SEC_007_USER` (separate rules from the deferred `SEC_007`), `SEC_008`, `SEC_008_ROLE`, `SEC_008_USER`, `SEC_024`-`SEC_029`. Snowflake's skill has no role hierarchy analysis, and its only least-privilege check is for tasks and procedures owned by admin roles ([t3-waf-controls-security](sources/t3-waf-controls-security.md)).
- Masking and row-policy coverage: `SEC_009`, `SEC_010`, `SEC_019`, `GOV_005`, `GOV_030`, `GOV_032`, `GOV_033` (merge the family).
- Other security: `SEC_003`, `SEC_018`, `SEC_020`, `SEC_022`, `SEC_023`, `SEC_033`, `SEC_035`, and one merged Trust Center pointer each for "scanners on" (`SEC_017` into `SEC_030`) and "open findings" (`SEC_036` into `SEC_021`).
- Reliability `REL_001`-`REL_010`. Eight of Snowflake's 19 reliability controls include a question put to the user, and six are wholly manual, and it has nothing on pipeline health or replication lag ([t3-waf-controls-reliability](sources/t3-waf-controls-reliability.md)).
- Operations `OPS_001`-`OPS_010`, `OPS_012`-`OPS_016`. Snowflake's checks return account-level figures; Snowfort names the objects.
- Governance `GOV_001`-`GOV_003`, `GOV_006`-`GOV_009`, `GOV_025`, `GOV_026`. For `GOV_009` (Iceberg), native orphan-file cleanup is in preview with a narrow scope, and its page describes no check of governance settings ([t2-ops-iceberg-orphan-file-deletion-docs](sources/t2-ops-iceberg-orphan-file-deletion-docs.md)).
- Cost: `COST_002` (merged with `COST_036`), `COST_003`, `COST_004`, `COST_008`, `COST_009`, `COST_011`, `COST_037`, `COST_038`, `COST_045`, `COST_046`. Cost Insights lists nothing for timeouts, cloud-services ratio, or data transfer ([t2-ops-cost-insights-docs](sources/t2-ops-cost-insights-docs.md)).
- Cortex "is the control on" checks: `COST_018`, `COST_022`, `COST_024`, `COST_026`, `COST_028`, `COST_029`, `COST_030`, `COST_032`, `COST_043` (after its fix), `CORTEX_001`, `CORTEX_004`, `CORTEX_007`.
- Cortex model choice: `COST_017` (checks calls against Snowfort's own allowlist, so the `CORTEX_MODELS_ALLOWLIST` change does not affect it) and `COST_041` (after its hardcoded model list is updated).
- Offline and static: `STAT_001`-`STAT_006`, `SQL_001`, and the offline paths of `COST_001`, `COST_005`, `REL_003`. No native equivalent was found. Be honest in public copy that this is 10 rules, not 164.
- Performance `PERF_006`-`PERF_013`, `PERF_020`-`PERF_022` after the Adaptive fix.

### Do first, whatever is decided

One breakage has already happened and two are close (all checked against Snowflake's docs on 2026-12-26):

- **Already broken:** the `--cortex` summary defaults to the `mistral-large` model, which Snowflake [deprecated in July 2026](https://docs.snowflake.com/en/release-notes/bcr-bundles/un-bundled/bcr-june-model-deprecations). `SHOW CORTEX BASE MODELS`, run on one live account on 2026-12-26, also lists it as end of life.
- **By the end of 2026:** Snowflake deprecates the legacy [`SNOWFLAKE.CORTEX.COMPLETE`](https://docs.snowflake.com/en/sql-reference/functions/complete-snowflake-cortex) function that the same summary calls.
- **2027-01-15:** the view behind `COST_020` is slated for deprecation.

The first two changes are to move the `--cortex` call to `AI_COMPLETE` with a supported default model, and to drop `COST_020`.

### What would change this recommendation

- If Snowflake bundles the WAF skill into CoCo and makes its grading reproducible, Option E (upstream and sunset) becomes the better choice.
- If the Phase 2 test shows CoCo cannot reliably run the CLI and return the same manifest, stop at Phase 1, which is Option A.
- If real users ask for Snowfort in Snowsight, add a read-only skill over the results Snowfort already saves with `--persist`. Do not move grading into the model.

### Honest limits of this recommendation

- This document was drafted from the source cards and the capability inventory before [README.md](README.md) existed. Its rule lists were reconciled with the README on 2026-12-26; the options and council sections were not re-reviewed.
- Three rounds of citation checking each found more than 10% of sampled cards with a fault (14.3%, 20.8% and 20.8%), so the evidence document is stamped NOT fact-checked. A fourth pass checked all 56 cards cited at the time and corrected what it found. An independent sample of the corrected text failed 1 of 17 readable cards (5.9%) and flagged further sentences, which were corrected too. Almost every fault was a wrong section label or a trailing full stop; one quote in round 3 did not match its source text ([verification-report](verification-report.md)). The cards' substance held, but the band is above the usual bar.
- There is no primary evidence yet that the agent door works. Option D's agent side is stamped **NO PRIMARY EVIDENCE** until the Phase 2 test below is run on a real account.
- No source shows demand for third-party CoCo skills, and no Snowfort usage numbers were in the evidence. Snowflake's own WAF skill showed 29 installs on the [skills.sh registry](https://skills.sh/snowflake-labs/coco-skills/well-architected-framework-assessment), whose FAQ says its ranking comes from anonymous telemetry in its own CLI.

Phase 2 test, as a sketch (the manifest carries run metadata, so compare the violations only):

```
cortex plugin install noah-goodrich/snowfort && \
snowfort audit scan --manifest > run1.json && \
snowfort audit scan --manifest > run2.json && \
jq -S .violations run1.json > v1.json && \
jq -S .violations run2.json > v2.json && \
diff v1.json v2.json && echo SAME
```

Then ask CoCo to "grade this account" twice with the plugin installed and confirm the score matches `v1.json` both times and the scan returns before the tool call times out.

## Options

Prior work catalogued and quarantined; options below were generated from zero.

The options differ in two things: where the grading happens (a Python engine, an AI model, or a stored procedure inside the account) and how the tool reaches people (pip, a CoCo skill, a CoCo plugin, the Marketplace, or Snowflake's own repository).

| Opt | Name                  | Feasibility | Sessions |
|-----|-----------------------|-------------|----------|
| A   | Standalone gate       | High        | 4-6      |
| B   | SQL-only skill pack   | Medium      | 8-12     |
| C   | In-account Native App | Low         | 15-25    |
| D   | One engine, two doors | Medium      | 9-13     |
| E   | Upstream and sunset   | Medium      | 3-5      |

### D3.5: is there a real tension?

Yes, one. Two constraints pull against each other:

- **Pole X, be agent-native.** Snowflake reports that 32% of its users use CoCo ([t4-agent-futurum-q3-fy27-adoption](sources/t4-agent-futurum-q3-fy27-adoption.md)). The normal way to be agent-native is to let the model run the SQL and decide the grade, which is how Snowflake's own skill works.
- **Pole Y, be deterministic.** The one property native tooling lacks is the same answer every run, which is what a CI gate needs. The normal way to get that is a standalone engine outside the agent.

Ideal final result: the deterministic grade appears inside the agent conversation by itself, using the engine and the JSON manifest Snowfort already has, without the model ever deciding a result.

Option D is the option that holds both poles. Options A and B each concede one.

### Option A: Standalone gate

**What it is.** Snowfort stays a pip-installed command-line tool and nothing else. It is trimmed to the rules Snowflake does not do well and sold as the check you run in CI.

**How it works.** Apply the drop, defer and fix lists. Add a `tier` field so informational rules never fail a build. Keep the JSON manifest and exit code as the only integration surface. Remove the three CoCo skill folders or leave them unmaintained.

**Pros.**

- Smallest change; all code exists.
- Keeps the one clear difference from native tooling: same answer every run.
- No dependence on CoCo's skill and plugin formats.

**Cons.**

- Invisible to anyone who works inside CoCo or Snowsight.
- Only 10 rules run offline, so "CI gate" mostly means "a scheduled job against a live account".
- Does nothing about the fact that a free Snowflake skill now answers "how is my account doing" in conversation.

**Key tradeoffs.** Gives up reach to keep simplicity. Concedes Pole X.

**Feasibility: High.** The engine, manifest and CI packaging exist at version 1.1.0 (inventory section 2). The work is deletion and fixes.

**Estimate.** 4 to 6 sessions.

**Visual.**

```mermaid
flowchart LR
    Dev[Engineer or CI job] --> CLI[snowfort CLI]
    CLI --> Eng[Rule engine, pruned]
    Eng --> SF[(Snowflake account)]
    Eng --> Out[Grade, JSON, exit code]
```

Minimum viable version: The smallest version that delivers the core value is: drop the 12 rules listed above, fix the two dated breakages, and ship 1.2.0 to PyPI with a `tier` field.

### Option B: SQL-only skill pack

**What it is.** Snowfort is rewritten as a CoCo skill with no Python engine: a `SKILL.md`, YAML files of checks, and SQL. The CLI is retired.

**How it works.** Each rule that can be expressed as a query becomes a YAML entry with SQL and a threshold, the same shape Snowflake's WAF skill uses. CoCo's model runs the SQL and writes the report. It is distributed from GitHub and by pull request to Snowflake's community repository, and it can be shared inside one account through the skill catalog ([t4-agent-coco-skills-community-repo](sources/t4-agent-coco-skills-community-repo.md), [t4-agent-skill-plugin-sharing](sources/t4-agent-skill-plugin-sharing.md)).

**Pros.**

- The only option that can work in Snowsight, which supports skills but not plugins ([Snowsight skills page](https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-snowsight/skills-and-plugins)).
- No install beyond pointing CoCo at a GitHub URL.
- The format is proven: Snowflake ships 67 controls this way.

**Cons.**

- The model becomes the grader, so results can differ between runs and models. That is the exact weakness of the native skill.
- Rules that need real code (role-graph analysis, static SQL linting with sqlfluff, Permifrost comparison) do not fit.
- No CI gate and no offline mode.
- Puts Snowfort in head-to-head competition with Snowflake's own free skill in the same format.
- Running it inside CoCo bills AI credits, on top of warehouse credits for the SQL it runs ([t4-agent-ai-pricing](sources/t4-agent-ai-pricing.md)).

**Key tradeoffs.** Gains the widest reach, gives up determinism and the code-heavy rules. Concedes Pole Y.

**Feasibility: Medium.** The format is documented and Apache 2.0 licensed since 2026-12-02 ([t3-waf-skill-commit-history](sources/t3-waf-skill-commit-history.md)), but a large share of Snowfort's kept rules are the code-heavy ones.

**Estimate.** 8 to 12 sessions.

**Visual.**

```mermaid
flowchart LR
    User[User in CoCo] --> Skill[SKILL.md plus YAML checks]
    Skill --> LLM[CoCo model runs SQL]
    LLM --> SF[(Snowflake account)]
    LLM --> Rep[Model-written report]
```

Minimum viable version: The smallest version that delivers the core value is: one pillar (Reliability, 10 rules) as a SQL-only skill installable from the Snowfort GitHub repository.

### Option C: In-account Native App

**What it is.** Snowfort becomes a Snowflake Native App installed from the Marketplace. The rules run as stored procedures inside the customer's account.

**How it works.** The app asks the customer for read access to account history, runs each rule as a stored procedure, and shows results three ways: as a Trust Center extension so findings appear in Trust Center, through an app-owned agent or MCP server so CoCo and other agents can call it, and in a web page inside Snowflake ([t1-sec-trust-center-extensions](sources/t1-sec-trust-center-extensions.md), [t4-agent-native-apps-agents-mcp-ga-rn](sources/t4-agent-native-apps-agents-mcp-ga-rn.md)).

**Pros.**

- Nothing leaves the account; no local install and no credentials on a laptop.
- Marketplace listing is a real distribution channel, which skills do not have ([t4-agent-neo4j-skills-distribution](sources/t4-agent-neo4j-skills-distribution.md)).
- Findings land next to Snowflake's own in Trust Center.
- Grading stays deterministic (stored procedures, not a model).

**Cons.**

- A Trust Center extension supports only one scanner type (vulnerability) and at most 1,000 flagged items per scanner, which does not fit cost, performance or reliability findings.
- An app can request "IMPORTED PRIVILEGES ON SNOWFLAKE DB", but the privileges page lists only ten requestable privileges and does not address commands such as `SHOW USERS` or `SHOW GRANTS`, which many kept rules use ([Native App privileges page](https://docs.snowflake.com/en/developer-guide/native-apps/requesting-privs)). Whether those rules can run in an app is unverified.
- App agents run under restricted caller's rights, and the app's managed MCP server cannot run arbitrary SQL ([t4-agent-native-apps-agents-mcp](sources/t4-agent-native-apps-agents-mcp.md)).
- No CI gate and no offline mode. The Python engine must be ported.
- A Native App scaffold was already removed in version 1.1.0 (inventory section 2).

**Key tradeoffs.** Gains in-account trust and a store listing, gives up CI, offline use, and a large amount of effort, with an open question about whether the kept rules can run at all.

**Feasibility: Low.** The privilege question is unanswered by the documentation, and the Trust Center extension limits exclude most of what Snowfort would keep.

**Estimate.** 15 to 25 sessions, plus Marketplace provider onboarding.

**Visual.**

```mermaid
flowchart LR
    Mkt[Marketplace listing] --> App[Native App in account]
    App --> Proc[Stored-procedure rules]
    Proc --> AU[(ACCOUNT_USAGE)]
    Proc --> TC[Trust Center findings]
    App --> Agent[App agent or MCP server]
```

Minimum viable version: The smallest version that delivers the core value is: a private (unlisted) Trust Center extension with five RBAC rules, used only to find out which kept rules can run inside an app.

### Option D: One engine, two doors

**What it is.** Keep the Python engine as the single grader and give it two entrances: the CLI for CI and scripts, and a CoCo plugin so an agent can call the same engine and talk about the result.

**How it works.** Prune and fix as in Option A. Where Snowflake already computes a finding (Trust Center findings, query insights), the engine reads the native result instead of re-deriving it. Package one CoCo plugin, installable with `cortex plugin install owner/repo`, containing two skills: one that runs `snowfort audit scan --manifest` and one that walks the user through the findings ([t4-agent-coco-cli-plugins](sources/t4-agent-coco-cli-plugins.md)). The skill tells CoCo to run under a read-only session scope ([t4-agent-coco-cli-restrict-session](sources/t4-agent-coco-cli-restrict-session.md)). Later, if a test shows a scan fits in a tool call, add a small local MCP server to the same plugin.

**Separation move:** separation by level. Determinism holds at the level of each rule result (the engine decides, every time the same). Conversation holds at the level of the whole report (the model explains, ranks and answers questions about results it did not produce).

**Pros.**

- Holds both poles: same answer in CI and in the agent.
- Builds on what exists: three CLI-wrapping skills and a JSON manifest with remediation text are already in the repository (inventory note 13).
- Snowfort's findings carry severity and an order; a reviewer said Snowflake's skill lists findings unordered, in one even tone, with severity language removed ([t3-waf-dynamicdata-acid-test](sources/t3-waf-dynamicdata-acid-test.md)).
- Complements Snowflake's skill instead of copying it.

**Cons.**

- Does not reach Snowsight: plugins are unsupported there and local skills do not carry over.
- The user still needs Python and the `snowfort` package on the machine where CoCo runs.
- A cold scan takes 2 to 5 minutes, which may be too long for a comfortable agent turn.
- Plugins are not signed or verified by Snowflake, so users must trust the author ([CoCo Desktop plugins page](https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-desktop/plugins)).
- Two surfaces to keep working.
- No primary evidence yet that the agent door behaves as described.

**Key tradeoffs.** Keeps determinism and gains CoCo CLI and Desktop reach, at the price of a second surface and no Snowsight reach.

**Feasibility: Medium.** The plugin format and install path are documented, and the CLI-wrapping pattern already exists in the repository. The scan-time and reliability questions are untested, so this is stamped NO PRIMARY EVIDENCE on the agent side until the probe runs.

**Estimate.** 9 to 13 sessions: 4 to 6 for pruning and fixes, 3 to 4 for the plugin and the test, 2 to 3 for the optional MCP server.

**Visual.**

```mermaid
flowchart LR
    CI[CI job] --> CLI[snowfort CLI]
    CoCo[CoCo CLI or Desktop] --> Plug[Plugin skill]
    Plug --> CLI
    CLI --> Eng[One rule engine]
    Eng --> SF[(Snowflake account)]
    Eng --> Nat[Native findings views]
    Eng --> Man[Same JSON manifest]
    Man --> CoCo
```

Minimum viable version: The smallest version that delivers the core value is: the pruned 1.2.0 engine plus one plugin with one skill that runs the scan and reports the grade in CoCo CLI.

### Option E: Upstream and sunset

**What it is.** Stop maintaining Snowfort as a product. Contribute its unique checks to Snowflake's own WAF skill and keep, at most, a small offline SQL linter.

**How it works.** Translate the checks Snowflake's skill lacks (role-shape analysis that fits in SQL, pipeline health, replication lag, backup coverage) into its YAML format and open pull requests against the community repository. Archive the audit engine. Optionally keep the seven static rules as a tiny separate linter.

**Pros.**

- Lowest ongoing cost; follows the owner's rule to its end.
- The checks reach every user of Snowflake's skill.
- The skill is Apache 2.0, and changes go in through pull request review ([t3-waf-coco-skills-readme](sources/t3-waf-coco-skills-readme.md)).

**Cons.**

- Snowflake decides what merges and when. The one WAF defect report in the repository sat open for over four months and the reply asked the reporter to send a fix ([t3-waf-issue-80-sec2-false-positive](sources/t3-waf-issue-80-sec2-false-positive.md)).
- The contribution rules exclude some security-checking categories; how that applies to a read-only audit is not stated ([t4-agent-coco-skills-community-repo](sources/t4-agent-coco-skills-community-repo.md)).
- Determinism, severity, per-object findings, CI gating and trends all disappear.
- The skill is not bundled with CoCo and showed 29 installs, so the reach gained may be small.

**Key tradeoffs.** Gives up the product and its differences in exchange for near-zero upkeep.

**Feasibility: Medium.** Technically simple; the outcome depends on a maintainer queue Snowfort does not control.

**Estimate.** 3 to 5 sessions.

**Visual.**

```mermaid
flowchart LR
    SFt[Snowfort unique checks] --> PR[Pull requests]
    PR --> WAF[Snowflake WAF skill]
    SFt --> Lint[Small offline linter]
    WAF --> User[CoCo users]
```

Minimum viable version: The smallest version that delivers the core value is: one pull request adding pipeline-health and replication-lag checks to the Reliability pillar of Snowflake's skill.

## Council and Dissent

Track findings are numbered TF1 to TF10 in the next section.

**Product Strategist.** The question is where Snowfort is different, not where it is present. TF1 says Snowflake's skill is model-graded, account-level and free of severity words; TF8 says it has 29 installs and is not bundled. So the native skill is real but neither strong nor widely used yet. I **KILL Option B**, and not for effort: it adopts the one weakness of the native skill (the model grades) and then competes with Snowflake's free product in Snowflake's own format. A and D both keep the difference. D also puts Snowfort where 32% of users now work. E is honest but premature while TF1 holds.

**Technical Realist.** I **KILL Option C**, and not for effort. TF7 shows a Trust Center extension accepts only vulnerability-type scanners with a 1,000-item cap, so most kept rules (reliability, operations, cost) have nowhere to land; and the documentation does not show that an app can run the `SHOW` commands the RBAC rules depend on. Building on an unanswered privilege question is a design risk, not a cost. On D, I log a named risk: **"Unproven agent door"**. A 2 to 5 minute scan inside an agent turn is untested, and D needs the `snowfort` package installed beside CoCo. Wrap the CLI with skills first; build an MCP server only after measuring. TF9 matters more than any option: two dated breakages land within weeks.

**User Advocate.** I formally **DISAGREE with Option D** as scoped. Named risk: **"Snowsight gap"**. An account admin who lives in the Snowflake web UI gets nothing from D, because Snowsight takes skills only and local skills do not carry over (TF7). That person can already run Snowflake's skill there. B is the only option that reaches them. I accept the Strategist's point that a model-graded Snowfort is a weaker Snowfort, so I do not ask for B; I ask that the gap be written down and that D not be described as "Snowfort for Cortex" without saying "CLI and Desktop only". I also note what users of the native skill complain about (TF1): no ordering, no severity, no sense of drift. Snowfort's severity and saved history answer exactly that, in any option that keeps the engine.

**Pragmatist.** The first four to six sessions are the same in A and D: prune and fix. Start there and decide about the plugin with a working 1.2.0 in hand. I back A as Phase 1 of D. I would not start E while the kept list is this long (TF5: no native check for backup coverage, replication lag or pipeline health). And the public copy should stop saying "164 rules" and "six pillars"; TF6 says only 10 rules run offline, and Snowflake's framework has five pillars.

**Recommender.** I name **Option D**, constrained as written in the Recommendation: engine is the only grader, Phase 1 is A's work, the agent door is a CLI-wrapping plugin for CoCo CLI and Desktop, and nothing Snowflake-hosted is built this round.

I am not choosing the lowest estimate. E (3 to 5 sessions) and A (4 to 6) are both cheaper than D (9 to 13). E is set aside because TF1 and TF5 show native cover is still thin where Snowfort is kept, and because its outcome depends on a queue Snowfort does not control. A is not set aside so much as absorbed: it is D's first phase, and D stops there if the Phase 2 test fails.

The strongest dissent is the User Advocate's Snowsight gap, and it is correct. D does not reach Snowsight. I do not resolve it by moving to B, because that makes the model the grader and removes the reason to choose Snowfort at all. I resolve it this way: the gap is logged as a named risk, public copy must say "CoCo CLI and Desktop", and the first follow-up, if anyone asks for it, is a read-only Snowsight skill that reads the results the engine already saves to `SNOWFORT.AUDIT` with `--persist`. That keeps grading in the engine and only moves the reading. It is deferred because there is no evidence of demand (TF8).

The Technical Realist's risk is also accepted and is why D carries a NO PRIMARY EVIDENCE stamp and a test before any MCP work.

**Named risks carried forward.**

| Risk                | Raised by         | Handling                  |
|---------------------|-------------------|---------------------------|
| Snowsight gap       | User Advocate     | Logged; deferred skill    |
| Unproven agent door | Technical Realist | Test before MCP work      |
| Thin offline story  | Pragmatist        | Say "10 rules" in copy    |
| Evidence faults     | Recommender       | See TF10; blind review    |

**Killed options.** B (Product Strategist: gives up determinism and competes on Snowflake's ground). C (Technical Realist: extension limits and an unanswered privilege question).

## Track Findings

The evidence deliverable is [README.md](README.md), with the capability map in its section 3. The findings below were written before it, from the [source cards](sources/) and the [capability inventory](snowfort-capability-inventory.md). Two gaps were closed with targeted web checks, cited by URL.

**TF1. Snowflake's WAF skill is real, free and model-graded.** It has 67 controls across five pillars; security and performance are fully automated, the other three mix SQL with questions to the user. One AI subagent per pillar runs the SQL and grades each control "holistically" on a three-step scale. Its own text says it "is not a comprehensive audit" and results may vary by model, and it forbids severity words. It returns one result per control, not lists of the objects at fault. It is not bundled with CoCo, has had one content change in about seven months, and has a known false positive open for over four months. It was first committed on 2026-05-28, before the date in the problem statement. Cards: [t3-waf-skill-skillmd](sources/t3-waf-skill-skillmd.md), [t3-waf-controls-security](sources/t3-waf-controls-security.md), [t3-waf-controls-cost](sources/t3-waf-controls-cost.md), [t3-waf-controls-performance](sources/t3-waf-controls-performance.md), [t3-waf-controls-reliability](sources/t3-waf-controls-reliability.md), [t3-waf-controls-opex](sources/t3-waf-controls-opex.md), [t3-waf-skill-commit-history](sources/t3-waf-skill-commit-history.md), [t3-waf-issue-80-sec2-false-positive](sources/t3-waf-issue-80-sec2-false-positive.md), [t3-waf-dynamicdata-acid-test](sources/t3-waf-dynamicdata-acid-test.md), [t3-waf-bundled-skills-docs](sources/t3-waf-bundled-skills-docs.md). Strength: strong (primary artifact plus one independent review).

**TF2. Security is where native cover is deepest.** Trust Center has five scanner packages and shipped about nine dated changes in the window, including one-click remediation and the AI Security and Data Security packages. Snowflake is also blocking password-only sign-in. Limits: some Trust Center checks only confirm that a control exists, every package except Security Essentials is off by default and costs credits, and it is unclear which CIS benchmark version it tracks. Cards: [t1-sec-trust-center-overview](sources/t1-sec-trust-center-overview.md), [t1-sec-feature-updates-2026-index](sources/t1-sec-feature-updates-2026-index.md), [t1-sec-trust-center-remediation](sources/t1-sec-trust-center-remediation.md), [t1-sec-mfa-password-deprecation](sources/t1-sec-mfa-password-deprecation.md), [t1-sec-cis-benchmark-v2](sources/t1-sec-cis-benchmark-v2.md), [t1-sec-tspannhw-trust-center-cost](sources/t1-sec-tspannhw-trust-center-cost.md). Strength: strong for what exists; one practitioner source for the cost objection.

**TF3. Cost waste and AI spend alarms are covered natively; settings discipline is not.** Cost Insights names nine savings insights that match Snowfort's storage and waste rules. Cost anomaly detection is always on, and per-user quotas are GA with blocking for AI access. Cost Insights lists nothing for statement timeouts, cloud-services ratio, data transfer, or per-object tagging; other native features were not searched for these. Cards: [t2-ops-cost-insights-docs](sources/t2-ops-cost-insights-docs.md), [t2-ops-cost-anomalies-docs](sources/t2-ops-cost-anomalies-docs.md), [t2-ops-rn-10-29-quotas-anomaly-monitors](sources/t2-ops-rn-10-29-quotas-anomaly-monitors.md), [t2-ops-finops-foundation-data-cloud](sources/t2-ops-finops-foundation-data-cloud.md). Strength: strong.

**TF4. Performance cover is per query and visual, and two new features change what sizing advice means.** Query Insights and Performance Explorer show several of the signals Snowfort checks (such as spilling and queuing) but give no pass or fail. Performance Explorer does show account-level views. Adaptive Warehouses remove size, cluster and suspend settings, and automatic clustering key selection went GA on 2026-12-04. Three practitioner write-ups found Adaptive is not always cheaper. Cards: [t2-ops-query-insights-docs](sources/t2-ops-query-insights-docs.md), [t2-ops-performance-explorer-docs](sources/t2-ops-performance-explorer-docs.md), [t2-ops-adaptive-compute-docs](sources/t2-ops-adaptive-compute-docs.md), [t2-ops-optima-clustering-key-selection-ga](sources/t2-ops-optima-clustering-key-selection-ga.md), [t2-ops-select-adaptive-vs-gen1](sources/t2-ops-select-adaptive-vs-gen1.md), [t2-ops-devto-adaptive-etl-revert](sources/t2-ops-devto-adaptive-etl-revert.md). Strength: strong on features; moderate on the Adaptive caution (preview-era tests).

**TF5. Reliability and operations are thinly covered.** Snowflake's skill has no check for pipeline failures, replication lag or data freshness, and the backup docs and Trust Center overview describe no check for a database with no backup policy. Snowflake's skill does check that a failover group is configured. Bundled CoCo skills answer questions on demand but are not described as a rule-based WAF review; one of them, `ai-readiness-score`, does produce a composite score for AI readiness. Cards: [t3-waf-controls-reliability](sources/t3-waf-controls-reliability.md), [t2-ops-backups-docs](sources/t2-ops-backups-docs.md), [t2-ops-optimized-refresh-rpo-docs](sources/t2-ops-optimized-refresh-rpo-docs.md), [t2-ops-coco-bundled-skills-docs](sources/t2-ops-coco-bundled-skills-docs.md). Strength: moderate (argument from absence in the pages read).

**TF6. Nothing native checks code before it is deployed, but Snowfort's offline story is small.** No card describes a native static or offline check. Only 10 of 164 Snowfort rules run offline (inventory section 0). Strength: moderate.

**TF7. The agent platform has several doors, each with a catch.**

- Skills install from a GitHub URL; there is no Marketplace route for skills, and the plugins catalog is described as sharing across your own organization, not with other customers ([t4-agent-neo4j-skills-distribution](sources/t4-agent-neo4j-skills-distribution.md), [t4-agent-skill-plugin-sharing](sources/t4-agent-skill-plugin-sharing.md)).
- Plugins bundle skills and MCP servers and install with `cortex plugin install owner/repo`, but only in CoCo CLI and Desktop, and they are unsigned ([t4-agent-coco-cli-plugins](sources/t4-agent-coco-cli-plugins.md), [CoCo Desktop plugins page](https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-desktop/plugins)). Web check: Snowsight "supports skills only" ([Snowsight skills page](https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-snowsight/skills-and-plugins)).
- A Snowflake-managed MCP server can expose stored procedures as tools, with a 15-minute call limit and 250 KB response cap ([t4-agent-managed-mcp-server](sources/t4-agent-managed-mcp-server.md)). The self-hosted server, `Snowflake-Labs/mcp`, was archived by its owner on 2026-11-17 ([t4-agent-snowflake-labs-mcp-issues](sources/t4-agent-snowflake-labs-mcp-issues.md)).
- Native Apps can ship agents and MCP servers (GA 2026-08-07) and can add scanners to Trust Center, within the limits listed under Option C ([t4-agent-native-apps-agents-mcp-ga-rn](sources/t4-agent-native-apps-agents-mcp-ga-rn.md), [t1-sec-trust-center-extensions](sources/t1-sec-trust-center-extensions.md)). Web check: an app can request "IMPORTED PRIVILEGES ON SNOWFLAKE DB"; `SHOW` commands are not addressed ([Native App privileges page](https://docs.snowflake.com/en/developer-guide/native-apps/requesting-privs)).
- A user-managed Restricted Session Scope, which can make a single CoCo chat read-only, is GA (2026-09-14), which suits an audit tool ([t4-agent-rss-user-managed-coco-ga-rn](sources/t4-agent-rss-user-managed-coco-ga-rn.md)).
- Agents and skills have a known attack surface: a 2026 prompt-injection flaw in CoCo CLI (fixed) and a study finding malicious skills in open registries ([t4-agent-promptarmor-sandbox-escape](sources/t4-agent-promptarmor-sandbox-escape.md), [t4-agent-arxiv-malicious-skills](sources/t4-agent-arxiv-malicious-skills.md)).

Strength: strong for what the documentation says; no hands-on test of any door.

**TF8. Demand is unproven either way.** Snowflake reports 32% of users use CoCo. Its WAF skill showed 29 installs on [one registry](https://skills.sh/snowflake-labs/coco-skills/well-architected-framework-assessment). No source measures use of third-party skills or plugins, and the evidence holds no Snowfort usage figures. Cards: [t4-agent-futurum-q3-fy27-adoption](sources/t4-agent-futurum-q3-fy27-adoption.md), [t4-agent-coco-skills-community-repo](sources/t4-agent-coco-skills-community-repo.md). Strength: weak.

**TF9. Several platform changes break or weaken current Snowfort code.** A behavior-change bundle replaces an `ACCESS_HISTORY` column, changes what an audit role sees in Information Schema, and removes model access control from `CORTEX_MODELS_ALLOWLIST`. The code still calls legacy Cortex function names and reads a view due for deprecation on 2027-01-15. Sources: [t1-sec-bcr-2026-07-bundle](sources/t1-sec-bcr-2026-07-bundle.md) and inventory notes 5 and 6. Strength: strong for the platform changes; the two deprecation dates came from the June validation document through the inventory and were confirmed in Snowflake's docs on 2026-12-26.

**TF10. Evidence quality.** Three verification rounds sampled 21, 24 and 24 cards and failed 3, 5 and 5 (14.3%, 20.8% and 20.8%), all above the 10% band. Almost all failures were section-label or punctuation faults; round 3 found one quote that did not match its source text ([verification-report](verification-report.md)). A fourth pass on 2026-12-26 checked all 56 cards cited at the time. An independent sample after that failed 1 of 17 (5.9%), just above the 5% bar. Three cards that failed round 1 were still marked Core or Supporting in round 2. The planned GTM research directory does not exist. Unresolved in the cards: whether the two read-only session scope pages disagree about changing a scope mid-session, and how premium organization views are billed.

## Prior Work

This catalogue was read for context only and kept out of option generation.

**Prior Snowfort research.**

- **Summit 2026 validation (2026-06-11).** Where: `docs/research/2026-06-11-summit-2026-article-validation.md`. What: a check of Snowfort's rules and copy against Summit announcements. Gets right: the Cortex function renames, native AI governance, and the instruction that rules should detect whether native controls are on. Gets wrong: its "only tool running an automated, scored assessment across all five pillars" claim was already untrue, because Snowflake's skill was committed on 2026-05-28; its action items were not applied to code.
- **GTM research (2026-05-25).** Where: `docs/research/2026-05-25-gtm/`. **Not found**; the directory does not exist. Nothing to assess.
- **June 2026 repositioning proposal.** Where: the June 2026 repositioning proposal (branch docs/repositioning-2026-06). What: new positioning ("CI-gateable six-pillar scorecard") and a rule-by-rule native migration table. Gets right: "complement, not competitor", and the idea of a scored tier and a context tier. Gets wrong: the table treats retired `SEC_001` as live, mislabels `COST_046`-`COST_047`, omits `COST_034`-`COST_040`, counts six pillars where Snowflake has five, and was never applied to code.
- **PR 24 description.** Where: the description of pull request 24. What: summary of the proposal ("only ~3-5 rules truly deprecate"). Gets right: it was honest that June's overlap was small. Gets wrong: "Reliability/Perf/Ops ... have no native equal" no longer holds as written, since Snowflake's skill grades all five pillars, if shallowly; this document's drop list is 15 rules, not 3 to 5.
- **Decision record 2026-06-12, "reposition, not kill".** Where: `.borg/knowledge/decisions/20260612-snowfort-reposition-not-kill.md` in the Snowfort repository (read through the inventory). What: reposition and "ship as a CoCo MCP Skill". Gets right: keep the product. Gets wrong: "MCP Skill" is not a real artifact (skills and MCP servers are separate things a plugin can bundle), and nothing was built.
- **April 2026 strategic analysis.** Where: `docs/STRATEGIC_ANALYSIS.md` in the Snowfort repository (read through the inventory). What: says native features cover 60 to 80% of security and governance rules; pivot to cost, performance, reliability, operations. Gets right: the direction, and "re-evaluate in six months". Gets wrong: the percentage was not tied to rule IDs.

**Snowflake's own tools.**

- **WAF assessment skill.** Where: `Snowflake-Labs/coco-skills`, folder `well-architected-framework-assessment`. What: a CoCo skill that scores 67 controls. Gets right: free, quick, all five pillars, Apache 2.0, exportable report. Gets wrong: the model grades, results vary, no severity, no object lists, no drift tracking, not bundled, slow fixes.
- **Blueprint Manager.** Where: a Snowflake-Labs repository. What: guided setup that generates SQL or Terraform. Gets right: turns advice into runnable setup, including an RBAC review step. Gets wrong for this purpose: it builds, it does not assess or score; its licence forbids derivative works ([t3-waf-blueprint-manager-repo](sources/t3-waf-blueprint-manager-repo.md)).
- **Trust Center and its extensions.** Where: built into Snowflake. What: security scanners, findings and remediation. Gets right: native findings with a lifecycle and one-click fixes. Gets wrong: security only, checks presence not effectiveness, most packages cost credits and are off by default.
- **Bundled CoCo skills** (`cost-intelligence`, `workload-performance-analysis`, `trust-center` and others). Where: shipped inside CoCo. What: on-demand analysis in conversation. Gets right: no install. Gets wrong: no rule list, thresholds or repeatable score.
- **Cost Insights, Query Insights, Performance Explorer.** Where: Snowsight and ACCOUNT_USAGE. What: savings tips, per-query hints, performance charts. Gets right: Snowflake's own numbers, kept current. Gets wrong: tiles and per-query hints, no pass or fail.

**Third parties named in the cards.**

- **SELECT and Revefi.** What: commercial Snowflake cost tools. Where: the cards hold only their articles on Adaptive Compute. Gets right: independent testing of a new feature. Gets wrong: one Revefi claim about missing per-query cost data is contradicted by Snowflake's documentation. Not assessed as products.
- **Neo4j's CoCo skill.** What: a vendor skill distributed from GitHub. Where: `neo4j-contrib/neo4j-skills`. Gets right: shows the working distribution path for a third-party skill. Gets wrong: nothing; it also confirms skills cannot be listed on the Marketplace.
- **DynamicData's review of the WAF skill.** What: an independent hands-on write-up. Where: the card [t3-waf-dynamicdata-acid-test](sources/t3-waf-dynamicdata-acid-test.md). Gets right: names the skill's lack of ordering, severity and drift tracking. Gets wrong: single author, no data.

Prior work catalogued and quarantined; options below were generated from zero.
