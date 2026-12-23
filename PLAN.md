---
this_file: PLAN.md
---

# Plan

The Prefect flow and `VideoTranscript` work, but both tasks are mocks.

1. Extract audio for real (ffmpeg).
2. Transcribe with a real speech-to-text backend; inference belongs in `twat-genai`.
3. Add a `twat-task` command that runs the flow on a video file.
