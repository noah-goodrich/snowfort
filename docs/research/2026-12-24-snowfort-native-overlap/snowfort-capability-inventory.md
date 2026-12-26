Generated: 2026-12-24

# Snowfort capability inventory (T5, internal, code-and-docs only)

Scope: `packages/snowfort-audit/` at a fresh checkout of origin/main (package version 1.1.0 in `pyproject.toml`; CHANGELOG 1.1.0 dated 2026-05-11). No web research. Source of truth is the registry `infrastructure/rule_registry.py::get_all_rules()` plus the rule modules under `src/snowfort_audit/domain/rules/`. The shipped `docs/RULES_CATALOG.md` is stale (see Notes) and was not used as the source.

## 0. Headline numbers

- Registered built-in rules: **164** (matches CHANGELOG 1.1.0 and the June 2026 docs). Package README still says 116 (stale).
- One more rule class exists but is retired and unregistered: `SEC_001` AdminExposureCheck (security.py).
- Offline-capable rules: **10** (COST_001, COST_005, REL_003 via `check()` on manifest definitions; STAT_001-006 and SQL_001 via `check_static()` on .sql/.sql.j2/.py files). Everything else is online-only.
- Rules count by ID prefix and by the pillar the code actually assigns (`pillar_from_rule_id`):

| Prefix | Rules | Pillar assigned by code |
|--------|-------|-------------------------|
| SEC    | 43    | Security                |
| STAT   | 6     | Security (PILLAR_MAP)   |
| COST   | 47    | Cost                    |
| PERF   | 18    | Performance             |
| SQL    | 1     | Performance (PILLAR_MAP)|
| OPS    | 16    | Operations              |
| GOV    | 16    | Governance              |
| REL    | 10    | Reliability             |
| CORTEX | 7     | Other (no prefix map)   |

- Pillar totals as scored: Security 49, Cost 47, Performance 19, Operations 16, Governance 16, Reliability 10, Other 7 = 164.

## 1. Rule inventory

Abbreviations used in the "src" field:

- AU = SNOWFLAKE.ACCOUNT_USAGE
- QH = AU.QUERY_HISTORY, TR = AU.TAG_REFERENCES, PR = AU.POLICY_REFERENCES
- GTR / GTU = AU.GRANTS_TO_ROLES / AU.GRANTS_TO_USERS
- WLH / WMH = AU.WAREHOUSE_LOAD_HISTORY / AU.WAREHOUSE_METERING_HISTORY
- TSM = AU.TABLE_STORAGE_METRICS, AH = AU.ACCESS_HISTORY
- TC = SNOWFLAKE.TRUST_CENTER
- "SHOW x" = a SHOW / DESCRIBE command run through the cursor
- "offline" = runs on manifest.yml / SQL files, no connection
- Severity: C critical, H high, M medium, L low (as set in code, not the catalog)
- File = module under `src/snowfort_audit/domain/rules/`

Every line below is `ID | name | sev | what it checks | src | file`. Descriptions for the RBAC (SEC_001a-d, SEC_024-029) and sizing (COST_034-040, PERF_020-023) rules come from class names, docstrings and conventions, not a line-by-line read of the logic.

### Security pillar (SEC_* 43, plus STAT_* 6 = 49)

SEC_* rules:

- SEC_001 | Admin Exposure | C | RETIRED, class exists but is not registered; replaced by SEC_001a-d | GTR/GTU or SHOW GRANTS OF ROLE | security.py
- SEC_001a | Admin Grant Count | H | ACCOUNTADMIN holder count vs min 2 / max 3 convention, including role-chain grants | GTR+GTU (fallback SHOW GRANTS OF ROLE) | rbac.py
- SEC_001b | Dormant Admin Accounts | H | Admin users with no recent login | SHOW USERS + grants | rbac.py
- SEC_001c | Admin As Default Role | H | Users whose default role is an admin role | SHOW USERS | rbac.py
- SEC_001d | Legacy Identity Duplication | C | Legacy admin identities duplicating a current identity | SHOW USERS | rbac.py
- SEC_002 | MFA Enforcement | C | Admin users without MFA / Duo | SHOW USERS + admin grants | security.py
- SEC_003 | Network Perimeter | C | No account network policy or open 0.0.0.0/0 policy | SHOW PARAMETERS NETWORK_POLICY, DESCRIBE NETWORK POLICY, AU.USERS | security.py
- SEC_004 | Public Grants | H | Privileges granted to PUBLIC | SHOW GRANTS TO ROLE PUBLIC | security.py
- SEC_005 | User Ownership | M | Objects owned by users instead of roles | SHOW <object types> | security.py
- SEC_006 | Service User Security | H | Service users with passwords or missing RSA keys | SHOW USERS | security.py
- SEC_007 | Zombie Users | H | Users with no login for more than the zombie window (default 90 d) | SHOW USERS | security.py
- SEC_007_ROLE | Service Role Scope | H | SVC_ roles reaching more than one database | GTR | security_advanced.py
- SEC_007_USER | Service User Scope | H | Service users with direct access to more than one database | GTR | security_advanced.py
- SEC_008 | Zombie Roles | L | Orphan or empty roles | SHOW ROLES, GTR, GTU | security.py
- SEC_008_ROLE | Read-Only Role Integrity | C | _RO roles holding write privileges | GTR | security_advanced.py
- SEC_008_USER | Read-Only User Integrity | C | _RO users holding write privileges | GTR | security_advanced.py
- SEC_009 | Data Masking Policy Coverage | M | Sensitive-tagged columns without a masking policy | TR, PR | security.py
- SEC_010 | Row Access Policy Coverage | M | Tables with sensitive data but no row access policy | TR, PR | security.py
- SEC_011 | Federated Authentication | M | Password-only users; recommends SSO or key-pair | SHOW USERS | security.py
- SEC_012 | Password Policy | M | No password policy in account | SHOW PASSWORD POLICIES IN ACCOUNT | security.py
- SEC_013 | Data Exfiltration Prevention | H | PREVENT_UNLOAD_TO_INLINE_URL / storage-integration params | SHOW PARAMETERS ... IN ACCOUNT | security.py
- SEC_014 | Private Connectivity | L | No network policy; suggests private link | SHOW PARAMETERS, SHOW NETWORK POLICIES | security.py
- SEC_015 | SSO Coverage | M | Non-SSO users in an SSO-enabled account | AU.USERS | security.py
- SEC_016 | MFA Account Enforcement | C | REQUIRE_MFA_FOR_ALL_USERS not enabled | SHOW PARAMETERS ... IN ACCOUNT | security.py
- SEC_017 | CIS Benchmark Scanner | M | Trust Center CIS scanner package not enabled | TC.SCANNER_PACKAGES (LOCAL.TRUST_CENTER fallback) | security.py
- SEC_018 | PAT Governance | H | Programmatic access tokens with no expiry or expiry above 90 d | AU.PROGRAMMATIC_ACCESS_TOKENS | security_advanced.py
- SEC_019 | AI_REDACT Policy Coverage | M | Sensitive-tagged columns without AI_REDACT masking | SNOWFLAKE.CORE.SEMANTIC_CATEGORY, TR, PR | security_advanced.py
- SEC_020 | Authorization Policy Coverage | M | Warehouses lacking an authorization policy | AU.WAREHOUSES | security_advanced.py
- SEC_021 | Trust Center Findings | H | Unresolved HIGH/CRITICAL Trust Center findings | TC.FINDINGS | security_advanced.py
- SEC_022 | PrivateLink Enforcement | M | PrivateLink configured but public endpoint not restricted | SYSTEM$ALLOWLIST_PRIVATELINK, SHOW PARAMETERS | security_advanced.py
- SEC_023 | SPCS Security | M | Snowpark Container Services without documentation comment (per catalog; thin check) | SHOW SERVICES IN ACCOUNT | security_advanced.py
- SEC_024 | Orphan Role Ratio | L | Share of roles with no users/privileges above threshold | AU.ROLES, SHOW ROLES, GTR, GTU | rbac.py
- SEC_025 | God Role Detection | H | Roles with excessive or MANAGE GRANTS-class privileges | GTR | rbac.py
- SEC_026 | Privilege Concentration | M | Privileges concentrated in few roles | GTR | rbac.py
- SEC_027 | Role Flow Validation | M | Role-to-user / role hierarchy flow against convention | GTU | rbac.py
- SEC_028 | User Role Explosion | L | Users holding too many roles | GTU | rbac.py
- SEC_029 | Incomplete Department Roles | L | Department role set missing expected functional roles | GTR (role graph) | rbac.py
- SEC_030 | Trust Center Scanner Status | H | Trust Center scanner packages disabled | TC.SCANNER_PACKAGES | security_posture.py
- SEC_031 | Session Policy | H | No session policy in account | SHOW SESSION POLICIES IN ACCOUNT | security_posture.py
- SEC_032 | Brute Force Detection | H | 5+ failed logins from same user in 7 d | AU.LOGIN_HISTORY | security_posture.py
- SEC_033 | Private Link Ratio | M | Private-endpoint login ratio below 80% | AU.LOGIN_HISTORY | security_posture.py
- SEC_034 | Large Export Volume | M | User exported more than 1M rows in 7 d | AU.COPY_HISTORY | security_posture.py
- SEC_035 | Periodic Rekeying | M | Periodic data rekeying not enabled | SHOW PARAMETERS ... IN ACCOUNT | security_posture.py
- SEC_036 | Threat Intelligence Findings | C | Open Trust Center Threat Intelligence findings | TC.FINDINGS | security_posture.py

