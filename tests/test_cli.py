# this_file: tests/test_cli.py
"""CLI tests for twat-task."""

from __future__ import annotations

import runpy
import sys
from collections.abc import Iterator
from contextlib import nullcontext
from importlib import import_module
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


def test_workflow_requires_prefect_extra() -> None:
    package = import_module("twat_task")
    assert "twat_task.task" not in sys.modules
    with pytest.raises(ImportError, match=r"twat-task\[prefect\]"):
        _ = package.extract_audio_task


@pytest.mark.parametrize("args", [[], ["info"], ["version"]])
def test_module_help(args: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    with patch.object(sys, "argv", ["twat_task", *args, "--help"]):
        runpy.run_module("twat_task", run_name="__main__")
    assert "SYNOPSIS" in capsys.readouterr().out


@pytest.mark.parametrize("verb", ["version", "info"])
def test_scripts(verb: str, capsys: pytest.CaptureFixture[str]) -> None:
    cli = import_module("twat_task.__main__")
    with patch.object(sys, "argv", ["twat-task", verb, "--verbose=false"]):
        cli.main()
    result = capsys.readouterr().out.strip()
    if verb == "version":
        assert result == cli.__version__ and "." in result
    else:
        assert "twat-task" in result
    with patch.object(sys, "argv", [f"twat-task-{verb}", "--verbose=false"]):
        getattr(cli, f"cmd_{verb}")()
    assert capsys.readouterr().out.strip() == result


@pytest.mark.parametrize("options", [["--flag=false"], ["--unknown"], ["-f"], ["--flag=false", "--help"]])
def test_plugin_validates_before_dispatch(options: list[str]) -> None:
    # Neither public verb takes arguments. Exercise conversion through the plugin dispatcher.
    calls: list[tuple[str, bool]] = []

    def probe(path: str, *, flag: bool = True) -> None:
        calls.append((path, flag))

    cli = import_module("twat_task.__main__")
    argv = ["twat.task", "probe", "2024_01", *options]
    outcome = pytest.raises(SystemExit, match=r"^2$") if options[0] in ("--unknown", "-f") else nullcontext()
    with patch.dict(cli.COMMANDS, probe=probe), patch.object(sys, "argv", argv), outcome:
        import_module("twat_task").main()
    assert calls == ([("2024_01", False)] if options == ["--flag=false"] else [])
