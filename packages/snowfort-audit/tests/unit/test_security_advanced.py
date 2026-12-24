from unittest.mock import MagicMock

import pytest

from snowfort_audit.domain.rule_definitions import Severity
from snowfort_audit.domain.rules.security_advanced import (
    ReadOnlyRoleIntegrityCheck,
    ReadOnlyUserIntegrityCheck,
    ServiceRoleScopeCheck,
    ServiceUserScopeCheck,
    TrustCenterExtensionsCheck,
)
from snowfort_audit.domain.scan_context import ScanContext
from tests.unit.sql_fake import SqlCursor


class TestAdvancedSecurityRules:
    @pytest.fixture
    def mock_cursor(self) -> MagicMock:
        cursor = MagicMock()
        return cursor

    def test_service_role_scope_check_pass(self, mock_cursor):
        rule = ServiceRoleScopeCheck()
        # Mock returns empty list (SQL HAVING clause filters out compliant roles)
        mock_cursor.fetchall.return_value = []
        assert len(rule.check_online(mock_cursor)) == 0

    def test_service_role_scope_check_fail(self, mock_cursor):
        rule = ServiceRoleScopeCheck()
        # Mock returns a violator (SVC_ETL accesses 2 DBs)
        mock_cursor.fetchall.return_value = [("SVC_ETL_ROLE", 2)]
        violations = rule.check_online(mock_cursor)
        assert len(violations) == 1
        assert violations[0].resource_name == "SVC_ETL_ROLE"
        assert "access to 2 DBs" in violations[0].message

    def test_readonly_integrity_fail(self, mock_cursor):
        rule = ReadOnlyRoleIntegrityCheck()
        # Mock returns a grant of INSERT to a RO role
        mock_cursor.fetchall.return_value = [("ANALYTICS_RO", "INSERT", "TABLE", "SALES_DATA")]
        violations = rule.check_online(mock_cursor)
        assert len(violations) == 1
        assert violations[0].resource_name == "ANALYTICS_RO"
        assert violations[0].severity == Severity.CRITICAL

    def test_service_user_scope_check_fail(self, mock_cursor):
        rule = ServiceUserScopeCheck()
        mock_cursor.fetchall.return_value = [("SVC_BI_USER", 2)]
        violations = rule.check_online(mock_cursor)
        assert len(violations) == 1
        assert violations[0].resource_name == "SVC_BI_USER"
        assert "2 DBs" in violations[0].message

    def test_readonly_user_integrity_fail(self, mock_cursor):
        rule = ReadOnlyUserIntegrityCheck()
        mock_cursor.fetchall.return_value = [("READER_RO", "UPDATE", "TABLE", "T1")]
        violations = rule.check_online(mock_cursor)
        assert len(violations) == 1
        assert violations[0].resource_name == "READER_RO"
        assert violations[0].severity == Severity.CRITICAL


# ---------------------------------------------------------------------------
# Regression: SEC_021 TRUST_CENTER.FINDINGS column names
# ---------------------------------------------------------------------------


def test_sec021_sql_uses_scanner_name_and_state():
    """SEC_021 must use SCANNER_NAME (not FINDING_TYPE) and STATE (not STATUS)."""
    rule = TrustCenterExtensionsCheck()
    c = MagicMock()
    c.fetchall.return_value = []
    rule.check_online(c)
    sql = c.execute.call_args[0][0]
    assert "SCANNER_NAME" in sql
    assert "STATE" in sql
    assert "FINDING_TYPE" not in sql
    assert "STATUS" not in sql


# GRANTS_TO_ROLES rows: (GRANTEE_NAME, NAME, GRANTED_ON, PRIVILEGE, TABLE_CATALOG, GRANTED_TO)
_GTR_SQL = "from snowflake.account_usage.grants_to_roles"


def _ctx():
    return ScanContext()


