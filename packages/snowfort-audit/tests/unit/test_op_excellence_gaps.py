"""Behaviour tests for OPS_001, OPS_002, OPS_004, OPS_009 and OPS_014 paths not reached elsewhere."""

from __future__ import annotations

import sys
from unittest.mock import MagicMock

from snowfort_audit.domain.rule_definitions import Severity
from snowfort_audit.domain.rules.op_excellence import (
    IaCDriftReadinessCheck,
    MandatoryTaggingCheck,
    ObjectCommentCheck,
    PermifrostDriftCheck,
    ResourceMonitorCheck,
)
from snowfort_audit.domain.scan_context import ScanContext
from tests.unit.sql_fake import SqlCursor

WH_COLS = ["name", "resource_monitor"]


class TestResourceMonitor:
    MONITORS = ("show resource monitors", [("RM1",)])

    def test_unmonitored_warehouses_are_graded_by_name(self):
        cursor = SqlCursor(
            [
                self.MONITORS,
                (
                    "show warehouses",
                    [
                        ("PLAIN_WH", "null"),
                        ("PROD_WH", ""),
                        ("DEV_SANDBOX", None),
                        ("MONITORED_WH", "RM1"),
                        ("SYSTEM$WH", None),
                    ],
                ),
            ],
            columns={"show warehouses": WH_COLS},
        )
        found = ResourceMonitorCheck().check_online(cursor)
        assert [(v.resource_name, v.message, v.severity) for v in found] == [
            ("PLAIN_WH", "Warehouse 'PLAIN_WH' has no Resource Monitor attached.", Severity.MEDIUM),
            ("PROD_WH", "Warehouse 'PROD_WH' has no Resource Monitor attached.", Severity.MEDIUM),
            ("DEV_SANDBOX", "Warehouse 'DEV_SANDBOX' has no Resource Monitor attached.", Severity.CRITICAL),
        ]

    def test_no_monitors_at_all_is_an_account_finding_before_warehouse_findings(self):
        ctx = ScanContext(warehouses=(("ETL_WH", None),), warehouses_cols={"name": 0, "resource_monitor": 1})
        found = ResourceMonitorCheck().check_online(SqlCursor([("show resource monitors", [])]), scan_context=ctx)
        assert [(v.resource_name, v.message) for v in found] == [
            ("Account", "No Resource Monitors defined in account."),
            ("ETL_WH", "Warehouse 'ETL_WH' has no Resource Monitor attached."),
        ]


class TestObjectComment:
    def test_direct_path_flags_uncommented_databases_only(self):
        cursor = SqlCursor(
            [
                (
                    "show databases",
                    [
                        ("2024-01-01", "SALES", "", "", "", "", "", "", "", "has a comment"),
                        ("2024-01-01", "HR", "", "", "", "", "", "", "", ""),
                        ("2024-01-01", "SYSTEM$X", "", "", "", "", "", "", "", None),
                    ],
                )
            ],
            columns={"show databases": ["created_on", "name", "a", "b", "c", "d", "e", "f", "g", "comment"]},
        )
        found = ObjectCommentCheck().check_online(cursor)
        assert [(v.resource_name, v.message, v.severity) for v in found] == [
            ("HR", "Database 'HR' is missing a comment/description.", Severity.LOW)
        ]


