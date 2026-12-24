"""Behaviour tests for RBAC rule paths not reached elsewhere."""

from __future__ import annotations

import pytest

from snowfort_audit.domain.rule_definitions import FindingCategory, Severity
from snowfort_audit.domain.rules.rbac import (
    AdminAsDefaultRoleCheck,
    AdminGrantCountCheck,
    GodRoleDetectionCheck,
    IncompleteDepartmentRolesCheck,
    LegacyIdentityDuplicationCheck,
    OrphanRoleRatioCheck,
)
from snowfort_audit.domain.scan_context import ScanContext
from tests.unit.sql_fake import SqlCursor

GTR = "from snowflake.account_usage.grants_to_roles"
GTU = "from snowflake.account_usage.grants_to_users"


def _gtr(grantee, name, granted_on, priv="USAGE", catalog="DB1"):
    return (grantee, name, granted_on, priv, catalog, "ROLE")


class TestAdminGrantCount:
    def _found(self, secadmins: int):
        users = [(f"AA{i}", "ACCOUNTADMIN") for i in range(2)] + [(f"SA{i}", "SECURITYADMIN") for i in range(secadmins)]
        cursor = SqlCursor([(GTR, []), (GTU, users)])
        return AdminGrantCountCheck().check_online(cursor, scan_context=ScanContext())

    def test_security_admins_at_twice_the_threshold_are_accepted(self):
        assert self._found(6) == []

    def test_security_admins_over_twice_the_threshold_are_flagged(self):
        found = self._found(7)
        assert [(v.resource_name, v.message, v.severity) for v in found] == [
            (
                "Account",
                "High number of SECURITYADMINs: 7 detected. "
                "Consider narrower functional roles to limit privilege blast radius.",
                Severity.MEDIUM,
            )
        ]

    @pytest.mark.parametrize("accountadmins,flagged", [(1, "Too few"), (2, None), (3, None), (4, "Too many")])
    def test_accountadmin_count_boundaries(self, accountadmins, flagged):
        users = [(f"AA{i}", "ACCOUNTADMIN") for i in range(accountadmins)]
        cursor = SqlCursor([(GTR, []), (GTU, users)])
        found = AdminGrantCountCheck().check_online(cursor, scan_context=ScanContext())
        if flagged is None:
            assert found == []
        else:
            assert len(found) == 1 and found[0].message.startswith(f"{flagged} ACCOUNTADMINs")


class TestAdminAsDefaultRoleDirect:
    COLS = {"show users": ["name", "login_name", "default_role"]}

    def test_users_whose_default_role_is_admin_are_flagged(self):
        cursor = SqlCursor(
            [("show users", [("ALICE", "a", "accountadmin"), ("BOB", "b", "ANALYST"), ("CAROL", "c", None)])],
            columns=self.COLS,
        )
        found = AdminAsDefaultRoleCheck().check_online(cursor)
        assert [(v.resource_name, v.message) for v in found] == [
            ("ALICE", "User default_role is 'ACCOUNTADMIN'; every session starts with admin privileges.")
        ]

    def test_missing_default_role_column_means_nothing_to_judge(self):
        cursor = SqlCursor([("show users", [("ALICE", "a")])], columns={"show users": ["name", "login_name"]})
        assert AdminAsDefaultRoleCheck().check_online(cursor) == []


class TestLegacyIdentityDuplication:
    GRANTS = [
        (GTR, [_gtr("ADMIN_ROLE", "ACCOUNTADMIN", "ROLE")]),
        (GTU, [("ALICE", "ADMIN_ROLE"), ("ALICE@X.COM", "ADMIN_ROLE")]),
    ]

    def test_users_query_is_used_when_the_prefetch_has_no_users(self):
        cursor = SqlCursor(
            [*self.GRANTS, ("show users", [("ALICE", "ALICE"), ("ALICE@X.COM", "alice@x.com")])],
            columns={"show users": ["name", "login_name"]},
        )
        found = LegacyIdentityDuplicationCheck().check_online(cursor, scan_context=ScanContext())
        assert len(found) == 1
        assert found[0].resource_name == "ALICE"
        assert found[0].message.startswith(
            "Legacy admin account 'ALICE' duplicates modern email-format admin 'ALICE@X.COM'."
        )

    def test_result_without_a_name_column_is_ignored(self):
        cursor = SqlCursor([*self.GRANTS, ("show users", [("x",)])], columns={"show users": ["login_name"]})
        assert LegacyIdentityDuplicationCheck().check_online(cursor, scan_context=ScanContext()) == []


