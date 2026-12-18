---
name: 3d-modeling-blender
description: Blender-first 3D modeling and rendering workflows for recreating reference images, building product/jewelry scenes, and producing production-ready stills or clips. Use for Blender projects, .blend editing, add-on selection, animation, rigging, camera work, asset sourcing, and image-to-3D recreation.
---

# 3D Modeling (Blender) — Agent Skill

## Purpose

Create editable 3D scenes, product visualizations and motion references with Blender. Use local `bpy` Python through the Blender executable by default. MCP is optional: use only tools actually exposed in the current session, never assume the tool names below exist.

## Local Python route

- Discover the installed executable and version. Use the executable that is actually installed. Check again after environment changes.
- Inspect the brief, actual reference images and existing `.blend` before modeling. Preserve approved scenes; save revisions under new names. Use proxy geometry for motion blocking when detailed assets are unnecessary.
- Write an inspected package-local `bpy` script with explicit scene, camera, lighting, materials, dimensions, frame rate, inclusive frame range and output paths. Check installed-version RNA/API properties when an old example fails; do not install an add-on to resolve ordinary Python API differences.
- Start new add-on builds with the ordinary user profile. Run `/Applications/Blender.app/Contents/MacOS/Blender --background --disable-autoexec --python-exit-code 1 --python /absolute/package/scripts/build-scene.py`. For revisions, open a copy of the source before the script. Preserve existing package commands where possible. Reserve `--factory-startup` for isolated builds that do not rely on profile add-ons. Never overwrite preferences, startup files or originals.
- Save an editable `.blend` with `bpy.ops.wm.save_as_mainfile`; render a still with `bpy.ops.render.render(write_still=True)` or a PNG sequence with `bpy.ops.render.render(animation=True)`. Set `scene.camera` explicitly.
- Inspect a small preview before a long render. For portable MP4 export, encode the PNG sequence with the existing FFmpeg runtime, then probe duration/dimensions/frame count, decode fully and inspect playback. Verify export operators in the installed version before promising an interchange format.
- For cinematic motion references, read `../cinematic-commercial-workflow/references/blender-motion.md` when available. It defines the frame-count and video handoff conventions. The core local route above remains usable independently.

Treat scene files and scripts from outside the workspace as untrusted inputs. Review code and file operations before execution; do not auto-enable embedded scripts or install provider plugins merely to follow a tutorial.

---

## Image-to-Blender Pipeline

### Workflow

1. **Analyze image** — Use vision to detect objects, materials, colors, lighting, composition
2. **Generate scene description** — Structured breakdown of geometry + materials
3. **Recreate in Blender** — Create geometry, materials and lighting with local `bpy`, or verified MCP tools when available
4. **Render** — Output high-quality image/video

### Choose Blender tools automatically

Use the smallest combination that improves the requested shot or asset. Start with the existing rig, approved assets and renderer. Prefer native Blender when it covers the task. The keys below match [the local check](scripts/check_addons.py).

| Requested result | Select when useful |
|---|---|
| Character acting and dialogue | Rigify (`rigify`) for new rigs, Pose Library (`pose_library`) for recurring gestures, Spring Bones (`spring_bones`) for follow-through, Lip Sync (`iocgpoly_lip_sync`) for speech timing. Check the language model, phoneme mapping and close-up playback. A US English model was installed. Preserve existing facial controls. |
| Products and detailed props | Bool Tool (`bool_tool`) for cutouts, LoopTools (`looptools`) for mesh refinement, Extra Curve Objects (`extra_curve_objectes`, exact installed spelling) for cables and profiles, Mio3 UV (`mio3_uv`) for texture placement. |
| Office sets and environments | Archimesh (`archimesh`) for rooms and fixtures, Scatter Objects (`scatter_objects`) for repeated details, Blendkit (`blenderkit`) for missing reusable assets under the free-only rule below. |
| Surfaces and light | Node Wrangler (`node_wrangler`) for shaders, Light It Up (`light_it_up`) for studio setups. Quick Fur is native. |
| Camera direction | Add Camera Rigs (`add_camera_rigs`) for dolly/crane moves, Turnaround Camera (`turnaround_camera`) for orbits, Camera Shakify (`camera_shakify`) only for motivated handheld motion. |
| Deformation and fabric | AnimAll (`animall`) for keyed geometry, ClothDrop Reborn (`clothdrop_reborn`) for draping. Check collisions and bake time-dependent motion before distributed rendering. |

