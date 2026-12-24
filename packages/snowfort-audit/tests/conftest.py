"""Fixtures shared by the whole test suite."""

from __future__ import annotations

import shutil
import tempfile
from pathlib import Path

import pytest

# Read before any test redirects HOME, which may point into /tmp.
_REAL_HOME = Path.home()


@pytest.fixture()
def safe_tmp():
    """Temp directory outside /tmp, where the private-key location check refuses to write."""
    base = _REAL_HOME / ".snowfort_test_tmp"
    base.mkdir(parents=True, exist_ok=True)
    d = Path(tempfile.mkdtemp(dir=base))
    yield d
    shutil.rmtree(d, ignore_errors=True)
