"""Every online rule that queries Snowflake must honour the query-error contract.

An object-not-found error (errno 2003) means the account lacks the view, so the rule
reports nothing.  Any other error must surface as ``RuleExecutionError`` carrying the
rule id, so the scan records an ERRORED finding instead of a false "all clear".

Each rule is exercised both ways the scan can call it: with no ScanContext (direct
query) and with a ScanContext (prefetch and cache path).  A rule that never reaches
the cursor in a given mode is simply not part of that mode's parametrization.
"""

from __future__ import annotations

from typing import Any
from unittest.mock import MagicMock

import pytest

from snowfort_audit.domain.rule_definitions import Rule, RuleExecutionError
from snowfort_audit.domain.scan_context import ScanContext
from snowfort_audit.infrastructure.rule_registry import get_rules
from tests.unit.sql_fake import SnowflakeError


class _FailingCursor:
    """Cursor whose every statement fails, recording the SQL it was given."""

    def __init__(self, error: Exception):
        self.error = error
        self.statements: list[str] = []
        self.description = None

    def execute(self, sql, *args, **kwargs):
        self.statements.append(str(sql))
        raise self.error


def _call(rule: Rule, error: Exception, with_context: bool):
    cursor = _FailingCursor(error)
    kwargs: dict[str, Any] = {"scan_context": ScanContext()} if with_context else {}
    try:
        return rule.check_online(cursor, **kwargs), cursor  # type: ignore[arg-type]
    except Exception as exc:
        return exc, cursor


def _modes() -> list[tuple[Rule, bool]]:
    found = []
    for rule in get_rules(MagicMock()):
        if type(rule).check_online is Rule.check_online:
            continue
        for with_context in (False, True):
            _, cursor = _call(rule, SnowflakeError("boom", 1), with_context)
            if cursor.statements:
                found.append((rule, with_context))
    return found


def _id(param) -> str:
    rule, with_context = param
    return f"{rule.id}-{'ctx' if with_context else 'direct'}"


# COST_004 and SEC_004 do not wrap cursor errors; the scan loop catches the raw exception
# and records the rule as errored, so the outcome is the same for the user.
# SEC_005 and SEC_017 probe several objects and tolerate a per-object failure by design
# (allowlisted in test_no_silent_swallow); test_security_rule_gaps.py pins what they report.
_UNWRAPPED = {"COST_004", "SEC_004", "SEC_005", "SEC_017"}

# These report the missing view itself as a finding when it is not accessible.
_FLAG_MISSING = {
    "GOV_003": "Snowflake Budgets feature not found or not accessible.",
    "COST_020": "CORTEX_AISQL_USAGE_HISTORY view is not accessible",
    "COST_022": "No Cortex Code CLI usage detected in the last 30 days",
}

_MODES = _modes()
_WRAPPING = [m for m in _MODES if m[0].id not in _UNWRAPPED]


def test_contract_covers_a_meaningful_number_of_rules():
    assert len({r.id for r, _ in _MODES}) > 100
    assert {r.id for r, ctx in _MODES if ctx} >= {"CORTEX_002", "CORTEX_007"}


@pytest.mark.parametrize("mode", _WRAPPING, ids=_id)
def test_generic_query_error_raises_rule_execution_error(mode):
    rule, with_context = mode
    outcome, _ = _call(rule, SnowflakeError("compilation error", 1003), with_context)
    assert isinstance(outcome, RuleExecutionError)
    assert outcome.rule_id == rule.id
    assert "compilation error" in str(outcome)


@pytest.mark.parametrize("mode", [m for m in _WRAPPING if m[0].id not in _FLAG_MISSING], ids=_id)
def test_object_not_found_reports_nothing(mode):
    rule, with_context = mode
    outcome, _ = _call(rule, SnowflakeError("does not exist", 2003), with_context)
    assert outcome == []


@pytest.mark.parametrize("rule_id", sorted(_FLAG_MISSING))
def test_missing_view_is_itself_a_finding(rule_id: str):
    rule, with_context = next(m for m in _WRAPPING if m[0].id == rule_id)
    outcome, _ = _call(rule, SnowflakeError("does not exist", 2003), with_context)
    assert len(outcome) == 1
    assert outcome[0].rule_id == rule_id
    assert outcome[0].resource_name == "Account"
    assert _FLAG_MISSING[rule_id] in outcome[0].message


@pytest.mark.parametrize("rule_id", ["COST_004", "SEC_004"])
def test_unwrapped_rules_let_the_raw_error_reach_the_scan_loop(rule_id: str):
    rule, with_context = next(m for m in _MODES if m[0].id == rule_id)
    outcome, _ = _call(rule, SnowflakeError("boom", 1), with_context)
    assert isinstance(outcome, SnowflakeError)
