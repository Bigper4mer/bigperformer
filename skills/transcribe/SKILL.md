---
name: transcribe
description: Transcribe audio files to text with optional diarization and known-speaker hints. Use when a user asks to transcribe speech from audio/video, extract text from recordings, or label speakers in interviews or meetings.
---

# Audio Transcribe

Use `scripts/transcribe_diarize.py` for deterministic transcription and optional diarization.

## Decision gate

- Default fast path: `gpt-4o-mini-transcribe` + text output
- Speaker labels requested: `gpt-4o-transcribe-diarize` + `diarized_json`

## Workflow

1. Collect audio paths, format, language hint, and speaker refs.
2. Validate API key and file constraints.
3. Run CLI with explicit output path.
4. Verify transcript quality and labels.
5. Iterate with one targeted change.

## Efficiency rules

- Use `--chunking-strategy auto` for long recordings.
- Use `--out-dir` for multi-file runs.
- Keep final assets under `output/transcribe/`.

## References

- `references/api.md`
