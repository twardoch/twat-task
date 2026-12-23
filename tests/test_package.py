# this_file: tests/test_package.py
"""Test suite for twat_task."""

import pytest

import twat_task  # PLC0415: Moved to top level


def test_version() -> None:  # Added return type hint for MyPy
    """Verify package exposes version."""
    assert twat_task.__version__


def test_public_exports_import() -> None:
    """Every public export listed in __all__ is importable from twat_task."""
    for name in twat_task.__all__:
        assert getattr(twat_task, name) is not None


def test_main_when_called_by_the_twat_host_then_runs_the_cli(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """``twat task info`` reaches the same Fire dispatcher as the console script."""
    monkeypatch.setattr("sys.argv", ["twat task", "info"])

    twat_task.main()

    assert "description" in capsys.readouterr().out
