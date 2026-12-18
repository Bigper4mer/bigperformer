# Commands and manifest schema

Run `python3 casefile --help` from the repository, or `python3 /path/to/installed/casefile-cinema/scripts/casefile.py --help`. All commands are local; no provider requests or publishing occur.

## Minimal shot

The initializer creates an empty draft. Populate real shots, not a fictional completion claim:

```json
{
  "id": "S01",
  "title": "An awkward discovery",
  "start_frame": 0,
  "end_frame": 120,
  "treatment": "live",
  "speech_mode": "on_camera",
  "dialogue": "Approved original line.",
  "requested_seconds": 6,
  "image": "assets/s01.png",
  "image_sha256": "actual SHA256 of selected image",
  "selected_audio": "assets/s01.wav",
  "selected_audio_sha256": "actual SHA256 of selected audio"
}
```

Use `live`, `cartoon` or `brand` treatment and `on_camera`, `narration`, `offscreen` or `silent` speech mode. Contiguous half-open [start,end) frame ranges must cover timeline.frames exactly. requested_seconds is the whole generation including handles; a multi-shot job's whole duration belongs here for each constituent shot or in the operation record, not an artificially shortened piece. The default maximum is15seconds. It is configurable in the project.

Images/audio are package-relative. Generate hashes with your operating system's SHA256 utility or Python hashlib. A changed selected input fails generation validation. An approval field contains direct human approval evidence or a pointer to the captured approval; writing a string yourself does not grant permission.

## Budget and operations

```json
{
  "budgets": {
    "runway": {"cap": 200, "approval_evidence": "actual human approval record"}
  },
  "operations": [
    {
      "id": "pilot-live-001",
      "provider": "runway",
      "model": "verified current model",
      "request_id": "provider request ID after actual submission",
      "quoted_credits": 120,
      "maximum_credits": 120,
      "actual_credits": null,
      "status": "queued",
      "warnings": []
    }
  ]
}
```

After completion, record the attributable actual debit (zero is valid), actual model/inputs, native output/hash and QA. Do not count both a reservation and actual debit. A genuinely cancelled/not-submitted/failed-with-confirmed-no-charge request may use `cancelled`, `not_submitted` or `failed_no_charge`. Unknown failure/charge remains reserved/held until reconciled.

`budget --provider runway --quote 120` is a dry check against recorded remaining allowance; it does not reserve the next quote or submit. Log a real pending operation before submitting. Every paid request needs its attempt maximum; historical overrun creates a hold even if total cap remains intact. An unresolved warning holds more work on that route.

## Generation handoff

`validate --stage plan` checks editorial contracts without requiring final assets. `validate --stage generation` also checks hashes, approval evidence and budget holds. `pilot_only=true` permits a pilot handoff with script/storyboard approval; full-batch handoff also needs live_pilot/cartoon_pilot acceptance. `handoff` writes production/generation-handoff.json only after those checks pass.

The host operator still verifies actual provider controls and job identity. CLI evidence strings cannot certify real human approval, model execution or image/voice quality.

## Media commands

`export --project PATH --source MASTER --output NEW.mp4` expects approved, conformed SDR BT709 picture and mastered audio. Source fps/frame count/geometry must match the project. The command never overwrites existing output, never adjusts speech speed and never claims AI upscale. It uses two-pass H264 and then inspect; a failing loudness/technical check writes QA as HOLD and exits nonzero. Failed partial outputs are preserved for diagnosis; choose a fresh name after resolving the cause.

`inspect --media FILE --report QA.json` hashes input before/after, fully decodes, probes and measures integrated loudness/true peak. It can inspect files of other dimensions, but its output is not automatic project acceptance. Analysis uses the loudnorm INPUT fields. Human picture/audio playback, source-resolution provenance, captions, platform state and creative quality remain separate checks.

`doctor` reports runtime paths only. It does not claim logins are valid or install/upgrade software.