STAT_* rules (offline static analysis; pillar mapped to Security by `PILLAR_MAP["STAT"]`):

- STAT_001 | Hardcoded Environment Check | L | _DEV/_PROD suffixes hardcoded in SQL | offline check_static | static.py
- STAT_002 | Naked Drop Statement | H | DROP TABLE/SCHEMA without guard | offline | static.py
- STAT_003 | Secret Exposure | C | Hardcoded secrets/keys in code | offline | static.py
- STAT_004 | MERGE Pattern Recommendation | M | INSERT INTO ... SELECT where MERGE is idempotent | offline | static.py
- STAT_005 | Dynamic Table Complexity | M | Dynamic Table definitions with more than 5 JOINs | offline | static.py
- STAT_006 | Anti-Pattern SQL Detection | M | ORDER BY without LIMIT, OR in JOIN, UNION vs UNION ALL | offline | static.py

### Cost pillar (COST_* 47)

Classic cost rules:

- COST_001 | Aggressive Auto-Suspend | M | Warehouses with loose AUTO_SUSPEND (convention default 1 s) | offline check() + SHOW WAREHOUSES, TR | cost.py
- COST_002 | Zombie Warehouses | H | Warehouses unused more than 7 d | AU.WAREHOUSE_EVENTS_HISTORY, SHOW WAREHOUSES | cost.py
- COST_003 | Cloud Services Ratio | M | Cloud services credits above 10% of compute | WMH | cost.py
- COST_004 | Runaway Query Protection | H | Account STATEMENT_TIMEOUT above 1 h | SHOW PARAMETERS | cost.py
- COST_005 | Multi-Cluster Safeguard | L | Scaling policy on multi-cluster warehouses | offline check() only | cost.py
- COST_006 | Underutilized Warehouse | L | Over-provisioned, low load | WLH | cost.py
- COST_007 | Stale Table Detection | M | Large tables not queried for 90+ d | AH, TSM | cost.py
- COST_008 | Staging Table Type | M | Permanent staging-named tables carrying fail-safe cost | TSM | cost.py
- COST_009 | Per-Warehouse Statement Timeout | M | Warehouses at default 48 h or no timeout | SHOW WAREHOUSES, SHOW PARAMETERS, AU.OBJECT_PARAMETERS | cost.py
- COST_010 | QAS Eligibility | M | Warehouses eligible for Query Acceleration | AU.QUERY_ACCELERATION_ELIGIBLE | cost.py
- COST_011 | Workload Heterogeneity | M | Mixed workloads via variance analysis | QH | cost_extensions.py
- COST_012 | High-Churn Permanent Tables | M | Permanent tables with high DML churn (consider transient) | TSM | cost.py
- COST_013 | Unused Materialized View | M | MVs refreshed but not queried in 30 d | AH, AU.MATERIALIZED_VIEW_REFRESH_HISTORY | cost.py
- COST_014 | Automatic Clustering Cost/Benefit | M | High clustering credits vs pruning benefit | AU.AUTOMATIC_CLUSTERING_HISTORY | cost.py
- COST_015 | Search Optimization Cost/Benefit | M | High SOS credits | AU.SEARCH_OPTIMIZATION_HISTORY | cost.py

Cortex cost family (cortex_cost.py; 30-day window, 50k-row cap, payload columns excluded via EXCLUDE):

