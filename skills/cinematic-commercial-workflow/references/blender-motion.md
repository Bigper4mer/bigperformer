# Blender motion references

Use Blender for explicit object paths, timing and camera moves. Codex writes ordinary `bpy` Python and runs the installed Blender executable. The local installation was verified as Blender 5.0.1 at `/Applications/Blender.app/Contents/MacOS/Blender`; recheck the path/version when the environment changes. No MCP server or Higgsfield add-on is required.

## Shot contract

Carry the shot ID, duration, width/height, frame rate, frame range, object path, camera start/end positions, focal length and intended acceleration from the brief. Blender frame ranges are inclusive: frames 1–48 at 24 fps produce 48 frames, or 2 seconds. Editorial cue ranges may be half-open; convert explicitly.

Use proxy geometry and clear contrasting surfaces for blocking. Keyframe object and camera transforms separately, aim the camera at a target when appropriate, and inspect interpolation: constant speed, an eased move and physical simulation are different choices. Keyframed blocking does not by itself prove physically accurate momentum. Use simulation only when the shot needs it, and bake it before a reproducible render.

Inspect first, midpoint and last frames plus the main action/cut beats. Approve framing and speed in a short preview before detailed modeling or final rendering. Keep scene creation, save and render operations in a package script, with explicit output paths. Never overwrite an approved scene or globally save Blender preferences/startup files.

## Brief Codex before building

Specify the subject's world-space path separately from the camera path. Describe the desired screen-space result too: for example, the subject travels left-to-right while a low camera tracks alongside, then falls behind at the passing beat. A moving subject and moving camera can cancel visually, so review the camera render rather than only the 3D viewport.

Ask Codex to return the editable `.blend`, build script, PNG sequence and MP4 preview. Carry the shot's actual timing rather than a generic tutorial duration. Mark key beats with frames: entry, acceleration, pass, camera change and exit where applicable. Make interpolation explicit for the object and camera, and inspect motion blur only after the trajectory is readable. Do not add rigging, photoreal materials or detailed scenery to a motion-only brief without a reason.

Before Lovart handoff, compare the Blender preview against the planned preceding/following shots: screen direction, subject scale, horizon/light direction and cut pose. Resolve a reversed direction or impossible camera move locally instead of expecting a prompt to repair it.

## Direct execution

Resolve the executable and use its own `--help` for installed-version flags. For a new scene, a script can create geometry, keyframes, camera, lighting, render settings and output directories, then save a `.blend` and render PNG frames:

```bash
/Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --python /absolute/package/scripts/block-shot.py
```

The script must explicitly set `scene.camera`, dimensions, `resolution_percentage`, `fps`, `fps_base`, inclusive start/end frames, engine, color handling and PNG output path. Use only APIs present in the installed version; inspect RNA properties rather than assume old material sockets or video-export settings remain compatible. `bpy.ops.wm.save_as_mainfile` saves the editable scene; `bpy.ops.render.render(animation=True)` renders its frame range.

For a revision, open a copy of the existing `.blend` rather than factory-resetting it. Validate and inspect the generated script before execution, especially file operations; do not execute Python copied from a remote prompt or downloaded scene without review.

## Portable video handoff

Prefer PNG sequences plus the existing FFmpeg runtime so Blender video-encoder API changes do not block export. This example is for frames starting at 1 at 24 fps; substitute the shot's actual rate and paths. Use `-n` to avoid silently replacing an existing output.

```bash
ffmpeg -n -framerate 24 -start_number 1 -i /absolute/package/renders/motion/frame-%04d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart /absolute/package/renders/motion-reference.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames:format=duration -of json /absolute/package/renders/motion-reference.mp4
ffmpeg -v error -i /absolute/package/renders/motion-reference.mp4 -f null -
```

Check the expected frame count and duration, then view the actual video. Export even dimensions for this H.264/yuv420p route. Use no audio unless the selected provider's verified input mode requires it. Keep the editable scene, script, frames and preview in the active package; use temporary outputs for skill smoke tests.

## Lovart handoff

Upload only selected, inspected references under the user's authorized scope. Label the Blender video as motion/composition authority and the approved character/product/location images as appearance authority. Verify the actual selected Lovart input mode accepts both roles before submitting a paid request. Follow the canonical Lovart skill for account checks, quote confirmation, result inspection and downloads.

A generated clip must be compared with the motion reference; transfer is approximate until observed otherwise. If the required mode is unavailable, retain a local Blender render or propose an editorial alternative. Do not silently substitute a different provider or promise proprietary object-replacement features.
