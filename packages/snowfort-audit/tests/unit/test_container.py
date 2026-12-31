"""Tests for DI container resolution."""

from snowfort_audit.di.container import AuditContainer
from snowfort_audit.infrastructure.wiring import register_all
from snowfort_audit.use_cases.offline_scan import OfflineScanUseCase
from snowfort_audit.use_cases.online_scan import OnlineScanUseCase
from tests.unit.sql_fake import SqlCursor


def _container() -> AuditContainer:
    container = AuditContainer()
    register_all(container)
    return container


def test_container_resolves_offline_scan_use_case():
    """AuditContainer.get('OfflineScanUseCase') returns an OfflineScanUseCase wired with the container's rules."""
    container = _container()
    use_case = container.get("OfflineScanUseCase")
    assert isinstance(use_case, OfflineScanUseCase)
    assert [r.id for r in use_case.rules] == [r.id for r in container.get_rules()]


def test_container_get_rules_returns_unique_ids_across_all_pillars():
    """AuditContainer.get_rules() returns the full rule set, each id once, covering every pillar prefix."""
    rules = _container().get_rules()
    ids = [r.id for r in rules]
    assert len(ids) == len(set(ids))
    assert len(ids) > 100
    assert {i.split("_")[0] for i in ids} >= {"SEC", "COST", "PERF", "OPS", "GOV", "REL"}
    assert all(r.name and r.severity for r in rules)


def test_scan_rule_ids_narrow_the_rule_set():
    container = _container()
    container.register_singleton("ScanRuleIds", frozenset({"SEC_007_ROLE", "COST_001", "NOPE_1"}))
    assert sorted(r.id for r in container.get_rules()) == ["COST_001", "SEC_007_ROLE"]


def test_container_resolves_online_scan_use_case_with_the_registered_client():
    """When SnowflakeClient is registered, get('OnlineScanUseCase') scans through that client."""
    container = _container()
    client = _Client()
    container.register_singleton("SnowflakeClient", client)
    container.register_singleton("ScanRuleIds", frozenset({"SEC_007_ROLE"}))
    use_case = container.get("OnlineScanUseCase")
    assert isinstance(use_case, OnlineScanUseCase)
    assert use_case.gateway is client
    assert [r.id for r in use_case.rules] == ["SEC_007_ROLE"]


class _Client:
    def __init__(self):
        self.cursor = SqlCursor()

    def get_cursor(self):
        return self.cursor


def test_container_excludes_default_disabled_rules_by_default():
    """Default get_rules() excludes rules marked default_disabled (SEC_008 is one)."""
    container = _container()
    rules = container.get_rules()
    rule_ids = {r.id for r in rules}
    assert "SEC_008" not in rule_ids


def test_container_includes_default_disabled_rules_when_explicitly_opted_in():
    """Selecting SEC_008 explicitly re-enables the default-disabled rule."""
    container = _container()
    container.register_singleton("ScanRuleIds", frozenset({"SEC_008"}))
    rules = container.get_rules()
    rule_ids = {r.id for r in rules}
    assert "SEC_008" in rule_ids


def test_container_lists_default_disabled_rules_when_asked():
    """Listings pass include_disabled so SEC_008 stays visible even though scans skip it."""
    ids = {r.id for r in _container().get_rules(include_disabled=True)}
    assert "SEC_008" in ids