class TestMandatoryTagging:
    def _ctx(self, **kw) -> ScanContext:
        return ScanContext(
            warehouses=(("ETL_WH",), ("COMPUTE_SERVICE_WH_1",)),
            databases=(("t", "SALES"),),
            **kw,
        )

    def test_index_tags_are_matched_per_domain_and_missing_tags_are_sorted(self):
        ctx = self._ctx(
            tag_refs_index={
                ("WAREHOUSE", "ETL_WH"): {"OWNER": "x"},
                ("DATABASE", "SALES"): {"COST_CENTER": "1", "OWNER": "x", "ENVIRONMENT": "p"},
                ("TABLE", "IGNORED"): {"OWNER": "x"},
            }
        )
        found = MandatoryTaggingCheck().check_online(SqlCursor(), scan_context=ctx)
        assert [(v.resource_name, v.message) for v in found] == [
            ("Warehouse 'ETL_WH'", "Missing recommended WAF tags: COST_CENTER, ENVIRONMENT")
        ]

    def test_tag_rows_are_upper_cased_and_untagged_objects_get_the_zero_tag_finding(self):
        ctx = self._ctx(
            tag_refs=(
                ("WAREHOUSE", "etl_wh", "owner", "x", None),
                ("WAREHOUSE", "ETL_WH", "cost_center", "1", None),
                ("WAREHOUSE", "ETL_WH", "environment", "p", None),
                ("SCHEMA", "SALES.PUBLIC", "owner", "x", None),
            )
        )
        found = MandatoryTaggingCheck().check_online(SqlCursor(), scan_context=ctx)
        assert [(v.resource_name, v.message, v.severity) for v in found] == [
            ("Database 'SALES'", "Object has ZERO tags. Governance failure.", Severity.MEDIUM)
        ]

    def test_direct_path_asks_for_warehouses_databases_and_tags(self):
        cursor = SqlCursor(
            [
                ("show warehouses", [("ETL_WH",), ("COMPUTE_SERVICE_WH_9",), ("SYSTEM$WH",)]),
                ("show databases", [("t", "SALES"), ("t", "SNOWFLAKE")]),
                ("account_usage.tag_references", [("WAREHOUSE", "etl_wh", "owner")]),
            ]
        )
        found = MandatoryTaggingCheck().check_online(cursor)
        assert sorted((v.resource_name, v.message) for v in found) == [
            ("Database 'SALES'", "Object has ZERO tags. Governance failure."),
            ("Warehouse 'ETL_WH'", "Missing recommended WAF tags: COST_CENTER, ENVIRONMENT"),
        ]

    def test_missing_tag_order_does_not_depend_on_set_iteration(self):
        rule = MandatoryTaggingCheck()
        rule.recommended_tags = {f"TAG_{i}" for i in (8, 2, 5, 1, 7, 3)}
        found = rule._validate_tags("WAREHOUSE", "W", {("WAREHOUSE", "W"): {"OTHER"}})
        names = found[0].message.split(": ")[1].split(", ")
        assert names == sorted(names)


class TestIaCDriftReadiness:
    WAREHOUSES = ("show warehouses", [("ETL_WH",)])
    DATABASES = ("show databases", [("t", "SALES")])

    def _run(self, **ctx_kw):

        ctx = ScanContext(
            warehouses=(("ETL_WH",),),
            databases=(("t", "SALES"),),
            **ctx_kw,
        )
        return IaCDriftReadinessCheck().check_online(SqlCursor(), scan_context=ctx)

    def test_index_with_managed_by_tags_on_both_domains_is_clean(self):
        assert (
            self._run(
                tag_refs_index={
                    ("WAREHOUSE", "ETL_WH"): {"MANAGED_BY": "tf"},
                    ("DATABASE", "SALES"): {"TERRAFORM": "1"},
                    ("TABLE", "T"): {"OTHER": "x"},
                }
            )
            == []
        )

    def test_index_without_warehouse_managed_tag_flags_warehouses_first(self):
        found = self._run(tag_refs_index={("WAREHOUSE", "ETL_WH"): {"OWNER": "x"}})
        assert [(v.resource_name, v.message) for v in found] == [
            ("Account", "No warehouses have MANAGED_BY (or similar) tag; add tag for IaC/drift detection.")
        ]

    def test_tag_rows_flag_databases_when_only_warehouses_are_managed(self):
        found = self._run(
            tag_refs=(
                ("WAREHOUSE", "ETL_WH", "source", "tf", None),
                ("DATABASE", "SALES", "owner", "x", None),
                ("SCHEMA", "S", "managed_by", "tf", None),
            )
        )
        assert [(v.resource_name, v.message) for v in found] == [
            ("Account", "No databases have MANAGED_BY (or similar) tag; add tag for IaC/drift detection.")
        ]

    def test_direct_path_reads_tag_references(self):

        cursor = SqlCursor(
            [
                ("account_usage.tag_references", [("WAREHOUSE", "ETL_WH", "management"), ("DATABASE", "SALES", None)]),
                self.WAREHOUSES,
                self.DATABASES,
            ]
        )
        found = IaCDriftReadinessCheck().check_online(cursor)
        assert [v.message for v in found] == [
            "No databases have MANAGED_BY (or similar) tag; add tag for IaC/drift detection."
        ]


