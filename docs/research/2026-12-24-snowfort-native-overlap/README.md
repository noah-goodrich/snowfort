Generated: 2026-12-24

# Snowfort vs native Snowflake: what Snowflake now does itself, and what is left for Snowfort

*Conducted: 2026-12-24 | Release window studied: 2026-06-11 to 2026-12-24 | Methodology: deep-research, full tier | AI-scoring: not run by the evidence-synthesis step*

---

## Glossary: read this first

- **Snowfort**: the open-source command-line tool under study. It runs 164 fixed checks ("rules") against a Snowflake account and prints a 0-100 score and an A-F grade.
- **WAF (Well-Architected Framework)**: Snowflake's published checklist of good practice, split into five "pillars": Security and Governance, Operational Excellence, Reliability, Performance, Cost Optimization.
- **Native**: built and shipped by Snowflake itself, as opposed to a third-party tool such as Snowfort.
- **GA (general availability) and Preview**: GA means Snowflake supports the feature for production use. Preview means it is still being tried out and can change.
- **Edition**: Snowflake's price tier (Standard, Enterprise, Business Critical, Virtual Private Snowflake). Some features only work on the dearer tiers.
- **Trust Center**: Snowflake's built-in security checker. It runs "scanner packages" (bundles of checks) and lists findings.
- **CIS Benchmark**: a security checklist for Snowflake published by the Center for Internet Security, an independent standards body.
- **CoCo (formerly Cortex Code)**: Snowflake's AI coding assistant. A **skill** is a folder of instructions (a SKILL.md file) that teaches CoCo a task.
- **MCP (Model Context Protocol)**: a standard way for an AI assistant to call outside tools. An MCP server is the program that offers those tools.
- **Native App**: a packaged application a vendor can sell on the Snowflake Marketplace and that runs inside the customer's account.
- **ACCOUNT_USAGE**: the set of system views in every account that record users, grants, queries and costs. Almost every audit reads it.
- **RSS (Restricted Session Scope)**: a ceiling on what an AI agent may do in a session, for example read-only.
- **Adaptive Compute**: a new kind of warehouse (the engine that runs queries) where Snowflake picks the size and the pause-and-resume timing itself.

---

## 1. Recommendations

Read these with the warning in section 2 in mind: the citation gate did not pass, so every recommendation is a prediction from documents, not a tested result.

**For the Snowfort rule set**

- Fix the four warehouse-setting rules (COST_001, COST_005, COST_010, PERF_023) so they skip Adaptive warehouses, because on those warehouses the customer no longer sets the values the rules grade (section 3, row 14; section 4.2).
- Restate the scorecard as five pillars, because Snowflake's framework has five and Snowfort's code scores six plus an "Other" bucket (section 3, row 36; section 4.3).
- Retire or demote the 14 rules marked DUPLICATE-DROP only after a one-account side-by-side run, because the native features exist and are free or always on, but nobody has measured how well they detect (section 3, rows 1, 2 and 16; section 2 testability list).
- Rewrite the ten AI spend-detection rules to ask "is a quota or budget set?", because per-user quotas went GA in August 2026 and now enforce the limits that Snowfort only reports on (section 3, rows 20 and 21).
- Re-base detection on native signals where they are GA, because reading QUERY_INSIGHTS, Trust Center findings and the IS_CLUSTER_BY_AUTO flag is cheaper and less likely to contradict Snowflake than re-deriving the same thing (section 3, rows 12, 23 and 24).
- Add the checks Snowflake's own assessment skill runs and Snowfort lacks: backup policy coverage, AI guardrails enabled, agent session ceilings, and DCM Projects as a recognised infrastructure-as-code tool (section 4.3; section 3, rows 22, 28 and 32).
- Test the grant-reading rules against the October 2026 behaviour-change bundle, because the metadata those rules read changed after Snowfort 1.1.0 was cut (section 4.1; section 3, row 6).
- Keep and invest in the 21 UNIQUE rules and the offline CI gate, because no card shows a native equivalent for static SQL checks, workload isolation, share risk or data-residency checks (section 3, rows 13, 19, 30, 33, 34 and 37).

**For positioning and packaging**

- Stop saying nothing native scores every pillar, because Snowflake's community assessment skill scores all five with 67 controls; lead with what the skill admits it lacks: fixed grading, stored history, a least-privilege role and an offline mode (section 4.3; section 3, rows 35, 37, 38 and 42).
- Ship the agent packaging as a CoCo skill installed from a Git address, and consider a pull request to Snowflake's community skill repository, because that is the only cross-customer route the documents show (section 4.4; section 3, row 41).
- Treat a Native App as a later option and test first whether one can read ACCOUNT_USAGE, because the documents read do not answer that and the whole audit depends on it (section 4.4).
- Avoid building auto-remediation, because Trust Center one-click fixes and CoCo-written fixes went GA in August 2026 and occupy that ground (section 4.1).
- Date-stamp every "native cannot do X" claim and re-check it each quarter, because a vendor gap list published in September 2026 was already wrong on three points (section 4.2).

**For this research record**

- Apply the pending card exclusions and location fixes before reusing any quote, because nine cards failed at least one verification round and none has been corrected or marked (section 6).

## 2. Summary

NOT fact-checked — citation failure rate above 5% after three verification rounds

NO PRIMARY EVIDENCE — all findings are literature-derived predictions

**What the failed checks were.** Three independent verifiers each re-opened about 30% of the source cards. The failure rates were 14.3%, 20.8% and 20.8%. Almost every failure was a wrong-section location: the quoted words were on the page, but under a different heading or paragraph than the card said. Two failures were punctuation: one card ended a quote with a full stop where the source sentence carries on, and one card wrote " - " between a date and a title where the page uses a colon. No verifier found a quote whose words were missing from its source. So the risk is sloppy pointers, not invented evidence, but the gate is the gate and it did not pass.

**What was studied and why.** Snowfort is a tool that checks a Snowflake account against 164 rules and prints a grade. Snowflake keeps building its own checkers. If Snowflake now does a check itself, well and for free, a Snowfort rule doing the same job is dead weight, and a rule that disagrees with Snowflake is worse than dead weight. This run read what Snowflake shipped between 2026-06-11 and 2026-12-15, re-read Snowflake's Well-Architected Framework (WAF, its good-practice checklist), and mapped every Snowfort rule to the nearest native feature. It used 80 source cards across four tracks.

**The five findings that matter most.**

