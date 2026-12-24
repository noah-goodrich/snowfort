"""Drive the real AuditTUI with Textual's pilot and assert on what the user sees."""

from __future__ import annotations

import asyncio

from rich.text import Text
from textual.widgets import ListView, Static

from snowfort_audit.domain.results import AuditResult
from snowfort_audit.domain.rule_definitions import Rule, Severity, Violation
from snowfort_audit.interface.tui import AuditTUI, PillarListItem, RulePanelListItem, SeverityListItem


def _rules():
    return [
        Rule("SEC_001", "Admin Exposure", Severity.CRITICAL, rationale="Too many admins.", remediation="Revoke admin."),
        Rule("COST_001", "Auto Suspend", Severity.MEDIUM, rationale="Idle credits.", remediation="Lower it."),
        Rule("COST_002", "Zombie Warehouse", Severity.HIGH),
    ]


def _violations():
    return [
        Violation("SEC_001", "ALICE", "alice is ACCOUNTADMIN", Severity.CRITICAL),
        Violation("SEC_001", "BOB", "bob is ACCOUNTADMIN", Severity.CRITICAL),
        Violation("COST_001", "WH1", "suspend is 600s", Severity.MEDIUM),
    ]


def _app(violations=None, rules=None, **kw):
    violations = _violations() if violations is None else violations
    rules = _rules() if rules is None else rules
    return AuditTUI(AuditResult.from_violations(violations), rules, violations, **kw)


def _text(widget) -> str:
    """Plain text of a Static, with Rich markup removed."""
    content = getattr(widget, "content", None)
    if content is None:
        content = widget.renderable
    return Text.from_markup(str(content)).plain


def _screen_text(app) -> str:
    return "\n".join(_text(w) for w in app.query(Static))


def run(app, script):
    async def go():
        async with app.run_test(size=(140, 60)) as pilot:
            await pilot.pause()
            return await script(app, pilot)

    return asyncio.run(go())


async def _select(app, pilot, item_type, match=lambda item: True):
    lv = app.query_one("#overview", ListView)
    items = [c for c in lv.children if isinstance(c, item_type) and match(c)]
    assert items, f"no {item_type.__name__} on screen"
    lv.index = list(lv.children).index(items[0])
    await pilot.press("enter")
    await pilot.pause()
    await pilot.pause()


def test_overview_shows_score_pillars_and_top_actions_in_severity_order():
    async def script(app, pilot):
        assert app.title == "Snowfort Audit"
        assert app.sub_title == f"Score: {app.result.scorecard.compliance_score}/100 ({app.result.scorecard.grade})"
        pillars = [c for c in app.query_one("#overview").children if isinstance(c, PillarListItem)]
        by_name = {p.pillar: p for p in pillars}
        assert (by_name["Security"].failed, by_name["Security"].total) == (1, 1)
        assert (by_name["Cost"].failed, by_name["Cost"].total) == (1, 2)
        text = _screen_text(app)
        assert "Overall:" in text and "(Pillar-first)" in text
        assert "1. CRITICAL SEC_001 Admin Exposure (2)" in text
        assert "2. MEDIUM COST_001 Auto Suspend (1)" in text
        assert "3." not in text

    run(_app(), script)


def test_toggle_switches_to_severity_first_with_counts_and_back():
    async def script(app, pilot):
        await pilot.press("v")
        await pilot.pause()
        items = [c for c in app.query_one("#overview").children if isinstance(c, SeverityListItem)]
        assert [(i.severity, i.count) for i in items] == [
            (Severity.CRITICAL, 2),
            (Severity.HIGH, 0),
            (Severity.MEDIUM, 1),
            (Severity.LOW, 0),
        ]
        assert "(Severity-first)" in _screen_text(app)
        await pilot.press("v")
        await pilot.pause()
        assert "(Pillar-first)" in _screen_text(app)

    run(_app(), script)


def test_pillar_drill_down_lists_rule_panels_then_rule_detail_then_back_twice():
    async def script(app, pilot):
        await _select(app, pilot, PillarListItem, lambda i: i.pillar == "Security")
        assert app._current_view == "detail"
        text = _screen_text(app)
        assert "Security" in text
        panel = next(iter(app.query(RulePanelListItem)))
        body = _text(panel.query_one(Static))
        assert "Admin Exposure" in body and "(SEC_001)" in body
        assert "WHY: Too many admins." in body
        assert "AFFECTED (2):" in body and "ALICE  alice is ACCOUNTADMIN" in body and "BOB" in body
        assert "FIX: Revoke admin." in body

        await pilot.press("enter")
        await pilot.pause()
        assert app._current_view == "rule_detail"
        detail = _screen_text(app)
        assert "Rule: SEC_001" in detail
        assert "Severity CRITICAL" in detail
        assert "Pillar   Security" in detail

        await pilot.press("escape")
        await pilot.pause()
        assert app._current_view == "detail"
        await pilot.press("escape")
        await pilot.pause()
        assert app._current_view == "overview"
        assert app.query_one("#overview").display is True

    run(_app(), script)


def test_pillar_without_findings_says_so():
    async def script(app, pilot):
        await _select(app, pilot, PillarListItem, lambda i: i.pillar == "Performance")
        text = _screen_text(app)
        assert "No violations found." in text
        assert "Press Escape to return." in text

    run(_app(), script)


