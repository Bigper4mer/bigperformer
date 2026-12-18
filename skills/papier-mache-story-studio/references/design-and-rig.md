# Brief, assets and natural rigging

## Translate the brief into a film

Extract supplied PDFs with the available document/PDF tool, retaining page references for facts, logos and visual direction. Inspect charts, images and layouts rather than assuming text extraction captures them. Use OCR only for scanned pages that need it. Identify audience, problem, useful explanation, story turn, payoff and one appropriate action. Keep approved script wording unless editing is in scope. Source current consequential claims; label unsupported draft claims, never invent business facts.

Use feature-animation story craft: a clear want and obstacle, readable silhouettes, anticipation, cause and effect, escalation, a reveal and a satisfying resolution. The reference's investigative office is an optional preset, not the only plot. Medical, educational, finance, product and entertainment niches need their own claims, tone and hooks.

Maintain one unified timeline: shot ID, source-time range, spoken words, cast/view, staging, action/anticipation/contact/settle, prop, expression/hand state, focus/camera, light, on-screen text, sound onset and transition. Choose the few details that carry the story; avoid collecting disconnected effect lists. Complete a plan self-review for continuity, asset coverage and information overload before expensive generation.

## Choose an asset strategy, rather than forcing one

| Method | Useful when | Main risk and check |
|---|---|---|
| Coherent full-body master, then cut into parts | A repeatable cutout rig needs matching clothing, lighting and anatomy; this worked better in the reference project | Hidden surfaces and rotation gaps need reconstruction; retain native scale and a common origin |
| Generate parts or missing states directly | A specific shoulder, shoe, hand or angle is missing | Parts can disagree in perspective/proportion; fit against the existing authority |
| Animate a whole body or whole head | Small movement, stable likeness, face implants won't fit efficiently | Preserve identity/frame consistency; avoid rubbery distortion or sliding |
| Hybrid existing assets plus targeted regeneration | Most of an accepted scene already works | Keep good work; regenerate only the failing art/view |

Manual fitting in a canvas/studio is optional. Use automated alignment if it meets the visual target. When a fitting studio is useful, the agent should perform the fitting, inspect it and save the parameters unless the user asks to edit manually. Never imply that optional fitting or optional full-body cutting was a universal requirement.

## Art direction and asset coverage

Retain photorealistic handcrafted papier-mâché: visible layered fibers, matte paper, gently irregular edges, credible folds and contact shadows. Simplify architecture so it supports the characters. Material texture can be tactile while motion remains smooth. Avoid changing to generic glossy cartoon art because a default provider preset happens to use it.

Establish character identity, anatomy/proportions, wardrobe, scale, paper palette and light direction using approved references. Track references and hashes. Build only views required by the storyboard: front, relevant three-quarter, side/profile and back as needed, plus transitions that must be visible. Do not generate a whole angle catalog without a scene need. A view matrix records required, available, missing and reviewed states, including hands, head expressions and occluded shoulders.

Keep separate rear arm, torso, near arm, head/neck, upper/lower limb, hands and feet where articulation needs them; additional cuts are a means, not a quota. Keep global coordinates, transparent crop bounds, pivots, scale, attachment joints and z-order in a per-view rig manifest. Preserve left/right anatomical identity separately from screen near/far. Do not mirror printed clothing, asymmetrical hands, noses, logos or camera-specific shoulders blindly. Whole heads are a practical default when small face implants repeatedly drift; keep head/neck contact consistent.

Lock face construction separately for each cast member. Preserve distinguishing features and prop scale at every angle.

## Fit, articulation and silhouette review

Regardless of the asset method, inspect the neutral full-body silhouette before motion. Arms should hang naturally with correctly facing palms/elbows, not reversed or rotated outward. Draw order follows the view: rear arm → torso → front arm. Maintain that relationship through poses, with explicit view/state changes when needed. Review shoulders and clothing overlap at their limits.

Place true hips inside the pelvis, knees in the trouser knee region and ankles at shoe attachment points. Rigidly rotating a calf does not fix a thigh that never bends at the hip. For cutout trousers, use a continuous garment skin or concealed overlapping native cloth cuts so the pelvis, thigh and calf bend coherently. Bind deformation to actual bones and blend narrowly around joints; do not independently stretch widths or expose triangular holes. Add hidden art/joint covers where necessary, rather than moving joints to hide missing pixels.

Use reach-limited two-bone IK with explicit bend direction per view. Unreachable targets must trigger a placement/stride adjustment, not dislocated joints. Keep hips/knees/ankles and their underlying garment geometry aligned. Check hands against references: palm orientation, thumb side, finger anatomy, grip contact, wrists and elbow bend. Check feet for correct shoe orientation, ankle placement and sole contact.

Gait: mark heel strike, load/stance, passing, toe-off, swing and settle. Lock planted feet in world coordinates; root travel must not create sliding. Account for rotated sole support and heel/toe roll. Review pelvis weight shift, knee direction, stride reach, opposite arm swing and stable final stance. Humans vary; do not encode one knee-angle threshold as universal proof. Review sitting, standing, reaching and prop handoffs only when the scene uses them.

## Layered scenery

Separate what the shot needs: outside/window, rear wall and art/signage, midground furniture, desk top/near and far supports, chair seat/back/legs, foreground occluders, interactive papers, contact shadows, practical lights and light masks. A flat plate is valid for a static plane; interactive/parallax elements need independent layers.

Align every chair, desk and window to the same horizon, vanishing points, floor and camera. Check leg contacts, chair scale, occlusion and shadows rather than only checking character arms. Use restrained background art and a correctly spelled brand sign where requested. Render exact text and official logo artwork as controlled layers instead of relying on generated lettering. Signs and props inherit the world's perspective, not the caption plane.

Asset records include source/job ID, local path/hash, dimensions/alpha, directional view, provenance, usage restrictions and acceptance state. Keep credentials and private account artifacts outside reusable packages.

## Minimum rig record when using separated parts

Use the chosen engine's native schema if it already works. Otherwise record a view's `design_size`, `master_file`, `master_sha256`, `parts` (file/hash, native crop box, pivot, anatomical side, z-order, attachment), `joints` in master coordinates, `bones` with rest lengths and bend directions, `sole/contact` data, and required hand/head states. Keep local rig, world and screen coordinates distinct; one master pixel is not one screen pixel after camera scale. Save fit changes as transforms/coordinates, not destructive resizes of the only original. Do not add a new manifest solely to duplicate an engine's existing authority.

## Text as part of staging

Plan each text element with exact copy, role (world sign, evidence label, title, spoken caption or CTA), source interval, anchor/plane, allowed bounds, hierarchy and entrance/exit. Shorten on-screen labels without changing meaning. Keep one dominant reading task at a time; captions, a meme's embedded text and an evidence paragraph must not compete. Review spelling, line breaks, contrasts and reading time at phone scale. Keep essential actions and text away from the current platform UI; measure the actual layout rather than blindly assuming one permanent safe-zone percentage. Use quiet holds where comprehension requires them, then trim only redundant time.
