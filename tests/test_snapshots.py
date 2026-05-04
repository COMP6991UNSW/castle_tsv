"""Snapshot / golden-file tests.

Each .py file in tests/fixtures/ is a self-contained script that uses the
castle_tsv API and calls flush(). Its expected output lives in a .tsv file
with the same stem.

Running with --update-snapshots regenerates the .tsv files.
"""

from __future__ import annotations

import pytest
from pathlib import Path
from conftest import FIXTURES_DIR, run_fixture


def _fixture_cases() -> list[Path]:
    return sorted(FIXTURES_DIR.glob("*.py"))


@pytest.fixture(params=_fixture_cases(), ids=lambda p: p.stem)
def fixture_path(request):
    return request.param


def test_snapshot(fixture_path: Path, request):
    golden = fixture_path.with_suffix(".tsv")
    actual = run_fixture(fixture_path)

    if request.config.getoption("--update-snapshots", default=False):
        golden.write_text(actual)
        pytest.skip("snapshot updated")

    if not golden.exists():
        golden.write_text(actual)
        pytest.fail(
            f"Golden file {golden.name} did not exist — created it. "
            f"Verify its contents and re-run."
        )

    expected = golden.read_text()
    if actual != expected:
        # Show a useful diff
        actual_lines = actual.splitlines(keepends=True)
        expected_lines = expected.splitlines(keepends=True)
        import difflib
        diff = "".join(difflib.unified_diff(
            expected_lines, actual_lines,
            fromfile=f"expected ({golden.name})",
            tofile="actual",
            lineterm="",
        ))
        pytest.fail(f"Snapshot mismatch for {fixture_path.stem}:\n{diff}")


def pytest_addoption(parser):
    parser.addoption(
        "--update-snapshots",
        action="store_true",
        default=False,
        help="Regenerate all golden .tsv files",
    )
