# this_file: tests/test_cli.py
"""CLI tests for twat-task."""

from __future__ import annotations

import sys
from collections.abc import Iterator
from contextlib import redirect_stderr, redirect_stdout
from importlib import import_module
from io import StringIO
from unittest.mock import patch

import pytest


@pytest.fixture(autouse=True)
def core_only() -> Iterator[None]:
    """Import the package afresh with Prefect unavailable."""
    with patch.dict(sys.modules, {"prefect": None}):
        for name in list(sys.modules):
            if name == "twat_task" or name.startswith("twat_task."):
                del sys.modules[name]
        yield


def _run(*args: str) -> str:
    output = StringIO()
    with patch.object(sys, "argv", ["twat-task", *args]), redirect_stdout(output), redirect_stderr(output):
        try:
            import_module("twat_task.__main__").main()
        except SystemExit as exc:
            assert exc.code in (None, 0)
    return output.getvalue()


def test_workflow_requires_prefect_extra() -> None:
    package = import_module("twat_task")
    assert "twat_task.task" not in sys.modules
    with pytest.raises(ImportError, match=r"twat-task\[prefect\]"):
        _ = package.extract_audio_task


def test_help_exits_zero() -> None:
    """twat-task --help exits 0 and prints output (Fire writes help to stderr)."""
    r = _run("--help")
    assert r.strip()


def test_version_exits_zero() -> None:
    """twat-task version prints a semver string."""
    r = _run("version")
    assert r.strip()


def test_version_looks_like_semver() -> None:
    """Version string contains at least one dot."""
    r = _run("version")
    assert "." in r


def test_info_exits_zero() -> None:
    """twat-task info exits 0."""
    r = _run("info")
    assert "twat-task" in r


def test_info_help() -> None:
    """twat-task info --help exits 0."""
    assert _run("info", "--help")


def test_version_help() -> None:
    """twat-task version --help exits 0."""
    assert _run("version", "--help")