- COST_016 | Cortex AI Function Credit Budget | H | Days over daily credit limit | AU.CORTEX_AI_FUNCTIONS_USAGE_HISTORY
- COST_017 | Cortex AI Function Model Allowlist | M | Calls to non-allowlisted models (snowfort-side allowlist from conventions) | same view
- COST_018 | Cortex AI Function Query Tag Coverage | M | More than 20% rows without QUERY_TAG | same view
- COST_019 | Cortex AI Function Per-User Spend Outlier | M | Users above 3x median | same view
- COST_020 | Cortex AI SQL Adoption | L | Usage of the AISQL view | AU.CORTEX_AISQL_USAGE_HISTORY
- COST_021 | Cortex Code CLI Per-User Limit | M | Users near/over daily CLI credit limit | AU.CORTEX_CODE_CLI_USAGE_HISTORY
- COST_022 | Cortex Code CLI Zombie Usage | L | CORTEX_USER role holders with no CLI use for 30 d | same view + SHOW GRANTS
- COST_023 | Cortex Code CLI Credit Spike | H | Day-over-day above 5x | same view
- COST_024 | Cortex Agent Budget Enforcement | H | Agents without an attached Budget | AU.CORTEX_AGENT_USAGE_HISTORY + SHOW BUDGETS
- COST_025 | Cortex Agent Spend Cap | H | Per-agent credits above threshold | same view
- COST_026 | Cortex Agent Tag Coverage | M | Agents with null AGENT_TAGS | same view
- COST_027 | Snowflake Intelligence Daily Spend | H | Daily spend above threshold | AU.SNOWFLAKE_INTELLIGENCE_USAGE_HISTORY
- COST_028 | Snowflake Intelligence Governance | M | No cost-center tag attribution | same view
- COST_029 | Cortex Search Consumption Breakdown | M | SERVING/EMBED split unexpected or cap breach | AU.CORTEX_SEARCH_DAILY_USAGE_HISTORY
- COST_030 | Cortex Search Zombie Service | M | Zero-serving services still burning batch refresh credits | same view
- COST_031 | Cortex Analyst Per-User Quota | M | Users above daily request quota | AU.CORTEX_ANALYST_USAGE_HISTORY
- COST_032 | Cortex Analyst Enabled Without Budget | H | Analyst enabled, no account budget | same view + AU.BUDGETS
- COST_033 | Cortex Document Processing Spend | M | AI_PARSE_DOCUMENT + AI_EXTRACT spend above threshold | AU.CORTEX_DOCUMENT_PROCESSING_USAGE_HISTORY
- COST_041 | Cortex Auto-Model Routing Recommendation | L | Explicit large-model calls (hardcoded list incl. llama3.1-405b, claude-3-5/3-7-sonnet) | AU.CORTEX_AI_FUNCTIONS_USAGE_HISTORY
- COST_042 | Cortex Power User Credit Concentration | M | Few users dominating credits | same view
- COST_043 | Cortex LLM Public Role Access | H | SNOWFLAKE.CORTEX.* functions grantable to PUBLIC (checks 6 legacy function signatures) | SHOW GRANTS ON FUNCTION
- COST_044 | Cortex Session Growth Trend | L | Sustained month-over-month Cortex credit growth | AU.METERING_DAILY_HISTORY

Directive B (warehouse sizing and storage; sizing.py):

- COST_034 | Consolidation Candidates | M | Warehouse pairs with low combined P50 utilization | WLH
- COST_035 | Savings Projection | L | Dollar savings estimate from downsizing (pricing.yaml credit rates) | WMH, WLH
- COST_036 | Dormant Warehouse | H | Warehouses with zero queries still running | QH, AU.WAREHOUSES
- COST_037 | Excessive Time Travel Retention | M | Large tables, long retention, no recent queries | AH, TSM, AU.TABLES
- COST_038 | Clone Sprawl | L | Excessive or stale clones | TSM
- COST_039 | Cold Storage Migration Candidate | M | Large unclustered rarely-queried tables | AH, TSM, AU.TABLES
- COST_040 | Stale Table Storage Impact | L | Ranks stale tables by storage cost (window cut 365 to 90 d) | AH, TSM

Other:

- COST_045 | Data Transfer Monitoring | M | High cross-region/egress transfer in 7 d | AU.DATA_TRANSFER_HISTORY | cost.py
- COST_046 | Isolation Pivot (Elephant Detection) | M | Recommends isolating heavy queries on a dedicated warehouse | QH | strategy.py
- COST_047 | Inactive User License Impact | L | Inactive users with active grants | AU.USERS, GTU | cost.py

### Performance pillar (PERF_* 18, plus SQL_001 = 19)

- PERF_001 | Cluster Key Validation | H | Large tables missing or with poor clustering | AU.TABLES, SYSTEM$CLUSTERING_DEPTH | perf.py
- PERF_002 | Query Queuing Detection | M | Sustained queuing | QH | perf.py
- PERF_003 | Remote Spillage (Critical) | C | Remote spill, undersized warehouse | QH | perf.py
- PERF_003_SMART | "Reliability (Undersized)" (SpillingMemoryCheck) | C | Smart pivot: Snowpark-optimized suggestion for spilling warehouses | QH | workload.py
- PERF_004 | Local Spillage (Warning) | H | Local spill | QH | perf.py
- PERF_005 | Poor Partition Pruning Detection | M | Low pruning ratio | AU.TABLE_PRUNING_HISTORY | perf.py
- PERF_006 | Workload Efficiency (Oversized) | M | Oversized warehouses, "Pincer" analysis | QH | workload.py
- PERF_007 | Gen 2 Upgrade Opportunity | L | DML-heavy workloads suited to Gen2 | QH | type_advisor.py
- PERF_008 | Snowpark Optimization | M | Memory-bound workloads for Snowpark-optimized | QH | type_advisor.py
- PERF_009 | Cache Contention (Eviction) | M | ETL evicting BI cache | QH | perf_extensions.py
- PERF_010 | Dynamic Table Lag Check | M | DTs repeatedly exceeding TARGET_LAG | AU.DYNAMIC_TABLE_REFRESH_HISTORY | perf.py
- PERF_011 | Clustering Key Quality | M | Cluster key anti-patterns (more than 4 expr, MOD) | AU.TABLES | perf.py
- PERF_012 | Warehouse Workload Isolation | M | Mixed BI + ETL on one warehouse | QH | perf.py
- PERF_013 | Query Latency SLO | M | P99 above threshold | QH | perf.py
- PERF_020 | Three-Layer Utilization Profile | M | Under/over-utilized vs P50 convention | WLH | sizing.py
- PERF_021 | Query Duration Anomaly | L | Duration outliers | QH | sizing.py
- PERF_022 | Workload Isolation | M | Isolation by workload type (overlaps PERF_012 and COST_046) | QH | sizing.py
- PERF_023 | Auto-Suspend Optimization | L | Auto-suspend vs idle gap (overlaps COST_001) | QH, AU.WAREHOUSES | sizing.py
- SQL_001 | No SELECT * | M | SELECT * in views/SQL files; uses sqlfluff | offline check_static | static.py

