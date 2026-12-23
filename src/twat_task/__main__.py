# this_file: src/twat_task/__main__.py
"""CLI entry points for twat-task."""

from __future__ import annotations

from twat.common.cli import run_cli

from twat_task.__version__ import __version__


def _version() -> str:
    """Print the installed twat-task version."""
    return __version__


def _info() -> dict[str, str]:
    """Show package info for twat-task."""
    return {
        "package": "twat-task",
        "version": __version__,
        "description": "Prefect flow for video processing; its two tasks are placeholders.",
        "note": (
            "This package provides Prefect tasks/flows for video transcription. "
            "Use the Python API directly: from twat_task import process_video_flow, VideoTranscript"
        ),
    }


COMMANDS = {"version": _version, "info": _info}


def cmd_version() -> None:
    """Entry point: twat-task-version."""
    run_cli(_version, name="twat-task-version")


def cmd_info() -> None:
    """Entry point: twat-task-info."""
    run_cli(_info, name="twat-task-info")


def main() -> None:
    """Dispatch a twat-task command."""
    run_cli(COMMANDS, name="twat-task")


if __name__ == "__main__":
    main()