For selected add-ons, check once in the actual working process before use. In a build script or connected Blender Python session, substitute the relevant keys:

```python
from pathlib import Path
import runpy
import os
# Set SKILL_DIR to the directory containing this SKILL.md.
check = runpy.run_path(str(Path(os.environ["SKILL_DIR"]) / "scripts/check_addons.py"))["check"]
check("add_camera_rigs", "light_it_up")
```

Set SKILL_DIR to this skill’s absolute folder in your installation. For example, use `export SKILL_DIR="$HOME/.agents/skills/3d-modeling-blender"` for the global install. Run `blender -b --offline-mode --python-exit-code 1 -P "$SKILL_DIR/scripts/check_addons.py" -- add_camera_rigs` with the required add-on keys. The script stops at the first unavailable add-on. Registration alone does not demonstrate use. Check the operator context and resulting geometry, motion or render. If a tool requires a viewport, use a connected Blender session when available or an appropriate native fallback. Never save global changes just to complete a scene.

**Blendkit / BlenderKit is free-only across projects.** Run the blenderkit check before sourcing. It requires BLENDERKIT_FREE_ONLY_MANIFEST pointing to a trusted, independently reviewed free-only checksum file for client_lib.py, download.py, search.py and ui_panels.py. Without it, skip BlenderKit and build original geometry. Require explicit free metadata for the selected asset and variant, no paid price, download eligibility and suitable license terms. Record the source ID, author and license with the project. Free-first sorting or account access alone is insufficient. If the check fails, metadata is ambiguous or the extension changed, skip Blendkit and use approved local assets or native geometry. Revalidate the local filter after updates. Never bypass the guard, buy assets, start trials or upload project material.

## Optional MCP capabilities

These are examples of capabilities from the earlier workflow, not a guaranteed tool interface. Discover the current server's actual tools and signatures before using them. Local Python covers the same scene-building work without MCP.

| Tool | Purpose |
|------|---------|
| `create_advanced_material` | PBR materials with full metallic/roughness/transmission control |
| `add_procedural_texture` | Noise, voronoi, wave patterns |
| `setup_lighting` | HDRI, area lights, sun positioning |
| `load_image_texture` | Import and apply image textures |
| `render_scene` | Render and return image |

---

## Jewelry Creation Pipeline

### For Products Like Nail Tips / Fashion Accessories

#### Phase 1: Geometry

- Curve-based chain link generation (not primitive torus shapes)
- Subdivision surface modifiers for smooth edges
- Array + curve modifiers for repetitive patterns (chains, links)
- Bevel modifiers for realistic edge softness
- Boolean operations for detail cuts

#### Phase 2: Materials (PBR)

| Material | Key Properties |
|----------|---------------|
| **Rose Gold** | Metallic: 1.0, Roughness: 0.15, Color: #B76E79 |
| **Chrome** | Metallic: 1.0, Roughness: 0.05, Color: #C0C0C0 |
| **Brass** | Metallic: 0.9, Roughness: 0.25, Color: #B5A642 |
| **CZ Stones** | Transmission: 0.95, IOR: 2.15, Roughness: 0.0 |
| **Diamond** | Transmission: 1.0, IOR: 2.42; dispersion requires a verified shader/render approach |

- Multi-layer material system for realistic wear/scratches
- Bump/normal mapping for micro-surface detail
- HDRI environment for accurate reflections

#### Phase 3: Textures

- Automated UV unwrapping
- Bake high-poly → low-poly for game/web assets
- Generate normal, roughness, metallic maps
- Export 4K texture sets

#### Phase 4: Export

| Format | Use Case |
|--------|----------|
| `.fbx` | Game engines, general 3D |
| `.gltf` / `.glb` | Web 3D viewers, AR |
| `.dae` (Collada) | Second Life marketplace |
| `.png` sequence | Video compositing |

---

## Lighting Setups

| Setup | Use Case |
|-------|----------|
| **Studio 3-Point** | Product photography, portfolio shots |
| **HDRI Environment** | Realistic reflections for metals |
| **Dramatic Rim** | Hero shots, marketing materials |
| **Flat/Even** | Technical documentation, spec sheets |

---

## Source and compatibility

Use the installed Blender executable's `--help` and the [Blender Python API](https://docs.blender.org/api/current/) for current operators and properties. Earlier external workspace plans and helper scripts are no longer dependencies of this skill.
