---
name: transcribe
description: Transcribe audio files to text with optional diarization and known-speaker hints. Use when a user asks to transcribe speech from audio/video, extract text from recordings, or label speakers in interviews or meetings.
---

# Audio Transcribe

Use `scripts/transcribe_diarize.py` for deterministic transcription and optional diarization.

## Decision gate

- Default file workflow: `gpt-transcribe` with JSON on the wire and text output locally. Use --response-format json to retain the full response. Use a current OpenAI Python SDK.
- Speaker labels require --model gpt-4o-transcribe-diarize --response-format diarized_json. This legacy option is scheduled to retire February 26, 2027. Verify availability in the [transcription reference](https://developers.openai.com/api/reference/resources/audio/subresources/transcriptions/methods/create/) before use.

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
