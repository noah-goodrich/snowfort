"""Shared harness for driving the real CLI against a real container with a fake Snowflake cursor."""

from __future__ import annotations

import json
from types import SimpleNamespace

from click.testing import CliRunner

from snowfort_audit.di.container import AuditContainer
from snowfort_audit.infrastructure.wiring import register_all
from snowfort_audit.interface.cli import main
from tests.unit.sql_fake import RecordingTelemetry, SqlCursor


class Gateway:
    """Gateway whose statements all go through one SqlCursor."""

    def __init__(self, cursor: SqlCursor):
        self.cursor = cursor
        self.connected = 0

    def connect(self):
        self.connected += 1

    def get_cursor(self):
        return self.cursor

    def execute(self, sql, params=None):
        return self.cursor.execute(sql, params)


class Resolver:
    def __init__(self):
        self.calls: list[dict] = []

    def resolve(self, **kwargs):
        self.calls.append(kwargs)
        return SimpleNamespace(
            account=kwargs.get("account") or "ACME",
            user=kwargs.get("user") or "me",
            authenticator=kwargs.get("authenticator"),
            role=kwargs.get("role"),
        )


class CliEnv:
    def __init__(self, root, monkeypatch, responses=(), *, columns=None, telemetry=None):
        monkeypatch.chdir(root)
        self.root = root
        self.container = AuditContainer()
        register_all(self.container)
        self.resolver = Resolver()
        self.telemetry = telemetry or RecordingTelemetry()
        self.cursor = SqlCursor(
            [("select current_account()", [("ACME_PROD",)]), ("select current_user()", [("ME",)]), *responses],
            columns=columns,
        )
        self.gateway = Gateway(self.cursor)
        self.options_seen: list = []
        self.container.register_singleton("TelemetryPort", self.telemetry)
        self.container.register_singleton("ConnectionResolver", self.resolver)
        self.container.register_singleton("SnowflakeGatewayFactory", self._factory)

    def _factory(self, options):
        self.options_seen.append(options)
        return self.gateway

    def invoke(self, *argv, input=None, env=None):
        return CliRunner(env={"COLUMNS": "250", **(env or {})}).invoke(
            main, ["audit", *argv], obj=self.container, input=input
        )

    def cache(self):
        return json.loads((self.root / ".snowfort" / "audit_results.json").read_text(encoding="utf-8"))
