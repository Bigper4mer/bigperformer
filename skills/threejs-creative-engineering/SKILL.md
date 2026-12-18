---
name: threejs-creative-engineering
description: Design, build, optimize, and troubleshoot premium interactive 3D web experiences and cinematic React/Remotion scenes with Three.js, React Three Fiber, Drei, WebGL, WebGPU, TSL, GLSL, GPU particles, shaders, procedural geometry, product configurators, scroll animations, and visual effects. Use for high-end 3D design, creative coding, 3D landing pages or product showcases, exploded views, GPU-powered animations, cinematic rendering, shader libraries, effect galleries, performance audits, and reusable 3D components.
---

# Three.js Creative Engineering

Deliver visually distinctive, original, purposeful experiences rather than a stack of effects. Treat the scene as a directed film: lock composition, subject, scale, material, lighting and motion before adding effects. Preserve client assets and design intent; do not duplicate proprietary interfaces, artworks or game assets. Reference external work for techniques, not exact appearance.

## Execution loop

1. Inspect the project's repository, instructions, dependency lockfile, existing components, models, target platforms and deployment constraints. Identify whether this is a browser experience, deterministic video, a standalone shader, or an existing scene repair. Preserve the existing working stack unless a migration has a specific benefit.
2. Define the visual brief in concrete terms: focal subject, intended action or story, camera path, palette, lighting, interactions, loading and accessibility. Default to a single signature effect with restrained secondary effects.
3. Choose the rendering path and document compatibility before coding:
   - Prefer WebGL + Three/GLSL or R3F for established browser support, existing shaders, or mature third-party WebGL effects.
   - Prefer WebGPU + TSL for GPU compute, advanced node materials, or when the project already uses it. Detect device support at runtime; feature-test compute separately. A WebGL2 backend fallback does not make WebGPU-only workloads universally supported.
   - Prefer R3F for React projects and reusable scene components; prefer vanilla Three for lean standalone demos. Check React/Fiber and Three/helper peer dependency versions. Never mix WebGL-only ShaderMaterial/onBeforeCompile/EffectComposer and WebGPU/TSL pipelines blindly.
   - Use a deterministic frame-driven timeline in Remotion; never drive exported frames with wall-clock delta, random per-render values, or real-time tween completion.
4. Build a complete baseline scene first: sizing, responsive camera, color space, lighting, loaders, sensible controls, and content independent of the canvas. Use an original or licensed model, not an unlicensed scraped asset. Add the signature effect as an isolated, configurable component.
5. Add motion: interpolate camera, target, transforms and shader uniforms from a shared, normalized progress value; use delta-time damping for live interactions and explicit frame-based functions for offline rendering. Maintain a reasonable reduced-motion alternative. Avoid hijacking scrolling.
6. Refine aesthetics: check focal hierarchy in a still frame, surface roughness, reflections, contact shadows, edge highlights, contrast, background separation, and legible interface. Use subtle tone mapping and selective post-processing; avoid excessive bloom, chromatic aberration, generic gradients and gratuitous HUD labels.
7. Optimize and verify real behavior using the QA guide. Build, launch, inspect on desktop and mobile, exercise controls and resize, and record timing or draw calls only when measured. Diagnose bottlenecks instead of blindly reducing resolution.
8. Deliver working source, integration notes, configurable values, original asset provenance, tested environments, and explicit limitations. Do not imply a static screenshot proves animation or a successful build proves graphics performance.

## Choose the right reference before implementation

