"""Shared test infrastructure for snapshot-based testing."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

FIXTURES_DIR = Path(__file__).parent / "fixtures"
CASTLE_TSV_ROOT = Path(__file__).parent.parent


def run_fixture(fixture_py: Path) -> str:
    """Run a fixture script and return its stdout."""
    result = subprocess.run(
        [sys.executable, str(fixture_py)],
        capture_output=True,
        text=True,
        env={"PYTHONPATH": str(CASTLE_TSV_ROOT), "PATH": ""},
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"{fixture_py.name} failed (exit {result.returncode}):\n{result.stderr}"
        )
    return result.stdout
