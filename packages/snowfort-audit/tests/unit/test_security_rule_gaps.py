"""SEC_004, SEC_005 and SEC_017 tolerate per-object failures; pin what they report."""

from __future__ import annotations

from snowfort_audit.domain.rule_definitions import Severity
from snowfort_audit.domain.rules.security import (
    CISBenchmarkScannerCheck,
    PublicGrantsCheck,
    UserOwnershipCheck,
)
from tests.unit.sql_fake import RecordingTelemetry, SqlCursor


class TestUserOwnership:
    COLS = {
        "show databases": ["name", "owner"],
        "show warehouses": ["name", "owner"],
        "show integrations": ["name", "owner"],
    }

    def test_objects_owned_by_people_are_flagged_per_type(self):
        cursor = SqlCursor(
            [
                ("show databases", [("SALES", "ALICE"), ("HR", "SYSADMIN"), ("SNOWFLAKE", "ALICE"), ("USER$X", "BOB")]),
                ("show warehouses", [("ETL_WH", "DATA_ROLE"), ("BI_WH", "bob"), ("NO_OWNER", None)]),
                ("show integrations", [("S3_INT", "PLATFORM_ADMIN"), ("SLACK_INT", "CAROL")]),
            ],
            columns=self.COLS,
        )
        found = UserOwnershipCheck().check_online(cursor)
        assert cursor.unmatched == []
        assert [(v.resource_name, v.message) for v in found] == [
            ("Database", "Database 'SALES' is owned by 'ALICE'. Transfer to Role."),
            ("Warehouse", "Warehouse 'BI_WH' is owned by 'bob'. Transfer to Role."),
            ("Integration", "Integration 'SLACK_INT' is owned by 'CAROL'. Transfer to Role."),
        ]

    def test_failed_listing_is_logged_and_the_other_types_are_still_checked(self):
        telemetry = RecordingTelemetry()
        cursor = SqlCursor(
            [("show warehouses", [("BI_WH", "bob")]), ("show integrations", [])],
            columns=self.COLS,
            errors={"show databases": RuntimeError("denied")},
        )
        found = UserOwnershipCheck(telemetry=telemetry).check_online(cursor)
        assert cursor.unmatched == []
        assert [v.message for v in found] == ["Warehouse 'BI_WH' is owned by 'bob'. Transfer to Role."]
        assert telemetry.of("debug") == ["Failed to show DATABASES: denied"]

    def test_listing_without_an_owner_column_is_skipped(self):
        cursor = SqlCursor(
            [("show databases", [("SALES",)]), ("show warehouses", []), ("show integrations", [])],
            columns={"show databases": ["name"], "show warehouses": ["name", "owner"], "show integrations": ["name"]},
        )
        assert UserOwnershipCheck().check_online(cursor) == []
        assert cursor.unmatched == []


class TestPublicGrants:
    def test_warehouse_usage_is_expected_other_grants_use_the_rule_severity(self):
        cursor = SqlCursor(
            [
                (
                    "show grants to role public",
                    [
                        ("t", "USAGE", "WAREHOUSE", "COMPUTE_WH"),
                        ("t", "OPERATE", "WAREHOUSE", "COMPUTE_WH"),
                        ("t", "SELECT", "TABLE", "SALES.PUBLIC.ORDERS"),
                        ("t", "USAGE", "DATABASE", "SNOWFLAKE_SAMPLE_DATA"),
                    ],
                )
            ]
        )
        found = PublicGrantsCheck().check_online(cursor)
        assert [(v.resource_name, v.severity, v.message) for v in found] == [
            (
                "ROLE PUBLIC (WAREHOUSE)",
                Severity.LOW,
                "Warehouse USAGE on 'COMPUTE_WH' granted to PUBLIC. This is common but consider restricting to specific roles.",
            ),
            (
                "ROLE PUBLIC (WAREHOUSE)",
                Severity.MEDIUM,
                "Privilege 'OPERATE' on WAREHOUSE 'COMPUTE_WH' granted to PUBLIC.",
            ),
            (
                "ROLE PUBLIC (TABLE)",
                Severity.HIGH,
                "Privilege 'SELECT' on TABLE 'SALES.PUBLIC.ORDERS' granted to PUBLIC.",
            ),
        ]


class TestCisTrustCenter:
    LOCAL = "snowflake.local.trust_center.scanner_packages"
    CENTER = "snowflake.trust_center.scanner_packages"

    def test_enabled_cis_package_is_clean(self):
        cursor = SqlCursor([(self.LOCAL, [("CIS_BENCHMARKS", "Snowflake CIS Benchmarks", "ENABLED")])])
        assert CISBenchmarkScannerCheck().check_online(cursor) == []

    def test_second_view_is_tried_when_the_first_is_missing(self):
        telemetry = RecordingTelemetry()
        cursor = SqlCursor(
            [(self.CENTER, [("cis_benchmarks", "x")])],
            errors={self.LOCAL: RuntimeError("002003: does not exist")},
        )
        assert CISBenchmarkScannerCheck(telemetry=telemetry).check_online(cursor) == []
        assert telemetry.of("debug") == [
            "SEC_017: SNOWFLAKE.LOCAL.TRUST_CENTER.SCANNER_PACKAGES not available: 002003: does not exist"
        ]

    def test_present_views_without_a_cis_package_is_a_finding(self):
        cursor = SqlCursor([(self.LOCAL, [("OTHER_PACKAGE", "Something else")])])
        found = CISBenchmarkScannerCheck().check_online(cursor)
        assert [(v.resource_name, v.severity) for v in found] == [("Account", Severity.MEDIUM)]
        assert found[0].message.startswith("CIS Snowflake Benchmark scanner package not found")

    def test_no_readable_view_is_a_finding_not_a_false_all_clear(self):
        cursor = SqlCursor(errors={self.LOCAL: RuntimeError("denied"), self.CENTER: RuntimeError("denied")})
        found = CISBenchmarkScannerCheck().check_online(cursor)
        assert [v.resource_name for v in found] == ["Account"]
