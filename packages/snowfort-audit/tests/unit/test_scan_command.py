"""End-to-end behaviour of ``snowfort audit scan`` against a real container.

Only the Snowflake gateway/cursor is faked.  Rule selection, scoring, reporting and the
audit cache run for real.
"""

from __future__ import annotations

import json
import sys
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from snowfort_audit.domain.results import CortexSummary
from snowfort_audit.infrastructure.database_errors import SnowflakeConnectorError
from snowfort_audit.interface.cli import main
from tests.unit.cli_env import CliEnv

GTR = "from snowflake.account_usage.grants_to_roles"
TWO_DB_SERVICE_ROLE = [
    ("SVC_ETL", "RAW", "DATABASE", "USAGE", "RAW", "ROLE"),
    ("SVC_ETL", "MART", "DATABASE", "USAGE", "MART", "ROLE"),
]


class Env(CliEnv):
    def __init__(self, tmp_path, monkeypatch):
        super().__init__(tmp_path, monkeypatch, [(GTR, TWO_DB_SERVICE_ROLE)])

    def run(self, *args, input=None):
        return self.invoke("scan", "--path", str(self.root), "--no-tui", "--auto", *args, input=input)


@pytest.fixture
def env(tmp_path, monkeypatch):
    return Env(tmp_path, monkeypatch)


def test_online_scan_reports_the_finding_scores_it_and_caches_the_account(env):
    result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--account", "ACME", "--user", "ME", "--role", "R")
    assert result.exit_code == 0, result.output
    assert "SVC_ETL" in result.output
    assert "Service Role has access to 2 DBs (Limit: 1)" in result.output
    assert env.resolver.calls == [
        {
            "account": "ACME",
            "user": "ME",
            "role": "R",
            "authenticator": None,
            "interactive": True,
            "default_role": "AUDITOR",
        }
    ]
    cache = env.cache()
    assert cache["target_name"] == "Snowflake account"
    assert cache["metadata"]["account_id"] == "ACME_PROD"
    assert cache["scorecard"]["total_violations"] == 1
    assert cache["scorecard"]["high_count"] == 1


def test_quiet_prints_only_the_score_line(env):
    result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--quiet")
    assert result.exit_code == 0
    score = next(line for line in result.output.splitlines() if line.startswith("Score: "))
    assert score.endswith("— 1 violation(s)")
    assert "SVC_ETL" not in result.output
    assert "errored" not in result.output


def test_quiet_counts_rules_that_could_not_run(env):
    env.cursor._errors["grants_to_roles"] = RuntimeError("insufficient privileges")
    result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--quiet")
    assert result.exit_code == 0
    score = next(line for line in result.output.splitlines() if line.startswith("Score: "))
    assert score.endswith("0 violation(s), 1 rule(s) errored")


def test_manifest_emits_machine_readable_findings(env):
    result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--manifest")
    assert result.exit_code == 0
    start = result.output.index("{")
    manifest = json.loads(result.output[start : result.output.rindex("}") + 1])
    assert "SEC_007_ROLE" in json.dumps(manifest)
    assert "SVC_ETL" in json.dumps(manifest)


def test_profile_prints_a_timing_table_for_each_rule(env):
    result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--profile")
    assert result.exit_code == 0
    assert "Rule Profile (slowest first)" in result.output
    assert "SEC_007_ROLE" in result.output
    assert "Service Role Scope" in result.output


def test_guided_mode_groups_findings(env):
    result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--guided")
    assert result.exit_code == 0, result.output
    assert "Security  82/100 (B)" in result.output
    assert "SEC_007_ROLE" in result.output and "Service Role Scope" in result.output
    assert "1. HIGH SEC_007_ROLE Service Role Scope (1 finding)" in result.output


def test_rule_filter_matching_nothing_warns(env):
    result = env.run("--rule", "NOPE_999", "--workers", "1")
    assert result.exit_code == 0
    assert any("No rules matched the given --rule ID(s)" in m for m in env.telemetry.of("warning"))


def test_unreadable_account_id_does_not_fail_the_scan(env):
    env.cursor._errors["current_account"] = RuntimeError("no session")
    result = env.run("--rule", "SEC_007_ROLE", "--workers", "1")
    assert result.exit_code == 0
    assert env.cache()["metadata"]["account_id"] == ""


