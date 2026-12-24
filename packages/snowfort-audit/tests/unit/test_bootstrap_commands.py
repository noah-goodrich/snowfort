"""Behaviour of the bootstrap, demo-setup, demo-teardown and deploy-dashboard commands.

The real container and use cases run; only the Snowflake cursor and the interactive
telemetry prompts are faked.
"""

from __future__ import annotations

import os
import stat

import pytest

from snowfort_audit.infrastructure.database_errors import SnowflakeConnectorError
from tests.unit.cli_env import CliEnv
from tests.unit.sql_fake import RecordingTelemetry


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    return CliEnv(tmp_path, monkeypatch, [("", [])], telemetry=RecordingTelemetry(confirm=True))


class TestRoleBootstrap:
    def test_confirmed_bootstrap_runs_the_plan_for_the_connected_user(self, env):
        env.telemetry.answers["Enter Warehouse name for auditing tasks"] = "AUDIT_WH"
        result = env.invoke("bootstrap", "--role", "SECURITYADMIN")
        assert result.exit_code == 0, result.output
        assert env.resolver.calls[0]["role"] == "SECURITYADMIN"
        steps = env.telemetry.of("step")
        assert steps[1:6] == [
            "Execution Plan:",
            "1. CREATE ROLE IF NOT EXISTS AUDITOR",
            "2. GRANT ROLE AUDITOR TO USER ME",
            "3. GRANT IMPORTED PRIVILEGES ON DATABASE SNOWFLAKE TO ROLE AUDITOR",
            "4. GRANT USAGE ON WAREHOUSE AUDIT_WH TO ROLE AUDITOR",
        ]
        assert steps[-1] == "Bootstrap completed successfully!"
        assert 'GRANT ROLE "AUDITOR" TO USER "ME"' in env.cursor.statements
        assert 'GRANT USAGE ON WAREHOUSE "AUDIT_WH" TO ROLE "AUDITOR"' in env.cursor.statements

    def test_declining_the_plan_changes_nothing(self, env):
        env.telemetry.confirm_answer = False
        result = env.invoke("bootstrap")
        assert result.exit_code == 0
        assert env.telemetry.of("step")[-1] == "Aborted."
        assert env.cursor.statements == ["SELECT CURRENT_USER()"]

    def test_connection_failure_aborts_with_the_error_and_a_saml_hint(self, env):
        def failing(_options):
            raise SnowflakeConnectorError("SAML assertion rejected (390190)")

        env.container.register_singleton("SnowflakeGatewayFactory", failing)
        result = env.invoke("bootstrap")
        assert result.exit_code == 1
        errors = env.telemetry.of("error")
        assert errors[0].startswith("Error during bootstrap: ")
        assert errors[1].startswith("Hint: Your account may use SAML/SSO")

    def test_failure_while_provisioning_is_reported_without_a_hint(self, env):
        env.cursor._errors["create role"] = RuntimeError("insufficient privileges")
        result = env.invoke("bootstrap")
        assert result.exit_code == 1
        assert env.telemetry.of("error") == ["Error during bootstrap: insufficient privileges"]


class TestKeypairBootstrap:
    def test_dry_run_prints_alter_user_sql_and_writes_nothing(self, env, tmp_path):
        key = tmp_path / "home" / ".snowflake" / "k.p8"
        result = env.invoke(
            "bootstrap", "--keypair", "--dry-run", "--key-path", str(key), "--snowflake-user", "SVC_AUDIT"
        )
        assert result.exit_code == 0, result.output
        assert "ALTER USER SVC_AUDIT SET RSA_PUBLIC_KEY=" in result.output
        assert not key.exists()
        steps = env.telemetry.of("step")
        assert steps[0] == "[dry-run] Generating keypair in memory — no files will be written."
        assert steps[-1] == "[dry-run] No files written. Remove --dry-run to write the private key."

    def test_real_run_writes_an_owner_only_key_and_prints_environment_exports(self, env, tmp_path):
        key = tmp_path / "home" / ".snowflake" / "k.p8"
        result = env.invoke("bootstrap", "--keypair", "--key-path", str(key), "--snowflake-user", "SVC_AUDIT")
        assert result.exit_code == 0, result.output
        assert key.read_text(encoding="utf-8").startswith("-----BEGIN")
        assert stat.S_IMODE(os.stat(key).st_mode) == 0o600
        assert f"export SNOWFLAKE_PRIVATE_KEY_PATH={key}" in result.output
        assert "export SNOWFLAKE_AUTHENTICATOR=snowflake_jwt" in result.output
        assert "ALTER USER SVC_AUDIT SET RSA_PUBLIC_KEY=" in result.output

    def test_username_falls_back_to_the_environment_then_a_prompt(self, env, tmp_path):
        key = str(tmp_path / "home" / "k1.p8")
        result = env.invoke(
            "bootstrap", "--keypair", "--dry-run", "--key-path", key, env={"SNOWFLAKE_USER": "FROM_ENV"}
        )
        assert "ALTER USER FROM_ENV SET" in result.output
        result = env.invoke(
            "bootstrap",
            "--keypair",
            "--dry-run",
            "--key-path",
            key,
            env={"SNOWFLAKE_USER": "", "SNOWFLAKE_USERNAME": ""},
            input="TYPED_USER\n",
        )
        assert "ALTER USER TYPED_USER SET" in result.output

    def test_unsafe_key_location_is_refused(self, env):
        result = env.invoke(
            "bootstrap", "--keypair", "--key-path", "/tmp/snowfort_test_key.p8", "--snowflake-user", "U"
        )
        assert result.exit_code == 1
        assert env.telemetry.of("error")[0].startswith("Keypair bootstrap failed: ")
        assert not os.path.exists("/tmp/snowfort_test_key.p8")


