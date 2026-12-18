---
name: vox-style-editing
description: 'Use when a narrated documentary is cut and edited in the Vox look: scene separation on the voice, paper-collage compositions with newspaper cut-outs, bold typography and motion graphics (labels, numbers, charts, hand-drawn marks, camera moves).'
metadata:
  title: Vox Style Editing
  version: '2'
---

# Vox Style Editing

How to separate the scenes and edit a documentary in the Vox style: a paper collage of newspaper cut-outs, strong typography and motion graphics that explain. The narration drives everything; each thing on screen is there because of what is being said at that moment.

Colours, fonts and the style of the images come from the workspace instructions and panel. Where they say something different, they win. For the mechanics of curves, camera, 3D turns and counters, read the skill `motion-graphics-pro` as well; on style, this one wins.

## 1. Start only when everything is ok

Editing starts only when the project holds:

- the approved script (`context.list`, `context.read` on `script.md`);
- the final voice audio;
- the images (`asset.list`).

If something is missing, stop and say what. Do not assemble on estimated timing, and do not generate images, voice or sound on your own: it costs money and is done only when the person asks.

Work as a single agent. Call other agents or split the scenes among several only when the person asks for it in their own words.

## 2. Scene separation

1. Transcribe the voice (`asset.transcribe`, `transcript.get`). The time of each word comes from there, never from an estimate.
2. Mark the scenes on the ruler (`marker.add`), one per beat of the script: hook, the question (the title scene), context, each block of the explanation, the turn, what it changes, close. Give each a short name that says what it is.
3. The line between two scenes falls on a pause of the voice, an instant before speech resumes.
4. A scene lasts 8 to 25 seconds. Inside it, something changes on screen at least as often as the control "Visual change every", and each change lands on the word that names it.
5. An image clip never crosses a scene line. Only audio does.

Show the scene list (name, from where to where, what appears) in a few lines and go on to the assembly without waiting for an answer.

## 3. The collage table

Each scene is a table seen from above, with papers stacked on it. Rows, from top to bottom:

1. camera (`camera.main`)
2. text
3. drawn marks: circles, highlighter strokes, arrows, label lines
4. cut-outs, from the nearest to the farthest
5. background photo or document, when there is one
6. the paper: a plain ground in the paper colour, with texture
7. voice
8. sound effects, in two rows
9. music

Read the rows with `scene.get` before creating clips.

- **The ground is never empty and never pure white.** It is paper (the workspace paper colour), black or the accent colour, always with texture. Change the ground between scenes to mark a change of subject.
- **The accent colour is the only vivid colour.** Background photos are black and white or desaturated; the accent shows on the highlighter stroke, on the word that matters, on the bar of the chart that is the point.
- **Few elements, large.** A main cut-out takes 55 to 80 % of the frame height. Leave air around it for the text.
- **Nothing floats without a reason.** Cut-outs have a short soft shadow underneath, like paper on paper, and sit slightly crooked, up to the control "Cut-out tilt", each to a different side.

## 4. Newspaper cut-outs

- Every cut-out has the white border of scissor-cut paper around it. It already comes in the image. If an image arrived without the border, add it with `outline.set`, white, at the width of the control "Paper outline", and tell the person.
- An image with a defect (wrong anatomy, a border eaten by the cut-out, a look different from the others) is redone, not disguised. Say which one.
- **Paper thrown on the table entrance**: it arrives from 108 % to 100 %, turning from about 6° to its resting angle, in 6 to 8 frames, decelerating. Or it slides in from the nearest edge, about 6 % of the frame, with a slight overshoot.
- Several cut-outs enter one at a time, 2 to 4 frames apart, in the order the voice names them.
- With the control "Stepped animation" on, the cut-outs move on twos (`hold` keyframes every 2 frames), like stop motion. Text and camera stay smooth.
- Depth: cut-out and background travel at slightly different speeds when the camera moves.
- To swap someone's pose, keep the body size: compare the head in the two images and adjust the scale.

## 5. Typography

Text is half of the style. Fonts and colours come from the workspace panel.