- [Rendering and effects](#rendering-and-effects-cookbook): technique recipes, material values, camera choreography, GPU simulations, post-processing, fallbacks.
- [Production and performance](#production-implementation-and-quality-gates): architecture, asset pipeline, accessibility, deterministic Remotion, budgets and validation gates.
- [Reference repositories](#reference-sources-for-higher-end-threejs): selected source repositories, official docs and creative tutorials; confirm licenses, versions and current APIs before integration.

## Quality bar

- Make the first frame polished even while optional assets are loading; show a proper poster or graceful fallback if 3D is unsupported.
- Keep controls and text accessible outside the canvas wherever possible; preserve keyboard navigation and normal scrolling.
- Reuse geometry, materials, textures and buffers; do not allocate large temporary objects every frame. Clean up owned resources and listeners on teardown; avoid disposing shared caches.
- Treat color spaces and render-pipeline compatibility as part of correctness. Lock versions for tested builds and document fallback limitations.
- Prefer realistic measurable improvements over fashionable stacks. Never state a performance target was achieved without measurement.
- When adding an effect library, expose reusable typed parameters, a standalone demo, safe defaults, two quality presets and a documented fallback. Validate it with a real camera/scene, not just type checking.


---

## Rendering and effects cookbook

### 1. Visual direction and lighting
- Build a physically plausible scene using consistent units (meters where feasible). Choose focal length deliberately: wide for spatial drama; longer for clean product views; avoid arbitrary camera FOV.
- Set image-based lighting from a licensed HDR environment or custom studio light rig. Rotate the environment or subject to place reflections on meaningful contours. Use contact shadows or baked shadows to ground objects. Do not duplicate baked and real-time occlusion indiscriminately.
- Treat texture roles correctly: base color/emissive generally sRGB, normals/roughness/metallic linear data. Confirm engine color-management defaults; avoid double tone mapping or double gamma correction.
- Use filmic tone mapping suitable to the art direction (ACES/AgX if supported by the installed version). Tune exposure with highlights and skin/material colors in view.
- Compose with key/fill/rim lighting, shallow depth of field only when it directs attention, and restrained fog. Prefer a high-quality HDRI and a few intentional lights to many expensive shadow lights.

### 2. Recipe matrix
Each recipe specifies the appearance, implementation mechanism, controls, and fallback.

| Effect | Mechanism | Controls / quality caveat |
|---|---|---|
| Liquid chrome | PBR metal plus animated noise/sine vertex or normal displacement, HDR reflections | Roughness, frequency, amplitude, speed; recompute normals or use normal perturbation; lower mesh subdivision on mobile |
| Glass / iridescence | Physical transmission or compatible custom transmission buffer; roughness, IOR, attenuation, Fresnel | Thickness, IOR, transmission, dispersion only if renderer supports it; avoid layered transparent surfaces and costly multi-pass refraction |
| Hologram | Rim term, animated scanlines, noise and subtle additive emissive material | Scanline density, opacity, rim exponent; preserve alpha ordering; lower glow on mobile |
| Particle morph | Sample compatible source/target geometry, equalize count, interpolate positions per particle, use deterministic seeds | Progress, jitter, point size; GPU vertex transform or instanced quads; reduce count or use static mesh fallback |
| Noise dissolve | Threshold 3D noise by progress; clip/discard or alpha-test; tint a narrow emissive band; particles originate from edge | Progress, edge width, noise scale; ensure matching shadows/depth passes; handle both transition directions |
| Flow-field particles | Curl/noise velocity field with bounded integration; GPU compute or ping-pong textures for state | Velocity, damping, turbulence, dt; cap dt and wrap/reset outliers; CPU low-count fallback |
| Fluid ink / interactive trail | Velocity/dye simulation with ping-pong buffers; add pointer splats; advect and diffuse; pressure solve when needed | Dissipation, force, resolution, iterations; half-res or lower, never assume float targets supported |
| Volumetric haze | Ray-marched density plus light attenuation; depth-aware compositing | Steps, density, noise, phase; low-res pass and jitter; cheaper fog/billboards on mobile |
| SDF morph / portals | Signed distance field blending or render-to-texture scene portal | Smooth-min amount, material ID, camera mapping; bound ray marching iterations, avoid portal self-recursion |
| Wet surface | Roughness/normal variation plus environment reflection or compatible SSR; reflection buffer where justified | Wetness, puddle mask, normal strength, SSR quality; baked/specular approximation fallback |
| Procedural geometry | Instanced primitives, structured buffers or TSL vertex displacement; deterministic seed | Density, seed, radius, taper; LOD/instancing; avoid rebuilding all buffers every render |
| Datamosh / feedback | Prior frame render target + motion-driven UV displacement and controlled temporal blending | Feedback decay, block size, velocity, reset; clear history on cuts/resizes; preserve readability |
| Exploded product view | Named mesh groups with stable origin transforms, per-group non-overlapping vectors and normalized timeline | Progress, easing, spacing, isolation; no procedural disassembly that obscures real mechanical relationships |
| Scroll-linked product reveal | Map semantic section scroll position to normalized camera/model/uniform timeline | Stops, easing, direction; reduced-motion static framing; do not block scrolling |
| Gaussian splats | Separate compatible splat renderer integrated with mesh scene; stream/LOD where supported | Point count, sorting, streaming cache, camera bounds; keep capture permissions and privacy; poster fallback |
| Path tracing | Specialized progressive physically-based renderer and BVH; accumulate while camera/static scene stays stable | Samples, bounces, denoise; raster fallback during interaction, reset accumulation when scene changes |

### 3. Shader patterns
- Keep shader uniforms and buffers stable across render loops; update their values rather than recreating materials. Define supported ranges for progress, speed, noise scale, exposure, resolution, pointer coordinates, seed.
- Start with shader pseudocode then implement in the target shading system. Example Fresnel: pow(1 - clamp(dot(normalize(N), normalize(V)), 0, 1), exponent). Transform vectors into the same coordinate space. Mix a restrained edge tint or intensity.
- Use periodic time functions for loopable animation. For deterministic video, derive time from frame/fps and seeded noise. Normalize screen UVs consistently, account for aspect ratio and device pixels, pass resolution explicitly.
- GPU simulation order: initialize state -> integrate/update into the write buffer -> render from latest output -> swap buffers. Avoid sampling and writing the same resource in a pass unless the API explicitly permits it. Reset state after context loss or incompatible resize.
- For complex GPU effects, choose an established compatible implementation before writing a bespoke simulation; test baseline and fallback. Do not invent availability of library exports.

### 4. Render pipelines
- WebGL: use the project's existing composer (Three addons or compatible third-party postprocessing) and explicitly define output/color handling. Avoid applying two output transforms.
- WebGPU: check the installed Three version. The current documented architecture uses TSL scene pass nodes and a RenderPipeline; older versions used PostProcessing. Consult official examples matching the pinned release rather than combining incompatible snippets.
- Typical ordered reasoning: scene/geometry outputs -> depth-aware effects as needed -> bloom from selected emissive content -> temporal effects only if justified -> grading/output. Exact ordering depends on render pipeline color space and effect requirements.
- Choose effects according to visual direction. Use multisampling, temporal AA or post AA only if compatible; manage motion vectors, history resets and transparent-mesh limitations when using temporal effects.
- Prefer native output from the scene over heavy post passes. Render costly secondary buffers at lower resolution when the appearance tolerates it.

### 5. Camera and interaction
- Plot a small set of camera position, target and lens keyframes. Use continuous interpolation; look-at target paths or quaternion interpolation avoid Euler discontinuities.
- For live animation, use exponential damping alpha = 1 - exp(-lambda*dt); clamp large time steps after inactivity. For scroll, derive a normalized progress from the actual container, then map to scene segments rather than frame accumulation.
- For a hero product, sequence: clear first frame -> intentional move toward detail -> closeup highlighting material or assembly -> stable frame near call to action. Keep actual content controls independent from WebGL.
- For interactive selection, use raycasting or BVH appropriate to mesh density. Map selected IDs to semantically labeled DOM UI. Disable or constrain orbit/pan where it conflicts with page navigation.


---

## Production implementation and quality gates

### Architecture
Use the existing project framework; structure reusable effects as modules rather than embedding whole scenes into a shader file. Suggested boundaries:
- Scene shell: renderer selection, responsive sizing, camera, lighting, loading, fallback/error boundary.
- Asset layer: load GLTF/GLB, textures and environment; output named nodes and shared resources. Preserve model metadata where required.
- Effects: independent typed parameter definitions, renderer-specific adapters, lifecycle, shader code, presets and demo.
- Motion: normalized progress/controller for browser; deterministic frame function for video.
- DOM controls: semantic text, accessible selection, motion preferences, loading state; canvas as enhancement.
- Profiling: quality tiers, renderer counters, measured frame intervals and asset size; debug controls opt-in.
Do not add extra global render loops, composers or loaders unless they have a clear reason.

### Asset pipeline
1. Check the original geometry, units, orientation, origin, named subassemblies, texture channels, animations and license.
2. Export GLB (especially Blender-to-browser) and retain the source. Test texture color spaces, normals and alpha. Preserve pivots and named meshes for configurators / exploded assemblies.
3. Optimize a copy: prune unused resources, deduplicate, compress geometry using Draco or Meshopt as supported by the loader, and consider KTX2/Basis for GPU texture compression. Verify decoder/transcoder URLs and hosting headers. Meshopt/Draco alter transfer size but do not automatically remove runtime geometry cost; simplify when appropriate. Compare the optimized model visually and functionally, including animated nodes.
4. Example verify commands if installed: `gltf-transform inspect source.glb`, `gltf-transform optimize source.glb optimized.glb --texture-compress webp`. Read the pinned CLI help; WebP reduces transfer, not necessarily GPU texture allocation. Use a compatible KTX2 workflow for GPU compression and inspect afterward. Avoid merging subassemblies needed for animation.
5. Load large models progressively, use LOD or streaming, cache shared assets and make first-frame fallback available.

### Runtime quality tiers
These are initial engineering targets, not universal rules or benchmarks. Adjust from profiling.
| Metric | Desktop starter target | Mobile starter target |
|---|---|---|
| Frame time while interacting | ~16.7 ms / 60 fps | ~33.3 ms / 30 fps minimum where practical |
| Canvas DPR cap | 1.5–2 | 1–1.5 |
| Shadows | One key shadow or baked; measured resolution | Baked or contact approximation |
| Post-processing | Only effects that justify their cost | Disable/reduce heavy passes |
| Particle/geometry count | Increase only after measuring | Reduced density/LOD |
| Initial 3D payload | Deferred and measured; agree on first-load budget | Small poster + deferred optional assets |
Record median and p95 frame time, test condition, device/browser and scene route. Use renderer.info counters where available, GPU/CPU tooling where possible, and performance trace to locate stalls. FPS sampled in a software-rendered or virtualized browser may not represent user hardware. Check memory and network separately.

Optimization order: reduce unnecessary React or JS work, batch/instance repeated geometry, cull unseen content, simplify materials/shadows, reduce texture memory, then adaptive quality. Never blindly use fixed polygon budgets: draw calls, transparent overdraw, pixel fill and expensive passes can dominate. Pause expensive animation when offscreen or tab hidden; consider on-demand frame rendering for static scenes. Use common geometry/material instances with explicit ownership. Preload and compile shaders asynchronously when compatible, not as a blocking startup surprise.

### Remotion / deterministic video
- Keep scene state a pure function of frame, fps, props and seed. Use useCurrentFrame/useVideoConfig or the host frame scheduler. Prefer explicit easing and interpolation over running live OrbitControls, GSAP wall-clock timelines or accumulated useFrame state.
- Make each frame independently renderable. If simulation depends on history, use an offline seeded bake/checkpoints or deterministic replay; otherwise random-access/out-of-order frames may diverge.
- Await asset readiness using supported rendering lifecycle methods. Ensure rendering waits for environment maps, font loads and shader setup; do not wait indefinitely.
- Test first, middle and last frame, plus a cut or loop boundary. Verify arbitrary frame rendering agrees with sequential rendering, and verify final codec/resolution/transparent background requirements.
- For reliable export, use a compute-compatible renderer only after testing capture environment support. Browser runtime success does not prove headless rendering support. Provide an equivalent WebGL or pre-render fallback if needed.

### QA gates
- Functional: install from the lockfile, run typecheck/build and existing tests; launch application; view rendered output and logs. Check loading, failure, animations, interaction, controls, resizing, route changes, repeated mount/unmount and console errors.
- Visual: compare at representative desktop, tablet and mobile sizes. Inspect long headings, safe margins, camera crop, material highlights, clipping, transparent order, color banding and jitter. Check before/after each added major effect. Verify a still frame and motion sequence rather than assuming a pretty screenshot equals good animation.
- Accessibility: no text necessary to use the site solely in canvas; meaningful HTML, focus states, keyboard/touch equivalents, reduced motion, appropriate contrast, no seizure-risk flashing or constant excessive movement. Keep scroll gestures usable. Provide a static poster/alternative content for renderer or asset errors, high computational cost, and users who prefer reduced motion.
- Performance: profile first-load and interaction with real representative hardware when available; test after warm-up and with cache disabled. Verify no growing counts of buffers, listeners or render targets after repeated mount/unmount. Test lower quality tier. Test context loss recovery or graceful failure.
- Compatibility: test at least one browser with the preferred renderer and one supported fallback; verify GPU-only features separately. Do not advertise WebGPU support from a version number alone.
- Security/licensing: no secrets in client bundles; inspect all third-party source licenses and model/texture provenance before reuse; pin dependencies; do not install arbitrary untrusted scripts or direct imports from uncontrolled URLs. No exact clones or proprietary asset redistribution.
- Delivery: report files and commands actually executed, browser/device checks actually performed, measured figures with limitations, fallback behavior and untested paths. For production deployments, follow the project's deployment skill and obtain any required authorization.

### Diagnostic quick map
Black or blank scene: verify canvas dimensions, render loop, active camera, mesh position/frustum, lights, material compatibility, loader errors, renderer/device creation, color and output pipeline.
Flipped/washed color: inspect sRGB vs data textures, linear workflow and duplicate output transforms.
Hitches: distinguish shader compile/asset decode from steady GPU fill and JS/React updates; profile before tuning.
Invisible glass or z-fighting: inspect transparency depth-write/sorting, geometry normals, near/far clip range and render transmission support.
Jittery scroll/camera: verify normalized progress, stable target, delta units, one motion authority and no conflicting controls.
Memory growth: inspect texture/geometry/render-target ownership, event cleanup, repeated allocation and multiple canvas instances.
Mobile fallback wrong: detect renderer and each feature independently, cap DPR, test actual browser and graceful poster.


---

## Reference sources for higher-end Three.js
Research snapshot: 2026-12-17. Use these as pointers; recheck current API, activity, compatibility, permissions, asset licenses and dependency versions before importing or copying any code. Some demos are historical and not drop-in compatible. Do not copy another creator's exact design or assets.

### Creative exemplars
- Bruno Simon interactive world: https://github.com/brunosimon/folio-2025 — world organization, physics, TSL and spatial story. Live: https://bruno-simon.com/
- Ektogamat cinematic rainy alley: https://github.com/ektogamat/threejs-conference — wet materials, dynamic rain, neon, WebGPU, collision.
- Garrett Johnson GPU path tracing: https://github.com/gkjohnson/three-gpu-pathtracer — progressive physical rendering built around BVH; WebGPU version may be unstable. Demo: https://gkjohnson.github.io/three-gpu-pathtracer/index.html
- Spark (World Labs): https://github.com/sparkjsdev/spark — integrate dynamic Gaussian splats with Three.js mesh scenes. Docs/demos: https://sparkjs.dev/
- Theatre.js: https://github.com/theatre-js/theatre — timeline/keyframing for motion and camera direction; verify licensing including editor components and runtime.
- Akella image transitions: https://github.com/akella/webGLImageTransitions — warp and displacement studies; inspect repository-specific reuse restrictions.
- Remotion/WebGPU demo: https://github.com/rayBlock/remotion-webGPU — TSL video experiments, not a guaranteed supported production stack.
- Fluid experiments: https://github.com/CrimsonGateway/three-fluid-fx-webgpu — fluid effect integration; evaluate version stability.

### Core and production tooling
- https://github.com/mrdoob/three.js — source and official examples, use pinned tag for API verification.
- https://github.com/pmndrs/react-three-fiber — React renderer.
- https://github.com/pmndrs/drei — material/lighting/control helpers; check renderer support of each helper.
- https://github.com/pmndrs/react-three-examples — official examples translated into React, WebGPU-first.
- https://github.com/pmndrs/react-postprocessing — React wrapper for WebGL-compatible effects; use native TSL pipeline for WebGPU.
- https://github.com/pmndrs/gltfjsx — convert GLTF into reusable JSX.
- https://github.com/donmccurdy/glTF-Transform and https://github.com/zeux/meshoptimizer — model optimization.
- https://github.com/gkjohnson/three-mesh-bvh — acceleration for raycasting/collision queries.
- https://github.com/pmndrs/three-stdlib — standalone example utilities.

### Official documentation
- https://threejs.org/examples/ — filter by visual effect and renderer.
- https://threejs.org/manual/pages/webgpurenderer — renderer and limitations.
- https://threejs.org/docs/pages/TSL.html — Three Shading Language reference.
- https://threejs.org/manual/pages/webgpu-postprocessing.html — current RenderPipeline approach.
- https://docs.pmnd.rs/react-three-fiber — Fiber documented APIs and performance.
- https://github.com/mrdoob/three.js/blob/dev/examples/webgpu_compute_particles_fluid.html — fluid particle compute example; consult release-specific version.
- https://www.remotion.dev/docs/ — supported video runtime and rendering methods.

### Creative tutorials (Codrops)
- Procedural Geometry Painter / WebGPU: https://tympanus.net/codrops/2026/08/11/exploring-procedural-geometry-with-three-js-and-webgpu/
- Datamosh with shaders: https://tympanus.net/codrops/2026/09/02/breaking-the-frame-building-a-real-time-datamosh-effect-with-three-js/
- Emissive dissolve + particles: https://tympanus.net/codrops/2025/02/17/implementing-a-dissolve-effect-with-shaders-and-particles-in-three-js/
- Browser short film: https://tympanus.net/codrops/2026/10/12/chasing-the-moment/
- Tutorial catalog: https://tympanus.net/codrops/hub/tutorials/

### Related agent skill references
Read as research only; do not run or install unknown code or skills blindly.
- https://github.com/tuomashatakka/threejs-scenes-skill
- https://github.com/dgreenheck/webgpu-claude-skill
- https://github.com/cloudai-x/threejs-skills
- https://github.com/enzed/r3f-skills

### Integration procedure
1. Identify the effect and renderer actually needed.
2. Start with official example and project version, then evaluate specialized repo.
3. Inspect license, code path, source assets and dependent licenses before adaptation.
4. Prototype a minimal original scene via the existing project tooling.
5. Preserve source attribution where required, document the version and reset/teardown behavior, and profile baseline vs added effect.
