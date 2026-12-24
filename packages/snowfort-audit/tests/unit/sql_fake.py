"""A fake Snowflake cursor that answers by the SQL it receives.

Only the cursor boundary is faked.  Each response is keyed by a fragment that must
appear in the statement; a statement matching no fragment raises AssertionError and is
recorded in ``unmatched``.  Rules that tolerate per-object failures can swallow that
error, so tests whose rule does so assert ``cursor.unmatched == []`` as well.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import Any


class SnowflakeError(Exception):
    """Stand-in for a Snowflake connector error: carries the numeric ``errno``."""

    def __init__(self, msg: str, errno: int = 1):
        super().__init__(msg)
        self.errno = errno


class SqlCursor:
    def __init__(
        self,
        responses: Sequence[tuple[str, Iterable[Sequence[Any]]]] = (),
        *,
        columns: dict[str, Sequence[str]] | None = None,
        errors: dict[str, Exception] | None = None,
    ):
        self._responses = [(frag.lower(), [tuple(r) for r in rows]) for frag, rows in responses]
        self._columns = {k.lower(): list(v) for k, v in (columns or {}).items()}
        self._errors = {k.lower(): v for k, v in (errors or {}).items()}
        self.statements: list[str] = []
        self.unmatched: list[str] = []
        self._rows: list[tuple] = []
        self.description: list[tuple[str]] | None = None

    def execute(self, command: str, params: Any | None = None) -> Any:
        sql = command
        text = " ".join(str(sql).split())
        self.statements.append(text)
        low = text.lower()
        for frag, err in self._errors.items():
            if frag in low:
                raise err
        for frag, rows in self._responses:
            if frag in low:
                self._rows = list(rows)
                cols = next((c for f, c in self._columns.items() if f in low), None)
                self.description = [(c,) for c in cols] if cols else None
                return self
        self.unmatched.append(text)
        raise AssertionError(f"unexpected SQL: {text}")

    def fetchall(self) -> list[tuple]:
        return list(self._rows)

    def fetchone(self) -> tuple | None:
        return self._rows[0] if self._rows else None

    def close(self) -> bool | None:
        return None

    def ran(self, fragment: str) -> bool:
        return any(fragment.lower() in s.lower() for s in self.statements)


class RecordingTelemetry:
    """TelemetryPort that keeps every message so tests can assert what the user was told."""

    def __init__(self, *, confirm: bool = False, answers: dict[str, str] | None = None):
        self.messages: list[tuple[str, str]] = []
        self.confirm_answer = confirm
        self.answers = answers or {}

    def _add(self, level: str, message: str) -> None:
        self.messages.append((level, message))

    def of(self, level: str) -> list[str]:
        return [m for lv, m in self.messages if lv == level]

    def set_log_level(self, level: str) -> None:
        self._add("log_level", level)

    def step(self, message: str) -> None:
        self._add("step", message)

    def info(self, message: str) -> None:
        self._add("info", message)

    def warning(self, message: str) -> None:
        self._add("warning", message)

    def error(self, message: str) -> None:
        self._add("error", message)

    def debug(self, message: str) -> None:
        self._add("debug", message)

    def ask(self, prompt: str, default: str | None = None) -> str:
        self._add("ask", prompt)
        return self.answers.get(prompt, default or "")

    def confirm(self, message: str) -> bool:
        self._add("confirm", message)
        return self.confirm_answer

    def handshake(self) -> None:
        self._add("handshake", "")