### Operations pillar (OPS_* 16)

- OPS_001 | Mandatory Tagging | M | Missing COST_CENTER, OWNER, ENVIRONMENT tags | SHOW WAREHOUSES, SHOW DATABASES, TR | op_excellence.py
- OPS_002 | Resource Monitoring | M | Missing resource monitors | SHOW RESOURCE MONITORS, SHOW WAREHOUSES | op_excellence.py
- OPS_003 | Alert Configuration | L | No alerts or none resumed | SHOW ALERTS | op_excellence.py
- OPS_004 | Object Documentation | L | Databases/schemas missing comments | SHOW DATABASES | op_excellence.py
- OPS_005 | SLO Efficiency (Throttler) | L | Warehouses much faster than SLO (oversized) | QH | ops.py
- OPS_006 | Resize Churn (Stability) | L | Frequent manual resizing | QH | ops_extensions.py
- OPS_007 | Notification Integration | L | No notification integration for alerts | SHOW NOTIFICATION INTEGRATIONS | op_excellence.py
- OPS_008 | Observability Infrastructure | L | No dedicated observability database | SHOW DATABASES | op_excellence.py
- OPS_009 | IaC Drift Readiness | L | Warehouses/DBs without MANAGED_BY tag | TR, SHOW WAREHOUSES, SHOW DATABASES | op_excellence.py
- OPS_010 | Event Table Configuration | L | No customer-owned event table | SHOW EVENT TABLES IN ACCOUNT | op_excellence.py
- OPS_011 | Data Metric Functions Coverage | L | No DMF references | AU.DATA_METRIC_FUNCTION_REFERENCES | op_excellence.py
- OPS_012 | Alert Execution Reliability | M | Alert success rate low over 7 d | AU.ALERT_HISTORY | op_excellence.py
- OPS_013 | Developer Sandbox Sprawl | L | Dropped DBs with Time Travel above 7 d | AU.DATABASES | op_excellence.py
- OPS_014 | Permifrost Drift Check | M | Actual grants diverge from Permifrost YAML; opt-in via --permifrost-spec | spec file + GTU | op_excellence.py
- OPS_015 | IaC Tool Detection | L | Detects Terraform/dbt/etc from query text/tags | QH (regex) | iac_drift.py
- OPS_016 | IaC Drift Indicators | M | Non-service-account DDL and MANAGED_BY tag coverage | QH, TR | iac_drift.py

### Governance pillar (GOV_* 16)

- GOV_001 | Future Grants Anti-Pattern | M | Manual FUTURE GRANTS | GTR | governance.py
- GOV_002 | Documentation Coverage | L | Production objects missing comments | AU.TABLES | governance.py
- GOV_003 | Account Budget Enforcement | C | No active Snowflake Budget | AU.BUDGETS | governance.py
- GOV_004 | Sensitive Data Classification Coverage | M | PII-like columns without classification tag | AU.COLUMNS, TR | governance.py
- GOV_005 | AI-Classify Sensitive Column Masking Coverage | H | AI_CLASSIFY-tagged columns without masking | TR, PR | governance.py
- GOV_006 | Inbound Share Risk | M | Inbound shares without owner tag/doc | AU.DATABASES | governance.py
- GOV_007 | Outbound Share Risk | H | Outbound shares without expiry or per-consumer grants | AU.SHARES | governance.py
- GOV_008 | Cross-Region Inference Risk | H | CORTEX_ENABLED_CROSS_REGION on with data-residency-tagged objects | SHOW PARAMETERS, TR | governance.py
- GOV_009 | Iceberg Table Governance | M | Iceberg tables missing catalog integration/retention | AU.ICEBERG_TABLES | governance.py
- GOV_025 | dbt Grant Target Validation | M | dbt-issued grants to non-functional roles | QH (grant fetcher) | iac_drift.py
- GOV_026 | dbt Schema Ownership | L | Schema ownership vs dbt convention | AU.SCHEMATA, QH | iac_drift.py
- GOV_030 | Unmasked Sensitive Columns | H | Sensitive-named columns with no masking policy | AU.COLUMNS, PR | sensitive_data.py
- GOV_031 | Untagged Sensitive Columns | M | Sensitive-named columns with no tag | AU.COLUMNS, AU.TAG_REFERENCES_COLUMNS | sensitive_data.py
- GOV_032 | No Row-Access Policy on Sensitive Table | H | Sensitive tables without RAP | AU.COLUMNS, PR | sensitive_data.py
- GOV_033 | Over-Permissive Sensitive Table Access | M | Broad grants on sensitive tables | AU.COLUMNS, GTR | sensitive_data.py
- GOV_034 | Content-Based PII Detection | H | Samples distinct column values for SSN/email/card patterns; DISABLED by default (enable_content_sampling=False); the only rule that reads customer row data | AU.COLUMNS + SELECT DISTINCT on user tables | sensitive_data.py

### Reliability pillar (REL_* 10)

- REL_001 | Replication Gaps | C | Production DBs not in a replication group | SHOW REPLICATION DATABASES, SHOW DATABASES | reliability.py
- REL_002 | Retention Safety | H | Production tables with 0-day Time Travel | AU.TABLES | reliability.py
- REL_003 | Schema Instability | H | ENABLE_SCHEMA_EVOLUTION = TRUE | offline check() + AU.TABLES / SHOW TABLES | reliability.py
- REL_004 | Failover Group Completeness | M | Failover groups missing account objects | SHOW FAILOVER GROUPS | reliability.py
- REL_005 | Replication Lag Monitoring | M | Lag above threshold | AU.REPLICATION_GROUP_REFRESH_HISTORY | reliability.py
- REL_006 | Adequate Time Travel Retention | L | Production tables with only 1 d | AU.TABLES | reliability.py
- REL_007 | Failed Task Detection | M | Recurring task failures in 7 d | AU.TASK_HISTORY | reliability.py
- REL_008 | Pipeline Object Replication | M | DBs with pipes not replicated | AU.PIPES, AU.REPLICATION_DATABASES | reliability.py
- REL_009 | Dynamic Table Refresh Lag | M | Actual lag above 1.5x target | AU.DYNAMIC_TABLE_REFRESH_HISTORY | reliability.py
- REL_010 | Dynamic Table Failure Detection | H | DTs in FAILED state in last 24 h | AU.DYNAMIC_TABLE_REFRESH_HISTORY | reliability.py