class TestOrphanRoleRatioDirect:
    def test_roles_catalog_comes_from_show_roles_when_not_prefetched(self):
        roles = [("t", f"R{i}") for i in range(5)] + [("t", "ACCOUNTADMIN"), ("t", "PUBLIC")]
        cursor = SqlCursor(
            [(GTR, [_gtr("R0", "T", "TABLE")]), (GTU, [("U", "R1")]), ("show roles", roles)],
            columns={"show roles": ["created_on", "name"]},
        )
        found = OrphanRoleRatioCheck().check_online(cursor, scan_context=ScanContext())
        assert [(v.resource_name, v.message, v.category) for v in found] == [
            (
                "Account",
                "Orphan role ratio is 60% (3/5 custom roles) — exceeds threshold of 20%. "
                "Review and drop unused roles to reduce RBAC sprawl.",
                FindingCategory.INFORMATIONAL,
            )
        ]

    def test_orphan_share_exactly_at_the_threshold_is_accepted(self):
        roles = [("t", f"R{i}") for i in range(5)]
        grants = [_gtr(f"R{i}", "T", "TABLE") for i in range(4)]
        cursor = SqlCursor(
            [(GTR, grants), (GTU, []), ("show roles", roles)], columns={"show roles": ["created_on", "name"]}
        )
        assert OrphanRoleRatioCheck().check_online(cursor, scan_context=ScanContext()) == []

    def test_only_system_roles_means_nothing_to_judge(self):
        cursor = SqlCursor(
            [(GTR, []), (GTU, []), ("show roles", [("t", "PUBLIC"), ("t", "SYSADMIN")])],
            columns={"show roles": ["created_on", "name"]},
        )
        assert OrphanRoleRatioCheck().check_online(cursor, scan_context=ScanContext()) == []


class TestGodRoleDetection:
    def test_manage_grants_is_critical_and_role_to_role_and_admin_grants_are_ignored(self):
        rows = [
            _gtr("MANAGER", "ACCOUNT", "ACCOUNT", "MANAGE GRANTS", ""),
            _gtr("MANAGER", "OTHER", "ROLE"),
            _gtr("SYSADMIN", "X", "TABLE"),
            _gtr("BYSTANDER", "X", "TABLE"),
        ]
        found = GodRoleDetectionCheck().check_online(SqlCursor([(GTR, rows)]), scan_context=ScanContext())
        assert [(v.resource_name, v.severity) for v in found] == [("MANAGER", Severity.CRITICAL)]
        assert found[0].message.startswith("Role 'MANAGER' holds MANAGE GRANTS")

    def test_privilege_and_database_span_must_both_exceed_their_thresholds(self):
        def role(name, privs, dbs):
            return [_gtr(name, f"T{i}", "TABLE", "SELECT", f"DB{i % dbs}") for i in range(privs)]

        rows = role("WIDE_GOD", 51, 4) + role("EXACT_PRIVS", 50, 4) + role("EXACT_SPAN", 51, 3)
        found = GodRoleDetectionCheck().check_online(SqlCursor([(GTR, rows)]), scan_context=ScanContext())
        assert [(v.resource_name, v.message) for v in found] == [
            (
                "WIDE_GOD",
                "Role 'WIDE_GOD' has 51 privilege grants spanning 4 databases "
                "(thresholds: >50 privs, >3 DBs). Decompose into narrower functional roles.",
            )
        ]


class TestIncompleteDepartmentRoles:
    def test_only_functional_roles_without_a_business_parent_are_flagged(self):
        rows = [
            _gtr("SALES_TEAM", "SALES_READ", "ROLE"),
            _gtr("SALES_TEAM", "SALES_MISC", "ROLE"),
            _gtr("PLAIN_ROLE", "OPS_WRITE", "ROLE"),
            _gtr("PLAIN_ROLE", "SALES_TEAM", "ROLE"),
        ]
        found = IncompleteDepartmentRolesCheck().check_online(SqlCursor([(GTR, rows)]), scan_context=ScanContext())
        assert [(v.resource_name, v.category) for v in found] == [("OPS_WRITE", FindingCategory.INFORMATIONAL)]
        assert found[0].message.startswith("Functional role 'OPS_WRITE' has no parent business-layer role.")
