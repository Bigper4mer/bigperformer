# three-beat launch

This timing study describes a short procurement brand film that moves from live-action procurement footage into a modular animated interface and a stylized space sequence. The durations, tools, and measurements below describe this production. Choose them afresh for a different brief.

## Editorial example

The delivered timeline is 720 frames at 2997/125 fps, about 30.03 seconds. These landmarks use half-open **output** frame ranges. The project keeps reference frame numbers separately in `timing.js`.

| Output frames | Main action | Secondary action to check |
| --- | --- | --- |
| `[0, 80)` | Three footage cuts establish the working environment under a diagonal train of cubes | Stagger the upper masks and individual words. Track cube spacing through the settle. |
| `[80, 132)` | Stepped tiles take over. The first wordmark gives way to a solo cube | Animate the face cells in groups and advance legible side text inside a mask. |
| `[132, 204)` | Desk details lead into a buying brief | Pin Foley to the visible handling and delay the UI camera move until the response begins. |
| `[204, 388)` | presenter, site plan, and a two-person exchange ground the story | Protect the contact point or cut above malformed hands. Leave time to read the lower third. |
| `[388, 448)` | Rocket launch and bank | Track the cockpit expression, nozzle, engine, and exhaust from the same motion. Give the controller contact its own cue. |
| `[448, 556)` | The sourcing question and supplier comparison lead into the tile transition | Give the text its own stagger. Finish the card scroll before emphasizing the tile contacts. |
| `[556, 720)` | A tile field gives way to the CTA and the official mark | Count the fully readable hold after the final reveal. |

## What changed the result

- **Motion reference audit.** Compare the reference, current edit, and revision at matched editorial frames. The useful corrections were staggered slats, a shared cube path, grouped face flips, clipped side copy, distinct press/response/camera timing, and row-by-row tile landings. For animation notes, state what moved, what looked wrong, and which transform, mask, or interval changed. See `qa/v012-reference-motion-audit.md`.
- **Footage replacement.** Plan coverage by in-point, handles, crop, output slot, and editorial purpose. Test a complete sequence before replacing more footage. Keep proof footage visually consistent across the depot, desk, and team shots. Conform generated plates against the delivery clock after checking what the provider actually returned. See `review/seedance-recut-v001/recut-qa.json`.
- **Sound choreography.** Pause or soften an accent when a suggested contact is absent in the delivered plate. Shape separate thrust and moving air from the exported rocket trajectory and use a quieter bed through reading holds. In this mix, integrated loudness was already near −14 LUFS before the repair. Balancing local segments reduced the middle 80% momentary level span from 10.1 to 7.8 LU and near-ceiling 100 ms blocks from 31 to 9. The finished AAC measured −14.14 LUFS and −1.57 dBTP. Those figures describe the change, while playback establishes whether the accents feel right. See `qa/v007-audio-intent-audit.md`, `review/rocket-choreography-v009/rocket-motion.json`, and `review/seedance-remix-v001/mix-qa.json`.
- **Cockpit reaction.** A reference-derived expression still, short recoil, curved inner mask, and soft jacket fade were enough for the launch beat. The wide-cut repair conformed the existing keyframe-bounded segment, compared decoded frame hashes outside it, and matched audio packet payloads and timing. The face remains inside the glass while the rocket banks. See `review/rocket-eric-v001/composite.py` and `review/rocket-eric-v001/cockpit-preview.jpg`.
- **Full-bleed portrait.** The inset layout and the full-bleed version are different editorial treatments. The selected full-bleed pass fills the 1080 × 1920 frame, cuts between face crops in the desk exchange, and reframes the rocket independently. The wide launch prompt was disabled for the affected SVG frames before overlaying the readable portrait title. Check both sides of that insert for a one-frame jump and check the closing card for duplicate wide lettering. See `review/rocket-eric-v001/portrait.py` and `review/rocket-eric-v001/launch-portrait.mjs`.
- **Centering and placement.** The centered pass moved type and the end mark onto the centerline and anchored the rocket crop to the host's canopy pose. The first Instagram export selected Reels because the brief named only the platform. The user's aspect-ratio correction led to a 1080 × 1350 Feed cut, reframed shot by shot and checked for stray landscape text. Carry the exact placement and framing into the brief before encoding. The 4:5 output was probed at 30 fps, fully decoded, and verified against the accepted audio packets and timed captions.

## Reuse checklist

1. Put the approved source file and its time base at the top of the existing job record. Decide which components should be native motion, sourced footage, or generated plates.
2. Add one measurable picture event per key sound or track, such as controller contact, visible ignition, peak bank, readable text, or first fully visible mark. Mark intentional silent holds.
3. Render one representative wide or vertical canary for the difficult transition. Review the affected frames and neighboring frames, then check the complete final export and compare any streams or captions intended to copy exactly.
4. For an authorized upload, reuse an approved cover and truthful metadata, confirm the exact encoded release derivative, and verify the saved platform status. Keep optimization scores separate from actual viewer performance.