### Cortex AI governance (CORTEX_* 7; pillar resolves to "Other")

All use the scan-context prefetch; return [] when offline or when the view is missing (errno 2003).

- CORTEX_001 | Cortex Search Service Governance | M | Search services without governance controls | SHOW CORTEX SEARCH SERVICES, SHOW GRANTS ON CORTEX SEARCH SERVICE | cortex_governance.py
- CORTEX_002 | Cortex Analyst Semantic Model Audit | M | Analyst use without governed semantic models; detected by text-matching query text | QH | cortex_governance.py
- CORTEX_003 | Cortex Agent Governance | H | Agent sessions above limits / no access controls; text match on query text | QH | cortex_governance.py
- CORTEX_004 | Cortex Intelligence Governance | M | Snowflake Intelligence used by roles lacking controls | AU.METERING_DAILY_HISTORY | cortex_governance.py
- CORTEX_005 | Cortex Fine-Tuning Cost Tracking | M | Idle fine-tuned models incurring storage; regex on query text | QH | cortex_governance.py
- CORTEX_006 | Cortex LLM Function Sprawl | L | Roles using too many distinct Cortex LLM functions; keyword match | QH | cortex_governance.py
- CORTEX_007 | Cortex Serverless AI Budget Gap | H | Serverless AI spend with no budget | AU.METERING_DAILY_HISTORY, SNOWFLAKE.LOCAL.BUDGETS | cortex_governance.py

## 2. Interfaces and modes

### CLI (entry point `snowfort` = `snowfort_audit.__main__:main`, click)

- `snowfort login [--reset]`: prompts, prints `export SNOWFLAKE_*` lines, used as `eval "$(snowfort login)"`. Auth choices: mfa (username_password_mfa), keypair (snowflake_jwt), pat (snowflake), browser (externalbrowser).
- `snowfort audit scan`: flags `--offline`, `--path`, `--verbose/-v`, `--log-level`, `--workers N` (default 4, parallel account-level rules), `--include-snowfort-db`, `--cortex`, `--guided` / `--auto`, `--account/--user/--role/--authenticator`, `--manifest` (JSON to stdout), `--rule ID` (repeatable; the only include mechanism, no --exclude-rule), `--rules-dir` (default ./custom_rules), `--billing-model on_demand|reserved`, `--quiet/-q`, `--persist`, `--profile`, `--no-tui`, `--permifrost-spec`.
- `snowfort audit show`: reads cache; `--pillar`, `--rule-id`, `--severity`, `--resource`, `--count-only`, `--interactive`, `--output/-o` (YAML export), `--re-scan`, plus connection flags.
- `snowfort audit rules [RULE_ID]`: lists registered rules or one rule's rationale/remediation plus convention defaults.
- `snowfort audit bootstrap [--role] [--keypair --key-path --dry-run --snowflake-user]`: creates AUDITOR role and grants (IMPORTED PRIVILEGES on SNOWFLAKE, warehouse usage), or generates an RSA-2048 keypair and prints the ALTER USER SQL.
- `snowfort audit demo-setup` / `demo-teardown`: seed/remove deliberately bad objects (ACCOUNTADMIN; resources/demo_setup.sql).
- `snowfort audit deploy-dashboard [--role]`: PUT + CREATE STREAMLIT of the multi-page Streamlit-in-Snowflake app (also `snowflake.yml` for `snow streamlit deploy`).
- `snowfort audit calculator-inputs`: emits JSON inputs for the Snowflake Pricing Calculator from account usage.

### Output and report formats

- Rich scorecard: 0-100 overall, A-F grade, per-pillar breakdown, violations table; guided (concept-grouped, TTY default) or flat (piped/CI default); `--quiet` one-liner.
- Textual TUI (`interface/tui.py`): keyboard drill-down pillar, severity, rule; launched by default on a TTY after a scan.
- JSON manifest (`--manifest`): `{"violations": [...], "metadata": {...}}`; each violation has rule_id, resource_name, message, severity, pillar, remediation_instruction, remediation_key, category (ACTIONABLE/EXPECTED/INFORMATIONAL), context, blast_radius, quick_win.
- YAML report (`show -o`), including a `cortex_summary` block (tl_dr, top_risks, quick_wins) when `--cortex` was used.
- Scan cache at `.snowfort/audit_cache.json`; `.snowfort/config.yml` stores account topology/environments.
- Persistence: `--persist` writes `SNOWFORT.AUDIT.SCAN_METADATA` and `SNOWFORT.AUDIT.SCAN_VIOLATIONS` (auto-creates DB/schema); Streamlit-in-Snowflake app (`streamlit/`: Dashboard, Explorer, Trends) reads them.
- Scoring (docs/SEVERITY_AND_GRADING.md, domain/results.py): per pillar start 100, minus 10/5/2/1 per C/H/M/L finding, floor 0; overall = unweighted mean of pillars; grades A 90+, B 80-89, C 70-79, D 60-69, F below 60. An "adjusted" score counts only ACTIONABLE findings. No context/tier concept exists.

### Modes

- Offline (`--offline`, `--path`): loads manifest.yml definitions plus walks .sql, .sql.j2, .py files; only the 10 offline-capable rules run. No Snowflake connection.
- Online (default): connects via the snowflake-connector, runs rules in parallel with a shared `ScanContext` prefetch/cache (GRANTS_TO_ROLES/USERS, TAG_REFERENCES, TABLES, SHOW WAREHOUSES/USERS/DATABASES/ROLES). A rule error becomes an ERRORED finding (not a silent pass); only errno 2003 (object not found) is swallowed.
- Default role AUDITOR; excluded DBs: SNOWFLAKE, SNOWFLAKE_SAMPLE_DATA, and SNOWFORT unless `--include-snowfort-db`.

### Conventions, config, extensibility

- Conventions in `pyproject.toml` under `[tool.snowfort.conventions.*]` (admin DB/role/user names, warehouse auto-suspend 1 s, statement timeout 3600 s, MCW policy ECONOMY, naming regexes, MFA/network-policy requirements, 2-3 admins, required tags COST_CENTER/OWNER/ENVIRONMENT, MANAGED_BY iac tag) plus thresholds sub-tables (zombie_user_days, high_churn, network_perimeter trusted ranges, mandatory_tagging, iac_drift, dbt_grants, Cortex thresholds, security posture thresholds, enable_content_sampling). Credit prices under `[tool.snowfort.audit]`.
- No per-rule suppression or exclusion; only threshold overrides and `--rule` inclusion.
- Custom rules: entry-point group `snowarch.audit.rules` (installed plugin) or a local `--rules-dir` folder of Rule subclasses with no-arg constructors.
- Rule metadata per rule: id, name, severity, rationale, remediation, remediation_key. There is no tier, deprecated, native-equivalent or default_disabled field in the code at this checkout.

