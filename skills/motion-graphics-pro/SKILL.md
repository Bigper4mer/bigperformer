---
name: motion-graphics-pro
description: 'Use when the person asks for motion graphics: animated titles, kinetic typography, lower thirds, stat and chart reveals, cards turning in 3D, camera moves, masks and designed transitions that should look made by a motion designer.'
metadata:
  title: Motion Graphics Pro
  version: '3'
---

# Motion Graphics Pro

Motion graphics that read as designed, not as presets stacked on a clip. Everything here is done
with the editor's own tools; this skill is the judgement about how.

## Before animating anything

1. Read what the video is for: `context.list` and `context.read` for a script or brief, then
   `scene.list` and `element.list` for what is already on the timeline.
2. Read the workspace's controls in the brief — title font, colours, where things sit. They win
   over every default below.
3. Decide **one idea per graphic**: what is the single thing the viewer should read? Write that
   down in your answer before you build. A graphic that says two things says neither.

## Type

- At most two families and three sizes in a whole video. Size is hierarchy: the number is big, its
  label is small, nothing is medium.
- A line of on-screen text is read at about three words per second. Hold it for that long **plus**
  the time its entrance takes, and never less than 1.2 s.
- Kinetic typography follows the voice: `caption.wordTiming` or `text.wordTiming` puts each word
  on the moment it is said, and `text.animate` gives the words their entrance. Emphasise one word
  per sentence — bigger, the accent colour, or held a beat longer. Never all of them.
- Keep text inside the middle 90 % of the frame, and inside the middle 80 % on vertical video,
  where the platform's own buttons sit over the edges.

## Movement

Read `references/easing.md` before setting curves. The short version:

- **Nothing moves linearly.** An entrance decelerates (ease-out), an exit accelerates (ease-in), a
  move between two places does both. Set them with `keyframe.easing` or shape them with
  `keyframe.bezier`.
- Entrances are 8–14 frames, exits are shorter (6–10). A long, slow entrance reads as lag.
- **Offset, do not synchronise.** When several things enter, stagger them by 2–4 frames in reading
  order (`keyframe.moveMany`). The stagger is what makes it look designed.
- Move things a short distance: 4–8 % of the frame, with opacity. A title that flies across the
  whole frame is a slide deck.
- Give every graphic an exit. A graphic that is simply cut off looks unfinished.
- Animate position, scale, rotation, the 3D turns and opacity. Animating width or font size re-flows the text
  on every frame and looks like a bug.

## What to build with

- A lower third, a title, a quote or a stat: start from `block.list` and `block.apply`, then
  restyle. Do not hand-build what a block already arranges.
- When you do build one, every piece that sits on a plate is created with `inFrontOf` naming the
  plate.