def test_severity_drill_down_shows_only_that_severity():
    async def script(app, pilot):
        await pilot.press("v")
        await pilot.pause()
        await _select(app, pilot, SeverityListItem, lambda i: i.severity == Severity.MEDIUM)
        assert app._detail_context == "severity:MEDIUM"
        text = _screen_text(app)
        assert "MEDIUM" in text and "1 violation(s)" in text
        bodies = [_text(p.query_one(Static)) for p in app.query(RulePanelListItem)]
        assert len(bodies) == 1 and "COST_001" in bodies[0] and "SEC_001" not in bodies[0]
        await pilot.press("enter")
        await pilot.pause()
        assert app._current_view == "rule_detail"
        await pilot.press("escape")
        await pilot.pause()
        assert app._current_view == "detail" and app._detail_context == "severity:MEDIUM"

    run(_app(), script)


def test_severity_without_findings_says_so():
    async def script(app, pilot):
        await pilot.press("v")
        await pilot.pause()
        await _select(app, pilot, SeverityListItem, lambda i: i.severity == Severity.LOW)
        assert "No violations for this severity." in _screen_text(app)

    run(_app(), script)


def test_unknown_rule_id_is_reported_in_rule_detail():
    async def script(app, pilot):
        app._show_rule_detail("nope_9")
        await pilot.pause()
        assert "Rule not found: nope_9" in _screen_text(app)

    run(_app(), script)


def test_rule_detail_without_rationale_uses_placeholders_and_remediation_key():
    rule = Rule("COST_002", "Zombie Warehouse", Severity.HIGH, remediation_key="DROP_WH")

    async def script(app, pilot):
        app._show_rule_detail("cost_002")
        await pilot.pause()
        text = _screen_text(app)
        assert "Rationale   (none)" in text
        assert "Remediation (none)" in text
        assert "Remediation key: DROP_WH" in text

    run(_app([], [rule]), script)


def test_rule_detail_with_container_lists_the_pillar_conventions():
    class _Container:
        def get(self, key):
            assert key == "load_conventions"
            return lambda root: __import__("snowfort_audit.domain.conventions", fromlist=["x"]).SnowfortConventions()

    async def script(app, pilot):
        app._show_rule_detail("COST_001")
        await pilot.pause()
        text = _screen_text(app)
        assert "Conventions (pillar)" in text
        assert "Override in pyproject.toml: [tool.snowfort.conventions]" in text

    run(_app(container=_Container()), script)


def test_broken_conventions_loader_does_not_break_rule_detail():
    class _Container:
        def get(self, key):
            raise ValueError(key)

    async def script(app, pilot):
        app._show_rule_detail("COST_001")
        await pilot.pause()
        text = _screen_text(app)
        assert "Rule: COST_001" in text and "Conventions" not in text

    run(_app(container=_Container()), script)


def test_back_on_overview_stays_and_q_quits():
    async def script(app, pilot):
        await pilot.press("escape")
        await pilot.pause()
        assert app._current_view == "overview"
        await pilot.press("q")
        await pilot.pause()

    run(_app(), script)


class TestExport:
    def _container(self):
        from snowfort_audit.infrastructure.config_loader import load_account_config

        class _C:
            def get(self, key):
                assert key == "load_account_config"
                return load_account_config

        return _C()

    def test_export_writes_an_owner_only_yaml_report_and_notifies(self, tmp_path):
        import os
        import stat

        import yaml

        notices = []

        async def script(app, pilot):
            app.notify = lambda msg, **kw: notices.append((msg, kw.get("severity")))
            await pilot.press("e")
            await pilot.pause()

        run(_app(container=self._container(), project_root=tmp_path), script)
        out = tmp_path / "report.yaml"
        report = yaml.safe_load(out.read_text(encoding="utf-8"))
        assert "SEC_001" in out.read_text(encoding="utf-8")
        assert isinstance(report, dict)
        assert stat.S_IMODE(os.stat(out).st_mode) == 0o600
        assert notices == [(f"Exported to {out}", "information")]

    def test_export_failure_is_reported_not_raised(self, tmp_path):
        notices = []

        class _Broken:
            def get(self, key):
                raise RuntimeError("no config")

        async def script(app, pilot):
            app.notify = lambda msg, **kw: notices.append((msg, kw.get("severity")))
            await pilot.press("e")
            await pilot.pause()

        run(_app(container=_Broken(), project_root=tmp_path), script)
        assert notices == [("Export failed: no config", "error")]
        assert not (tmp_path / "report.yaml").exists()

    def test_export_without_a_container_does_nothing(self, tmp_path):
        async def script(app, pilot):
            await pilot.press("e")
            await pilot.pause()

        run(_app(project_root=tmp_path), script)
        assert not (tmp_path / "report.yaml").exists()


def test_empty_audit_renders_all_pillars_healthy():
    async def script(app, pilot):
        pillars = [c for c in app.query_one("#overview").children if isinstance(c, PillarListItem)]
        assert len(pillars) == 6
        assert all(p.failed == 0 and p.grade == "A" for p in pillars)
        assert "Top 3 actions" not in _screen_text(app)

    run(_app([], []), script)
