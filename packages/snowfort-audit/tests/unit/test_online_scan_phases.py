"""Behaviour tests for OnlineScanUseCase: prefetch, view phase, parallel fallback, error accounting.

Only the cursor boundary is faked; rules are small real Rule subclasses.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from unittest.mock import MagicMock

import pytest

from snowfort_audit.domain.rule_definitions import Rule, RuleExecutionError, Severity, Violation
from snowfort_audit.use_cases.online_scan import (
    OnlineScanUseCase,
    _check_views_chunk,
    _derive_sso_and_zombies,
    _inspect_uses_resource_name,
    _is_zombie_user,
)
from tests.unit.sql_fake import SqlCursor

NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)
COLS = {"name": 0, "last_success_login": 1, "created_on": 2, "ext_authn_uid": 3, "type": 4}


class TestZombieUserDetection:
    @pytest.mark.parametrize(
        "row,expected",
        [
            (("u", NOW - timedelta(days=91), None, None, "PERSON"), True),
            (("u", NOW - timedelta(days=90), None, None, "PERSON"), False),
            (("u", datetime(2025, 9, 1), None, None, "PERSON"), True),
            (("u", None, NOW - timedelta(days=31), None, "PERSON"), True),
            (("u", None, NOW - timedelta(days=30), None, "PERSON"), False),
            (("u", None, datetime(2025, 11, 1), None, "PERSON"), True),
            (("u", None, None, None, "PERSON"), False),
            (("u", None, "not-a-date", None, "PERSON"), False),
            (("u", "not-a-date", None, None, "PERSON"), False),
        ],
    )
    def test_login_and_creation_age_thresholds(self, row, expected):
        assert _is_zombie_user(row, COLS, NOW) is expected

    def test_without_a_login_column_nothing_can_be_judged(self):
        assert _is_zombie_user(("u",), {"name": 0}, NOW) is False

    def test_never_logged_in_without_a_created_column_is_not_a_zombie(self):
        assert _is_zombie_user(("u", None), {"name": 0, "last_success_login": 1}, NOW) is False


class TestSsoAndZombieDerivation:
    def _users(self):
        old = datetime.now(timezone.utc) - timedelta(days=200)
        recent = datetime.now(timezone.utc) - timedelta(days=1)
        return (
            ("ALICE", recent, None, "alice@x", "PERSON"),
            ("Bob", old, None, None, "PERSON"),
            ("SVC", old, None, None, "SERVICE"),
        )

    def test_service_users_are_excluded_and_zombie_names_are_lower_cased(self):
        sso, zombies = _derive_sso_and_zombies(self._users(), COLS)
        assert sso is True
        assert zombies == {"bob"}

    def test_threshold_is_inclusive(self):
        assert _derive_sso_and_zombies(self._users(), COLS, sso_threshold=0.5)[0] is True
        assert _derive_sso_and_zombies(self._users(), COLS, sso_threshold=0.51)[0] is False

    def test_no_human_users_means_sso_is_not_enforced(self):
        assert _derive_sso_and_zombies((("SVC", None, None, None, "SERVICE"),), COLS) == (False, set())

    def test_missing_optional_columns_are_tolerated(self):
        assert _derive_sso_and_zombies((("a",), ("b",)), {}) == (False, set())


class _UsesName(Rule):
    def __init__(self):
        super().__init__("T_VIEW", "View rule", Severity.LOW)

    def check_online(self, cursor, resource_name=None, **_kw):
        return [self.violation(resource_name, "from online")] if resource_name else []

    def check_static(self, file_content, file_path):
        return [self.violation(file_path, "select star")] if "SELECT *" in file_content else []


class _IgnoresName(Rule):
    def check_online(self, cursor, resource_name=None, **_kw):
        return []


class _Explodes(Rule):
    def __init__(self):
        super().__init__("T_BOOM", "Boom", Severity.LOW)

    def check_online(self, cursor, resource_name=None, **_kw):
        raise ValueError("boom")

    def check_static(self, file_content, file_path):
        raise ValueError("static boom")


class _ViewExplodes(Rule):
    def __init__(self):
        super().__init__("T_VBOOM", "View boom", Severity.LOW)

    def check_online(self, cursor, resource_name=None, **_kw):
        return [self.violation(resource_name, "x")] if resource_name else []

    def check_static(self, file_content, file_path):
        raise ValueError("static boom")


class TestResourceNameDetection:
    def test_rule_reading_its_third_parameter_is_view_scoped(self):
        assert _inspect_uses_resource_name(_UsesName) is True

    def test_rule_ignoring_its_third_parameter_is_not(self):
        assert _inspect_uses_resource_name(_IgnoresName) is False

    def test_class_without_check_online_is_not(self):
        assert _inspect_uses_resource_name(object) is False

    def test_source_unavailable_falls_back_to_the_signature(self):
        ns: dict = {}
        exec("class Dyn:\n    def check_online(self, cursor, name=None):\n        return []\n", ns)  # noqa: S102
        assert _inspect_uses_resource_name(ns["Dyn"]) is True
        exec("class Dyn2:\n    def check_online(self, cursor):\n        return []\n", ns)  # noqa: S102
        assert _inspect_uses_resource_name(ns["Dyn2"]) is False

    def test_source_unavailable_for_the_base_implementation_is_not_view_scoped(self):
        ns: dict = {}
        exec("class Dyn3(Rule):\n    pass\n", {"Rule": Rule}, ns)  # noqa: S102
        assert _inspect_uses_resource_name(ns["Dyn3"]) is False


def test_view_chunk_collects_violations_and_names_the_failing_view():
    found, errors = _check_views_chunk(
        [("DB.S.V1", "SELECT * FROM T"), ("DB.S.V2", "SELECT A FROM T")], [_UsesName(), _Explodes()]
    )
    assert [(v.rule_id, v.resource_name) for v in found] == [("T_VIEW", "DB.S.V1")]
    assert errors == [("T_BOOM", "DB.S.V1: static boom"), ("T_BOOM", "DB.S.V2: static boom")]


class _Gateway:
    def __init__(self, cursor, *, worker_cursors=None, fail_workers=False, fail_cursor=None):
        self.cursor = cursor
        self.worker_cursors = worker_cursors or {}
        self.fail_workers = fail_workers
        self.fail_cursor = fail_cursor
        self.worker_calls: list[int] = []
        if worker_cursors is not None or fail_workers:
            self.get_cursor_for_worker = self._for_worker

    def get_cursor(self):
        if self.fail_cursor:
            raise self.fail_cursor
        return self.cursor

    def _for_worker(self, worker_id):
        self.worker_calls.append(worker_id)
        if self.fail_workers:
            raise RuntimeError("mfa")
        return self.worker_cursors.get(worker_id, self.cursor)


SHOW_COLS = {
    "show warehouses": ["name", "auto_suspend"],
    "show users": ["name", "last_success_login", "created_on", "ext_authn_uid", "type"],
    "show databases": ["created_on", "name"],
    "show roles": ["created_on", "name"],
}


def _base_responses(**overrides):
    base = {
        "show warehouses": [("WH", 60)],
        "show users": [("ALICE", datetime.now(timezone.utc), None, "sso", "PERSON")],
        "show databases": [("t", "SALES")],
        "show roles": [("t", "R")],
        "account_usage.tag_references": [
            ("WAREHOUSE", "wh", "owner", "x", None),
            ("WAREHOUSE", "wh", "env", None, None),
        ],
        "account_usage.tables": [],
        "account_usage.databases where deleted is null": [("SALES",)],
        "account_usage.views": [],
    }
    base.update(overrides)
    return [(frag, rows) for frag, rows in base.items()]


def _use_case(rules, cursor=None, gateway=None, telemetry=None):
    telemetry = telemetry or MagicMock()
    gateway = gateway or _Gateway(cursor or SqlCursor(_base_responses(), columns=SHOW_COLS))
    return OnlineScanUseCase(gateway, rules, telemetry), telemetry


def _messages(telemetry, level):
    return [c.args[0] for c in getattr(telemetry, level).call_args_list]


class TestPrefetch:
    def test_prefetch_populates_inventory_tag_index_and_sso_state(self):
        cursor = SqlCursor(_base_responses(), columns=SHOW_COLS)
        uc, _ = _use_case([], cursor)
        ctx = uc._prefetch(cursor)
        assert ctx.warehouses == (("WH", 60),)
        assert ctx.warehouses_cols == {"name": 0, "auto_suspend": 1}
        assert ctx.databases_cols == {"created_on": 0, "name": 1}
        assert ctx.tag_refs_index == {("WAREHOUSE", "WH"): {"OWNER": "x", "ENV": ""}}
        assert ctx.sso_enforced is True
        assert ctx.zombie_user_logins == frozenset()

    def test_unavailable_prefetch_queries_are_skipped_not_fatal(self):
        cursor = SqlCursor(
            _base_responses(),
            columns=SHOW_COLS,
            errors={"show roles": RuntimeError("denied"), "account_usage.tag_references": RuntimeError("gone")},
        )
        uc, telemetry = _use_case([], cursor)
        ctx = uc._prefetch(cursor)
        assert ctx.roles is None
        assert ctx.tag_refs is None
        assert ctx.tag_refs_index is None
        assert any("SHOW ROLES unavailable: denied" in m for m in _messages(telemetry, "debug"))


class TestSequentialScan:
    def test_rule_errors_are_recorded_and_the_summary_says_results_may_be_incomplete(self):
        class _Wrapped(Rule):
            def check_online(self, cursor, resource_name=None, **_kw):
                raise RuleExecutionError("T_WRAP", "denied")

        wrapped = _Wrapped("T_WRAP", "Wrapped", Severity.LOW)
        uc, telemetry = _use_case([wrapped, _Explodes(), _IgnoresName("T_OK", "Ok", Severity.LOW)])
        found = uc.execute(profile=True)
        assert found == []
        assert uc.errored_rules == ["T_WRAP", "T_BOOM"]
        assert any("ERRORED T_WRAP: denied" in m for m in _messages(telemetry, "error"))
        assert any("Rule execution failed: boom" in m for m in _messages(telemetry, "error"))
        assert "2 rule(s) errored" in _messages(telemetry, "info")[-1]
        assert [t[0] for t in uc.profile_timings] == ["T_WRAP", "T_BOOM", "T_OK"]

    def test_failing_connection_is_reported_and_re_raised(self):
        gateway = _Gateway(SqlCursor(), fail_cursor=RuntimeError("no network"))
        uc, telemetry = _use_case([], gateway=gateway)
        with pytest.raises(RuntimeError, match="no network"):
            uc.execute()
        assert _messages(telemetry, "error") == ["Failed to obtain Snowflake cursor: no network"]


class _Marks(Rule):
    """Violation names the cursor it ran on so tests can see which worker ran it."""

    def check_online(self, cursor, resource_name=None, **_kw):
        return [self.violation(cursor.label, "ran")]


class _Labelled(SqlCursor):
    def __init__(self, label):
        super().__init__(_base_responses(), columns=SHOW_COLS)
        self.label = label


class TestParallelScan:
    def test_rules_are_spread_across_worker_connections(self):
        main = _Labelled("main")
        workers = {0: _Labelled("w0"), 1: _Labelled("w1")}
        rules = [_Marks(f"R{i}", f"Rule {i}", Severity.LOW) for i in range(4)]
        uc, telemetry = _use_case(rules, gateway=_Gateway(main, worker_cursors=workers))
        found = uc.execute(workers=2, profile=True)
        assert sorted((v.rule_id, v.resource_name) for v in found) == [
            ("R0", "w0"),
            ("R1", "w1"),
            ("R2", "w0"),
            ("R3", "w1"),
        ]
        assert len(uc.profile_timings) == 4
        assert any("in parallel with 2 workers" in m for m in _messages(telemetry, "info"))

    def test_interactive_auth_falls_back_to_one_worker_with_a_warning(self):
        main = _Labelled("main")
        gateway = _Gateway(main, fail_workers=True)
        uc, telemetry = _use_case([_Marks("R0", "Rule", Severity.LOW)], gateway=gateway)
        found = uc.execute(workers=4)
        assert [(v.rule_id, v.resource_name) for v in found] == [("R0", "main")]
        assert gateway.worker_calls == [1]
        assert "Falling back to 1 worker" in _messages(telemetry, "warning")[0]

    def test_worker_rule_errors_are_collected_per_rule(self):
        main = _Labelled("main")
        rules = [_Explodes(), _Marks("R1", "Rule", Severity.LOW)]
        uc, telemetry = _use_case(rules, gateway=_Gateway(main, worker_cursors={}))
        found = uc.execute(workers=2)
        assert [v.rule_id for v in found] == ["R1"]
        assert uc.errored_rules == ["T_BOOM"]
        assert any("ERRORED T_BOOM: boom" in m for m in _messages(telemetry, "error"))


VIEW_ROWS = [
    ("SALES", "PUBLIC", "V_STAR", "SELECT * FROM T"),
    ("SALES", "PUBLIC", "V_OK", "SELECT A FROM T"),
    ("SNOWFLAKE", "X", "V_SYS", "SELECT * FROM T"),
    ("GONE_DB", "X", "V_DROPPED", "SELECT * FROM T"),
    ("SALES", "PUBLIC", "V_NULL", None),
    ("SHORT",),
]


class TestViewPhase:
    def test_batch_ddl_checks_only_active_user_databases(self):
        cursor = SqlCursor(_base_responses(**{"account_usage.views": VIEW_ROWS}), columns=SHOW_COLS)
        uc, telemetry = _use_case([_UsesName()], cursor)
        found = uc.execute(profile=True)
        assert [(v.rule_id, v.resource_name, v.message) for v in found] == [
            ("T_VIEW", "SALES.PUBLIC.V_STAR", "select star")
        ]
        view_sql = next(s for s in cursor.statements if "ACCOUNT_USAGE.VIEWS" in s)
        assert "NOT IN (" in view_sql and "'SNOWFLAKE'" in view_sql
        assert "UPPER(TABLE_CATALOG) IN ('SALES')" in view_sql
        assert [t[0] for t in uc.profile_timings] == ["T_VIEW", "T_VIEW"]

    def test_batch_ddl_with_workers_splits_views_and_records_each_failing_rule_once(self):
        rows = [("SALES", "PUBLIC", f"V{i}", "SELECT * FROM T") for i in range(4)]
        cursor = SqlCursor(_base_responses(**{"account_usage.views": rows}), columns=SHOW_COLS)
        gateway = _Gateway(cursor, worker_cursors={})
        uc, telemetry = _use_case([_UsesName(), _ViewExplodes()], gateway=gateway)
        found = uc.execute(workers=2, profile=True)
        assert sorted(v.resource_name for v in found if v.rule_id == "T_VIEW") == [
            f"SALES.PUBLIC.V{i}" for i in range(4)
        ]
        assert uc.errored_rules == ["T_VBOOM"]
        assert ("VIEW_PHASE", "Batch DDL (parallel)") == uc.profile_timings[-1][:2]
        assert sum("static boom" in m for m in _messages(telemetry, "error")) == 4

    def test_batch_with_no_user_views_says_so(self):
        cursor = SqlCursor(_base_responses(), columns=SHOW_COLS)
        uc, telemetry = _use_case([_UsesName()], cursor)
        uc.execute()
        assert "  No user views to check (system DBs excluded)." in _messages(telemetry, "info")

    def test_rules_that_ignore_the_view_name_skip_the_phase(self):
        cursor = SqlCursor(_base_responses(), columns=SHOW_COLS)
        uc, telemetry = _use_case([_IgnoresName("T_NOP", "Nop", Severity.LOW)], cursor)
        uc.execute()
        assert "  No rules use view name; skipping per-view phase." in _messages(telemetry, "info")
        assert not cursor.ran("account_usage.views")

    def test_unavailable_view_catalog_falls_back_to_show_views_and_get_ddl_checks(self):
        show_views = [
            ("t", "V_A", "r", "VIEW", "SALES", "PUBLIC"),
            ("t", "V_SYS", "r", "VIEW", "SNOWFLAKE", "X"),
            ("t", "V_GONE", "r", "VIEW", "GONE_DB", "X"),
            ("t",),
        ]
        cursor = SqlCursor(
            _base_responses(**{"show views in account": show_views}),
            columns=SHOW_COLS,
            errors={"account_usage.views": RuntimeError("not available")},
        )
        uc, telemetry = _use_case([_UsesName(), _ViewExplodes()], cursor)
        found = uc.execute(profile=True)
        assert sorted((v.rule_id, v.resource_name) for v in found) == [
            ("T_VBOOM", "SALES.PUBLIC.V_A"),
            ("T_VIEW", "SALES.PUBLIC.V_A"),
        ]
        assert sorted(t[0] for t in uc.profile_timings) == ["T_VBOOM", "T_VBOOM", "T_VIEW", "T_VIEW"]
        assert any("falling back to per-view GET_DDL" in m for m in _messages(telemetry, "debug"))
        assert "  Checked 1/1 views..." in _messages(telemetry, "info")

    def test_fallback_without_active_database_list_still_excludes_system_databases(self):
        show_views = [("t", "V_A", "r", "VIEW", "SALES", "PUBLIC"), ("t", "V_SYS", "r", "VIEW", "SNOWFLAKE", "X")]
        cursor = SqlCursor(
            _base_responses(**{"show views in account": show_views}),
            columns=SHOW_COLS,
            errors={
                "account_usage.views": RuntimeError("n/a"),
                "account_usage.databases where deleted is null": RuntimeError("denied"),
            },
        )
        uc, telemetry = _use_case([_UsesName()], cursor)
        found = uc.execute()
        assert [v.resource_name for v in found] == ["SALES.PUBLIC.V_A"]
        assert any("Could not prefetch active databases" in m for m in _messages(telemetry, "warning"))

    def test_fallback_with_only_system_views_reports_nothing_to_check(self):
        cursor = SqlCursor(
            _base_responses(**{"show views in account": [("t", "V_SYS", "r", "VIEW", "SNOWFLAKE", "X")]}),
            columns=SHOW_COLS,
            errors={"account_usage.views": RuntimeError("n/a")},
        )
        uc, telemetry = _use_case([_UsesName()], cursor)
        assert uc.execute() == []
        assert "  No user views to check (SNOWFLAKE/SNOWFORT and system DBs excluded)." in _messages(telemetry, "info")

    def test_include_snowfort_db_keeps_snowfort_views_in_scope(self):
        rows = [("SNOWFORT", "S", "V1", "SELECT * FROM T")]
        cursor = SqlCursor(
            _base_responses(
                **{"account_usage.views": rows, "account_usage.databases where deleted is null": [("SNOWFORT",)]}
            ),
            columns=SHOW_COLS,
        )
        uc, _ = _use_case([_UsesName()], cursor)
        assert uc.execute() == []
        uc2, _ = _use_case([_UsesName()], cursor)
        found = uc2.execute(include_snowfort_db=True)
        assert [v.resource_name for v in found] == ["SNOWFORT.S.V1"]

    def test_losing_the_connection_before_the_view_phase_is_reported_not_raised(self):
        class _DropsLate(_Gateway):
            calls = 0

            def get_cursor(self):
                self.calls += 1
                if self.calls > 3:
                    raise RuntimeError("connection lost")
                return super().get_cursor()

        gateway = _DropsLate(SqlCursor(_base_responses(), columns=SHOW_COLS))
        uc, telemetry = _use_case([_UsesName()], gateway=gateway)
        assert uc.execute() == []
        assert _messages(telemetry, "error") == ["Failed to fetch views for online scan: connection lost"]


def test_system_and_tool_filter_is_applied_to_the_final_result():
    class _Mixed(Rule):
        def check_online(self, cursor, resource_name=None, **_kw):
            return [
                Violation("T", "SNOWFLAKE.X", "sys", Severity.LOW),
                Violation("T", "SNOWFORT.X", "tool", Severity.LOW),
                Violation("T", "SYSTEM$WH", "sys", Severity.LOW),
                Violation("T", "SALES.X", "user", Severity.LOW),
            ]

    rule = _Mixed("T", "Mixed", Severity.LOW)
    uc, telemetry = _use_case([rule])
    assert [v.resource_name for v in uc.execute()] == ["SALES.X"]
    assert any("Filtered 3 violation(s)" in m for m in _messages(telemetry, "debug"))
    uc2, _ = _use_case([rule])
    assert [v.resource_name for v in uc2.execute(include_snowfort_db=True)] == ["SNOWFORT.X", "SALES.X"]
