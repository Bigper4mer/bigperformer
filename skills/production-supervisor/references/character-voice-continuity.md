# Character and voice continuity

## Establish authority before generating anything

Read the job record first. Identify the shot range, aspect ratio, visual treatment, target performer and every bystander to preserve. For a revision, keep the previously accepted performance unless the requested change touches it. Record which reference wins for each of face geometry, profile, clothing, props, scale, linework, lighting and camera. Separate the film and cover identities. A cover approval applies only to the cover.

Create a project-local character-lock.json with an ordered reference_priority array. Each entry needs a role and a file relative to the lock. Compute SHA-256 for the source images. Open each one, verify that it depicts the intended person or design, and audit usage permission before sending anything to a provider. Reject conflicts between costume and identity before generation. Do not infer a license from access to a file.

### Preflight contract

The reference checker expects these exact role names. Each file is relative to the job directory, must resolve inside it and needs its own lowercase SHA-256 digest. Replace the illustrative paths and digest labels with real values before testing.

```json
{
  "style_family": "project_cast",
  "reference_priority": [
    {"role": "identity_and_linework", "file": "assets/face.png", "sha256": "FACE_DIGEST"},
    {"role": "wardrobe_prop_contact_scale_authority", "file": "assets/costume.png", "sha256": "COSTUME_DIGEST"}
  ]
}
```

Save this as character-lock.json in the job directory. Run `python3 scripts/media_preflight.py --kind thumbnail --package JOB` from this skill folder for a thumbnail. Use the video workflow for film delivery. A different approved style requires an explicit matching --expected-style-family argument.

## Shot checks

1. Extract first visible, first contact, largest motion, direction reversal and last visible frames. Keep a crop of the face and a full-frame contact sheet. Label sides in screen coordinates.
2. Compare eye spacing, head-to-body ratio, nose profile, wardrobe seams, handedness, prop contact and relative height against the governing images. Watch both sides of every cut for swaps or costume resets.
3. For a redirection, retain the source camera and action. Repair the smallest failed region on a fresh copy. Composite approved marks with a tracked surface, occlusion matte and matching grain. Inspect when the surface turns and leaves frame.
4. Record pass, repair or unreviewed per shot. A technically valid render can still fail identity. Require playback review at full speed after a patch.

## Voice lock

Use only a voice the project can use. Keep speaker, provider, voice identifier, approved sample hash, model, speed, stability, language, pronunciation notes and consent evidence in a private project record. Keep keys outside the record. Match dialogue to the corresponding speaker and approved transcript. For a missing line, audition the replacement between the two original lines and compare pace, distance, pitch, breath placement and room tone.

Check lip closure on plosives, mouth rest on silence and drift at the first, middle and final phrase. Preserve ambience underneath dialogue edits. Verify peaks, loudness, mono playback and intelligibility on a phone. Rebuild affected captions after audio changes. Do not send a reference, spend credits or publish without current authorization.
