"""The TUI module must be importable on its own, before the CLI package is loaded."""

import subprocess
import sys


def test_tui_imports_in_a_fresh_interpreter():
    proc = subprocess.run(
        [sys.executable, "-I", "-c", "import snowfort_audit.interface.tui as t; print(t.AuditTUI.__name__)"],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.strip() == "AuditTUI"
