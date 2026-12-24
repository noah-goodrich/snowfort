"""Behaviour tests for GOV_003, the inbound-share rule and cross-region inference."""

from __future__ import annotations

import pytest

from snowfort_audit.domain.rule_definitions import RuleExecutionError, Severity
from snowfort_audit.domain.rules.governance import (
    AccountBudgetEnforcement,
    CrossRegionInferenceCheck,
    InboundShareRiskCheck,
)
from tests.unit.sql_fake import SnowflakeError, SqlCursor

_sf_error = SnowflakeError


class TestAccountBudgetEnforcement:
    def test_missing_budgets_view_falls_back_to_bc_usage_with_no_budgets(self):
        cursor = SqlCursor(
            [("bc_usage.budget_alerts", [(0,)])],
            errors={"account_usage.budgets": _sf_error("gone", 2003)},
        )
        found = AccountBudgetEnforcement().check_online(cursor)
        assert [(v.message, v.severity, v.remediation_key) for v in found] == [
            ("No Snowflake Budgets found via BC_USAGE.", Severity.CRITICAL, "CREATE_ACCOUNT_BUDGET")
        ]

    def test_missing_budgets_view_with_alerts_present_is_clean(self):
        cursor = SqlCursor(
            [("bc_usage.budget_alerts", [(3,)])],
            errors={"account_usage.budgets": _sf_error("gone", 2003)},
        )
        assert AccountBudgetEnforcement().check_online(cursor) == []

    def test_fallback_failure_other_than_missing_object_is_an_execution_error(self):
        cursor = SqlCursor(
            errors={
                "account_usage.budgets": _sf_error("gone", 2003),
                "bc_usage.budget_alerts": _sf_error("insufficient privileges", 3001),
            }
        )
        with pytest.raises(RuleExecutionError, match="insufficient privileges") as info:
            AccountBudgetEnforcement().check_online(cursor)
        assert info.value.rule_id == "GOV_003"


class TestInboundShareRisk:
    def test_each_documentation_gap_is_named(self):
        cursor = SqlCursor(
            [
                (
                    "type = 'imported database'",
                    [
                        ("SHARE_A", None, None),
                        ("SHARE_B", "OWNER_ROLE", "NULL"),
                        ("SHARE_C", " ", "documented"),
                        ("SHARE_D", "OWNER_ROLE", "documented"),
                    ],
                )
            ]
        )
        found = InboundShareRiskCheck().check_online(cursor)
        assert [(v.resource_name, v.message) for v in found] == [
            (
                "SHARE_A",
                "Inbound share database 'SHARE_A' has governance gaps: no owner, no documentation comment. "
                "Document the provider and use case.",
            ),
            (
                "SHARE_B",
                "Inbound share database 'SHARE_B' has governance gaps: no documentation comment. "
                "Document the provider and use case.",
            ),
            (
                "SHARE_C",
                "Inbound share database 'SHARE_C' has governance gaps: no owner. Document the provider and use case.",
            ),
        ]


class TestCrossRegionInference:
    PARAM = "show parameters like 'cortex_enabled_cross_region'"
    ROW = ("CORTEX_ENABLED_CROSS_REGION", "ANY_REGION", "DISABLED", "ACCOUNT")

    @pytest.mark.parametrize("value", ["DISABLED", "disabled", "FALSE", "false", "0", ""])
    def test_values_meaning_off_are_clean(self, value):
        cursor = SqlCursor([(self.PARAM, [("CORTEX_ENABLED_CROSS_REGION", value)])])
        assert CrossRegionInferenceCheck().check_online(cursor) == []

    def test_enabled_without_residency_tags_reports_only_the_routing_risk(self):
        cursor = SqlCursor([(self.PARAM, [self.ROW]), ("tag_references", [(0,)])])
        found = CrossRegionInferenceCheck().check_online(cursor)
        assert [(v.resource_name, v.message) for v in found] == [
            (
                "Account",
                "CORTEX_ENABLED_CROSS_REGION is set to 'ANY_REGION'. "
                "Cortex LLM inference may route outside the account's home region.",
            )
        ]

    def test_enabled_with_residency_tags_adds_the_count(self):
        cursor = SqlCursor([(self.PARAM, [self.ROW]), ("tag_references", [(4,)])])
        found = CrossRegionInferenceCheck().check_online(cursor)
        assert len(found) == 1
        assert found[0].message.endswith(
            " 4 object(s) with data-residency tags (GDPR/HIPAA/SOVEREIGNTY) detected — potential compliance violation."
        )

    def test_unreadable_tag_references_do_not_hide_the_finding(self):
        cursor = SqlCursor([(self.PARAM, [self.ROW])], errors={"tag_references": Exception("denied")})
        found = CrossRegionInferenceCheck().check_online(cursor)
        assert len(found) == 1
        assert "object(s) with data-residency tags" not in found[0].message
