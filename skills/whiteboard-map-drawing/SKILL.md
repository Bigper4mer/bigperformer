---
name: whiteboard-map-drawing
description: 'Use when a video needs a map drawn on the whiteboard: a place located, a region filled in, a route or a shape that draws itself between real places, labels and a camera that travels, all on the words of the narration.'
metadata:
  title: Whiteboard Map Drawing
  version: '1'
---

# Whiteboard Map Drawing

How to draw a map on the whiteboard: a real map underneath, and on top of it the outlines, fills, routes, shapes and labels drawn as if by a pen and a marker, on the words of the narration.

**How the map looks is not decided here.** Colours, line, labels, texture and what the base map shows are in the section "Map style" of the workspace instructions, with the colours and fonts of the workspace panel. Read it before writing a line of code and follow it; this skill is only how to build what it describes.

## Before you start

- `whiteboard.define` takes the person's own words asking for it as `personRequest`, and refuses without them. This skill being on is not that request, and words the person did not say are never written there.
  - If the person's message asks for a map, those words are the request.
  - If it does not, ask once for the whole video, naming every map it needs: "this video needs three maps — where the triangle is, the route of the flight, the shipping lanes. Shall I draw them on the whiteboard?" Their answer is the request for all of them.
  - Until the answer, a place is a name and a year on screen.
- Call `agent.task` with `whiteboard`: its guide is how a whiteboard is programmed, and it wins over anything here about the mechanics.
- A map needs the network for its tiles, in the preview and in the export. Say so to the person.

## 1. Decide what the map is for

One map, one idea. Before building, write in one line what the viewer must take from it:

- **where** — a place located in the world: start wide enough to recognise the continent, end on the place;
- **which** — one region among its neighbours: the region filled, the rest quiet;
- **from where to where** — a route that grows with the sentence;
- **how big** — an area drawn between real places: a triangle, a radius, a border;
- **how many, where** — points appearing on a map, one per event.

A map that tries two of these is two maps, one after the other, on the same base.

Then take from the transcript (`transcript.get`) the time of every word that names a place. Every stroke below starts on one of those words.

## 2. The base map

A whiteboard with `canvas: "map"`. The code is the body of `draw(map, frame)`.

- Set the style and add sources and layers inside `map.once('setup', ...)`, and wait for `style.load` before touching layers.
- Start from the plainest style (`map.style('positron')`) and strip it down to what "Map style" asks for. Go through `map.map.getStyle().layers` and decide by type, so it works on any style:
  - `symbol` layers are the base map's own labels and icons: hide them (`setLayoutProperty(id, 'visibility', 'none')`). The labels of this channel are drawn by you.
  - `line` layers: hide roads, rails, paths and waterways; keep only country borders, in the colour, width and opacity of the style.
  - `fill` layers: water takes the water colour; parks, land use and buildings are hidden.
  - the `background` layer takes the land colour.
- North is up and the map is flat: `bearing: 0`, `pitch: 0`, unless "Map style" says otherwise.
- Look at the stripped base alone (`whiteboard.preview`) before drawing on it. A base that still shows a road or a city name is not ready.

## 3. Drawing on the map

Everything drawn by hand goes on `map.ctx`, the 2D canvas over the map. A point on the map becomes pixels with `map.map.project([lng, lat])`, for the camera you set in this same frame — so project again on every frame, after `jumpTo`.

**A line draws itself.** Build the path in pixels, measure its length, and stroke only the part that `frame.t` has reached: `setLineDash([length * k, length])`, with `k` from 0 to 1 between the start word and the end word. Never fade a line in and never scale it up.

**It is drawn by a hand.** Move each point of the path sideways by a small amount from `frame.noise`, up to the control "Line wobble", and let the end of a closed shape overshoot its start by a few pixels. Feed the noise with the point's position along the path, never with `frame.t`, so the line stays the same line on every frame. With the control "Redrawn poses" on, add `Math.floor(frame.t * 6)` to the noise input: the line is redrawn six times a second, like a drawing that was photographed pose by pose.

**Speed.** A line travels at about the control "Draw speed", and a long one is capped at the length of the sentence that describes it. The pen is in one place: two things never draw at once.

What to draw:

- **An outline of a country or a state.** `map.regions('Bermuda', 'US-FL')` answers its GeoJSON. Project the coordinates of its rings and stroke them as above. After projecting, drop every point closer than 2 pixels to the previous one: a coastline has thousands of points and a pen does not follow each of them.
- **A fill.** Close the same path and fill it in the colour and opacity of "Map style", with `globalCompositeOperation = 'multiply'` so the paper and the borders show through like marker ink. The fill arrives after the outline has closed, as a wipe along the direction the outline was drawn, or as hatching: parallel strokes, a few degrees off each other, drawn one after the other.
- **A shape between places** (a triangle, a corridor). One side at a time, each starting on the word that names the place it leaves from. The corner gets its dot and its label as the line arrives there.
- **A route.** From the first place to the fraction of the way `frame.t` has reached, with a dot at the start, a dot at the moving tip and a dot at the end once it arrives. Over a long distance, draw it along the great circle (interpolate on the sphere, then project each point), not a straight line on the screen: on a map of an ocean the difference is seen.
- **A point.** A dot that lands with a small ring opening around it, on the word. Many points arrive in the order of the story, not all at once.
- **An area of uncertainty** (a search area, a range). A circle or an ellipse drawn by hand, around the place, on the word.

## 4. Labels

- A label that **sits still** — the title of the map, a year, a distance, a caption — is a `text.basic` clip over the whiteboard, in the fonts of the workspace, so the person can retype it.
- A label that **travels with the map** — a country, a sea, a city the camera moves past — is drawn by the code on `map.ctx` at the place (`map.map.project`), in the font, case and size of "Map style". Check in `whiteboard.preview` that it came out in that font; if the canvas fell back to another one, hold the camera still while the label is up and use a `text.basic` clip instead.
- A label is written just after the thing it names is drawn, and never sits over a line or a coast: offset it to the side with more empty map.
- Few labels. Only the places the voice names, plus one that says where in the world this is.

## 5. The camera

Every frame calls `map.map.jumpTo({ center, zoom, bearing, pitch })` with values computed from `frame.t`. Never `flyTo`, `easeTo` or an animated `fitBounds`: they run on a clock of their own and the export will not match the preview.

- For a view that fits a set of places, `map.map.cameraForBounds(bounds)` answers the camera without moving; add a margin so nothing touches the edge and there is room for the labels.
- Interpolate between two cameras yourself, with an ease in and out. On a long trip, pull the zoom out in the middle and back in on arrival.
- Open wide enough for the viewer to know where in the world this is, then go in. A map that opens already close is a shape, not a place.
- One move at a time: while the camera travels, nothing is drawn; while something is drawn, the camera drifts by a percent or two at most.
- The camera of the editor (`camera.main`) stays out of it: a zoom there enlarges pixels, a zoom in the map draws a sharper map. Move inside the map.

## 6. Controls

Declare what the person will want to tune, and read every one in the code: the land, water, ink and accent colours (with the values of "Map style" as defaults), the line thickness, and the controls of this skill. A change of colour by the person must not need a new whiteboard.

## 7. Placing it

- A full-frame map is the ground of its scene: the project's size, at `x: 0, y: 0`, on the lowest picture row. Cut-outs, text and marks sit on the rows above it.
- The paper grain and the print texture of the channel go over the map like over everything else, so it belongs to the same collage.
- One whiteboard per map idea; the same base and the same code style across all the maps of a video, so they read as one map seen several times.
- Look at it before placing it: `whiteboard.preview` over the whole duration.

## Honesty

- Places are where they are: take coordinates from a source, not from memory, and check each drawn point against the base map before hiding its labels.
- A boundary that is only a convention — an area with no official limits, a disputed border, an approximate route — is drawn as such: a dashed or hand-drawn line and, where it matters, a small label ("approximate").
- A route that is not known is not drawn as known.

## Check

`whiteboard.preview` and `frame.sheet` across the map:

- the base shows nothing the style did not ask for — no road, no stray label, no icon;
- every dot is on its real place and every label names the right thing;
- each line starts on its word and finishes before its sentence ends, and only one thing is being drawn at any moment;
- the lines do not shiver unless "Redrawn poses" is on;
- the labels are readable, in the channel's fonts, and clear of the lines;
- the first frame tells where in the world this is.

Then `document.check`. Tell the person which controls each map has, and that the export needs an internet connection.