### Cortex and AI usage

- `--cortex` (online only): `CortexSynthesizer` runs `SELECT SNOWFLAKE.CORTEX.COMPLETE(model, prompt)` with default model `mistral-large`, over at most 50 violations, producing TL_DR / TOP_RISKS / QUICK_WINS. Fully-qualified names in messages are replaced with `<RESOURCE_n>` before the prompt. Hard-disable with `SNOWFORT_DISABLE_CORTEX=1`. Uses the legacy function name, not AI_COMPLETE.
- 29 rules audit Cortex spend and governance (22 COST_016-033/041-044, 7 CORTEX_*).
- Cortex Code skills in `packages/snowfort-audit/.cortex/skills/`: `snowfort-audit` (run scan --manifest, parse, emit remediation SQL), `snowfort-audit-interactive` (multi-phase triage, challenge mode, remediation plan YAML, optional execution via sql_execute with safety confirmations), `snowarch-audit` (older variant). These shell out to the `snowfort` CLI; they are the only Cortex-agent integration.
- No MCP server, no Agent SDK integration, no Cortex Agent/Native App packaging in code (grep for MCP hits only strategy/plan docs). `native_app/` scaffold was removed in 1.1.0. The "fix" command is intentionally absent (diagnostician, not remediator).

### Packaging and distribution

- PyPI package `snowfort-audit`, hatchling build, Python >= 3.10, MIT. `.github/workflows/publish-snowfort-audit.yml` publishes on GitHub release via PyPI trusted publishing (id-token). CI: `ci.yml` (ruff, mypy, pytest, coverage gate 80%, raised to 85% per a June decision record) and `adversarial-review.yml`.
- Runtime deps: click, keyring, pydantic, pyyaml, rich, textual, snowflake-connector-python, sqlfluff. Optional `deploy` extra: snowflake-cli. Dev extra includes streamlit, pandas, plotly.
- Not verified here: whether 1.1.0 is actually on PyPI (no network); repo decision records mention a broken pipx smoke test (2026-06-12).
- Architecture: Clean Architecture layers (domain, use_cases, infrastructure, interface) enforced by import-linter and pylint-clean-architecture; `_vendor/` holds an inlined connection/gateway layer.

## 3. Prior research (read-only context, quarantined: do not generate options from this)

### 3a. Files found and not found

- Read: `docs/research/2026-06-11-summit-2026-article-validation.md`.
- Read: scratchpad `snowfort-repositioning-2026-06-proposal.md` (484 lines, status "Proposal (do not apply)", branch docs/repositioning-2026-06) and `snowfort-pr24.md` (the PR description).
- Also read for context: `docs/brainstorms/2026-06-11-snowfort-strategy-council.md` (first 120 lines), `.borg/knowledge/decisions/20260612-snowfort-reposition-not-kill.md`, and in-repo `docs/STRATEGIC_ANALYSIS.md` (2026-04-06).
- NOT FOUND: `docs/research/2026-05-25-gtm/` does not exist (the research dir holds only the 2026-06-11 file; a repo-wide search for "gtm" hit only the council doc and an unrelated eval file). The GTM research is a gap for this inventory.

### 3b. June 2026 positioning (verbatim where quoted)

