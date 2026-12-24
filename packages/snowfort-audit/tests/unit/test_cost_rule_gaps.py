"""Behaviour tests for COST_001, COST_008 and COST_009 paths not reached elsewhere."""

from __future__ import annotations

import pytest

from snowfort_audit.domain.rule_definitions import RuleExecutionError, Severity
from snowfort_audit.domain.rules.cost import (
    AggressiveAutoSuspendCheck,
    PerWarehouseStatementTimeoutCheck,
    StagingTableTypeOptimizationCheck,
)
from snowfort_audit.domain.scan_context import ScanContext
from tests.unit.sql_fake import SqlCursor

WH_COLS = ["name", "auto_suspend"]
_TAGS = ("from snowflake.account_usage.tag_references", [("BI_WH", "dev")])


def _warehouse_ctx(rows, tags=None, tag_index=None) -> ScanContext:
    return ScanContext(
        warehouses=tuple(rows),
        warehouses_cols={"name": 0, "auto_suspend": 1},
        tag_refs=tags,
        tag_refs_index=tag_index,
    )


class TestAggressiveAutoSuspend:
    ROWS = [("BI_WH", 600), ("ETL_WH", 7200), ("IDLE_WH", None), ("FAST_WH", 30), ("SYSTEM$WH", 9999)]
    EXPECTED = [
        ("BI_WH", "Auto-suspend 600s exceeds Snowfort convention (30s).", Severity.MEDIUM),
        (
            "ETL_WH",
            "Auto-suspend 7200s greatly exceeds recommended maximum (3600s). Warehouse may idle for hours.",
            Severity.MEDIUM,
        ),
        ("IDLE_WH", "Auto-suspend is NULL (Never suspends).", Severity.CRITICAL),
    ]

    def _summaries(self, found):
        return [(v.resource_name, v.message, v.severity) for v in found]

    def test_cached_warehouses_are_judged_by_value(self):
        ctx = _warehouse_ctx(self.ROWS)
        found = AggressiveAutoSuspendCheck().check_online(SqlCursor([_TAGS]), scan_context=ctx)
        assert self._summaries(found) == self.EXPECTED

    def test_direct_path_reads_tags_then_warehouses(self):
        cursor = SqlCursor(
            [_TAGS, ("show warehouses", self.ROWS)],
            columns={"show warehouses": WH_COLS},
        )
        found = AggressiveAutoSuspendCheck().check_online(cursor)
        assert self._summaries(found) == self.EXPECTED
        assert cursor.ran("tag_name = 'environment'")

    def test_boundary_values(self):
        ctx = _warehouse_ctx([("AT_LIMIT", 30), ("ONE_OVER", 31), ("AT_MAX", 3600), ("OVER_MAX", 3601)])
        found = AggressiveAutoSuspendCheck().check_online(SqlCursor([_TAGS]), scan_context=ctx)
        assert [(v.resource_name, v.message.split(" exceeds")[0].split(" greatly")[0]) for v in found] == [
            ("ONE_OVER", "Auto-suspend 31s"),
            ("AT_MAX", "Auto-suspend 3600s"),
            ("OVER_MAX", "Auto-suspend 3601s"),
        ]
        assert [v.message.count("greatly") for v in found] == [0, 0, 1]


class TestPerWarehouseStatementTimeout:
    DEFAULT = 172800

    def _cursor(self, *, account, overrides=None, override_error=None):
        return SqlCursor(
            [
                ("show warehouses", [("A_WH", 60), ("B_WH", 60), ("C_WH", 60)]),
                ("show parameters like 'statement_timeout_in_seconds'", [("STATEMENT_TIMEOUT_IN_SECONDS", account)]),
                ("object_parameters", overrides or []),
            ],
            columns={"show warehouses": WH_COLS},
            errors={"object_parameters": override_error} if override_error else None,
        )

    def test_override_below_default_is_clean_and_others_inherit_account_value(self):
        cursor = self._cursor(account="172800", overrides=[("A_WH", "900"), ("B_WH", "0"), ("C_WH", "bad")])
        found = PerWarehouseStatementTimeoutCheck().check_online(cursor)
        assert [(v.resource_name, v.message) for v in found] == [
            ("B_WH", "Warehouse has no or default statement timeout (0s). Set a sensible limit."),
            ("C_WH", "Warehouse has no or default statement timeout (172800s). Set a sensible limit."),
        ]

    def test_unparseable_account_value_falls_back_to_default(self):
        found = PerWarehouseStatementTimeoutCheck().check_online(self._cursor(account="n/a", overrides=[("A_WH", 60)]))
        assert [v.resource_name for v in found] == ["B_WH", "C_WH"]
        assert all("(172800s)" in v.message for v in found)

    def test_unavailable_override_view_falls_back_to_account_default(self):
        err = Exception("gone")
        err.errno = 2003
        found = PerWarehouseStatementTimeoutCheck().check_online(self._cursor(account=900, override_error=err))
        assert found == []

    def test_other_override_view_error_is_an_execution_error(self):
        with pytest.raises(RuleExecutionError, match="denied") as info:
            PerWarehouseStatementTimeoutCheck().check_online(
                self._cursor(account=900, override_error=Exception("denied"))
            )
        assert info.value.rule_id == "COST_009"


class TestStagingTableTypeOptimization:
    def test_failsafe_bytes_are_reported_only_when_present(self):
        cursor = SqlCursor([("table_storage_metrics", [("DB", "S", "STG_A", 2048, 10), ("DB", "S", "TMP_B", 0, 10)])])
        found = StagingTableTypeOptimizationCheck().check_online(cursor)
        base = "Permanent table with staging-like name has fail-safe/active storage; use TRANSIENT or TEMPORARY for staging."
        assert [(v.resource_name, v.message, v.severity) for v in found] == [
            ("DB.S.STG_A", base + " Fail-safe bytes: 2,048.", Severity.MEDIUM),
            ("DB.S.TMP_B", base, Severity.MEDIUM),
        ]