- A recurring graphic (the channel's lower third, a subscribe bump): build it once, save it with
  `preset.create`, and apply the preset everywhere after.
- An icon, a badge, an arrow, a chart: a sticker (`sticker.define`), with controls for what the
  person will want to tune — colour, the number, the label. Draw it in SVG; animate its controls
  and its transform with keyframes.
- A reveal through a shape: `mask.add` on the clip, then keyframe the mask (`mask.setPoints`).
- A transition that is part of the design: `transition.list` first. Write a new one with
  `shader.define` only when no listed one is the idea, and use at most two different transitions
  in a video.

## Depth: turning things in 3D

Every clip turns in space: `rotateX` tips it towards the viewer or away, `rotateY` swings it like
a door, and `perspective` (1200 until you set it) is how far the eye is — lower is more violent,
higher is flatter. Depth is what separates a designed piece from a slide, so use it on purpose:

- **A flip is an entrance.** A card, a word or a plate arrives from 90° — edge-on, invisible —
  to its resting angle: `rotateX` from -90 for something falling into place, `rotateY` from 90
  for something swinging in. Ease out, 12–16 frames, with a stagger between pieces.
- **The hinge is the `anchor`.** A panel that falls forward hinges on its bottom edge (anchor y
  100), a door on its side (anchor x 0 or 100). The same flip around the centre is weaker.
- **Rest at an angle, not flat.** Cards side by side read as a space when the outer ones stay
  turned 20–30° towards the middle one. Past 35° the words on them stop being readable.
- **What turns together is one picture.** A card is a plate and its words; turned one by one, each
  about its own centre, they come apart. Nest them first (`element.compound`) and turn the
  compound. Its box is the frame, so its `anchor` is the card's centre as a percentage of the frame.
- **A floor makes a stage.** A grid or a plate laid down with `rotateX` near 70 and its anchor at
  the bottom, low in the frame and faint, gives everything above it a place to stand.
- Never animate `perspective` for its own sake, and never leave text past 90° — it is its back.

## The camera

A `camera.main` clip frames every row **below** its own, as one picture: `zoom` (100 is the film
as authored), `x` and `y` (where it looks, in frame pixels from the centre), `rotation` (a dutch
angle). One camera for the whole piece, on the top row; anything that must not move with it — a
logo, a caption — goes on a row above the camera.

The camera is what makes separate graphics one piece of film:

- **Never still.** While a graphic holds, the camera pushes in a little, linearly — 100 to
  104–108 over the hold. It is the difference between a frame and a shot.
- **Pull back to reveal.** Open close on a detail (zoom 130–160, aimed at it) and ease out to 100
  as the pieces arrive: the viewer discovers the layout instead of being handed it.
- **Punch in on the point.** When the number lands, 100 to 115–125 in 6–8 frames, ease-out, aimed
  at the number.
- **Travel through the cut.** To leave a section, zoom into its accent — the word or the bar in
  the accent colour — accelerating (ease-in) to 300 % or more, aimed at it with `x` and `y`. On
  the cut, jump with a `hold` keyframe to the next section already zoomed out or in, and ease out
  to 100. Two graphics become one move, and no transition is needed.
- **A dutch angle is a spice.** 3–6° at the start of a section, eased back to 0 as it settles.
- **One move at a time.** While the camera travels, the pieces under it hold; while the pieces
  enter, the camera only drifts. Both at once is noise.

Aim before you zoom: to put a point of the frame in the centre, `x` is its distance right of the
frame's centre and `y` its distance below it. Check the frame at the peak of every zoom
(`frame.snapshot`) — a zoom aimed a little off shows an empty corner.

## The whiteboard: what clips cannot do

A whiteboard is a canvas you program in JavaScript, one frame at a time. Clips, stickers and
keyframes are for things a person will click, retype and retime; the whiteboard is for pictures
made of **many things moving on their own** — and that is where a motion piece gets its
atmosphere:

- a field of particles, dust or light drifting behind the type
- lines that flow, a grid that ripples, a pattern that grows
- a swarm settling into a shape, confetti on the number that lands
- a chart with hundreds of points, a map (`canvas: "map"`) with a route and regions

The editor takes a whiteboard only on the person's own request — `whiteboard.define` carries their
words as `personRequest` and refuses without them, and this skill being on is not that request.
So offer it — "a particle field behind the titles would lift this; shall I program it on the
whiteboard?" — and build it when they say yes, with their words.

Call `agent.task` with `whiteboard` for the contract. For a motion piece:

- **Everything is a function of `frame.t`.** Each particle's place comes from `t` and its own
  `frame.random(i)`; nothing is remembered between frames, so the export matches the preview.
- **It is the background, not the subject.** Low contrast, slow, in the palette; the words stay
  `text.basic` clips in front of it. Put the whiteboard's clip on the lowest row.
- **Controls for what a person tunes**: the colours, the density, the speed. Keyframe a control
  to make the field react — the density swelling as the number lands.
- Under the camera it gains depth for free: the camera frames every row below it, the whiteboard
  included.
- Look at it before placing it (`whiteboard.preview`).

## Numbers and charts

- A number that counts is a `text.counter` clip: `counter.from`, `counter.to`, a `counter.suffix`
  such as `%`, and it counts over its own length and **holds** at the end. Do not fake it with a
  row of text clips.
- One chart, one comparison. Highlight the bar that is the point with the accent colour and leave
  the rest grey.
- Bars grow from their baseline (anchor y 100, `scale.y` from 0), lines draw left to right, in
  the order the voice mentions them.

## Check your work

After each graphic, look at it: `frame.sheet` across its duration shows the entrance, the hold and
the exit in one image; `frame.snapshot` at the hold shows whether it reads. Then `document.check`.
Fix what you see before moving on — text over a face, a word cut by the frame, an entrance that
has not finished when the cut comes.
