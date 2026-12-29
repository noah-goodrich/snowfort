"""Regression: 11 rules queried columns that do not exist on the live ACCOUNT_USAGE views.

Each case runs a rule against a mock cursor, captures the SQL it sends, and checks
(a) none of the previously-wrong columns for that view appear (DEPRECATED_COLUMNS), and
(b) the columns that replaced them appear and exist in the schema fixture (verified live).

Rules: COST_021/022/023 (CORTEX_CODE_CLI_USAGE_HISTORY), COST_035 (WAREHOUSE_METERING_HISTORY),
COST_037/039/040 (ACCESS_HISTORY), COST_038 (TABLE_STORAGE_METRICS), GOV_030/032
(POLICY_REFERENCES), SEC_033 (LOGIN_HISTORY).
"""

import re
from unittest.mock import MagicMock

import pytest

from snowfort_audit.domain.rules.cortex_cost import (
    CortexCodeCLICreditSpikeCheck,
    CortexCodeCLIPerUserLimitCheck,
    CortexCodeCLIZombieUsageCheck,
)
from snowfort_audit.domain.rules.security_posture import PrivateLinkRatioCheck
from snowfort_audit.domain.rules.sensitive_data import NoRowPolicyOnSensitiveTableCheck, UnmaskedSensitiveColumnsCheck
from snowfort_audit.domain.rules.sizing import (
    CloneSprawlCheck,
    ColdStorageMigrationCheck,
    ExcessiveTimeTravelRetentionCheck,
    SavingsProjectionCheck,
    StaleTableStorageImpactCheck,
)
from snowfort_audit.domain.scan_context import ScanContext
from tests.unit.fixtures.account_usage_schema import ACCOUNT_USAGE_SCHEMA, DEPRECATED_COLUMNS


def _sqls(rule, *, scan_context=None) -> list[str]:
    cursor = MagicMock()
    cursor.fetchall.return_value = []
    cursor.fetchone.return_value = None
    kwargs = {"scan_context": scan_context} if scan_context is not None else {}
    rule.check_online(cursor, **kwargs)
    return [call[0][0] for call in cursor.execute.call_args_list if call[0]]


def _sql_for(rule, view: str, *, scan_context=None) -> str:
    sql = next((s for s in _sqls(rule, scan_context=scan_context) if view in s.upper()), None)
    assert sql is not None, f"{rule.id} never queried {view}"
    return sql


# (rule factory, view the SQL reads, columns that must appear, needs a ScanContext)
CASES = [
    (
        CortexCodeCLIPerUserLimitCheck,
        "CORTEX_CODE_CLI_USAGE_HISTORY",
        ("USAGE_TIME", "USER_NAME", "TOKEN_CREDITS"),
        True,
    ),
    (
        CortexCodeCLIZombieUsageCheck,
        "CORTEX_CODE_CLI_USAGE_HISTORY",
        ("USAGE_TIME", "USER_NAME", "TOKEN_CREDITS"),
        True,
    ),
    (
        CortexCodeCLICreditSpikeCheck,
        "CORTEX_CODE_CLI_USAGE_HISTORY",
        ("USAGE_TIME", "USER_NAME", "TOKEN_CREDITS"),
        True,
    ),
    (SavingsProjectionCheck, "WAREHOUSE_METERING_HISTORY", ("CREDITS_USED", "START_TIME"), False),
    (ExcessiveTimeTravelRetentionCheck, "ACCESS_HISTORY", ("BASE_OBJECTS_ACCESSED", "QUERY_START_TIME"), False),
    (CloneSprawlCheck, "TABLE_STORAGE_METRICS", ("TABLE_CREATED", "CLONE_GROUP_ID", "TABLE_DROPPED"), False),
    (ColdStorageMigrationCheck, "ACCESS_HISTORY", ("BASE_OBJECTS_ACCESSED", "QUERY_START_TIME"), False),
    (StaleTableStorageImpactCheck, "ACCESS_HISTORY", ("BASE_OBJECTS_ACCESSED", "QUERY_START_TIME"), False),
    (UnmaskedSensitiveColumnsCheck, "POLICY_REFERENCES", ("POLICY_STATUS", "POLICY_KIND", "REF_COLUMN_NAME"), True),
    (NoRowPolicyOnSensitiveTableCheck, "POLICY_REFERENCES", ("POLICY_STATUS", "POLICY_KIND", "REF_COLUMN_NAME"), True),
    (PrivateLinkRatioCheck, "LOGIN_HISTORY", ("CLIENT_PRIVATE_LINK_ID", "IS_SUCCESS", "EVENT_TIMESTAMP"), False),
]