class TestPermifrostDrift:
    SPEC = """
users:
  alice:
    member_of: [analyst, loader]
  bob: {}
  carol:
    member_of: [analyst]
"""

    def _rule(self, tmp_path, text=SPEC):

        spec = tmp_path / "permifrost.yml"
        spec.write_text(text, encoding="utf-8")
        return PermifrostDriftCheck(spec_path=spec)

    GRANTS = (
        "from snowflake.account_usage.grants_to_users",
        [("ALICE", "ANALYST"), ("ALICE", "PUBLIC"), ("ALICE", "ADMIN"), ("CAROL", "ANALYST"), ("DAVE", "X")],
    )

    def test_missing_and_extra_roles_are_reported_per_user(self, tmp_path):
        found = self._rule(tmp_path).check_online(SqlCursor([self.GRANTS]))
        assert [(v.resource_name, v.message) for v in found] == [
            (
                "ALICE",
                "Permifrost drift for user 'ALICE': spec requires roles ['LOADER'] but they are not granted.",
            ),
            (
                "ALICE",
                "Permifrost drift for user 'ALICE': roles ['ADMIN'] are granted but not in the spec.",
            ),
        ]

    def test_scan_context_prefetch_gives_the_same_answer(self, tmp_path):
        cursor = SqlCursor(
            [("from snowflake.account_usage.grants_to_users", [("ALICE", "ANALYST"), ("ALICE", "LOADER")])]
        )
        found = self._rule(tmp_path).check_online(cursor, scan_context=ScanContext())
        assert [(v.resource_name, v.message) for v in found] == [
            ("CAROL", "Permifrost drift for user 'CAROL': spec requires roles ['ANALYST'] but they are not granted.")
        ]

    def test_without_a_spec_path_nothing_is_checked_and_user_is_told(self):

        telemetry = MagicMock()
        cursor = SqlCursor()
        assert PermifrostDriftCheck(telemetry=telemetry).check_online(cursor) == []
        assert cursor.statements == []
        assert "--permifrost-spec" in telemetry.info.call_args.args[0]

    def test_unreadable_spec_is_reported_and_skipped(self, tmp_path):

        telemetry = MagicMock()
        rule = PermifrostDriftCheck(spec_path=tmp_path / "missing.yml", telemetry=telemetry)
        assert rule.check_online(SqlCursor()) == []
        assert "failed to load spec" in telemetry.error.call_args.args[0]

    def test_spec_without_users_does_not_query_snowflake(self, tmp_path):
        cursor = SqlCursor()
        assert self._rule(tmp_path, "roles: {}\n").check_online(cursor) == []
        assert cursor.statements == []

    def test_missing_pyyaml_skips_with_a_warning(self, tmp_path, monkeypatch):

        monkeypatch.setitem(sys.modules, "yaml", None)
        telemetry = MagicMock()
        rule = PermifrostDriftCheck(spec_path=tmp_path / "s.yml", telemetry=telemetry)
        assert rule.check_online(SqlCursor()) == []
        assert "PyYAML not installed" in telemetry.warning.call_args.args[0]

    def test_allowlisted_grants_view_error_skips_and_is_logged(self, tmp_path):

        err = Exception("gone")
        err.errno = 2003
        telemetry = MagicMock()
        spec = tmp_path / "s.yml"
        spec.write_text(self.SPEC, encoding="utf-8")
        rule = PermifrostDriftCheck(spec_path=spec, telemetry=telemetry)
        assert rule.check_online(SqlCursor(errors={"grants_to_users": err})) == []
        assert "failed to query GRANTS_TO_USERS" in telemetry.error.call_args.args[0]
