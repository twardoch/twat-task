# this_file: src/twat_task/task.py
"""
Video-processing workflow using Prefect.

PLACEHOLDER: the two tasks below do not process video or audio. One writes a
JSON file where the audio should be, the other returns random words.

What is Prefect?
----------------
`Prefect <https://www.prefect.io>`_ is a Python workflow orchestration library.
You decorate normal functions with ``@task`` and ``@flow``; Prefect then
handles retries, logging, caching of intermediate results, and a web UI for
monitoring runs.  A *task* is a single unit of work; a *flow* is a directed
graph of tasks.

What this module does
----------------------
Defines a two-step video-processing pipeline:

1. :func:`extract_audio_task` — strip the audio track from a video file.
2. :func:`generate_transcript_task` — convert that audio to a text transcript
   (speech-to-text).

Both tasks carry ``retries=2`` so transient failures (API timeouts, I/O
hiccups) are handled automatically.

:func:`process_video_flow` wires the two tasks together as a Prefect flow.
It skips audio extraction if the ``.mp3`` file already exists (idempotent).

:class:`VideoTranscript` is a Pydantic model with ``@cached_property``
computed fields — accessing ``.audio_path`` or ``.text_transcript`` triggers
the flow lazily and caches the result.

Note: the current implementation uses **mock logic** (simulated delays +
random text) so the module can run without actual video/audio dependencies.
Replace the body of each task to plug in real tools such as ``ffmpeg`` or
OpenAI Whisper.
"""

from __future__ import annotations

import json  # PLC0415: Moved to top level
import os
import time  # PLC0415: Moved to top level
from functools import cached_property
from pathlib import Path
from random import choice, randint  # PLC0415: Moved to top level, S311: random is fine for mock data

from pydantic import BaseModel, computed_field, field_validator


try:
    from prefect import flow, task
except ModuleNotFoundError as exc:
    if exc.name != "prefect":
        raise
    msg = "Install twat-task[prefect] to use video workflows."
    raise ImportError(msg) from exc


def _check_audio_path(video_path: Path, audio_path: Path) -> None:
    if video_path == audio_path or (audio_path.exists() and audio_path.samefile(video_path)):
        msg = "Video and audio paths refer to the same file"
        raise ValueError(msg)


@task(retries=2)
def extract_audio_task(video_path: Path, audio_path: Path, *, overwrite: bool = False) -> None:
    """
    Extract audio from a video file.

    PLACEHOLDER: writes JSON text to the audio path; the video is not read.

    This task simulates audio extraction. In a real implementation,
    this would use a library like moviepy or ffmpeg.

    Args:
        video_path: Path to the input video file.
        audio_path: Path where the extracted audio should be saved.
        overwrite: Allow replacing an existing output, never the input.

    Note:
        This is currently a mock implementation for demonstration purposes.
        It simulates a delay and creates a text file with mock metadata
        instead of an actual audio file.
    """

    _check_audio_path(video_path, audio_path)
    if audio_path.exists() and not overwrite:
        raise FileExistsError(audio_path)

    time.sleep(2)  # Simulate API call

    metadata = {
        "duration": randint(60, 3600),  # nosec B311: random is fine for mock data
        "codec": "aac",
        "bitrate": f"{randint(128, 320)}kbps",  # nosec B311: random is fine for mock data
        "channels": 2,
        "sample_rate": 44100,
    }

    duration_val = metadata["duration"]
    if not isinstance(duration_val, int):  # mypy check
        msg = "Duration should be an int"
        raise TypeError(msg)
    duration_val // 10  # Original logic, now with type safety for mypy
    for _i in range(10):
        time.sleep(0.5)  # Simulate processing time

    # Save simulated audio and metadata
    # Open without truncating so a late alias can be checked on the actual descriptor.
    with audio_path.open("a" if overwrite else "x") as output:
        if overwrite:
            if os.path.samefile(video_path, output.fileno()):
                msg = "Video and audio paths refer to the same file"
                raise ValueError(msg)
            output.truncate(0)
        json.dump(metadata, output)


