# Workflow dependencies

Use the smallest working path. These are workflow dependencies, not a request to upgrade every installed package.

| Capability | Dependency | Check / fallback |
| --- | --- | --- |
| Character and release control | `../production-supervisor` | Read thumbnail-release and continuity references; run its local media preflight. |
| Reference retrieval | Available web/image search and permitted downloads | Inspect actual era-specific stills and retain URLs; search results alone do not validate faces. |
| Generation/editing | Available image generation tool and its skill, or user's chosen provider | Attach references; respect the selected tool's editing rules. Do not silently switch paid providers. |
| Lovart, only if selected | Canonical `../lovart-api` runner | Use production preflight `--provider lovart`, then verify live read-only access and actual cost approval. No second runner or mandatory Lovart dependency for other tools. |
| Local reference validation | Python 3, standard library | `media_preflight.py` checks local files, hashes and declared style; it cannot judge resemblance. |
| Image geometry/export | Tool-native export; available `sips` on macOS or an already installed image library when permitted | Inspect actual dimensions and file decode. Do not install Pillow or a new image stack merely to read PNG dimensions. |
| Source-video frame extraction, if needed | Existing FFmpeg/ffprobe | Verify binaries only for this route; do not require video rendering dependencies for a supplied still. |
| Upload verification | Available authorized YouTube connector or browser UI | Verify exact video/channel, persisted thumbnail and visibility. UI support can change. |

Default cartoon preflight:

```sh
python3 ../production-supervisor/scripts/media_preflight.py --package /absolute/film-package --kind thumbnail --provider none
```

For thumbnail-specific cast or references that differ from other scenes in the film, save a separate `thumbnail-character-lock.json` and select it with `--character-lock thumbnail-character-lock.json`; preserve the film lock.

For an explicitly approved alternate style, supply its exact family using `--expected-style-family`, taken from the approved creative decision, and compare it to the package lock. Never merely echo an unreviewed lock value to make a failure disappear. This option changes the expected style only; reference roles, hashes, path safety and human identity review still apply. Keep the approval/authority in the job record.

Record the interpreter/tool versions actually used in package QA. Missing optional tools are not a reason to reinstall the full media stack. Preserve existing application lockfiles; add dependencies only for a demonstrated requirement. Skill dependencies are documented here because skill-to-skill references are not MCP server declarations in `agents/openai.yaml`.