1. Snowflake already has a free, whole-account scorecard. A skill for CoCo (Snowflake's AI assistant) runs 67 controls across all five WAF pillars and reports a score (section 4.3). It is community-contributed and unsupported, an AI model does the grading, results "may vary" with the model, there is no history between runs, and one known false alarm has sat open for over four months. Those admitted limits are Snowfort's opening.
2. Security is where native went furthest. Trust Center (the built-in security checker) now has five scanner packages, fixes for its own findings, and alerts to Slack and Jira, and Snowflake itself now blocks password-only sign-in (section 4.1). Only the first package is free and on by default.
3. Two Snowfort behaviours now contradict Snowflake. Four warehouse-setting rules grade values that do not exist on Adaptive warehouses, and the scorecard uses six pillars where Snowflake uses five (section 3, rows 14 and 36).
4. Most overlap is partial. Of 164 rules, 14 duplicate something native that is free or always on, 54 duplicate something that is still preview, edition-gated, opt-in or weaker, 4 conflict, 71 add something on top of a native feature, and 21 have no native equivalent in any card (section 3).
5. For agents, there is no app-store for skills. A third party can share a skill by Git address or by a pull request to Snowflake's community repository; Snowflake's own skill catalogue works only inside one account. A Native App is the only route with Marketplace distribution (section 4.4).

**Where sources agree, disagree, and what surprised.** Sources agree that no one outside Snowflake has measured how accurate any native detector is. They disagree on whether Adaptive warehouses save money: one production team saw daily credits rise 26% and switched back, while Snowflake's guidance treats Adaptive as the simpler default (section 4.2). The surprise was how fast gap lists rot: a tool vendor's "native cannot do this" list, updated in September 2026, was contradicted by Snowflake's own documentation on per-query cost, per-user limits and anomaly detection.

**Testability classification.** No in-account test was run in this evidence phase; everything above comes from reading.

- Cheaply testable in one Snowflake account, with no new artifact to build: (a) run the WAF assessment skill twice and compare the two scores with each other and with a Snowfort scan; (b) list Snowsight's nine Optimization insights next to Snowfort's seven matching storage rules; (c) point Snowfort at an Adaptive warehouse and at a CLUSTER BY AUTO table and see whether it misfires; (d) compare Trust Center Threat Intelligence findings with SEC_007 and SEC_032; (e) search Snowfort's code for the invoker_identity column that Snowflake replaced; (f) check whether a Native App can read ACCOUNT_USAGE.
- Declared untestable here: accuracy of Trust Center, guardrail and classification detectors (needs many accounts with known ground truth); customer demand for third-party agent tools (no public data source exists); whether the password-only block has finished rolling out everywhere (only Snowflake knows); what changed in CIS Benchmark v2 (the change log sits behind a registration wall); Adaptive cost after GA (needs weeks of real production load).

**The one thing to remember.** Snowflake now checks most of what Snowfort checks, but in pieces that are scattered, often paid or preview, and graded by an AI model with no memory. Snowfort's defensible ground is the part Snowflake says its own tools do not do: the same answer every run, a record over time, and a check that runs before deployment without touching the account.

## 3. Snowfort vs native Snowflake capability map

**How to read this.** Each row is a group of Snowfort rules or a Snowfort capability from `snowfort-capability-inventory.md`. "Nearest native" is the closest thing Snowflake ships. The verdict is exactly one of:

- **DUPLICATE-DROP**: native does it, generally available, with no edition gate or extra charge found.
- **DUPLICATE-DEFER**: native exists but is preview, edition-gated, opt-in and billed, unsupported, or weaker.
- **CONFLICT**: Snowfort contradicts current Snowflake guidance or behaviour.
- **COMPLEMENT**: native exists and Snowfort adds something.
- **UNIQUE**: no native equivalent in any card.

Rule IDs, native status and date, the reason and the cards sit in the bullets under each table. All 164 registered rules appear exactly once (rows 1 to 34); rows 35 to 43 are non-rule capabilities.

**Limits of the map.** The rule side comes from rule names and one-line descriptions in the inventory, not from reading each rule's SQL. "DUPLICATE-DROP" rests on the native feature existing, not on any measurement of its quality; no such measurement was found (section 4). Cards marked "failed" below failed a citation check on location or punctuation (section 6).

### 3.1 Security and governance rules

| #  | Snowfort group             | Nearest native          | Verdict         |
|----|----------------------------|-------------------------|-----------------|
| 1  | MFA and passwords          | Platform MFA mandate    | DUPLICATE-DROP  |
| 2  | Dormant users, brute force | Security Essentials     | DUPLICATE-DROP  |
| 3  | Account security settings  | CIS scanner package     | DUPLICATE-DEFER |
| 4  | Network policy             | Security Essentials     | DUPLICATE-DEFER |
| 5  | Private connectivity       | WAF skill SEC-10, 11    | COMPLEMENT      |
| 6  | Role and grant hygiene     | Admin scanner, blueprint| COMPLEMENT      |
| 7  | Tokens, keys, sessions     | AI Security PAT scanner | COMPLEMENT      |
| 8  | Data exfiltration          | Data movement policies  | DUPLICATE-DEFER |
| 9  | Sensitive-data discovery   | Data classification     | DUPLICATE-DEFER |
| 10 | Masking, row policies      | Tag-based policies      | COMPLEMENT      |
| 11 | Trust Center on or off     | WAF skill SEC-8         | DUPLICATE-DEFER |
| 12 | Trust Center findings      | Trust Center itself     | COMPLEMENT      |
| 13 | Offline static checks      | None found              | UNIQUE          |

- **Row 1** (SEC_002, SEC_006, SEC_011, SEC_016). Native: Snowflake itself blocks password-only sign-in for people and passwords for service users, rolling from August 2026 with a documented window to October 2026, all editions; the free, default-on Security Essentials package also flags password-only users. Caveats: reader, trial and Snowflake Postgres accounts are exempt, per-account extensions exist, and the documentation does not confirm the rollout finished. SEC_016 reads a single account parameter; Snowflake's own skill has an open false-alarm report for the same kind of parameter-only MFA check. Cards: `sources/t1-sec-mfa-password-deprecation.md`, `sources/t1-sec-trust-center-overview.md`, `sources/t3-waf-issue-80-sec2-false-positive.md`.
- **Row 2** (SEC_007, SEC_032, COST_047). Native: Trust Center Threat Intelligence scanners for dormant sign-ins and for authentication-failure volume, GA, off by default (corrected 2026-12-26; this row first named the always-on Security Essentials package, and `recommendation.md` now defers these rules instead of dropping them). Thresholds were not compared with Snowfort's 90 days and 5 failures. Card: `sources/t1-sec-trust-center-overview.md`.
- **Row 3** (SEC_012, SEC_015, SEC_031). Native: the Trust Center CIS Benchmarks package (GA, opt-in, bills serverless compute) and the WAF skill's SSO usage check. Deferred because the package costs money, Snowflake does not say which CIS version it evaluates (CIS moved to v2.0.0 in July 2026), and no card lists its checks one by one. Cards: `sources/t1-sec-trust-center-overview.md`, `sources/t1-sec-cis-benchmark-v2.md`, `sources/t3-waf-controls-security.md`.
- **Row 4** (SEC_003, SEC_014). Native: a Security Essentials scanner for the account network policy (GA, default on); the WAF skill checks coverage and wildcard addresses. Deferred because no card shows the supported scanner testing for open address ranges, and ingress policies (Preview, 2026-10-22) add a third gate Snowfort does not read. Cards: `sources/t1-sec-trust-center-overview.md`, `sources/t3-waf-controls-security.md`, `sources/t1-sec-ingress-policies.md`.
- **Row 5** (SEC_022, SEC_033). Native: WAF skill checks for inbound and outbound Private Link, which need Business Critical edition and are graded by an AI model. Snowfort adds a measured share of logins over private endpoints. Card: `sources/t3-waf-controls-security.md`.
- **Row 6** (SEC_001a, SEC_001b, SEC_001c, SEC_001d, SEC_004, SEC_005, SEC_008, SEC_024 to SEC_029, SEC_007_ROLE, SEC_007_USER, SEC_008_ROLE, SEC_008_USER, GOV_001). Native: a Security Essentials scanner for users with admin privileges (GA), and the Blueprint Manager "rbac-hardening" blueprint, whose first step is a read-only audit of role hierarchy, grants and stale access (source-available, 2026-03-27 baseline). The WAF skill has no role-hierarchy or least-privilege checks. Risk: inherited grants (GA 2026-09-10), SHOW GRANTS INCLUDE HIERARCHY (GA 2026-11-16), temporary role grants (GA 2026-12-01) and bundle 2026_07 changed the grant metadata these rules read. Cards: `sources/t1-sec-trust-center-overview.md`, `sources/t3-waf-blueprint-manager-repo.md` (failed, round 3), `sources/t1-sec-feature-updates-2026-index.md` (failed, round 3), `sources/t1-sec-bcr-2026-07-bundle.md`.
- **Row 7** (SEC_018, SEC_020, SEC_023, SEC_035). Native: an AI Security scanner that flags CoCo CLI use of programmatic access tokens (PATs, long-lived login tokens) without a role restriction and network policy (GA 2026-08-03). No PAT or authentication-policy release note appeared in the window. Snowfort's token-expiry, rekeying and container-service checks have no match in the cards. Cards: `sources/t1-sec-trust-center-overview.md`, `sources/t1-sec-feature-updates-2026-index.md` (failed, round 3).
- **Row 8** (SEC_013, SEC_034). Native: data movement policies (GA 2026-08-19, Enterprise edition or higher) limit, alert on or block unloads and downloads; the Data Security scanner package (GA 2026-10-26, opt-in and billed) compares unloads with each user's own baseline. Stronger than a fixed one-million-row threshold, but edition-gated and paid; Snowflake also documents missing violation records. Cards: `sources/t1-sec-data-movement-policies.md`, `sources/t1-sec-feature-updates-2026-index.md` (failed, round 3).
- **Row 9** (GOV_004, GOV_031, GOV_033, GOV_034). Native: sensitive data classification (Enterprise or higher) with Autopilot scheduling (Public Preview 2026-10-26) and AI mode (GA 2026-12-07); Sensitive Data Entitlement and Access reports (GA 2026-10-20, Enterprise or higher) answer "who can reach sensitive tables". No accuracy figures exist. Cards: `sources/t1-sec-sensitive-data-classification.md`, `sources/t1-sec-feature-updates-2026-index.md` (failed, round 3).
- **Row 10** (SEC_009, SEC_010, SEC_019, GOV_005, GOV_030, GOV_032). Native: tag-based row access, aggregation, projection and join policies (GA 2026-12-10) make protection follow the tag; the AI Governance page (Preview 2026-11-19) shows each agent's exposure to sensitive objects. No card shows a native "sensitive column with no policy" check, and the WAF skill has none. Cards: `sources/t1-sec-join-policies-ga.md`, `sources/t1-sec-ai-governance-page.md`, `sources/t3-waf-controls-security.md`.
- **Row 11** (SEC_017, SEC_030). Native: WAF skill control SEC-8 checks that scanners are active (community skill, unsupported). Snowflake only auto-enables the AI Security package on Business Critical or Virtual Private accounts with a capacity contract (2026-09-08). One field account recommends turning the CIS and Threat Intelligence packages off on cost grounds, so a High finding for a disabled paid package is open to challenge. Cards: `sources/t3-waf-controls-security.md`, `sources/t1-sec-trust-center-remediation.md`, `sources/t1-sec-tspannhw-trust-center-cost.md`.
- **Row 12** (SEC_021, SEC_036). Native: Trust Center lists its own findings and pushes them to Slack, Teams, PagerDuty, Jira and ServiceNow (GA 2026-11-11). Snowfort adds them to one scored report and a CI gate. Cards: `sources/t1-sec-feature-updates-2026-index.md` (failed, round 3), `sources/t1-sec-trust-center-overview.md`.
- **Row 13** (STAT_001 to STAT_006, SQL_001). No native equivalent: the WAF skill needs a live connection, and no bundled CoCo skill is described as a pre-deployment check of SQL files. Cards: `sources/t3-waf-skill-skillmd.md`, `sources/t4-agent-coco-bundled-skills.md`.

### 3.2 Cost and AI-spend rules

| #  | Snowfort group         | Nearest native        | Verdict         |
|----|------------------------|-----------------------|-----------------|
| 14 | Warehouse settings     | Adaptive Compute      | CONFLICT        |
| 15 | Idle and oversized     | Optimization insights | DUPLICATE-DEFER |
| 16 | Unused objects         | Optimization insights | DUPLICATE-DROP  |
| 17 | Other storage hygiene  | WAF storage checks    | COMPLEMENT      |
| 18 | Spend guardrails       | WAF skill, budgets    | COMPLEMENT      |
| 19 | Workload isolation     | None found            | UNIQUE          |
| 20 | AI spend detection     | Per-user quotas       | DUPLICATE-DEFER |
| 21 | AI cost controls set   | Budgets, AI Gateway   | COMPLEMENT      |
| 22 | AI agent governance    | AI Security scanners  | DUPLICATE-DEFER |

- **Row 14** (COST_001, COST_005, COST_010, PERF_023). Adaptive Compute went GA on AWS on 2026-06-16 (Enterprise or higher, select regions). On an Adaptive warehouse the customer no longer sets size, multi-cluster settings, query-acceleration settings or the pause policy, so these rules grade values that are not there; the inventory records no Adaptive awareness in the code. On standard warehouses the rules still apply and partly overlap two Optimization insights. The dials worth checking instead are MAX_QUERY_PERFORMANCE_LEVEL and QUERY_THROUGHPUT_MULTIPLIER. Cards: `sources/t2-ops-adaptive-compute-docs.md`, `sources/t2-ops-cost-insights-docs.md`.
- **Row 15** (COST_002, COST_006, COST_034, COST_035, COST_036, PERF_006, PERF_020, OPS_005, OPS_006). Native: Optimization insights for "active warehouses with large gaps between successive queries" and "inefficient usage of multi-cluster warehouses" (baseline, refreshed weekly, no status label on the page), plus the bundled CoCo warehouse skill. Deferred because the WAF skill has no per-warehouse sizing check and nothing measures the insights' precision. Cards: `sources/t2-ops-cost-insights-docs.md`, `sources/t3-waf-controls-cost.md`, `sources/t2-ops-coco-bundled-skills-docs.md`.
- **Row 16** (COST_007, COST_012, COST_013, COST_014, COST_015, COST_039, COST_040). Native: seven of the nine Optimization insights name the same things: rarely used materialized views, auto-clustered tables and search-optimization paths, never-queried large tables, written-not-read tables over 100 GB, short-lived permanent tables and cold storage. Baseline feature, no edition gate stated, each with estimated savings. This is the closest rule-for-rule overlap in the run. Confidence is moderate: nobody has measured precision. Card: `sources/t2-ops-cost-insights-docs.md`.
- **Row 17** (COST_008, COST_037, COST_038). Native: the WAF skill reports account-wide unused storage and inactive Time Travel and Fail-safe storage, without naming tables. Snowfort adds staging-table type, long retention on idle tables and clone sprawl by object. Card: `sources/t3-waf-controls-cost.md`.
- **Row 18** (COST_003, COST_004, COST_009, COST_045, GOV_003). Native: the WAF skill checks the account statement-timeout parameter, cloud-services overhead, and budget and resource-monitor counts, all at account level. The Optimization insights list has no item for timeouts, cloud-services ratio or data transfer, and the FinOps Foundation recommends these as practices without saying Snowflake flags them. Snowfort adds per-warehouse timeouts and data-transfer cost. Cards: `sources/t3-waf-controls-cost.md`, `sources/t2-ops-finops-foundation-data-cloud.md`.
- **Row 19** (COST_011, COST_046, PERF_009, PERF_012, PERF_022). Workload isolation appears in Snowflake's pillar guides as advice with no automated control behind it. Card: `sources/t3-waf-sfquickstarts-pr3711.md`.
- **Row 20** (COST_016, COST_019, COST_021, COST_023, COST_025, COST_027, COST_031, COST_033, COST_042, COST_044). Native: per-user quotas (GA in release 10.29, 2026-08-15 to 2026-08-19; weekly limits GA 2026-09-16; overrides GA 2026-11-11) and always-on daily cost anomaly detection. Deferred because automatic blocking is described for AI access only, edition is not stated, and tag-scoped anomaly monitors are still Preview. Cards: `sources/t2-ops-rn-10-29-quotas-anomaly-monitors.md`, `sources/t2-ops-cost-anomalies-docs.md`.
- **Row 21** (COST_017, COST_018, COST_020, COST_022, COST_024, COST_026, COST_028, COST_029, COST_030, COST_032, COST_041, COST_043, CORTEX_007). Native controls exist by service: Cortex Search resource budgets (2026-07-03), Cortex AI Gateway cost management (GA 2026-11-03). No card shows Snowflake flagging an AI service that has no budget or tag, which is what these rules do. Risks: bundle 2026_07 says the CORTEX_MODELS_ALLOWLIST parameter no longer controls model access, and the inventory (not a card) records that COST_020 reads a view due for removal on 2027-01-15 and COST_043 checks pre-rename function names. Cards: `sources/t2-ops-rn-feature-updates-2026.md`, `sources/t1-sec-bcr-2026-07-bundle.md`.
- **Row 22** (CORTEX_001 to CORTEX_006). Native: the Trust Center AI Security package (GA 2026-08-03) checks Cortex Search privileged roles, agent access to sensitive data and whether the prompt-injection guardrail is on; the AI Governance page (Preview 2026-11-19) audits CoCo and Cortex Agents usage. Native reads purpose-built records where Snowfort matches text in query history. Deferred because the package is opt-in and billed, and the page and agent inventory are Preview. Cards: `sources/t1-sec-trust-center-overview.md`, `sources/t1-sec-ai-governance-page.md`, `sources/t1-sec-cortex-ai-guardrails.md`.

### 3.3 Performance, reliability, operations and governance rules

| #  | Snowfort group         | Nearest native        | Verdict         |
|----|------------------------|-----------------------|-----------------|
| 23 | Query problems         | Query insights        | DUPLICATE-DEFER |
| 24 | Clustering keys        | CLUSTER BY AUTO       | DUPLICATE-DEFER |
| 25 | Warehouse type advice  | CoCo warehouse skill  | DUPLICATE-DEFER |
| 26 | Pipeline health        | WAF task error rate   | COMPLEMENT      |
| 27 | Replication, failover  | WAF reliability checks| COMPLEMENT      |
| 28 | Retention              | WAF Time Travel check | COMPLEMENT      |
| 29 | Basic ops presence     | WAF opex checks       | DUPLICATE-DEFER |
| 30 | Other ops hygiene      | None found            | UNIQUE          |
| 31 | Data quality coverage  | DQ dashboard          | DUPLICATE-DEFER |
| 32 | IaC and drift          | WAF OPEX-10 (DCM)     | COMPLEMENT      |
| 33 | Data shares            | None found            | UNIQUE          |
| 34 | Residency, Iceberg     | Lens guidance only    | UNIQUE          |

- **Row 23** (PERF_002, PERF_003, PERF_003_SMART, PERF_004, PERF_005, PERF_013, PERF_021). Native: query insights flag remote spilling, queue overload, weak filters and bad joins per query (baseline GA); Performance Explorer charts the same themes; the WAF skill reports account-wide percentages without naming the offender. Deferred because native works one query at a time, skips multi-step plans, secure objects and hybrid tables, and gives no roll-up by warehouse. Cards: `sources/t2-ops-query-insights-docs.md`, `sources/t2-ops-performance-explorer-docs.md`, `sources/t3-waf-controls-performance.md`, `sources/t3-waf-workload-performance-coco-docs.md`.
- **Row 24** (PERF_001, PERF_011). Native: CLUSTER BY AUTO lets Snowflake pick and adjust the clustering key (GA 2026-12-04, opt-in per table, edition not stated). Deferred because it is three weeks old with no field reports. Snowfort should skip tables where IS_CLUSTER_BY_AUTO is true, or it will criticise keys Snowflake chose. Card: `sources/t2-ops-optima-clustering-key-selection-ga.md`.
- **Row 25** (PERF_007, PERF_008). Native: the bundled CoCo warehouse skill gives Gen1, Gen2 and Adaptive recommendations in conversation; depth is undocumented. Whether Adaptive is cheaper is contested, so Gen2 advice now needs a third branch. Cards: `sources/t2-ops-coco-bundled-skills-docs.md`, `sources/t2-ops-select-adaptive-vs-gen1.md`.
- **Row 26** (PERF_010, REL_007, REL_009, REL_010, OPS_012). Native: the WAF skill reports a task error rate; the window's pipeline releases (adaptive refresh mode GA 2026-07-30, EXPLAIN CHANGES GA 2026-09-15) are features, not warnings. No release note makes Snowflake flag lagging dynamic tables or failing alerts. Cards: `sources/t2-ops-rn-feature-updates-2026.md`, `sources/t3-waf-controls-opex.md`.
- **Row 27** (REL_001, REL_004, REL_005, REL_008). Native: the WAF skill checks that failover groups and client-redirect connections exist. Optimized Refresh and RPO Assurance (GA 2026-09-30, Business Critical or higher) add auditable columns to SHOW FAILOVER GROUPS. Nothing native flags a missing or incomplete failover group. Cards: `sources/t3-waf-controls-reliability.md`, `sources/t2-ops-optimized-refresh-rpo-docs.md`.
- **Row 28** (REL_002, REL_003, REL_006). Native: WAF skill Time Travel coverage and permanent-versus-transient mix. Gap on the Snowfort side: the WAF skill has six backup controls and Snowfort has no backup rule, although new ACCOUNT_USAGE backup views make one easy. Cards: `sources/t3-waf-controls-reliability.md`, `sources/t2-ops-backups-docs.md`.
- **Row 29** (OPS_001, OPS_002, OPS_003, OPS_007). Native: the WAF skill checks tag existence and coverage, resource-monitor coverage, alerts and notification integrations. Deferred because the skill is community-contributed, unsupported and graded by an AI model. Cards: `sources/t3-waf-controls-opex.md`, `sources/t3-waf-coco-skills-readme.md`.
- **Row 30** (OPS_004, OPS_008, OPS_010, OPS_013, GOV_002). Object comments, an observability database, a customer event table and sandbox sprawl: no control in the WAF skill; naming and documentation appear in the pillar guides as advice only. Cards: `sources/t3-waf-controls-opex.md`, `sources/t3-waf-sfquickstarts-pr3711.md`.
- **Row 31** (OPS_011). Native: the Snowsight data quality dashboard recommends unmonitored schemas and sets up freshness and volume checks; still Public Preview (opened to all Enterprise-or-higher users 2026-12-14). Card: `sources/t2-ops-dq-dashboard-dec14-rn.md`.
- **Row 32** (OPS_009, OPS_014, OPS_015, OPS_016, GOV_025, GOV_026). Native: WAF control OPEX-10 gained an automated check for DCM Projects on 2026-12-15 and its guidance now treats DCM Projects (GA 2026-08-07) as the native default. Snowfort adds Terraform, dbt and Permifrost drift detection. Risk: Snowfort 1.1.0 predates DCM Projects and is probably blind to it. Card: `sources/t3-waf-controls-opex.md`.
- **Row 33** (GOV_006, GOV_007). Secure sharing appears in the pillar guides as advice with no control. Card: `sources/t3-waf-sfquickstarts-pr3711.md`.
- **Row 34** (GOV_008, GOV_009). The two WAF "lenses" (AI and data governance; open and interoperable) cover this ground as guidance only; the assessment skill has no lens, Iceberg or interoperability check. Card: `sources/t3-waf-skill-skillmd.md`.

### 3.4 Snowfort capabilities that are not rules

| #  | Snowfort capability    | Nearest native          | Verdict         |
|----|------------------------|-------------------------|-----------------|
| 35 | Scorecard and grade    | WAF assessment skill    | COMPLEMENT      |
| 36 | Pillar model           | Five WAF pillars        | CONFLICT        |
| 37 | Offline mode, CI gate  | None found              | UNIQUE          |
| 38 | History and dashboard  | Trust Center, PDF report| COMPLEMENT      |
| 39 | Custom rules           | Trust Center extensions | COMPLEMENT      |
| 40 | LLM summary flag       | CoCo itself             | DUPLICATE-DEFER |
| 41 | CoCo skill wrappers    | Skill channels          | COMPLEMENT      |
| 42 | Audit role bootstrap   | USAGE_VIEWER role       | COMPLEMENT      |
| 43 | Helper commands        | None found              | UNIQUE          |

- **Row 35.** Native: the WAF assessment skill scores 67 controls as "controls on track divided by total" on a three-step scale, graded by an AI model, with a required disclaimer that results may vary with the model. Snowfort adds fixed arithmetic, severity weights and a letter grade. Cards: `sources/t3-waf-skill-skillmd.md`, `sources/t3-waf-dynamicdata-acid-test.md`.
- **Row 36.** Snowflake's framework has five pillars in every source read; Snowfort's code scores Security, Cost, Performance, Operations, Governance and Reliability, and puts the seven CORTEX rules in an "Other" bucket that enters the average. Cards: `sources/t3-waf-skill-skillmd.md`, `sources/t3-waf-blog-2026-update.md`.
- **Row 37.** The WAF skill needs a live connection as ACCOUNTADMIN or a role that can read ACCOUNT_USAGE; nothing native runs against files before deployment. Card: `sources/t3-waf-skill-skillmd.md`.
- **Row 38.** Native: Trust Center keeps findings in a view and offers a PDF posture report (Preview 2026-09-23). The WAF skill keeps no history, trend or diff. Snowfort adds stored scans, a trends page and a JSON manifest. Cards: `sources/t3-waf-skill-skillmd.md`, `sources/t1-sec-feature-updates-2026-index.md` (failed, round 3).
- **Row 39.** Native: Trust Center extensions let a partner ship scanner packages as a Native App (GA baseline 2026-03-20), limited to one scanner type and 1,000 at-risk entities per scanner. Snowfort's plug-in rules cover every pillar, not only security. Card: `sources/t1-sec-trust-center-extensions.md`.
- **Row 40.** Native: CoCo explains and fixes Trust Center findings in account context (GA 2026-08-14), billed in AI Credits per token. Deferred because that covers Trust Center findings, not Snowfort's. Cards: `sources/t1-sec-trust-center-remediation.md`, `sources/t4-agent-ai-pricing.md`.
- **Row 41.** The channel exists (Git address, pull request to Snowflake-Labs/coco-skills, per-account catalogue) and Snowflake's own WAF skill already sits in it. Cards: `sources/t4-agent-coco-skills-community-repo.md`, `sources/t4-agent-skill-plugin-sharing.md`.
- **Row 42.** Native: the WAF skill asks for ACCOUNTADMIN or ACCOUNT_USAGE access and names no narrower role; the workload skill points to the SNOWFLAKE.USAGE_VIEWER database role. Snowfort creates a dedicated read-only AUDITOR role. Cards: `sources/t3-waf-skill-skillmd.md`, `sources/t3-waf-workload-performance-coco-docs.md`.
- **Row 43.** Demo seeding and pricing-calculator inputs: no equivalent in the bundled-skills list. This is an absence in one page, the weakest evidence in the map. Card: `sources/t4-agent-coco-bundled-skills.md`.

### 3.5 Tally

| Verdict         | Rule groups | Rules | Capabilities |
|-----------------|-------------|-------|--------------|
| DUPLICATE-DROP  | 3           | 14    | 0            |
| DUPLICATE-DEFER | 13          | 54    | 1            |
| CONFLICT        | 1           | 4     | 1            |
| COMPLEMENT      | 12          | 71    | 5            |
| UNIQUE          | 5           | 21    | 2            |
| Total           | 34          | 164   | 9            |

## 4. Analysis

Evidence tags: "strong" means primary Snowflake documentation or a primary artifact; "moderate" means one independent source or an inference across two primary sources; "weak" means one unverified account. Card names refer to files under `sources/`.

### 4.1 Security and governance

**Research question:** What did Snowflake ship natively for security and governance between 2026-06-11 and 2026-12-24, and how far does it reach?

**What the evidence says:** Trust Center grew from a checklist into a small product: five scanner packages, fixes for its own findings, a posture report and outbound alerts (`sources/t1-sec-trust-center-overview.md`, `sources/t1-sec-trust-center-remediation.md`, `sources/t1-sec-feature-updates-2026-index.md`). The platform itself now enforces what used to be a recommendation: no password-only sign-in (`sources/t1-sec-mfa-password-deprecation.md`). Data protection moved toward "set it once on a tag": tag-based policies, join policies and data movement policies all reached GA (`sources/t1-sec-join-policies-ga.md`, `sources/t1-sec-data-movement-policies.md`). A new layer for AI agents appeared: guardrails, an AI Security scanner package, an AI Governance page and session ceilings (`sources/t1-sec-cortex-ai-guardrails.md`, `sources/t1-sec-ai-governance-page.md`, `sources/t4-agent-rss-admin-managed-ga-rn.md`).

**Where sources agree:** Native security checks are real and GA, but only Security Essentials is free and on by default; the rest are opt-in and billed, and many governance features need Enterprise edition or higher (strong; `sources/t1-sec-trust-center-overview.md`, `sources/t1-sec-sensitive-data-classification.md`). Trust Center itself says it tests whether a control exists, not whether it works (strong; `sources/t1-sec-trust-center-overview.md`, `sources/t3-waf-trust-center-overview.md`).

**Where sources disagree:** Snowflake's skill grades disabled scanner packages as a shortfall (`sources/t3-waf-controls-security.md`), while the one field account recommends disabling two packages because of cost and noise: 4,616 open CIS findings in one account (weak; `sources/t1-sec-tspannhw-trust-center-cost.md`). A critic argues agents inherit a user's full privileges with no inner boundary (`sources/t1-sec-idsa-agent-access.md`); later releases answer part of that with a privilege ceiling for agents (`sources/t4-agent-agent-identity-rss.md`).

**What's missing:** No independent test of Trust Center accuracy, of CoCo-written fixes, of guardrails or of classification precision. Snowflake does not say which CIS version its package evaluates, and the CIS v2 change log is behind registration (`sources/t1-sec-cis-benchmark-v2.md`). The detail pages of the behaviour changes were not opened (`sources/t1-sec-bcr-2026-07-bundle.md`).

**Institutional vs. ground truth:** Institutional sources describe a complete, growing checker. The only ground-level voice describes a checker that is expensive to leave on and produces thousands of findings. One account cannot settle this.

### 4.2 Cost, performance, reliability and operations

**Research question:** What does Snowflake now flag or fix natively for cost, speed, recovery and day-to-day operations?

**What the evidence says:** Cost has the most rule-for-rule overlap: nine Optimization insights name specific wasteful objects (`sources/t2-ops-cost-insights-docs.md`). Adaptive Compute removes the settings several Snowfort rules grade (`sources/t2-ops-adaptive-compute-docs.md`). Per-user quotas turn spend reporting into spend enforcement (`sources/t2-ops-rn-10-29-quotas-anomaly-monitors.md`). For performance, query insights detect per-query problems (`sources/t2-ops-query-insights-docs.md`). For reliability and operations the window brought features, not warnings (`sources/t2-ops-rn-feature-updates-2026.md`, `sources/t2-ops-optimized-refresh-rpo-docs.md`, `sources/t2-ops-backups-docs.md`).

**Where sources agree:** Native covers "this object is wasteful" and "this query is slow" better than it covers "this setting is missing". Nothing native flags a missing failover group, a database without a backup policy, a warehouse without a timeout or untagged resources (moderate; `sources/t2-ops-finops-foundation-data-cloud.md`, `sources/t2-ops-backups-docs.md`).

**Where sources disagree:** Whether Adaptive saves money. A production team saw daily credits go from 15.2 to 19.1 and reverted after 16 days (`sources/t2-ops-devto-adaptive-etl-revert.md`); a benchmark found the older warehouse type usually cheaper for sequential work and Adaptive better for bursts (`sources/t2-ops-select-adaptive-vs-gen1.md`). Both predate GA. Separately, a vendor says Snowflake publishes no per-query cost for Adaptive warehouses (`sources/t2-ops-revefi-adaptive-review.md`); Snowflake's guide lists a per-query view (`sources/t2-ops-adaptive-compute-docs.md`). The primary document is the stronger source.

**What's missing:** Any post-GA production report on Adaptive; any measure of how precise the cost insights or anomaly detection are; a rule-by-rule comparison of Snowfort's SQL against the nine cost insights and the query insight types.

**Institutional vs. ground truth:** Vendor "what native cannot do" lists go stale within months. That cuts both ways: it also applies to any Snowfort claim built on a native gap.

### 4.3 The Well-Architected Framework, re-read

**Research question:** What is in Snowflake's framework today, what does Snowflake automate from it, and what stays advice?

**What the evidence says:** Five pillars, unchanged. The 2026 update added cross-cutting "lenses", an automated assessment run as a CoCo skill, and Blueprint Manager, which generates setup code (`sources/t3-waf-blog-2026-update.md`, `sources/t3-waf-blueprint-manager-repo.md`). The skill defines 67 controls and 82 checks: 67 run SQL, 15 ask the user a question (`sources/t3-waf-skill-skillmd.md`). Reliability is the most questionnaire-driven pillar; performance and security are fully automated (`sources/t3-waf-controls-reliability.md`, `sources/t3-waf-controls-performance.md`, `sources/t3-waf-controls-security.md`).

**Where sources agree:** The skill is a real, free, cross-pillar scored assessment, and it is not a supported product: it lives in a community repository whose README says Snowflake cannot guarantee correctness, it has no version number, and it does not appear in product release notes (strong; `sources/t3-waf-coco-skills-readme.md`, `sources/t3-waf-skill-commit-history.md`, `sources/t3-waf-release-notes-2026.md`).

**Where sources disagree:** The blog says the skill connects through built-in database roles; the skill file asks for ACCOUNTADMIN or ACCOUNT_USAGE access and names no narrower role (`sources/t3-waf-blog-2026-update.md` against `sources/t3-waf-skill-skillmd.md`). Unresolved, and the blog was read only through search snippets.

**What's missing:** No one has measured the skill's accuracy or whether two runs give the same score. The lens guides and the rewritten pillar pages could not be opened. The split between "automated" and "advice only" is this run's own comparison of two primary sources, not something a source states (`sources/t3-waf-sfquickstarts-pr3711.md`).

**Institutional vs. ground truth:** Snowflake presents the assessment as part of the framework. The one practitioner write-up calls it quick but flat: findings arrive unordered, in one even tone, as a snapshot with no drift tracking (`sources/t3-waf-dynamicdata-acid-test.md`). The one bug report shows a false alarm on MFA unresolved after four months (`sources/t3-waf-issue-80-sec2-false-positive.md`).

### 4.4 The agent platform and how a third-party tool plugs in

**Research question:** Through which doors can a tool like Snowfort reach customers inside Snowflake's AI assistant world?

**What the evidence says:** Four doors. (a) A CoCo skill: instructions plus SQL run under the user's role, shared by Git address, by pull request to Snowflake's community repository, or inside one account through the skill catalogue (`sources/t4-agent-coco-skills-community-repo.md`, `sources/t4-agent-skill-plugin-sharing.md`). (b) A custom tool for a Cortex Agent, and (c) a tool on a Snowflake-managed MCP server: both are stored procedures created inside the customer's own account (`sources/t4-agent-cortex-agents-manage.md`, `sources/t4-agent-managed-mcp-server.md`). (d) A Native App: the only route with Marketplace distribution (`sources/t4-agent-native-apps-agents-mcp-ga-rn.md`).

**Where sources agree:** There is no cross-customer registry for skills. The catalogue shares within one account only, and a vendor with a Marketplace product states that skills cannot be distributed through the Marketplace (`sources/t4-agent-skill-plugin-sharing.md`, `sources/t4-agent-neo4j-skills-distribution.md`). Plugins are not signed or verified by Snowflake (`sources/t4-agent-coco-desktop-plugins.md`). Agent use is billed per token on top of warehouse cost (`sources/t4-agent-ai-pricing.md`).

**Where sources disagree:** How safe the agent runtime is. Snowflake documents privilege ceilings and consumer grants (`sources/t4-agent-native-apps-consumer-agents-mcp.md`, `sources/t4-agent-oauth-token-exchange-rss.md`); a security firm showed a prompt injection that escaped the CoCo sandbox, fixed in February 2026 (`sources/t4-agent-promptarmor-sandbox-escape.md`); an academic study found 157 malicious skills among 98,380 in two public registries, none of them Snowflake's (`sources/t4-agent-arxiv-malicious-skills.md`).

**What's missing:** Whether a Native App can read ACCOUNT_USAGE; how a third party gets into the "official CoCo plugin marketplace"; what one agent-run audit costs in AI Credits; any evidence of customer demand for third-party agent tools. The only usage signals are Snowflake's own: 8,500 weekly active CoWork accounts and 32% of users on CoCo (`sources/t4-agent-futurum-q3-fy27-adoption.md`).

**Institutional vs. ground truth:** Almost all evidence here is Snowflake documentation. The one ground-level source is a list of issue titles on an MCP server Snowflake has since archived (`sources/t4-agent-snowflake-labs-mcp-issues.md`).

### 4.5 Where Snowfort overlaps

**Research question:** Rule by rule, is Snowfort duplicating, contradicting or adding to native Snowflake?

**What the evidence says:** Section 3 holds the full map. In short: 14 rules duplicate free, GA, always-on native checks; 54 duplicate something gated, paid, preview or weaker; 4 rules and the pillar model conflict; 71 rules add to a native feature; 21 have no native equivalent.

**Where sources agree:** The clearest duplicates are sign-in hygiene (rows 1 and 2) and unused-object waste (row 16). The clearest conflicts are Adaptive warehouses (row 14) and the six-pillar model (row 36).

**Where sources disagree:** Whether the WAF skill makes the scorecard itself redundant. On paper it scores every pillar; by its own text it is not an audit and may vary by model.

**What's missing:** A side-by-side run. Every verdict is from documents.

**Institutional vs. ground truth:** Not applicable; there is no field evidence on Snowfort versus native.

### Steel-man the contrarian

The bias-guard count is 7 agree to 1 disagree, above the 3:1 trigger. The seven "agree" sources all point out limits of native Snowflake, so the run leans toward "there is room for Snowfort". Here is the strongest honest case for the opposite view: **native is already enough, and a third-party audit tool is redundant.**

- Snowflake gives away a cross-pillar scored assessment. It is Apache 2.0, installs by asking the assistant to fetch a Git address, and updates with one sentence (`sources/t3-waf-coco-skills-readme.md`). A third of Snowflake users already use the assistant it runs in (`sources/t4-agent-futurum-q3-fy27-adoption.md`).
- Around eighty bundled skills cover cost, performance, governance, network security and Trust Center with no install step (`sources/t4-agent-coco-bundled-skills.md`, `sources/t3-waf-bundled-skills-docs.md`). A customer can simply ask.
- Native keeps closing the loop that Snowfort leaves open: Trust Center now writes and runs the fix (`sources/t1-sec-trust-center-remediation.md`). Snowfort deliberately has no fix command.
- The platform is removing the knobs. Adaptive Compute, automatic clustering keys and Autopilot classification each delete a class of misconfiguration instead of flagging it (`sources/t2-ops-adaptive-compute-docs.md`, `sources/t2-ops-optima-clustering-key-selection-ga.md`, `sources/t1-sec-sensitive-data-classification.md`).
- The pace favours Snowflake. The release index shows new governance and cost features almost weekly (`sources/t2-ops-rn-feature-updates-2026.md`), and a competitor's gap list was stale in months (`sources/t2-ops-revefi-adaptive-review.md`). Snowfort's own inventory records stale documentation, pre-rename function names and no Adaptive awareness.
- The "agree" sources are thin. Two predate GA, one is a single unverified account, one is a consultancy opinion with no run data.

Where the steel-man stops: the assessment skill says of itself that it is not a comprehensive audit; it keeps no history; its grading is done by a model; much of native is preview, opt-in or tied to dearer editions; and nothing native runs before deployment. The contrarian case is strong for a customer on Business Critical edition who lives in the assistant. It is weak for a team that wants the same number twice and a gate in its build pipeline.

## 5. Research

Findings by topic area. Each citation gives the card, its score band (keep, borderline) and its evidence level (L1 strongest to L9 weakest). "Failed rN" means the card failed citation verification in round N on location or punctuation; the quoted words were found on the source page in every case. Dates are as recorded on the cards.

### 5.1 Security and governance (17 cards)

- Trust Center has five scanner packages: Security Essentials, CIS Benchmarks, Threat Intelligence, AI Security, Data Security. Only Security Essentials is on by default and free on its schedule. Named scanners cover password-only users, account network policy, authentication-failure volume, dormant sign-ins, admin-privilege users and sensitive parameters. It documents its own limits: reader accounts unsupported, some CIS checks test only that a control exists. `sources/t1-sec-trust-center-overview.md` [keep, L4].
- Violation remediation went GA 2026-08-14: one-click fixes for ten CIS scanners, and CoCo-written fixes for everything else. From 2026-09-08 Snowflake auto-enables the AI Security package on Business Critical or Virtual Private accounts with a capacity contract. `sources/t1-sec-trust-center-remediation.md` [keep, L4].
- The dated release index records: posture reporting with a PDF (Preview 2026-09-23); finding notifications to Slack, Teams, PagerDuty, Jira and ServiceNow (GA 2026-11-11); the Data Security package (GA 2026-10-26); Sensitive Data Entitlement and Access reports (GA 2026-10-20); additive authentication features; and access-control changes including inherited grants (GA 2026-09-10) and temporary role grants (GA 2026-12-01). `sources/t1-sec-feature-updates-2026-index.md` [keep, L4; failed r3].
- Partners can ship scanner packages as Native Apps whose findings land in the Trust Center findings view, limited to one scanner type and 1,000 at-risk entities per scanner (baseline, GA 2026-03-20). `sources/t1-sec-trust-center-extensions.md` [keep, L4].
- CIS published Snowflake Foundations Benchmark v2.0.0 in July 2026; the change log is not public. `sources/t1-sec-cis-benchmark-v2.md` [keep, L4].
- Password-only sign-in is being blocked for all human users, and passwords for non-human users, in a phase rolling from August 2026; exemptions and extensions exist, and completion is not confirmed. `sources/t1-sec-mfa-password-deprecation.md` [keep, L4].
- Ingress policies (Preview 2026-10-22) admit or block requests on combined signals; a request must pass network, authentication and ingress policies. `sources/t1-sec-ingress-policies.md` [keep, L4].
- Join policies went GA 2026-12-09 for Enterprise or higher; tag-based aggregation, row access, projection and join policies went GA 2026-12-10. `sources/t1-sec-join-policies-ga.md` [keep, L4]. A hands-on test in preview found them enforcing as documented, with one unexplained failure that did not repeat. `sources/t1-sec-classmethod-tag-policies.md` [borderline, L5].
- Sensitive data classification (Enterprise or higher) gained Autopilot scheduling and an AI mode (GA 2026-12-07); no accuracy figures are published. `sources/t1-sec-sensitive-data-classification.md` [keep, L4].
- Data movement policies went GA 2026-08-19 (Enterprise or higher), with documented gaps in violation records. `sources/t1-sec-data-movement-policies.md` [keep, L4].
- Cortex AI Guardrails (Enterprise or higher) are opt-in and gained an audit view and a log-only mode; the documentation concedes false positives. `sources/t1-sec-cortex-ai-guardrails.md` [keep, L4].
- The AI Governance page (Preview 2026-11-19) audits CoCo and Cortex Agents usage and each agent's data exposure; it depends on tagging and classification already being in place. `sources/t1-sec-ai-governance-page.md` [keep, L4].
- Bundle 2026_07 (on by default from 2026-10-08 to 2026-10-16) replaces the invoker_identity column in access history, changes how Information Schema views show grants, and ends model-access control through CORTEX_MODELS_ALLOWLIST. Detail pages were not opened. `sources/t1-sec-bcr-2026-07-bundle.md` [keep, L4].
- Organization-wide premium views grew by 26 on 2026-09-08; they cost extra and by default need a capacity contract. `sources/t1-sec-org-usage-premium-views.md` [keep, L4].
- One account reports 6,547 CIS package runs in 132 days and 4,616 open CIS findings, and recommends disabling two packages; costs are modelled, not measured. `sources/t1-sec-tspannhw-trust-center-cost.md` [borderline, L5].
- A critic argues Cortex agents inherit the invoking role's privileges with no internal boundary. `sources/t1-sec-idsa-agent-access.md` [borderline, L7].

### 5.2 Cost, performance, reliability and operations (18 cards)

- Adaptive Compute went GA on AWS 2026-06-16 (Enterprise or higher). The customer no longer sets size, multi-cluster, query-acceleration or pause settings; two new dials exist; a per-query metering view is listed. `sources/t2-ops-adaptive-compute-docs.md` [keep, L4].
- A benchmark found the older warehouse type usually cheaper for sequential runs and Adaptive better for bursts. `sources/t2-ops-select-adaptive-vs-gen1.md` [borderline, L5]. A production team saw credits rise 26% and latency worsen, and reverted. `sources/t2-ops-devto-adaptive-etl-revert.md` [borderline, L5]. A vendor critique says native lacks per-query cost, per-user attribution and anomaly detection; primary documentation contradicts parts of each. `sources/t2-ops-revefi-adaptive-review.md` [borderline, L7].
- Per-user quotas went GA in release 10.29 (2026-08-15 to 2026-08-19); tag-scoped anomaly monitors entered Preview in the same release. `sources/t2-ops-rn-10-29-quotas-anomaly-monitors.md` [keep, L4].
- Account-level cost anomaly detection is always on at daily grain and flags unusual totals, not misconfiguration. `sources/t2-ops-cost-anomalies-docs.md` [keep, L4].
- Snowsight lists nine weekly Optimization insights naming wasteful objects; none covers timeouts, cloud-services ratio, data transfer, monitors or tagging. `sources/t2-ops-cost-insights-docs.md` [keep, L4].
- The FinOps Foundation paper (updated 2026-12-06) recommends auto-suspend values, statement timeouts, tagging and infrastructure-as-code enforcement as practices, without saying Snowflake flags them. `sources/t2-ops-finops-foundation-data-cloud.md` [keep, L4].
- Query insights flag spilling, queue overload, weak filters and bad joins per query, and skip multi-step plans, secure objects and hybrid tables. `sources/t2-ops-query-insights-docs.md` [keep, L4].
- Performance Explorer is a visual history, not a finding list. `sources/t2-ops-performance-explorer-docs.md` [keep, L4].
- Automatic clustering key selection (CLUSTER BY AUTO) went GA 2026-12-04 with a new IS_CLUSTER_BY_AUTO field. `sources/t2-ops-optima-clustering-key-selection-ga.md` [keep, L4].
- Inverse functions for user-defined and external functions went GA 2026-12-10; a capability, not a recommendation. `sources/t2-ops-inverse-functions-ga.md` [keep, L4; failed r3].
- The data quality dashboard is still Public Preview, opened to all Enterprise-or-higher users 2026-12-14. `sources/t2-ops-dq-dashboard-dec14-rn.md` [keep, L4].
- Optimized Refresh and RPO Assurance went GA 2026-09-30 (Business Critical or higher); nothing native flags an account with no failover group. `sources/t2-ops-optimized-refresh-rpo-docs.md` [keep, L4].
- Backups are on all editions with new ACCOUNT_USAGE views; no native check flags databases without a backup policy. `sources/t2-ops-backups-docs.md` [keep, L4].
- Orphan file deletion for Snowflake-managed Iceberg tables entered Preview 2026-11-30 and needs Support to enable. `sources/t2-ops-iceberg-orphan-file-deletion-docs.md` [keep, L4].
- Other dated items: pipeline features (adaptive refresh mode, EXPLAIN CHANGES), reliability features, and budgets widening by service. `sources/t2-ops-rn-feature-updates-2026.md` [keep, L4].
- CoCo's bundled skills cover cost, warehouses, workload performance, data quality, alerts and tasks in conversation; none is a scored cross-pillar review. `sources/t2-ops-coco-bundled-skills-docs.md` [keep, L4].

### 5.3 The Well-Architected Framework (17 cards)

- The 2026 update announced lenses, an automated assessment as a CoCo skill, and Blueprint Manager; five pillars remain. Read through search snippets only. `sources/t3-waf-blog-2026-update.md` [borderline, L9].
- The skill defines 67 controls and 82 checks, runs one AI subagent per pillar, grades "holistically" on three tiers, keeps no history, and carries a disclaimer that it is not a comprehensive audit. `sources/t3-waf-skill-skillmd.md` [keep, L4].
- Security checks cover network policy, MFA, SSO, service authentication, Trust Center scanners and Private Link; none covers masking, classification or role hierarchy. `sources/t3-waf-controls-security.md` [keep, L4].
- Cost checks are account-level ratios and counts. `sources/t3-waf-controls-cost.md` [keep, L4].
- Operational excellence mixes 13 automated checks with 6 questions; a DCM Projects check was added 2026-12-15. `sources/t3-waf-controls-opex.md` [keep, L4].
- Reliability has 19 controls, 8 of them questions, including six backup controls. `sources/t3-waf-controls-reliability.md` [keep, L4].
- Performance has 8 automated account-wide percentages; two read Snowflake's own query insights view. `sources/t3-waf-controls-performance.md` [keep, L4].
- The repository labels its skills community-contributed and says Snowflake cannot guarantee correctness; Apache 2.0 from 2026-12-02. `sources/t3-waf-coco-skills-readme.md` [keep, L4].
- The skill was added 2026-05-28 and changed three times in the window. `sources/t3-waf-skill-commit-history.md` [keep, L4].
- An MFA false alarm has been open since 2026-08-04. `sources/t3-waf-issue-80-sec2-false-positive.md` [keep, L8].
- Blueprint Manager generates SQL or Terraform from guided questions; it builds, it does not score; its licence forbids redistribution. `sources/t3-waf-blueprint-manager-repo.md` [keep, L4; failed r3].
- The five pillar guides were archived 2026-11-13 and replaced by "journey" pages; their text was not rewritten for the 2026 update. `sources/t3-waf-sfquickstarts-pr3711.md` [keep, L4].
- The framework update does not appear in product release notes. `sources/t3-waf-release-notes-2026.md` [keep, L4].
- Trust Center tests whether a measure is implemented, not whether it achieves its aim. `sources/t3-waf-trust-center-overview.md` [keep, L4; failed r2].
- Bundled skills overlap audit ground pillar by pillar. `sources/t3-waf-bundled-skills-docs.md` [keep, L4; failed r1 and r2].
- The workload performance skill reads past runs from ACCOUNT_USAGE and often needs the SNOWFLAKE.USAGE_VIEWER role. `sources/t3-waf-workload-performance-coco-docs.md` [keep, L4].
- A practitioner says the run is quick, findings come unordered, and the result is a snapshot. `sources/t3-waf-dynamicdata-acid-test.md` [borderline, L7].

### 5.4 The agent platform (28 cards)

- Cortex Agents accept ten tool types, including custom tools (stored procedures or functions), agent skills and MCP connectors. `sources/t4-agent-cortex-agents-manage.md` [keep, L4]; `sources/t4-agent-cortex-agents-overview.md` [keep, L4; failed r2].
- A custom tool needs only USAGE on the procedure; with default secondary roles an agent can reach beyond the selected role. `sources/t4-agent-agents-access-control.md` [keep, L4].
- The Snowflake-managed MCP server publishes procedures and functions as tools under two layers of access control, up to 50 tools per server. `sources/t4-agent-managed-mcp-server.md` [keep, L4].
- Agents can call an outside MCP server through an admin-created integration; Snowflake does not verify such servers. `sources/t4-agent-mcp-connectors.md` [keep, L4].
- Tools for Cortex AI Gateway went GA 2026-12-08; per-tool access control needs a paid add-on. `sources/t4-agent-ai-gateway-tools-ga.md` [keep, L4].
- A plugin bundles skills, subagents, hooks and MCP servers; install sources and marketplace wording come from a card that failed twice. `sources/t4-agent-coco-cli-plugins.md` [keep, L4; failed r2 and r3]. Plugins are not signed or verified by Snowflake. `sources/t4-agent-coco-desktop-plugins.md` [keep, L4].
- The native skill catalogue went GA 2026-10-22 and shares within one account only. `sources/t4-agent-skill-plugin-sharing.md` [keep, L4].
- About eighty bundled skills ship with the CLI, including trust-center, data-governance, network-security and cost-intelligence; none is a Well-Architected assessment. `sources/t4-agent-coco-bundled-skills.md` [keep, L4].
- The community repository accepts skills by pull request under Apache 2.0 and already holds the WAF assessment skill. `sources/t4-agent-coco-skills-community-repo.md` [keep, L4].
- A Marketplace vendor distributes its skill from GitHub and says Marketplace distribution of skills is not supported. `sources/t4-agent-neo4j-skills-distribution.md` [keep, L5].
- Native Apps can create agents and MCP servers (GA 2026-08-07). `sources/t4-agent-native-apps-agents-mcp-ga-rn.md` [keep, L4]; `sources/t4-agent-native-apps-agents-mcp.md` [keep, L4; failed r1 and r3]. Consumers must grant caller access before an app's agent can touch their objects. `sources/t4-agent-native-apps-consumer-agents-mcp.md` [keep, L4]. App code runs with the app's own rights unless the consumer grants more. `sources/t4-agent-native-apps-restricted-callers-rights.md` [keep, L4].
- A Native App can carry a web interface built on Snowflake App Runtime (Preview 2026-12-04). `sources/t4-agent-app-runtime-native-apps.md` [keep, L4].
- Restricted Session Scope is a privilege ceiling for agents: admin-managed GA 2026-09-03, `sources/t4-agent-rss-admin-managed-ga-rn.md` [keep, L4]; user-managed in CoCo GA 2026-09-14, `sources/t4-agent-rss-user-managed-coco-ga-rn.md` [keep, L4]; set through a session policy and active only when an agent is, `sources/t4-agent-agent-identity-rss.md` [keep, L4]; three ways to restrict a CLI session, `sources/t4-agent-coco-cli-restrict-session.md` [keep, L4]; delegated tokens can carry a scope, `sources/t4-agent-oauth-token-exchange-rss.md` [keep, L4]. Documented leaks come from a card that failed twice. `sources/t4-agent-restricted-session-scope.md` [keep, L4; failed r1 and r2].
- Agents, CoCo and CoWork bill in AI Credits per token, the same on every edition, on top of warehouse cost. `sources/t4-agent-ai-pricing.md` [keep, L4].
- A prompt injection made the CoCo CLI run commands outside its sandbox; fixed in version 1.0.25. `sources/t4-agent-promptarmor-sandbox-escape.md` [borderline, L5].
- A study of 98,380 skills in two public registries confirmed 157 malicious ones; no Snowflake channel was studied. `sources/t4-agent-arxiv-malicious-skills.md` [keep, L3].
- Snowflake archived its open-source MCP server on 2026-11-17 with 21 issues open. `sources/t4-agent-snowflake-labs-mcp-issues.md` [borderline, L8].
- Company-reported adoption: over 8,500 weekly active CoWork accounts and 32% of users on CoCo. `sources/t4-agent-futurum-q3-fy27-adoption.md` [borderline, L7].

## 6. Methodology

NOT fact-checked — citation failure rate above 5% after three verification rounds

### Research Design

**Research questions:**

1. For each Snowfort rule or capability, does native Snowflake now do the same job, and how well?
2. What did Snowflake ship between 2026-06-11 and 2026-12-24 for security and governance (track T1) and for cost, performance, reliability and operations (track T2)?
3. What does the Well-Architected Framework say and automate today (track T3)?
4. How can a third-party tool plug into Snowflake's agent platform (track T4)?

**Scope boundaries:**

- In scope: Snowflake documentation and release notes, Snowflake-Labs repositories, independent write-ups, and the Snowfort capability inventory (164 registered rules, package version 1.1.0).
- Out of scope: running anything in a Snowflake account; reading each Snowfort rule's SQL; Snowfort's earlier positioning research, which the inventory marks as quarantined context.

**Target audience:** the Snowfort maintainer deciding which rules to keep, change or drop, and how to package the tool.

**Methodology version:** deep-research, full tier. The version number was not stated in the inputs.

### Source Discovery

**Search strategy:** 102 web searches plus 2 direct sweeps of the Snowflake release-note index, run on 2026-12-24 across four tracks. Two searches failed because reddit.com and stackoverflow.com were not reachable by the search tool. Diversity targets: academic, institutional, practitioner, boots-on-the-ground, contrarian.

**Search log, by track:**

| Track              | Queries       | Falsif. or contr. | Kept |
|--------------------|---------------|-------------------|------|
| T1 security        | 24            | 9                 | 11   |
| T2 cost and ops    | 27 + 1 sweep  | 7                 | 20   |
| T3 WAF             | 26            | 4                 | 7    |
| T4 agent platform  | 25 + 1 crawl  | 4                 | 20   |
| Total              | 102 + 2       | 24                | 58   |

- "Kept" is the number of cards each track credited to a query. It is below 80 because many cards came from direct page reads and 11 cards were written later as replacements.

**Search log, by framing:**

| Framing                    | T1 | T2 | T3 | T4 | All |
|----------------------------|----|----|----|----|-----|
| Factual                    | 6  | 8  | 15 | 11 | 40  |
| Evaluative, practitioner   | 4  | 6  | 2  | 1  | 13  |
| Experiential               | 4  | 5  | 4  | 8  | 21  |
| Falsification, contrarian  | 9  | 7  | 4  | 4  | 24  |
| Academic                   | 1  | 1  | 1  | 1  | 4   |
| Direct sweep               | 0  | 1  | 0  | 1  | 2   |
| Total                      | 24 | 28 | 26 | 26 | 104 |

**Falsification and contrarian queries (one row each):**

| ID  | Track | Query topic                              | Kept |
|-----|-------|------------------------------------------|------|
| F1  | T1    | Trust Center limits, third-party posture | 0    |
| F2  | T1    | Password deprecation broke service users | 0    |
| F3  | T1    | Trust Center vs third-party gap critique | 0    |
| F4  | T1    | Classification accuracy, false positives | 1    |
| F5  | T1    | Posture vendors on Trust Center limits   | 0    |
| F6  | T1    | Forum: Trust Center false positives      | 1    |
| F7  | T1    | Cortex sandbox escape, CVE-2026-6442     | 0    |
| F8  | T1    | Guardrails bypass, independent test      | 0    |
| F9  | T1    | Was the password block delayed?          | 0    |
| F10 | T2    | Adaptive warehouse problems, cost rise   | 2    |
| F11 | T2    | Native cost management not enough        | 1    |
| F12 | T2    | Data quality monitoring limits, cost     | 0    |
| F13 | T2    | Cost anomaly false positives, lateness   | 0    |
| F14 | T2    | Backups and recovery limits              | 1    |
| F15 | T2    | Per-query cost view for Adaptive         | 0    |
| F16 | T2    | Is native observability sufficient?      | 0    |
| F17 | T3    | WAF skill inaccurate results             | 0    |
| F18 | T3    | WAF as marketing or lock-in              | 0    |
| F19 | T3    | Blueprint Manager hands-on limits        | 0    |
| F20 | T3    | AI-run audit varies vs fixed SQL checks  | 0    |
| F21 | T4    | CoCo problems and cost complaints        | 0    |
| F22 | T4    | CoCo CLI prompt injection, sandbox       | 1    |
| F23 | T4    | Agents in production: limits, cost       | 0    |
| F24 | T4    | Agents unreliable with custom tools      | 0    |

- 24 falsification or contrarian queries produced 7 kept cards. Seventeen returned nothing usable, which is itself a finding: critical field evidence on native Snowflake checkers is scarce.

**Total sources pulled for evaluation:** 80 carded, plus 71 triage-log entries (some covering groups of pages) that were read or screened and not carded.

### Source Evaluation

**Evaluation framework:** 10-dimension credibility rubric, summarised on each card as a band: keep (7.0 or above), borderline (5.0 to 6.9), reject (below 5.0).

**Evidence classification:** 9-level hierarchy, from L1 (systematic review) to L9 (marketing).

**Bias guards applied:** each card records whether the analyst agreed, disagreed or was neutral, and scores dimensions 5, 6 and 8 harder on agreement and more gently on disagreement.

**Bias-Guard Summary:**

| Bias-guard outcome                              | Count |
|-------------------------------------------------|-------|
| Agreed with source, scored harder               | 7     |
| Disagreed with source, scored more generously   | 1     |
| Neutral / no strong reaction                    | 72    |
| **Total sources evaluated**                     | 80    |

- The agree-to-disagree ratio is 7:1, above the 3:1 trigger. Falsification queries are listed above, and section 4 carries "Steel-man the contrarian".
- By track: T1 1/0/16, T2 2/1/15, T3 2/0/15, T4 2/0/26 (agree/disagree/neutral).

**Pre-verification card audit.** Two audit logs were named as inputs. `location-audit-A.md` is not present in the research directory, so its counts cannot be reported. `location-audit-B.md` covers the t3-waf and t4-agent cards and states that it changed no existing card. Its counts:

| Audit B outcome                              | Count |
|----------------------------------------------|-------|
| Existing cards modified                      | 0     |
| Replacement cards written                    | 3     |
| Exclusions recommended, not applied          | 5     |
| Round-1 failure needing a ruling             | 1     |
| Location fix needed, not applied             | 9     |
| Punctuation fix needed, not applied          | 2     |
| Quotes replaced                              | 0     |
| Claims dropped                               | 0     |
| Unreachable source                           | 1     |
| Checked, no change needed                    | 13    |

- The unreachable source is the June 2026 WAF blog (HTTP 403), carded as cached/partial.
- Because no exclusion was applied, every card still reads Core or Supporting, and all 80 count as included in this document.

**Citation-Verification Report** (full text in `verification-report.md`):

| Metric                  | Round 1    | Round 2    | Round 3    |
|-------------------------|------------|------------|------------|
| Total source cards      | 69         | 77         | 80         |
| Cards sampled           | 21 of 69   | 24 of 77   | 24 of 80   |
| Sample share            | 30.4%      | 31%        | 30%        |
| Verified                | 18         | 19         | 19         |
| Failed                  | 3          | 5          | 5          |
| Inaccessible            | 0          | 0          | 0          |
| Failure rate            | 14.3%      | 20.8%      | 20.8%      |
| Failure-rate band       | >10%       | >10%       | >10%       |

- The gate requires a band of 5% or below. It was not met in any round, so this deliverable ships marked as not fact-checked.
- Kinds of failure across the three rounds: 11 of the 13 failed rulings were wrong-section or wrong-paragraph locations; 2 were punctuation (a full stop added where the source sentence continues, and " - " where the page has a colon). No quote's words were absent from its source.
- Nine distinct cards failed at least once: `t3-waf-bundled-skills-docs`, `t3-waf-trust-center-overview`, `t3-waf-blueprint-manager-repo`, `t4-agent-native-apps-agents-mcp`, `t4-agent-restricted-session-scope`, `t4-agent-coco-cli-plugins`, `t4-agent-cortex-agents-overview`, `t1-sec-feature-updates-2026-index`, `t2-ops-inverse-functions-ga`.
- Rounds 2 and 3 both noted that cards described by their replacements as failed were never marked excluded, so they stayed in the sample pool and failed again. Leaving those out, round 3 would have been 3 of 22 (13.6%), still above 10%.
- All three verifiers disclosed that they could not compare raw page text: the fetch tool returns excerpts through a summarising model.

**Paywall and access scan.** Ten items were flagged as paywalled, member-only or registration-gated and were not read: 3 in T1 (the CIS benchmark document and two Medium posts on Trust Center remediation), 0 in T2, 1 in T3 (a Medium post), 6 in T4 (five Medium-hosted posts, including a practitioner-built security audit skill directly comparable to Snowfort, and one scan report behind a free account). Nothing was paid for or registered for. Separately, every snowflake.com page outside the documentation site returned HTTP 403, so Snowflake's blog, engineering blog, WAF product page and lens guides were not read in place.

### Inclusion/Exclusion Results

**Summary:**

| Category                   | Count |
|----------------------------|-------|
| Total sources evaluated    | 80    |
| Included, Core             | 43    |
| Included, Supporting       | 37    |
| Excluded                   | 0     |
| Overrides applied          | 0     |

- Six exclusions were recommended by the card audit and not applied (see above). Eleven borderline cards were kept as the only voice for a perspective or for a unique finding; none carries a formal override label.

**Distribution by evidence level:**

| Level | Description                          | Count |
|-------|--------------------------------------|-------|
| 1     | Systematic review / meta-analysis    | 0     |
| 2     | RCT                                  | 0     |
| 3     | Large-scale observational            | 1     |
| 4     | Expert consensus / professional body | 66    |
| 5     | Practitioner case study              | 6     |
| 6     | Qualitative research                 | 0     |
| 7     | Expert opinion / thought leadership  | 4     |
| 8     | Anecdotal / personal experience      | 2     |
| 9     | Marketing / promotional              | 1     |

- Levels 1 and 2 are both 0, so section 2 carries the "NO PRIMARY EVIDENCE" banner. Level 4 here is mostly official vendor documentation, the closest fit in the hierarchy.

**Distribution by source category:**

| Category            | Included | Excluded |
|---------------------|----------|----------|
| Academic            | 1        | 0        |
| Institutional       | 68       | 0        |
| Practitioner        | 4        | 0        |
| Boots-on-the-ground | 4        | 0        |
| Contrarian          | 3        | 0        |

**Distribution by credibility band:**

| Band       | Weighted average | Count | Disposition  |
|------------|------------------|-------|--------------|
| keep       | 7.0 or above     | 69    | 69 included  |
| borderline | 5.0 to 6.9       | 11    | 11 included  |
| reject     | below 5.0        | 0     | none carded  |

**Real cut made this run:** rejected before carding were an unbylined scraper mirror of the WAF blog (T3), an anonymous aggregator piece on CoCo token limits (T4), and a stale vendor comparison table and a pre-window competitor benchmark (T2). The lowest-scoring sources that cleared the bar were `t1-sec-tspannhw-trust-center-cost` (the only first-hand Trust Center usage account), `t2-ops-revefi-adaptive-review` (the only in-window contrarian) and `t4-agent-snowflake-labs-mcp-issues` (the only reachable first-hand user evidence).

**Count reconciliation:** 80 card files in `sources/`; 80 in the tables above (17 + 18 + 17 + 28 by track); 80 cited in section 5; 80 listed in section 7.

### Perspective Balance

| Topic area        | Academic | Institutional | Practitioner | Boots | Contrarian |
|-------------------|----------|---------------|--------------|-------|------------|
| T1 security       | N        | Y (14)        | Y (1)        | Y (1) | Y (1)      |
| T2 cost and ops   | N        | Y (15)        | Y (1)        | Y (1) | Y (1)      |
| T3 WAF            | N        | Y (15)        | Y (1)        | Y (1) | N          |
| T4 agent platform | Y (1)    | Y (24)        | Y (1)        | Y (1) | Y (1)      |

- Every topic meets the three-of-five minimum, but each non-institutional cell holds one card. Institutional sources are 85% of the base.
- Academic gaps in T1 to T3 are genuine absences after targeted searches. T3 has no independent contrarian on the framework itself.

### Limitations

- The citation gate failed three times. Treat quote locations as unreliable until the cards are corrected.
- No experiment was run. No Snowflake account was queried, the WAF skill was not executed, and Snowfort was not run against any native feature.
- This synthesis read every card's citation, evidence level, band, bias-guard, decision and perspective fields, and the key findings of the eleven replacement cards. For the other cards it relied on the track returns' distilled findings and did not re-read each card body.
- The Snowfort side of the map rests on rule names and one-line descriptions. T2 mapped rules from class names. No rule's SQL or thresholds were compared with a native check.
- Vendor documentation dominates. Efficacy claims for every native detector are the vendor's own; no independent evaluation was found.
- Release coverage ends at 2026-12-15. Snowflake's blog and guide pages were unreachable, so Summit and BUILD announcements, private previews and roadmap statements are missing.
- Edition requirements are often simply not stated. "Not stated" is not evidence that all editions qualify.
- Field evidence is thin and old: the two Adaptive data points predate GA, and Reddit and Stack Overflow were unreachable.
- Credibility scores come from single evaluators with no second rater.
- One named input, `location-audit-A.md`, was not available.

## 7. Bibliography

Every included source. Format: card file, citation, band | evidence level | decision, then its contribution. "Failed rN" marks a card that failed citation verification on location or punctuation in round N.

### T1 Security and governance (17)

- `sources/t1-sec-feature-updates-2026-index.md`: Snowflake Inc. "Feature updates earlier in 2026." Snowflake Documentation, release notes; entries through 2026-12-15. keep | L4 | Core. Failed r3. Dated record of what shipped for security in the window.
- `sources/t1-sec-trust-center-overview.md`: Snowflake Inc. "Trust Center overview." Snowflake Documentation. keep | L4 | Core. The five scanner packages, what is free, and the stated limits.
- `sources/t1-sec-trust-center-remediation.md`: Snowflake Inc. "Using the Trust Center." Snowflake Documentation. keep | L4 | Core. One-click and CoCo remediation; auto-enable rules.
- `sources/t1-sec-trust-center-extensions.md`: Snowflake Inc. "Using Trust Center extensions." Snowflake Documentation. keep | L4 | Supporting. How a partner rule set can live inside Trust Center.
- `sources/t1-sec-mfa-password-deprecation.md`: Snowflake Inc. "Planning for the deprecation of single-factor password sign-ins." Snowflake Documentation. keep | L4 | Core. The platform-level MFA mandate and its exemptions.
- `sources/t1-sec-join-policies-ga.md`: Snowflake Inc. "Dec 9, 2026: Join policies (General availability)." Release note. keep | L4 | Core. GA date and edition for join and tag-based policies.
- `sources/t1-sec-sensitive-data-classification.md`: Snowflake Inc. "Introduction to sensitive data classification." Snowflake Documentation. keep | L4 | Core. Autopilot and AI-mode classification; edition gate.
- `sources/t1-sec-data-movement-policies.md`: Snowflake Inc. "Data movement policies." Snowflake Documentation. keep | L4 | Core. Native exfiltration controls and their documented gaps.
- `sources/t1-sec-ingress-policies.md`: Snowflake Inc. "Ingress policies." Snowflake Documentation (Preview). keep | L4 | Supporting. A new third sign-in gate.
- `sources/t1-sec-cortex-ai-guardrails.md`: Snowflake Inc. "Cortex AI Guardrails." Snowflake Documentation. keep | L4 | Core. Opt-in agent guardrails and their audit view.
- `sources/t1-sec-ai-governance-page.md`: Snowflake Inc. "AI Governance." Snowflake Documentation (Preview). keep | L4 | Core. Native audit page for agent usage and exposure.
- `sources/t1-sec-org-usage-premium-views.md`: Snowflake Inc. "Premium views in the organization account." Snowflake Documentation. keep | L4 | Supporting. Organization-wide governance views and their cost.
- `sources/t1-sec-bcr-2026-07-bundle.md`: Snowflake Inc. "2026_07 Bundle (Enabled by default)." Behavior change release notes. keep | L4 | Supporting. Metadata changes that an external audit reads.
- `sources/t1-sec-cis-benchmark-v2.md`: Center for Internet Security. "CIS Benchmarks July 2026 Update." CIS Insights blog, July 2026. keep | L4 | Supporting. The independent baseline moved to v2.
- `sources/t1-sec-classmethod-tag-policies.md`: Kawabata (Classmethod, Inc.). Hands-on test of the four tag-based policy types. 2026-08-06. borderline | L5 | Supporting. Independent check that tag-based policies enforce as documented.
- `sources/t1-sec-tspannhw-trust-center-cost.md`: tspannhw. "trustcenterifallon.md." GitHub repository SNACKAI-CoCo-AIQueries, 2026. borderline | L5 | Supporting. The only first-hand account of Trust Center volume and cost.
- `sources/t1-sec-idsa-agent-access.md`: Neha Duggal. "When your Snowflake AI agent can query everything you can query." Identity Defined Security Alliance blog, 2026-06-02. borderline | L7 | Supporting. Contrarian case on agent privileges.

### T2 Cost, performance, reliability and operations (18)

- `sources/t2-ops-rn-feature-updates-2026.md`: Snowflake Inc. "Feature updates earlier in 2026." Release-notes index; entries 2026-06-01 to 2026-12-15. keep | L4 | Core. Dated record for cost, pipeline and reliability items.
- `sources/t2-ops-adaptive-compute-docs.md`: Snowflake Inc. "Adaptive Compute." Snowflake Documentation. keep | L4 | Core. What customers no longer set, and the new dials.
- `sources/t2-ops-rn-10-29-quotas-anomaly-monitors.md`: Snowflake Inc. "10.29 Release Notes: Aug 15, 2026 - Aug 19, 2026." keep | L4 | Core. Per-user quotas GA and anomaly monitors in Preview.
- `sources/t2-ops-cost-anomalies-docs.md`: Snowflake Inc. "Introduction to cost anomalies." Snowflake Documentation. keep | L4 | Core. Always-on anomaly detection and its scope.
- `sources/t2-ops-cost-insights-docs.md`: Snowflake Inc. "Using Optimization insights to save." Snowflake Documentation. keep | L4 | Core. The nine native savings recommendations.
- `sources/t2-ops-query-insights-docs.md`: Snowflake Inc. "Using query insights to improve performance." Snowflake Documentation. keep | L4 | Core. Native per-query problem detection.
- `sources/t2-ops-performance-explorer-docs.md`: Snowflake Inc. "Performance Explorer." Snowflake Documentation. keep | L4 | Supporting. A chart view, not a finding list.
- `sources/t2-ops-optima-clustering-key-selection-ga.md`: Snowflake Inc. "Dec 4, 2026: Optima Clustering automatic clustering key selection (General availability)." keep | L4 | Core. Snowflake now picks clustering keys on request.
- `sources/t2-ops-inverse-functions-ga.md`: Snowflake Inc. "Dec 10, 2026: Inverse functions for UDFs and external functions (General availability)." keep | L4 | Supporting. Failed r3. A capability that duplicates no rule.
- `sources/t2-ops-dq-dashboard-dec14-rn.md`: Snowflake Inc. "Dec 14, 2026: Significant improvements to the data quality dashboard public preview." keep | L4 | Core. The dashboard is still Preview.
- `sources/t2-ops-optimized-refresh-rpo-docs.md`: Snowflake Inc. "Optimized Refresh and RPO Assurance." Snowflake Documentation. keep | L4 | Core. New failover features and auditable columns.
- `sources/t2-ops-backups-docs.md`: Snowflake Inc. "Backups for disaster recovery and immutable storage." Snowflake Documentation. keep | L4 | Core. Backup views exist; no native coverage check.
- `sources/t2-ops-iceberg-orphan-file-deletion-docs.md`: Snowflake Inc. "Orphan file deletion for Snowflake-managed Iceberg tables." Snowflake Documentation. keep | L4 | Supporting. A Preview clean-up feature no rule covers.
- `sources/t2-ops-coco-bundled-skills-docs.md`: Snowflake Inc. "CoCo CLI bundled skills." Snowflake Documentation. keep | L4 | Core. Which bundled skills touch cost and operations.
- `sources/t2-ops-revefi-adaptive-review.md`: Girish Bhat (Revefi). "Snowflake Adaptive Compute review." Revefi blog, updated 2026-09-15. borderline | L7 | Supporting. Contrarian gap list, partly contradicted.
- `sources/t2-ops-select-adaptive-vs-gen1.md`: Jeff Skoldberg (SELECT). "Adaptive vs Gen1: Where does Snowflake's new warehouse actually save you money?" 2026-05-29. borderline | L5 | Supporting. Benchmark on when Adaptive costs more.
- `sources/t2-ops-devto-adaptive-etl-revert.md`: Krishna Tangudu. "Evaluating Adaptive Warehouses for ETL: Why We Reverted to Standard." DEV Community, 2026-05-27. borderline | L5 | Supporting. First-hand production revert.
- `sources/t2-ops-finops-foundation-data-cloud.md`: FinOps Foundation working group. Paper on FinOps for data cloud platforms, updated 2026-12-06. keep | L4 | Core. Independent practice list that native does not flag.

### T3 The Well-Architected Framework (17)

- `sources/t3-waf-skill-skillmd.md`: Snowflake-Labs. "well-architected-framework-assessment/SKILL.md." GitHub; 2026-05-28 to 2026-12-15. keep | L4 | Core. How the assessment skill runs, grades and limits itself.
- `sources/t3-waf-controls-security.md`: Snowflake-Labs. "security_governance.yaml" (skill controls). keep | L4 | Core. The security checks, and what is absent.
- `sources/t3-waf-controls-cost.md`: Snowflake-Labs. "cost_optimization.yaml" (skill controls). keep | L4 | Core. Account-level cost ratios and counts.
- `sources/t3-waf-controls-opex.md`: Snowflake-Labs. "operational_excellence.yaml" (skill controls). keep | L4 | Core. Operations checks and the DCM Projects change.
- `sources/t3-waf-controls-reliability.md`: Snowflake-Labs. "reliability.yaml" (skill controls). keep | L4 | Core. Reliability controls, including six on backups.
- `sources/t3-waf-controls-performance.md`: Snowflake-Labs. "performance.yaml" (skill controls). keep | L4 | Core. Eight account-wide performance percentages.
- `sources/t3-waf-coco-skills-readme.md`: Snowflake-Labs. "README.md," coco-skills repository. keep | L4 | Core. Community status, licence and disclaimer.
- `sources/t3-waf-skill-commit-history.md`: Snowflake-Labs. Commit history for the assessment skill, 2026-05-28 to 2026-12-15. keep | L4 | Core. When the skill appeared and changed.
- `sources/t3-waf-issue-80-sec2-false-positive.md`: sfc-gh-eheilman. Issue #80, "WAF SEC-2 (MFA Enforcement)...", Snowflake-Labs/coco-skills, 2026-08-04. keep | L8 | Supporting. A confirmed open false alarm.
- `sources/t3-waf-blueprint-manager-repo.md`: Snowflake-Labs. "blueprint-manager" repository README and tree. keep | L4 | Core. Failed r3. What Blueprint Manager builds and its licence.
- `sources/t3-waf-blog-2026-update.md`: Snowflake. "Architecting for the AI Era with the Snowflake Well-Architected Framework." 2026-06-16; cached/partial access. borderline | L9 | Supporting. The announcement of lenses, skill and blueprints.
- `sources/t3-waf-sfquickstarts-pr3711.md`: sfc-gh-amadan. Pull request #3711, "Retire duplicate guides superseded by journey topics (DG-242)," Snowflake-Labs/sfquickstarts, 2026-11-13. keep | L4 | Core. Pillar guides archived; basis for the automated-versus-advice split.
- `sources/t3-waf-dynamicdata-acid-test.md`: Florencia Rottoli (DynamicData). "Snowflake Well-Architected Framework: The Acid Test." 2026-10-28. borderline | L7 | Supporting. The one practitioner view of an assessment run.
- `sources/t3-waf-bundled-skills-docs.md`: Snowflake Inc. "CoCo CLI bundled skills." Snowflake Documentation. keep | L4 | Supporting. Failed r1 and r2. Bundled skills by pillar.
- `sources/t3-waf-trust-center-overview.md`: Snowflake Inc. "Trust Center overview." Snowflake Documentation. keep | L4 | Supporting. Failed r2. Trust Center's stated depth limit.
- `sources/t3-waf-release-notes-2026.md`: Snowflake Inc. "Server release notes and feature updates, earlier in 2026." keep | L4 | Supporting. The WAF update is absent from product release notes.
- `sources/t3-waf-workload-performance-coco-docs.md`: Snowflake Inc. "Analyze Workload Performance with CoCo." Snowflake Documentation. keep | L4 | Supporting. Access needs of the workload skill.

### T4 The agent platform (28)

- `sources/t4-agent-cortex-agents-overview.md`: Snowflake Inc. "Cortex Agents." Snowflake Documentation. keep | L4 | Core. Failed r2. Overview of agents and tool types.
- `sources/t4-agent-cortex-agents-manage.md`: Snowflake Inc. "Create and manage agents." Snowflake Documentation. keep | L4 | Core. The ten tool types; custom tools.
- `sources/t4-agent-agents-access-control.md`: Snowflake Inc. "Access control and authentication" (Cortex Agents). keep | L4 | Core. What an agent tool is allowed to reach.
- `sources/t4-agent-managed-mcp-server.md`: Snowflake Inc. "Snowflake-managed MCP server." Snowflake Documentation. keep | L4 | Core. Tool publishing, limits and access control.
- `sources/t4-agent-mcp-connectors.md`: Snowflake Inc. "MCP Connectors." Snowflake Documentation. keep | L4 | Supporting. Calling a vendor-hosted MCP server.
- `sources/t4-agent-ai-gateway-tools-ga.md`: Snowflake Inc. "Dec 8, 2026: Tools for Cortex AI Gateway (General availability)." keep | L4 | Supporting. Admin-governed tool distribution.
- `sources/t4-agent-coco-cli-plugins.md`: Snowflake Inc. "CoCo CLI plugins." Snowflake Documentation. keep | L4 | Core. Failed r2 and r3. Plugin contents and install sources.
- `sources/t4-agent-coco-desktop-plugins.md`: Snowflake Inc. "Plugins in CoCo Desktop." Snowflake Documentation. keep | L4 | Supporting. Plugins are unsigned and unverified.
- `sources/t4-agent-skill-plugin-sharing.md`: Snowflake Inc. "Share skills and plugins." Snowflake Documentation. keep | L4 | Core. The catalogue shares within one account only.
- `sources/t4-agent-coco-bundled-skills.md`: Snowflake Inc. "CoCo CLI bundled skills." Snowflake Documentation. keep | L4 | Core. The eighty bundled skills.
- `sources/t4-agent-coco-skills-community-repo.md`: Snowflake-Labs. "coco-skills" repository README. keep | L4 | Core. The community channel and its terms.
- `sources/t4-agent-native-apps-agents-mcp.md`: Snowflake Inc. "Use Cortex Agents and MCP servers in an app." Snowflake Documentation. keep | L4 | Core. Failed r1 and r3. Provider-side rules for agents in apps.
- `sources/t4-agent-native-apps-agents-mcp-ga-rn.md`: Snowflake Inc. "Aug 7, 2026: Snowflake Native Apps: Cortex Agents and MCP servers (General availability)." keep | L4 | Core. GA date and the three object types.
- `sources/t4-agent-native-apps-consumer-agents-mcp.md`: Snowflake Inc. "Use app-created Cortex Agents and MCP servers." Snowflake Documentation. keep | L4 | Core. What the consumer must grant and inspect.
- `sources/t4-agent-native-apps-restricted-callers-rights.md`: Snowflake Inc. "Use owner's rights and restricted caller's rights in an app." Snowflake Documentation. keep | L4 | Supporting. Whose privileges app code runs with.
- `sources/t4-agent-app-runtime-native-apps.md`: Snowflake Inc. "Dec 4, 2026: Snowflake App Runtime in Snowflake Native Apps (Preview)." keep | L4 | Supporting. A web interface option for Native Apps.
- `sources/t4-agent-restricted-session-scope.md`: Snowflake Inc. "Restricted Session Scope for agents." Snowflake Documentation. keep | L4 | Supporting. Failed r1 and r2. The privilege ceiling and its leaks.
- `sources/t4-agent-rss-admin-managed-ga-rn.md`: Snowflake Inc. "Sep 3, 2026: Restricted Session Scope for agents (General availability)." keep | L4 | Supporting. Admin-managed ceiling GA.
- `sources/t4-agent-rss-user-managed-coco-ga-rn.md`: Snowflake Inc. "Sep 14, 2026: User-managed Restricted Session Scope in CoCo (General availability)." keep | L4 | Supporting. Per-chat read-only mode GA.
- `sources/t4-agent-agent-identity-rss.md`: Snowflake Inc. "Agent identity." Snowflake Documentation. keep | L4 | Supporting. How and when the ceiling applies.
- `sources/t4-agent-coco-cli-restrict-session.md`: Snowflake Inc. "CoCo CLI," section "Restrict a session." keep | L4 | Supporting. Three ways to narrow a CLI session.
- `sources/t4-agent-oauth-token-exchange-rss.md`: Snowflake Inc. "OAuth token exchange for agent delegation." Snowflake Documentation. keep | L4 | Supporting. Delegated tokens that carry a scope.
- `sources/t4-agent-ai-pricing.md`: Snowflake Inc. "Snowflake AI pricing." Snowflake Documentation. keep | L4 | Core. Per-token AI Credit billing.
- `sources/t4-agent-neo4j-skills-distribution.md`: Neo4j, Inc. "Skills for Cortex Code." Neo4j documentation. keep | L5 | Supporting. A vendor ships its skill from GitHub.
- `sources/t4-agent-promptarmor-sandbox-escape.md`: PromptArmor Threat Intel Team. "Snowflake Cortex AI Escapes Sandbox and Executes Malware." Disclosed 2026-03-16. borderline | L5 | Supporting. A fixed agent-runtime vulnerability.
- `sources/t4-agent-arxiv-malicious-skills.md`: Liu, Y. et al. "'Do Not Mention This to the User': ..." arXiv preprint, v4 2026-06-10. keep | L3 | Supporting. Malicious skills in public registries.
- `sources/t4-agent-snowflake-labs-mcp-issues.md`: Snowflake-Labs/mcp users. "Issues · Snowflake-Labs/mcp." GitHub; archived 2026-11-17. borderline | L8 | Supporting. User-reported MCP server problems.
- `sources/t4-agent-futurum-q3-fy27-adoption.md`: Futurum Research. "Snowflake Q3 FY 2027: CoWork Unlocks Demand From Business..." 2026-12-04. borderline | L7 | Supporting. Company-reported adoption figures.

### Excluded sources

No carded source is marked excluded. Six cards carry an unapplied exclusion recommendation from the card audit: `t3-waf-bundled-skills-docs`, `t3-waf-trust-center-overview`, `t4-agent-coco-cli-plugins`, `t4-agent-cortex-agents-overview`, `t4-agent-restricted-session-scope` and `t4-agent-native-apps-agents-mcp`. Sources screened and not carded (71 triage-log entries) are summarised in section 6.
