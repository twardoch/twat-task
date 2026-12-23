# this_file: src/twat_task/__init__.py
"""twat-task: Video processing task utilities using Prefect for workflow management.

PLACEHOLDER: the audio extraction and transcription tasks do not process
anything. They write a fake audio file and return random words.

This package provides the tasks and flows around those two steps. It uses Prefect for workflow
management and Pydantic for data validation.

Example:
    >>> from twat_task import VideoTranscript
    >>> from pathlib import Path
    >>>
    >>> # Process a video file
    >>> vt = VideoTranscript(video_path=Path("video.mp4"))
    >>> print(vt.audio_path)  # Writes a fake audio file
    >>> print(vt.text_transcript)  # Random words, not a transcript
"""

from __future__ import annotations
from typing import TYPE_CHECKING

from .__version__ import __version__

if TYPE_CHECKING:
    from .task import VideoTranscript, extract_audio_task, generate_transcript_task, process_video_flow


def __getattr__(name: str) -> object:
    """Load Prefect only when a workflow export is requested."""
    if name not in __all__:
        raise AttributeError(name)
    from . import task  # noqa: PLC0415

    return getattr(task, name)


def main() -> None:
    """Entry point for ``twat task``: run the same CLI as ``twat-task``."""
    from twat_task.__main__ import main as cli_main  # noqa: PLC0415 - avoid the runpy double import

    cli_main()


__all__ = [
    "VideoTranscript",
    "__version__",
    "extract_audio_task",
    "generate_transcript_task",
    "main",
    "process_video_flow",
]