class TestDemoCommands:
    def test_demo_setup_runs_every_statement_in_the_script(self, env):
        result = env.invoke("demo-setup")
        assert result.exit_code == 0, result.output
        assert env.gateway.connected == 1
        assert env.resolver.calls[0]["role"] == "ACCOUNTADMIN"
        steps = env.telemetry.of("step")
        executed = [s for s in steps if s.startswith("Executed: ")]
        assert len(executed) == len([s for s in env.cursor.statements if s != "SELECT CURRENT_USER()"])
        assert len(executed) > 5
        assert steps[0] == "Demo setup: creating WAF violations in account..."
        assert steps[-1] == "Done. Run: snowfort audit scan"

    def test_demo_setup_failure_is_reported_with_the_hint(self, env):
        env.cursor._errors["create"] = SnowflakeConnectorError("SAML 390190")
        result = env.invoke("demo-setup")
        assert result.exit_code == 1
        errors = env.telemetry.of("error")
        assert errors[0].startswith("Demo setup failed: ")
        assert errors[1].startswith("Hint: Your account may use SAML/SSO")

    def test_demo_teardown_runs_the_teardown_script(self, env):
        result = env.invoke("demo-teardown")
        assert result.exit_code == 0, result.output
        steps = env.telemetry.of("step")
        assert steps[0] == "Demo teardown: removing WAF test objects..."
        assert steps[-1] == "Done. Test objects removed."
        assert any(s.upper().startswith("DROP") for s in env.cursor.statements)

    def test_demo_teardown_failure_aborts(self, env):
        env.cursor._errors["drop"] = RuntimeError("object in use")
        result = env.invoke("demo-teardown")
        assert result.exit_code == 1
        assert env.telemetry.of("error") == ["Demo teardown failed: object in use"]


class TestDeployDashboard:
    def test_deploys_schema_stage_files_and_streamlit_app(self, env):
        env.cursor._responses.insert(0, ("show streamlits", [("SNOWFORT_AUDIT_DASHBOARD",)]))
        result = env.invoke("deploy-dashboard", "--role", "SYSADMIN")
        assert result.exit_code == 0, result.output
        stmts = env.cursor.statements
        assert stmts[:3] == [
            "CREATE DATABASE IF NOT EXISTS SNOWFORT",
            "CREATE SCHEMA IF NOT EXISTS SNOWFORT.AUDIT",
            "CREATE STAGE IF NOT EXISTS SNOWFORT.AUDIT.STREAMLIT_STAGE",
        ]
        assert any(s.startswith("PUT 'file://") and "snowfort_app.py" in s for s in stmts)
        assert any("CREATE OR REPLACE STREAMLIT SNOWFORT.AUDIT.SNOWFORT_AUDIT_DASHBOARD" in s for s in stmts)
        assert env.telemetry.of("step")[-2:] == [
            "Dashboard deployed successfully!",
            "Open in Snowsight: Streamlit > SNOWFORT.AUDIT.SNOWFORT_AUDIT_DASHBOARD",
        ]

    def test_missing_app_object_gets_the_softer_message(self, env):
        env.cursor._responses.insert(0, ("show streamlits", []))
        result = env.invoke("deploy-dashboard")
        assert result.exit_code == 0, result.output
        assert env.telemetry.of("step")[-1] == "Dashboard created. Open it from Snowsight > Streamlit."

    def test_failure_is_reported_with_the_hint(self, env):
        env.cursor._errors["create database"] = SnowflakeConnectorError("SAML 390190")
        result = env.invoke("deploy-dashboard")
        assert result.exit_code == 1
        errors = env.telemetry.of("error")
        assert errors[0].startswith("Deploy failed: ")
        assert errors[1].startswith("Hint: ")
