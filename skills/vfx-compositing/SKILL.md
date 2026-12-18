---
name: vfx-compositing
description: "Use this skill to integrate foreground and background plates."
---

# Integrate foreground and background plates

Start from the current brief and available source files. Identify what is approved and what may change. Ask only for missing inputs that affect the result.

## Method

1. Match lens distortion, perspective, shutter and light direction.
2. Track before masking, restore occlusions and add contact shadows.
3. Match grain after compositing.
4. Inspect edges on bright and dark backgrounds.

## Deliverable

Return an edit decision with source timecodes, action, reason and verification. Distinguish an untested recommendation from a change verified against the export.

Preserve originals. Obtain approval before spending money, distributing files or publishing.


When the user selects an already generated version, identify and download that exact output before creating another job. Inspect the actual dimensions, cadence, gesture range and settings; a thumbnail alone does not establish which version was selected.

Keep each moving face, hand and torso region continuous. A face-only patch over a held lower body can create a seam when a gesture crosses the patch edge. Inspect the gesture's full extent, then use a continuous generated upper-body region or an appropriate tracked/masked composite. Do not silently freeze or crop away the requested performance to hide the join. Preserve adjacent people and accepted source timing; disclose any necessary editorial substitutions.

If a cropped mouth overlay is rejected for distortion, return to the selected full-frame performance; do not keep refining the rejected crop by default. Diagnose audio timing separately. Replace the complete affected performance only when required and authorized.

For background glitches, a continuous full-subject matte over a new clean plate can preserve a good performance. A background replacement cannot repair a deformation inside the blazer or body: restore clean subject pixels or repair that affected performance separately. Inspect the entire contour, hands, lapels, chair and right-side region on consecutive affected frames plus neighboring cuts; check halos, rectangular mask edges, chatter and foreground occlusion.

For an opaque logo box, derive transparency from the approved artwork while preserving intentional white details. Use the requested stroke or rounded backing for contrast, and inspect alpha edges on light and dark backgrounds. Do not redraw the mark with a generator.


For each screen, card, folder, placard, or logo replacement, record:

- the real outer tracking quad
- the desired inner content quad
- the reference frame and active range
- whether the border/bezel belongs to the source plate
- foreground occluders and expected motion blur

Track high-contrast features on the physical plane, then map the insert into the inner content quad. For a phone, the replacement belongs inside the actual glass. Preserve the real bezel, notch, and perspective; do not add a second generated frame or artificial internal border.


Screen content should be rigid in stabilized screen space while inheriting the device's picture-space motion. If the phone bounces, the insert must move through the same homography; an independent screen animation or fixed overlay will visibly drift.

For interface animation, animate internal content only when it is intentional and does not fight the plate's movement. A static interface attached correctly to a moving phone is preferable to unsynchronized scrolling or bouncing.

If independent per-frame plane solves cause chatter, track sequentially with forward-backward feature checks and a robust plane fit, then smooth the corner/transform trajectory before the full render. A seven-frame local quadratic smoother worked in the Casefile Cinema episode; choose its window against actual motion rather than imposing it universally. Measure residuals and corner acceleration, keep occlusion mattes independent and inspect native-rate motion. Low reprojection error alone does not prove temporal stability.


Numerical tracking metrics are necessary but insufficient. Require:

- finite, convex, consistently wound quads for every active frame
- reprojection/inlier metrics within the package contract
- native-rate or dense 10–15 FPS full-context sheets
- stabilized-space sheets at tighter sampling around difficult edges
- close crops of all four corners at representative start, peak, and end frames
- explicit containment checks showing insert corners remain inside the bezel or paper edge
- visual checks for halos, seams, double borders, overshoot, texture mismatch, occlusion errors, and logo drift

When a user identifies a bad frame, inspect neighboring frames at a higher sampling rate before changing the transform. Fix the physical plane or content geometry, rerender the affected shot, and rerun both the targeted audit and regressions for previously approved screens.


Do not ask a video or image generator to produce authoritative UI copy, statistics, qualifiers, URLs, certifications, or logos. Generate or preserve the physical scene, then composite exact approved artwork and words. Neutral placeholders are acceptable only during picture development and must not survive final delivery.