- **Key word**: upper case, title font, dark ink over a band in the accent colour (`background.enabled`), like a highlighter stroke. One per sentence, four words at most, arriving on the word as it is said (`text.wordTiming`, `text.animate`).
- **Video title**: the question of the script, in two or three large lines, one word in the accent colour. It appears in the question scene.
- **Label of a thing** (name, place, year): support font, small, tied to what it names by a thin line. Work out where the tip of the line lands before placing it.
- **Number**: the biggest element on screen, with a small label under it. A number that counts up is a `text.counter` clip.
- **Quote**: the words on screen as they are read, with who said it and when.
- At most two families and three sizes in the whole video. The text says only what the voice says: no date, name or number the narration does not contain.
- Hold each text for its reading time (about three words per second) plus its entrance, never less than 1.2 s. Inside the middle 90 % of the frame and off the faces of the cut-outs.

## 6. Motion graphics

One idea per graphic. Before building, see what already exists: `block.list` and `block.apply` for a lower third, a title, a quote and a stat.

- **Hand-drawn marks**: a circle around what matters, a highlighter stroke under a line of a document, an arrow from one thing to another, an X over what fell. They are stickers (`sticker.define`) with a colour control, that draw themselves on the word (revealed through a mask, `mask.add`), in 8 to 12 frames.
- **Chart**: one chart, one comparison. Bars grow from the baseline (anchor y 100, `scale.y` from 0), lines draw from left to right, in the order of the speech. Only the bar that is the point takes the accent colour; the rest is grey.
- **Comparison**: two cut-outs side by side, each with its label underneath, entering one at a time.
- **Timeline**: a thin line with the years, advancing as the voice moves on; the cut-out of each period lands above its year.
- **Document**: the whole page as a paper on the table, the camera pushes in and the highlighter passes over the line the voice reads.
- **Map**: when the story changes place. A real map is a whiteboard, and the editor takes a whiteboard only on the person's own request. So ask ("this part needs a map, shall I build it?"); until the answer, the place is a name and a year on screen.
- A graphic that repeats (the label, the channel's lower third) is built once, saved with `preset.create`, and reapplied.

Movement: nothing moves linearly. Entrances of 8 to 14 frames decelerating, shorter exits accelerating, short distances (4 to 8 % of the frame) together with opacity. Every graphic has an exit. Nothing loops.

## 7. Camera

A `camera.main` clip on the top row frames everything below it.

- **Never still**: while the scene holds, it pushes in slowly, by the control "Camera push".
- **Pull back to reveal**: start close on a detail (zoom 130 to 160) and open to 100 as the pieces arrive.
- **Punch in on the point**: when the number or the key word lands, 100 to 115–125 in 6 to 8 frames, aimed at it.
- **Travel through the cut**: to leave a scene, dive into the accent colour, accelerating; on the cut, the next scene starts already in motion and settles at 100.
- One move at a time: while the camera travels, the pieces hold.

Check the frame at the peak of every zoom (`frame.snapshot`): a zoom aimed a little off shows an empty corner.

## 8. Cuts and transitions

Almost everything is a hard cut on the voice or the camera travelling through the cut. At most two kinds of transition in the whole video (`transition.list`), and only at a change of block.

## 9. Sound

- The voice leads. Music stays under it and is lowered while someone speaks (`audio.duck`). Silence at the turn.
- Effects are paper and newsroom sounds: paper thrown down, scissors, a pen stroke, a stamp, a camera shutter, a typewriter, plus whoosh and pop. Each on a visible event, quieter than the voice.
- Density follows the control "Sound effects per minute". Two sounds never overlap on the same row: alternate between the two.
- Use the sounds in the workspace assets. If there are none, say which are missing.

## 10. Honesty

This is a documentary. A generated image is an illustration, not evidence.

- Never present a generated image as a real photograph of an event or of a real person. For a real person and a real event, use an archive photograph with a free licence and credit, or illustrate the idea with an object, a place, a map or a number.
- Numbers, dates and quotes on screen are the ones the narration says.

## 11. Check before saying it is done

- Look at real frames: `frame.sheet` across each scene.
- Look for: a cut-out without its paper border, text that is hard to read or sits over a face, a stretch that stays still beyond the control "Visual change every", a clip crossing a scene line, an instant with no ground, an entrance that has not finished before the cut, a label pointing at the wrong place.
- Run `document.check` until there are no errors.
- Pick the project cover (`project.setCover`) on a frame that shows what the video is.
- Say what was done, scene by scene, and what was not checked.