def test_cache_write_failure_is_logged_not_fatal(env):
    (env.root / ".snowfort").write_text("a file, not a directory", encoding="utf-8")
    result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--log-level", "DEBUG")
    assert result.exit_code == 0
    assert any("Could not write audit cache" in m for m in env.telemetry.of("debug"))


def test_connection_failure_aborts_with_a_saml_hint(env):
    def failing(_options):
        raise SnowflakeConnectorError("SAML assertion rejected (390190)")

    env.container.register_singleton("SnowflakeGatewayFactory", failing)
    result = env.run("--workers", "1")
    assert result.exit_code == 1
    errors = env.telemetry.of("error")
    assert errors[0].startswith("Scan failed: ") and errors[0].endswith("SAML assertion rejected (390190)")
    assert errors[1].startswith("Hint: Your account may use SAML/SSO")


def test_other_connection_failure_has_no_hint(env):
    def failing(_options):
        raise RuntimeError("network unreachable")

    env.container.register_singleton("SnowflakeGatewayFactory", failing)
    result = env.run("--workers", "1")
    assert result.exit_code == 1
    assert env.telemetry.of("error") == ["Scan failed: network unreachable"]


def test_permifrost_spec_is_handed_to_the_rule_set(env):
    spec = env.root / "permifrost.yml"
    spec.write_text("users:\n  alice:\n    member_of: [analyst]\n", encoding="utf-8")
    env.cursor._responses.append(("from snowflake.account_usage.grants_to_users", []))
    result = env.run("--rule", "OPS_014", "--workers", "1", "--permifrost-spec", str(spec))
    assert result.exit_code == 0, result.output
    assert "Permifrost drift for user 'ALICE'" in result.output


class TestPersist:
    def test_persisted_scan_is_written_and_reported(self, env):
        env.cursor._responses.append(("snowfort", []))
        result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--persist")
        assert result.exit_code == 0, result.output
        assert any(m.startswith("Scan persisted to SNOWFORT.AUDIT (scan_id: ") for m in env.telemetry.of("step"))
        assert env.cursor.ran("INSERT INTO SNOWFORT.AUDIT.SCAN_METADATA")
        assert env.cursor.ran("INSERT INTO SNOWFORT.AUDIT.SCAN_VIOLATIONS")

    def test_persist_failure_is_reported_and_the_scan_still_succeeds(self, env):
        env.cursor._errors["snowfort"] = RuntimeError("no schema privilege")
        result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--persist")
        assert result.exit_code == 0
        assert env.telemetry.of("error") == ["Failed to persist scan: no schema privilege"]

    def test_persist_is_ignored_offline(self, env):
        result = env.run("--offline", "--persist")
        assert result.exit_code == 0
        assert env.telemetry.of("warning") == ["--persist requires online mode (ignored in offline scan)."]


class TestCortex:
    class _Synth:
        def __init__(self, cursor):
            self.cursor = cursor

        def summarize_structured(self, violations):
            return CortexSummary(tl_dr=f"{len(violations)} finding(s) need attention")

    def test_summary_panel_is_shown_for_the_findings(self, env):
        env.container.register_singleton("CortexSynthesizerClass", self._Synth)
        result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--cortex")
        assert result.exit_code == 0, result.output
        assert "AI Augmentation enabled." in env.telemetry.of("step")
        assert "Executive Summary (Cortex)" in result.output
        assert "1 finding(s) need attention" in result.output
        assert env.cache()["scorecard"]["total_violations"] == 1

    def test_summary_failure_is_logged_and_the_report_still_stands(self, env):
        class _Broken(self._Synth):
            def summarize_structured(self, violations):
                raise RuntimeError("cortex unavailable")

        env.container.register_singleton("CortexSynthesizerClass", _Broken)
        result = env.run("--rule", "SEC_007_ROLE", "--workers", "1", "--cortex")
        assert result.exit_code == 0
        assert env.telemetry.of("error") == ["Cortex summary failed: cortex unavailable"]
        assert env.cache()["scorecard"]["total_violations"] == 1

    def test_cortex_is_skipped_offline(self, env):
        env.run("--offline", "--cortex")
        assert "--cortex requires online mode; skipping AI summary." in env.telemetry.of("step")


