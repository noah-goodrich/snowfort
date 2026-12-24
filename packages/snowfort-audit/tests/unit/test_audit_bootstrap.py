import pytest

from snowfort_audit.domain.models import BootstrapRequestDTO
from snowfort_audit.infrastructure.repositories.governance import SnowflakeGovernanceRepository
from snowfort_audit.use_cases.bootstrap import BootstrapUseCase
from tests.unit.cli_env import Gateway
from tests.unit.sql_fake import RecordingTelemetry, SqlCursor


@pytest.fixture(name="cursor")
def fixture_cursor() -> SqlCursor:
    return SqlCursor([("", [])])


@pytest.fixture(name="telemetry")
def fixture_telemetry() -> RecordingTelemetry:
    return RecordingTelemetry()


@pytest.fixture(name="use_case")
def fixture_use_case(cursor, telemetry):
    return BootstrapUseCase(SnowflakeGovernanceRepository(Gateway(cursor)), telemetry)


def test_bootstrap_provisions_the_auditor_role_with_exact_statements(use_case, cursor, telemetry):
    request = BootstrapRequestDTO(
        admin_role="SYSADMIN", auditor_role="AUDITOR", target_warehouse="COMPUTE_WH", target_user="TEST_USER"
    )

    use_case.execute(request)

    assert cursor.statements == [
        'CREATE ROLE IF NOT EXISTS "AUDITOR"',
        'GRANT ROLE "AUDITOR" TO USER "TEST_USER"',
        'GRANT IMPORTED PRIVILEGES ON DATABASE "SNOWFLAKE" TO ROLE "AUDITOR"',
        'GRANT USAGE ON WAREHOUSE "COMPUTE_WH" TO ROLE "AUDITOR"',
        "CREATE DATABASE IF NOT EXISTS SNOWFORT",
        "CREATE SCHEMA IF NOT EXISTS SNOWFORT.AUDIT",
        'GRANT USAGE ON DATABASE SNOWFORT TO ROLE "AUDITOR"',
        'GRANT USAGE ON SCHEMA SNOWFORT.AUDIT TO ROLE "AUDITOR"',
        'GRANT SELECT, INSERT ON ALL TABLES IN SCHEMA SNOWFORT.AUDIT TO ROLE "AUDITOR"',
        'GRANT SELECT, INSERT ON FUTURE TABLES IN SCHEMA SNOWFORT.AUDIT TO ROLE "AUDITOR"',
    ]
    assert telemetry.of("step") == ["Provisioning Prime Directive: Establishing AUDITOR role for AUDITOR..."]


def test_bootstrap_stops_at_the_first_failing_statement(cursor):
    cursor._errors["grant imported privileges"] = RuntimeError("insufficient privileges")
    use_case = BootstrapUseCase(SnowflakeGovernanceRepository(Gateway(cursor)), RecordingTelemetry())
    request = BootstrapRequestDTO(admin_role="SYSADMIN", auditor_role="AUDITOR", target_warehouse="WH", target_user="U")

    with pytest.raises(RuntimeError, match="insufficient privileges"):
        use_case.execute(request)

    assert cursor.statements == [
        'CREATE ROLE IF NOT EXISTS "AUDITOR"',
        'GRANT ROLE "AUDITOR" TO USER "U"',
        'GRANT IMPORTED PRIVILEGES ON DATABASE "SNOWFLAKE" TO ROLE "AUDITOR"',
    ]