@pytest.mark.parametrize(("factory", "view", "required", "needs_ctx"), CASES, ids=[c[0]().id for c in CASES])
def test_rule_sql_uses_only_real_columns(factory, view, required, needs_ctx):
    rule = factory()
    sql = _sql_for(rule, view, scan_context=ScanContext() if needs_ctx else None)
    upper = sql.upper()
    wrong = {c for c in DEPRECATED_COLUMNS.get(view, frozenset()) if re.search(rf"\b{c}\b", upper)}
    assert not wrong, f"{rule.id} references non-existent {view} column(s): {wrong}"
    for col in required:
        assert col in ACCOUNT_USAGE_SCHEMA[view], f"fixture is missing {view}.{col}"
        assert re.search(rf"\b{col}\b", upper), f"{rule.id} should use {view}.{col}"


@pytest.mark.parametrize(
    "factory", [ExcessiveTimeTravelRetentionCheck, ColdStorageMigrationCheck, StaleTableStorageImpactCheck]
)
def test_access_history_object_name_comes_from_flattened_variant(factory):
    """FLATTEN yields VALUE/KEY/...; the table name is value:objectName, not an OBJECT_NAME column."""
    sql = _sql_for(factory(), "ACCESS_HISTORY")
    assert not re.search(r"\boa\.OBJECT_NAME\b", sql, re.IGNORECASE)
    assert "oa.value:objectName" in sql


def test_cold_storage_joined_catalog_filter_is_qualified():
    """TABLES and TABLE_STORAGE_METRICS both carry TABLE_CATALOG: the system-db filter must be qualified."""
    sql = _sql_for(ColdStorageMigrationCheck(), "ACCESS_HISTORY")
    assert "UPPER(sm.TABLE_CATALOG)" in sql


def test_time_travel_join_does_not_reference_select_alias():
    sql = _sql_for(ExcessiveTimeTravelRetentionCheck(), "ACCESS_HISTORY")
    assert not re.search(r"=\s*qn\b", sql)


def test_clone_sprawl_counts_only_real_clones():
    """CLONE_GROUP_ID is set on every table and equals ID when the table is not a clone."""
    sql = _sql_for(CloneSprawlCheck(), "TABLE_STORAGE_METRICS")
    assert "CLONE_GROUP_ID != ID" in sql
    assert "CLONE_GROUP_ID IS NOT NULL" not in sql


def test_never_read_table_is_aged_from_its_creation():
    """A new table that nobody has read yet is not 90 days idle."""
    sql = _sql_for(StaleTableStorageImpactCheck(), "ACCESS_HISTORY")
    assert "COALESCE(la.last_seen, sm.TABLE_CREATED) < DATEADD('DAY', -30" in sql
    assert "GREATEST(sm.TABLE_CREATED, DATEADD('DAY', -90" in sql


def test_savings_projection_reads_size_from_query_history_not_metering():
    sql = _sql_for(SavingsProjectionCheck(), "WAREHOUSE_METERING_HISTORY")
    metering_cte = sql[sql.index("WITH metering AS") : sql.index("sizes AS")]
    assert "WAREHOUSE_SIZE" not in metering_cte
    assert "ACCOUNT_USAGE.QUERY_HISTORY" in sql
    assert "WAREHOUSE_SIZE" in ACCOUNT_USAGE_SCHEMA["QUERY_HISTORY"]


def test_code_cli_fetch_selects_explicit_columns_not_star():
    sql = _sql_for(CortexCodeCLICreditSpikeCheck(), "CORTEX_CODE_CLI_USAGE_HISTORY", scan_context=ScanContext())
    assert sql.upper().startswith("SELECT USAGE_TIME, USER_NAME, TOKEN_CREDITS FROM")
    assert "WHERE USAGE_TIME >=" in sql


def test_columns_from_fixture_include_live_only_names():
    """Guards the fixture itself: columns that earlier fixtures got wrong."""
    assert "IS_CLONE" not in ACCOUNT_USAGE_SCHEMA["TABLE_STORAGE_METRICS"]
    assert "USAGE_TIME" in ACCOUNT_USAGE_SCHEMA["CORTEX_CODE_CLI_USAGE_HISTORY"]
    assert "START_TIME" not in ACCOUNT_USAGE_SCHEMA["CORTEX_CODE_CLI_USAGE_HISTORY"]
    assert "DELETED" not in ACCOUNT_USAGE_SCHEMA["POLICY_REFERENCES"]
    assert "CONNECTION_TYPE" not in ACCOUNT_USAGE_SCHEMA["LOGIN_HISTORY"]