class TestOfflineScan:
    def test_violation_in_a_scanned_file_exits_non_zero(self, env):
        (env.root / "bad.sql").write_text("SELECT * FROM t;\n", encoding="utf-8")
        result = env.run("--offline", "--rule", "SQL_001")
        assert result.exit_code == 1, result.output
        cached = json.dumps(env.cache())
        assert "bad.sql" in cached
        assert "Query produces an unknown number of result columns" in cached
        assert "SQL_001" in result.output

    def test_clean_project_exits_zero_and_filters_are_announced(self, env):
        (env.root / "ok.sql").write_text("SELECT a FROM t;\n", encoding="utf-8")
        result = env.run("--offline", "--rule", "sql_001", "--rule", "SQL_002", "--profile")
        assert result.exit_code == 0, result.output
        assert "Rule filter: running only 2 rule(s): SQL_001, SQL_002" in env.telemetry.of("step")


class _TtySys:
    """Stand-in for the sys module as seen by the scan command, reporting a terminal."""

    def __init__(self):
        self.stdout = SimpleNamespace(isatty=lambda: True)

    def __getattr__(self, name):
        return getattr(sys, name)


class TestInteractiveTerminal:
    def test_tui_is_launched_with_the_scan_result_unless_disabled(self, env, monkeypatch):
        from snowfort_audit.interface.cli import scan as scan_module

        launched = []
        monkeypatch.setattr(scan_module, "sys", _TtySys())
        monkeypatch.setattr(scan_module, "run_interactive", lambda *a, **k: launched.append((a, k)))
        monkeypatch.setattr(scan_module, "_prompt_account_config", lambda root: {})
        argv = ["audit", "scan", "--path", str(env.root), "--rule", "SEC_007_ROLE", "--workers", "1"]
        result = CliRunner(env={"COLUMNS": "250"}).invoke(main, argv, obj=env.container)
        assert result.exit_code == 0, result.output
        assert len(launched) == 1
        args, kwargs = launched[0]
        assert [v.resource_name for v in args[2]] == ["SVC_ETL"]
        assert kwargs["project_root"] == env.root.resolve()

    def test_quiet_never_launches_the_tui(self, env, monkeypatch):
        from snowfort_audit.interface.cli import scan as scan_module

        launched = []
        monkeypatch.setattr(scan_module, "sys", _TtySys())
        monkeypatch.setattr(scan_module, "run_interactive", lambda *a, **k: launched.append(1))
        monkeypatch.setattr(scan_module, "_prompt_account_config", lambda root: {})
        argv = ["audit", "scan", "--path", str(env.root), "--rule", "SEC_007_ROLE", "--workers", "1", "--quiet"]
        assert CliRunner(env={"COLUMNS": "250"}).invoke(main, argv, obj=env.container).exit_code == 0
        assert launched == []


class TestDurationFormatting:
    @pytest.mark.parametrize(
        "seconds,text",
        [(0.0004, "0ms"), (0.25, "250ms"), (1.0, "1.00s"), (59.994, "59.99s"), (60, "1m 0.0s"), (125.5, "2m 5.5s")],
    )
    def test_profile_durations_switch_unit_at_one_second_and_one_minute(self, seconds, text):
        from snowfort_audit.interface.cli.scan import _fmt_duration

        assert _fmt_duration(seconds) == text

    def test_profile_table_lists_slowest_rule_first(self, capsys):
        from rich.console import Console

        from snowfort_audit.interface.cli.scan import _print_profile_table

        _print_profile_table([("A", "Fast", 0.01), ("B", "Slow", 2.5)], Console(width=100))
        lines = [ln for ln in capsys.readouterr().out.splitlines() if "│" in ln]
        assert "B" in lines[0] and "2.50s" in lines[0]
        assert "A" in lines[1] and "10ms" in lines[1]

    def test_empty_profile_prints_nothing(self, capsys):
        from rich.console import Console

        from snowfort_audit.interface.cli.scan import _print_profile_table

        _print_profile_table([], Console())
        assert capsys.readouterr().out == ""