class TestScopeChecksFromScanContext:
    def test_service_role_with_two_databases_is_flagged_and_one_is_not(self):
        cursor = SqlCursor(
            [
                (
                    _GTR_SQL,
                    [
                        ("SVC_ETL", "RAW", "DATABASE", "USAGE", "RAW", "ROLE"),
                        ("SVC_ETL", "MART", "DATABASE", "USAGE", "MART", "ROLE"),
                        ("SVC_BI", "MART", "DATABASE", "USAGE", "MART", "ROLE"),
                        ("SVC_BI", "T", "TABLE", "SELECT", "OTHER", "ROLE"),
                        ("ANALYST", "RAW", "DATABASE", "USAGE", "RAW", "ROLE"),
                        ("ANALYST", "MART", "DATABASE", "USAGE", "MART", "ROLE"),
                    ],
                )
            ]
        )
        found = ServiceRoleScopeCheck().check_online(cursor, scan_context=_ctx())
        assert [(v.rule_id, v.resource_name, v.message, v.severity) for v in found] == [
            ("SEC_007_ROLE", "SVC_ETL", "Service Role has access to 2 DBs (Limit: 1)", Severity.HIGH)
        ]

    def test_service_user_with_two_direct_databases_is_flagged(self):
        cursor = SqlCursor(
            [
                (
                    _GTR_SQL,
                    [
                        ("SVC_BI", "RAW", "DATABASE", "USAGE", "RAW", "USER"),
                        ("SVC_BI", "MART", "DATABASE", "USAGE", "MART", "USER"),
                        ("SVC_ONE", "MART", "DATABASE", "USAGE", "MART", "USER"),
                        ("SVC_ROLE_ONLY", "RAW", "DATABASE", "USAGE", "RAW", "ROLE"),
                        ("SVC_ROLE_ONLY", "MART", "DATABASE", "USAGE", "MART", "ROLE"),
                    ],
                )
            ]
        )
        found = ServiceUserScopeCheck().check_online(cursor, scan_context=_ctx())
        assert [(v.resource_name, v.message, v.severity) for v in found] == [
            ("SVC_BI", "Service User has direct access to 2 DBs", Severity.HIGH)
        ]

    def test_direct_query_asks_for_user_grants_only(self):
        cursor = SqlCursor([("granted_to = 'user'", [("SVC_X", 3)])])
        found = ServiceUserScopeCheck().check_online(cursor)
        assert [(v.resource_name, v.message) for v in found] == [("SVC_X", "Service User has direct access to 3 DBs")]


class TestReadOnlyIntegrityFromScanContext:
    ROWS = [
        ("ANALYTICS_RO", "SALES", "TABLE", "INSERT", "DB1", "ROLE"),
        ("ANALYTICS_RO", "SALES", "TABLE", "SELECT", "DB1", "ROLE"),
        ("BI_READER", "V1", "VIEW", "ownership", "DB1", "ROLE"),
        ("WRITER", "SALES", "TABLE", "INSERT", "DB1", "ROLE"),
        ("SVC_RO", "SALES", "TABLE", "DELETE", "DB1", "USER"),
    ]

    def test_role_check_flags_only_ro_and_reader_with_write_privilege(self):
        found = ReadOnlyRoleIntegrityCheck().check_online(SqlCursor([(_GTR_SQL, self.ROWS)]), scan_context=_ctx())
        assert [(v.resource_name, v.message, v.severity) for v in found] == [
            ("ANALYTICS_RO", "Read-Only Role has 'INSERT' on TABLE SALES", Severity.CRITICAL),
            ("BI_READER", "Read-Only Role has 'ownership' on VIEW V1", Severity.CRITICAL),
            ("SVC_RO", "Read-Only Role has 'DELETE' on TABLE SALES", Severity.CRITICAL),
        ]

    def test_role_check_stops_at_the_limit(self):
        rows = [(f"R{i}_RO", "T", "TABLE", "INSERT", "DB", "ROLE") for i in range(60)]
        found = ReadOnlyRoleIntegrityCheck().check_online(SqlCursor([(_GTR_SQL, rows)]), scan_context=_ctx())
        assert len(found) == 50
        assert found[-1].resource_name == "R49_RO"

    def test_user_check_flags_only_user_grants(self):
        found = ReadOnlyUserIntegrityCheck().check_online(SqlCursor([(_GTR_SQL, self.ROWS)]), scan_context=_ctx())
        assert [(v.resource_name, v.message, v.severity) for v in found] == [
            ("SVC_RO", "Read-Only User has 'DELETE' check on TABLE", Severity.CRITICAL)
        ]

    def test_user_check_stops_at_the_limit(self):
        rows = [(f"U{i}_RO", "T", "TABLE", "UPDATE", "DB", "USER") for i in range(60)]
        found = ReadOnlyUserIntegrityCheck().check_online(SqlCursor([(_GTR_SQL, rows)]), scan_context=_ctx())
        assert len(found) == 50