Old public copy as of June (per the proposal's gap audit): root README "Your Snowflake account is bleeding money in places you can't see. snowfort scans it and shows you where."; landing page tag "The only WAF scorecard for Snowflake."; pyproject description "Clean Architecture WAF auditor for Snowflake".

Proposed positioning:

- Headline: "The one CI-gateable Well-Architected scorecard for Snowflake."
- Body: "snowfort runs 164 deterministic checks across all six Snowflake WAF pillars — Cost, Security, Performance, Reliability, Operations, and Governance — and hands you an A-through-F grade per pillar plus an overall score. No agent, no cloud sign-up, no LLM required."
- Claim: "Snowflake's native surfaces (Trust Center, Cost Insights, Adaptive Compute) cover security and basic cost. Nobody grades Reliability, Performance-config, and Operations with a number you can commit to source control and gate a deploy on."
- Package README lede: "The one CI-gateable Well-Architected scorecard for Snowflake." plus "Run it on a live account or run it with `--offline` in CI to gate deploys before a bad change reaches prod."
- Proposed pyproject description: "CI-gateable six-pillar WAF scorecard for Snowflake".
- Guardrail (section 2e): "Complement, not competitor. snowfort grades your Snowflake account deterministically across all six Well-Architected pillars. Trust Center and CoCo are your remediation layer, not your competition: Trust Center detects and CoCo fixes, both inside Snowflake's perimeter. snowfort does the grading before you deploy, outside the perimeter, from source control, with an answer that does not change between runs. The right workflow is: snowfort grades and gates in CI; Trust Center monitors live; CoCo remediates."
- Explicit non-claims: does not replace Trust Center CIS scanner; does not replace CoCo AI remediation; no auto-fix (no `fix` command); DOES claim a deterministic six-pillar letter grade from a CLI with no cloud sign-up is not available natively, and that the offline CI gate has no native equivalent.
- Tier model: first-class (counts toward pillar score, CRITICAL/HIGH fail the CI gate) vs context/informational (`"tier": "context"` in manifest; reported, not scored, never blocks CI). Estimated about 20-25 rules to context tier, 139-144 first-class. A rule-level `tier_online` / `tier_offline` split was raised as an open decision.
- Logged dissent: "the standalone `--offline` CI gate is first-class and must not be deprecated in favor of a Skill-only surface."
- Decision record 2026-06-12 `snowfort-reposition-not-kill`: "Reposition snowfort as a six-pillar WAF scorecard tool and ship as a CoCo MCP Skill, rather than deprecating it" (confidence 0.7; reasoning: scorecard angle is the defensible niche, MCP Skill is a moat via integration, Reveal is the template).
- PR description (pr24): "Verdict: only ~3-5 rules truly deprecate to native; ~15-20 demote to a context tier; ~140 stay first-class (Reliability/Perf/Ops + offline CI gate have no native equal)."
- April 2026 in-repo analysis (STRATEGIC_ANALYSIS.md): Q1-2026 Trust Center Extensions, Cortex Code Governance Skills and Cortex Code in Snowsight "cover 60-80% of ... security and governance rules"; recommendation "Ship"; pivot to cost/performance/reliability/operations positioning; re-evaluate in 6 months.

### 3c. Native-first migration table (June 2026, from the proposal section 2d)

Labels: DEPRECATE = full native parity, no offline or cross-pillar value; DEMOTE = partial parity, keep in manifest as context tier, not scored; KEEP = no native equivalent or native is online-only and the offline gate is unreachable natively. Native surfaces cited then: Trust Center Data Security GA (2026-04-24, CIS + Security Essentials + Threat Intel), Network Policy Advisor GA (2026-03-13), MFA mandate (Oct 2026), Adaptive Compute, Cost Insights, native AI governance GA (2026-03-02).

Security (IDs as written in the proposal):

| IDs | Rec | Native feature cited |
|-----|-----|----------------------|
| SEC_002 | DEPRECATE | MFA mandate (Oct 2026), TC CIS |
| SEC_016 | DEPRECATE | REQUIRE_MFA_FOR_ALL_USERS native |
| SEC_032 | DEPRECATE | TC Threat Intel |
| SEC_011, SEC_015 | DEMOTE | TC Security Essentials |
| SEC_003, SEC_014 | DEMOTE | Network Policy Advisor, TC CIS |
| SEC_001 | DEMOTE | TC CIS privilege checks |
| SEC_004 | DEMOTE | TC CIS PUBLIC grants |
| SEC_007 | DEMOTE | TC inactive-user detection |
| SEC_012 | DEMOTE | TC CIS password policy |
| SEC_013 | DEMOTE | TC CIS unload params |
| SEC_031 | DEMOTE | TC session policy presence |
| SEC_036 | DEMOTE | TC Threat Intel findings |
| SEC_005, 006, 008 | KEEP | none |
| SEC_007_ROLE/_USER | KEEP | none |
| SEC_008_ROLE/_USER | KEEP | none |
| SEC_009, SEC_010 | KEEP | none |
| SEC_017, SEC_030 | KEEP | meta-checks on TC |
| SEC_018 - SEC_020 | KEEP | none |
| SEC_033 - SEC_035 | KEEP | none |
| GOV_030 - GOV_034 | KEEP | none |

Notes on the Security table: SEC_032 was to be redirected to "verify Trust Center Threat Intel is enabled"; SEC_036 was to stay as context or a CI-only check.

Cost:

| IDs | Rec | Native feature cited |
|-----|-----|----------------------|
| COST_010 | DEPRECATE | Cost Insights QAS advice |
| COST_001 | DEMOTE | Adaptive Compute, Cost Insights |
| COST_002 | DEMOTE | Cost Insights idle warehouses |
| COST_003 | DEMOTE | Cost Insights cloud services |
| COST_005 | DEMOTE | Cost Insights MCW advice |
| COST_006 | DEMOTE | Adaptive Compute, Cost Insights |
| COST_014 | DEMOTE | Cost Insights clustering cost |
| COST_047 | DEMOTE | TC inactive users |
| COST_016-044 | split | native AI governance GA |
| COST_004, 007, 008, 009 | KEEP | none |
| COST_011, 012, 013, 015 | KEEP | none |
| COST_045 | KEEP | none |
| "COST_046-047" | KEEP | none (see Note 4) |

- COST_016-044 (Cortex) split: DEMOTE the spend-detection rows, KEEP the "is governance configured?" rows.
- Basic sizing rules COST_001, 002, 005, 006 were to move to context tier but stay in the manifest (offline IaC gate is the residual value).
- COST_001 and COST_006 were DEMOTE, not DEPRECATE, because the offline IaC gate keeps value.

Other pillars: REL_001-010, PERF_001-013 and PERF_020-023, OPS_001-016, GOV_001-009/025-026/030-034, SQL_001 and STAT_001-006 all KEEP (no native surface found). Cortex governance rules should "detect 'native governance not configured' rather than re-implementing governance".

Summary counts in the proposal: DEPRECATE about 4-5 (SEC_002, SEC_016, SEC_032, COST_010); DEMOTE about 15-20 (SEC_001, 003, 004, 007, 011, 012, 013, 015, 031, 036; COST_001-003, 005-006, 014, 047); KEEP about 139-145. Honest-parity note: "the council doc described the SEC_* catalog as '~49 rules commoditized.' Code inspection shows ~36 distinct SEC_* rule IDs. Of those, only ~3 are true DEPRECATE candidates".

### 3d. 2026-06-11 Summit validation doc (rule-affecting points)

- Rule inventory then: 162 rule classes, 23 modules; IDs COST 47, SEC 36, PERF 17, OPS 16, GOV 16, REL 10, CORTEX 7, STAT 6, SQL 1. Governance article cited 23 GOV rules vs 16 in code (unreconciled).
- Cortex renames: `SNOWFLAKE.CORTEX.COMPLETE` to `AI_COMPLETE`, `EXTRACT_ANSWER` to `AI_EXTRACT`, `EMBED_TEXT_768/1024` to `AI_EMBED`; "Cortex AISQL" to "Cortex AI Functions"; `CORTEX_AISQL_USAGE_HISTORY` slated for deprecation 2027-01-15; legacy names deprecating by end of 2026; `CORTEX_ENABLED_CROSS_REGION` unchanged.
- Native AI governance GA 2026-03-02 (per-user spend with auto revoke/restore, `CORTEX_AI_FUNCTIONS_USAGE_HISTORY`, resource budgets, `CORTEX_MODELS_ALLOWLIST`); Summit added AI Security Posture Management, Agent Identity, Horizon AI Guardrails, Multi-Party Approval. Action: rules should detect whether native controls are configured. Real holes noted: budgets unsupported for Cortex Analyst and fine-tuning, enforcement lag up to about 8 h.
- Adaptive Compute (public preview then; AWS-only regions; Enterprise+): make Gen2 advice (PERF_007) two-tier.
- Trust Center: about 39 CIS checks plus AI-security scanner and third-party Extensions; Cortex Code (CoCo) Governance Skills GA 2026-03-18 (live-account, scored 0-5, governance only); AWS-Snowflake Custom WAF Lens (2026-06-10; questionnaire/AI-guided, not live scan).
- Defensible niche stated: "the only tool running an automated, self-serve, scored assessment across all FIVE WAF pillars against live account state"; drop unqualified "category of one" copy. Rebrands: Cortex Code to CoCo, Snowflake Intelligence to CoWork.

## 4. Notes (surprises and mismatches found while inventorying)

1. Stale docs: `docs/RULES_CATALOG.md` is dated 2026-04-10 and lists 116 rules. Package README repeats "116 rules" and per-category counts (Cost 35, Security 26, ...). It still lists retired SEC_001, omits SEC_001a-d, SEC_024-036, GOV_025/026/030-034, COST_047 and CORTEX_*. Several ID/name/severity entries differ from code (for example catalog COST_036 "Zombie Warehouse (Active)" vs code "Dormant Warehouse"; catalog COST_041 HIGH vs code LOW; COST_043 CRITICAL vs code HIGH; OPS_001 HIGH vs MEDIUM; GOV_005 MEDIUM vs HIGH). A June observation (20260527) already recorded this "rule count multi-file drift" pattern.
2. The June migration table was applied to documentation only. Nothing in code implements `tier`, deprecation, or native-equivalent metadata. This origin/main checkout also lacks `docs/research/`, `docs/site/`, the strategy council, and the repositioned README (those live in the local dev checkout or unmerged branches). Root README here is a 20-line monorepo stub; package README still leads with the 116-rule, "Snowarch" framing.
3. Rules the June table already tagged as native-duplicated: DEPRECATE SEC_002, SEC_016, SEC_032, COST_010. DEMOTE SEC_001, 003, 004, 007, 011, 012, 013, 014, 015, 031, 036 and COST_001, 002, 003, 005, 006, 014, 047 (plus Cortex spend rows COST_016-044 partially).
4. Table-vs-code mismatches in the June table: (a) it treats SEC_001 as live ("recursive graph") but SEC_001 is retired and replaced by SEC_001a-d, which the table never mentions (nor SEC_024-029). (b) It labels "COST_046-COST_047" as credit budget enforcement, but COST_046 is Isolation Pivot and COST_047 is Inactive User License; the budget rule is GOV_003 (plus COST_032 and CORTEX_007 for Cortex). (c) COST_034-040 (sizing/storage family) appear in no row. (d) SEC_014 is LOW and checks CLIENT_PREFETCH_THREADS plus network-policy presence, a thin fit for "network perimeter".
5. Time-based triggers that have now passed (today 2026-12-24): the Oct 2026 MFA mandate (basis for deprecating SEC_002/SEC_016) and "legacy Cortex function names deprecating by end of 2026". `CORTEX_AISQL_USAGE_HISTORY` (used by COST_020) is slated for deprecation 2027-01-15, about three weeks out.
6. Code still uses the pre-rename Cortex surface: the synthesizer calls `SNOWFLAKE.CORTEX.COMPLETE` (model mistral-large); COST_043 grant-checks six `SNOWFLAKE.CORTEX.*` function signatures; COST_041 hardcodes a model list (llama3.1-405b, mistral-large2, claude-3-5/3-7 sonnet). No `AI_COMPLETE`/`AI_EXTRACT`/`AI_EMBED` call logic, no Adaptive Compute awareness, no `CORTEX_MODELS_ALLOWLIST` check (COST_017 uses a snowfort-side allowlist); only doc strings mention AI_PARSE_DOCUMENT/AI_EXTRACT. The validation doc's action items 1-3 appear not yet applied at this checkout.
7. Pillar quirk: `CORTEX_001-007` match no prefix in `PILLAR_MAP`, so they get pillar "Other". `_compute_pillar_scores` iterates whatever pillars have violations, so an "Other" score appears in the overall mean when any CORTEX_* fires (reading of results.py, not run). STAT_* is scored under Security and SQL_001 under Performance, which is where the council doc's "49 SEC rules" figure comes from (43 SEC + 6 STAT).
8. Dead or unregistered code: `SEC_001` AdminExposureCheck (retired); `COST_018_ALT` demo built by `ParameterizedRuleFamily` in cortex_cost.py (commented "not registered"). Single-rule modules (`perf_extensions.py`, `ops.py`, `ops_extensions.py`, `strategy.py`, `workload.py` has two, `type_advisor.py` has two, `cost_extensions.py`) show module sprawl.
9. Decision-vs-code mismatch: decision 20260527 says SEC_008 zombie roles became default-disabled via a `default_disabled` class attribute; no such attribute exists anywhere in `src/` at this checkout, and SEC_008 is registered and enabled. Either the change is on another branch or was not merged.
10. Overlap inside snowfort itself (consolidation candidates independent of native overlap): COST_002 vs COST_036 (zombie/dormant warehouse); COST_001 vs PERF_023 (auto-suspend); PERF_012 vs PERF_022 vs COST_046 (workload isolation); COST_007 vs COST_037/039/040 (stale-table storage family); SEC_009/SEC_010/SEC_019/GOV_005/GOV_030-032 (masking/RAP coverage family); SEC_004/SEC_025/SEC_026 (privilege breadth); SEC_017/SEC_030 and SEC_021/SEC_036 (Trust Center meta-checks and findings); REL_009 vs PERF_010 (dynamic table lag, once as reliability and once as performance).
11. Rules depending on preview or recently renamed Snowflake features (higher native-churn risk): SEC_018 (PATs), SEC_019 (AI_REDACT / SEMANTIC_CATEGORY), SEC_020 (authorization policies), SEC_017/SEC_021/SEC_030/SEC_036 (Trust Center views), COST_021-023 (CLI usage view), COST_024-028 (Agent/Intelligence views), CORTEX_001-007, GOV_008/GOV_009, OPS_011.
12. Two rules read customer data or external files: GOV_034 samples live column values (default off); OPS_014 reads a Permifrost YAML (opt-in). The Cortex rules deliberately EXCLUDE prompt/response payload columns and the synthesizer redacts FQNs, a privacy design worth carrying into any agentic reuse.
13. Cortex/agent integration status for the agentic-tool evaluation: the only integration is three CLI-wrapping Cortex Code skills (SKILL.md files) plus the `--cortex` summary. The June decision calls for shipping "as a CoCo MCP Skill", but there is no MCP server, no Cortex Agent tool definition, and no Native App at this checkout; the JSON manifest with `remediation_instruction` and `quick_win` is the integration surface. The skill docs note 2-5 minutes for a cold scan, which matters for agent tool-call budgets.
14. `snowflake.yml` and the Streamlit app already target Snowflake-hosted execution (SiS) but only for viewing persisted results; scanning itself is client-side only.
15. Naming drift: README/docs still use "Snowarch", `snowarch-admin`, `snowarch-deploy`, the `snowarch.audit.rules` entry-point group, and pyproject author "Snowarch Team"; CLI and package are "snowfort".
16. Test and coverage figures are not re-verified here (no Python toolchain run). June docs claim about 1,329 tests and an 80% coverage gate (a decision record says raised to 85%); Cortex cost rules are noted as unit-tested only (no live seeding).