@task(retries=2)
def generate_transcript_task(audio_path: Path) -> str:
    """
    Generate transcript from an audio file.

    PLACEHOLDER: returns random words; no speech recognition takes place.

    This task simulates speech recognition and transcription. In a real
    implementation, this would use a service like OpenAI Whisper,
    Google Speech-to-Text, or another speech recognition library.

    Args:
        audio_path: Path to the input audio file.

    Returns:
        The generated transcript text.

    Note:
        This is currently a mock implementation for demonstration purposes.
        It simulates reading metadata from the audio file (which itself is
        a mock) and generating random text.
    """
    # Imports moved to top level

    # Simulate loading audio metadata
    loaded_metadata = json.loads(audio_path.read_text())  # Renamed to avoid conflict with outer scope 'metadata'

    time.sleep(1.5)

    # Simulate processing chunks with progress
    duration = loaded_metadata.get("duration")
    if not isinstance(duration, int):  # mypy check
        # Fallback or error for missing/invalid duration
        duration = 60  # Default to 60 seconds if not found or invalid
        # Or raise TypeError(f"Duration {duration} should be an int or is missing")

    chunk_size = 30  # Process in 30-second chunks
    chunks = duration // chunk_size

    words = [
        "hello",
        "world",
        "this",
        "is",
        "a",
        "test",
        "video",
        "with",
        "some",
        "random",
        "words",
        "being",
        "processed",
    ]

    transcript_parts = []
    for _i in range(chunks):
        time.sleep(0.3)  # Simulate API call and processing
        # Generate some random text
        # nosec B311: random is fine for mock data
        chunk_text = " ".join(choice(words) for _ in range(randint(5, 15)))
        transcript_parts.append(chunk_text)

    return " ".join(transcript_parts)


@flow
def process_video_flow(video_path: Path) -> tuple[Path, str]:
    """
    Process a video file to extract audio and generate its transcript.

    PLACEHOLDER: both steps are fakes, so the result says nothing about the video.

    This Prefect flow coordinates the video processing tasks:
    1. Extract audio from the video (if an audio file doesn't already exist).
    2. Generate a transcript from the extracted audio.

    Args:
        video_path: Path to the input video file.

    Returns:
        A tuple containing:
            - `audio_path` (Path): Path to the extracted (mock) audio file.
            - `transcript` (str): The generated (mock) transcript text.
    """
    audio = video_path.with_suffix(".mp3")
    _check_audio_path(video_path, audio)
    if not audio.exists():
        extract_audio_task(video_path, audio)
    transcript = generate_transcript_task(audio)
    return audio, transcript


class VideoTranscript(BaseModel):
    """
    A Pydantic model for managing video transcription.

    PLACEHOLDER: ``audio_path`` is a fake file and ``text_transcript`` random words.

    This class provides a high-level interface for processing a video file.
    Audio extraction and transcript generation are performed lazily using
    Prefect flows when the `audio_path` or `text_transcript` attributes
    are accessed for the first time. Results are cached for subsequent access.

    Attributes:
        video_path: The path to the input video file.
        audio_path: Path to the extracted audio file. This is a computed
            property. Accessing it will trigger the video processing flow
            if it hasn't run yet.
        text_transcript: The generated transcript text. This is a computed
            property. Accessing it will trigger the video processing flow
            if it hasn't run yet.
    """

    video_path: Path

    @field_validator("video_path", mode="before")
    @classmethod
    def _validate_video_path(cls, value: object) -> Path:
        """Require callers to pass a pathlib.Path instead of coercing strings."""
        if not isinstance(value, Path):
            msg = "video_path must be a pathlib.Path instance"
            raise ValueError(msg)
        return value

    @cached_property
    def _processed_video(self) -> tuple[Path, str]:
        """Run the video-processing flow once and cache both outputs."""
        return process_video_flow(self.video_path)

    @computed_field(alias="audio_path", repr=False)  # type: ignore[prop-decorator]
    @cached_property
    def audio_path(self) -> Path:
        """
        Gets the path to the extracted audio file.

        If the video has not been processed yet, this will trigger the
        `process_video_flow` to extract audio and generate the transcript.
        The result is cached.
        """
        audio, _ = self._processed_video
        return audio

    @computed_field(alias="text_transcript", repr=False)  # type: ignore[prop-decorator]
    @cached_property
    def text_transcript(self) -> str:
        """
        Gets the transcript text for the video.

        If the video has not been processed yet, this will trigger the
        `process_video_flow` to extract audio and generate the transcript.
        The result is cached.
        """
        _, transcript = self._processed_video
        return transcript
