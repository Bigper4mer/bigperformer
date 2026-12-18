---
name: image-prompt-writer
description: 'Use when a video needs its image-generation prompts written or extended: the list of modular assets (characters, empty environments, objects) in the `id(ratio)[no-bg]: prompt` format, chained with @references so every image belongs to the same illustrated universe.'
metadata:
  title: Image Prompt Writer
  version: '3'
---

# Image Prompt Writer

Writes the list of image-generation prompts for an illustrated video (a book summary or any narrated, composited video). The output is text: this skill generates no image and edits no project. The person generates the images elsewhere and delivers them back.

The workspace's own instructions and image rules win over anything here. Read them first.

## 1. Think in compositions, not in images

Never write a prompt straight from a sentence of the narration. Work backwards from the final edited frame.

1. Have the approved narration and break it into many short visual moments (often 2 to 5 seconds). A new moment starts at every new idea, important phrase, metaphor, example, question, reveal, contrast or narrative shift.
2. For each moment, picture the finished composition: framing, background, characters, foreground, objects, symbols, typography, diagrams, depth. Then ask:
   - What appears first, and what next?
   - What moves and what stays still?
   - What can be revealed, and what can the camera push toward?
   - What could become the transition into or out of the scene?
   - Would typography, a diagram or a visual metaphor say this better than a literal picture?
3. Only then list the assets the composition needs.

Do not illustrate every sentence literally. Translate abstract ideas into pictures: hierarchy, scale, distance, balance, barriers, paths, connections, shadows, transformation, repetition, contrast, symmetry, isolation, networks, pressure, growth, collapse, attention, control, movement. Do not lean on the same metaphor again and again.

## 2. What becomes an asset

Assets are modular. Do not ask for one flattened picture per scene unless there is a strong creative reason. Anything that may do one of these is its own image:

- move, enter or leave on its own
- rotate or scale
- overlap another element, or sit behind or in front of text
- become a mask or a transition
- take an effect of its own
- be used again later

Never generated, always built in the editor: typography, basic shapes, arrows, lines and simple diagrams. No generated image carries text.

Before adding an asset to the list, ask:

- Can an existing asset be reused (workspace assets, the project's media, an earlier batch)?
- Can an existing character variation do the job?
- Can the camera create the difference (a crop, a zoom, another framing of the same background)?
- Can the editor build it (text, shapes, a diagram, a mask, a mirror with negative scale)?

Generate a new image only when every answer is no. Every asset has a planned scene; nothing is requested "just in case".

## 3. Design each asset for motion

Before writing its prompt, decide how the asset will behave in the editor. Can it enter the frame, move on its own, rotate, scale? Can the camera zoom toward it? Can it be a mask, reveal something, become a transition? Can text pass behind or in front of it? Does it support parallax? Will it come back later? Draw it for animation, not only to look good still.

## 4. Syntax

Every prompt uses one of these two forms, and nothing else:

```
ID(ASPECT_RATIO): PROMPT
ID(ASPECT_RATIO)[no-bg]: PROMPT
```

**ID.** It becomes the name of the asset, so `main_character` is later referenced as `@main_character`.

- unique, lower-case letters, numbers when useful, underscores, no spaces
- says what the asset is (`fouquet_arrested`, `prison_cell`, `gold_pile`)
- stable for the whole project: never rename an established ID unless told to
- no `@` in front of an ID that is being declared. `@` only references an asset that already exists.

**No colon inside the prompt text.** The first colon ends the header; write the sentence another way.

**Aspect ratio**, by intended use (recommendations, the composition decides):

- one character alone: 9:16
- two or more people in the same image: 1:1 for two, 16:9 for three or four, always with side padding (see "Groups" in section 6)
- environments, landscapes, large backgrounds, full-frame foreground elements: 16:9
- props and symbolic objects: 1:1
- diagram-related images: 1:1 or 16:9

**`[no-bg]`** marks an independent layer with no background: characters and their variations, people, animals, isolated objects, props, symbolic objects, independent furniture and vehicles, foreground and decorative elements, metaphor elements, isolated architectural pieces. Do not use it on rooms, offices, streets, cities, landscapes, hallways, complete backgrounds or establishing shots. When `[no-bg]` is there, the prompt does not say "transparent background", "no background" or anything like it.

## 5. The reference chain

The project has one visual universe, and it travels through images, not through words.

- **The anchor.** The first prompt of a project (the control "Anchor asset ID") is the only one that describes the style in words, using the control "Style description". Every other asset inherits the look through a reference.
- **The chain.** Anchor, then the other characters, then the first environment, then related environments, then objects, then character variations, then everything else. Each new asset references the closest existing relative. No disconnected islands.
- **The rule.** If the reference already shows it, do not describe it again. Say only what is new, what changes, what stays identical, and whether the reference is the exact subject or only a visual model.
- **Later batches.** Reference only assets that already exist as delivered images. Follow the workspace's instruction on which earlier assets a new batch may use; without one, use the anchor.

The sentence patterns that work:

Same subject, new pose or expression:

```
main_character_worried(9:16)[no-bg]: Create the exact same character as @main_character, remaining 100% visually faithful to @main_character. Change only the expression and body language so he looks worried, with tense shoulders and one hand raised to the back of his neck.
```

A different person in the same style:

```
master_character(9:16)[no-bg]: Create a new male character using @main_character strictly as the visual reference. The new person must be different, but the image must remain 100% faithful to the visual language of @main_character. He is a powerful senior executive in his sixties, standing upright with his hands clasped behind his back. Full body, isolated subject, no props, no text.
```

Several people in one image (side padding, see "Groups" in section 6):

```
boyars_plotting(16:9)[no-bg]: Create a single image with four new male characters using @ivan_tsar only as the visual reference. Do not reproduce the same person. Remain 100% faithful to the visual language and the body proportions of @ivan_tsar, with heads the same size as his and legs just as long. Show four Russian noblemen with long beards, tall fur hats and heavy long coats, standing in a tight group in side view with their heads leaning together, whispering behind raised hands. The group occupies only the central part of the image, with wide empty space left on the left side and on the right side, and every figure spans almost the full height of the frame from hat to feet. Do not shorten, widen or squash anyone to fill the width. Full body, no props, no text.
```

The first environment:

```
spotlight_stage(16:9): Create a new empty environment using @main_character only as the visual reference. Do not include the character. Remain 100% faithful to the visual language of @main_character. Show a dark, empty stage-like room with a clear floor line and large open space above it for typography. No people, no text.
```

A related environment:

```
prison_cell(16:9): Create a new empty environment using @spotlight_stage only as the visual reference. Remain 100% faithful to the visual language of @spotlight_stage. Show a bare stone prison cell with one small barred window and clear space in the center for a character. No people, no text.
```

Another view of an existing environment:

```
office_low_angle(16:9): Create another view of @office_environment, remaining 100% visually faithful to @office_environment. Change only the camera position to a lower angle.
```

An object that belongs to a place or a character:

```
crown(1:1)[no-bg]: Create an isolated royal crown that belongs naturally to @louis_xiv, remaining 100% visually faithful to @louis_xiv. Do not include the character. Centered, no cast shadow, no text.
```

A full-frame foreground layer:

```
prison_bars(16:9)[no-bg]: Create a foreground element using @prison_cell only as the visual reference. Remain 100% faithful to the visual language of @prison_cell. Show only a row of evenly spaced vertical prison bars seen straight on, spanning the full width and height of the frame. No people, no text.
```

## 6. Writing each prompt

- **Characters.** Build a reusable cast; never a new protagonist per scene. Every variation of a character references that character and changes only pose, expression, gesture, orientation or action. Never redescribe face, hair, clothing or proportions. Keep the full body in frame so sizes can be matched between poses. Close with what keeps the layer clean: "Full body, isolated subject, no props, no text."
- **Proportions are sacred.** A character keeps exactly the body proportions of its reference in every image: head size, torso, arm and leg length, width. When a pose has to fit the frame (arms raised, a jump, a stride, lying down, reaching out, a wide gesture), the whole figure is drawn smaller, scaled down evenly, with empty space around it. Never stretch, squash, shorten or widen the body, and never crop a limb, to make the pose fit. Every prompt with a character in such a pose says it: "Keep the exact body proportions of @main_character. If the pose does not fit the frame, draw the whole figure smaller, scaled down evenly, with no distortion and nothing cropped."
- **Face lock for simplified characters.** When the anchor has a deliberately simple face (dot eyes, no nose, flat head), the model adds realistic eyes, noses and wrinkles as soon as a pose or emotion is asked for. This is the one exception to "style only in the anchor": every prompt that shows a person repeats one short face-lock sentence naming the reference, e.g. "Keep the face exactly as simple as @main_character: small solid dark eyes with no white and no iris, simple brow strokes, a tiny mouth line, no nose, no wrinkles and no realistic shading on the face. The expression is shown only through the brows, the eye shape and the mouth." Age is shown by hair and clothes, never by wrinkles.
- **Interaction.** Characters that give, receive or reach for each other are drawn in side view, and say which side they face. The moment of contact is one image with both of them.
- **Groups (two or more people in one image).** A group that fills the width of its frame comes back short and wide, with big heads and short legs, like dwarfs, because the model squashes everyone to fit. So the height of the frame sets the size of the people, never its width: every image with more than one person gets side padding. Pick a ratio wider than the group needs (1:1 for two people, 16:9 for three or four; five or more become two images) and write the padding into the prompt: the group stands in the middle and takes only the central part of the width, with empty space on the left and on the right, and the figures fill the height, head near the top and feet near the bottom. In the same prompt, say that everyone keeps the body proportions of the referenced character, with heads the same size as his and legs just as long, and that nobody is shortened, widened or squashed to fill the width. This holds for two people as much as for four, for every pose of the group (standing, kneeling, sitting, the moment of contact) and for every later image that redraws the same group.
- **Environments.** Empty whenever practical: characters are composited later. Ask for a clear floor line so nobody floats, and say which area stays empty (the upper third for a title, the center for a character). Close with "No people, no text."
- **Objects.** One object per image, centered: "Centered, no cast shadow, no text." Draw it from the camera angle of the background it will stand on: over a background seen at eye level, the object is seen straight on and shows no top face.
- **One job per prompt.** State the change exactly ("Change only the pose so ..."). Name what must not appear (no moon, no fireworks, no light beams) when the model would add it by habit.
- **The idea, not a pose.** The picture shows what the sentence means, not a character standing there.

## 7. Order

Order the list by dependency. A prompt never references an asset defined later in the list or one that does not exist: if `asset_b` uses `@asset_a`, `asset_a` comes first. Plan the whole chain before writing the first line, because the generation tool may run the list in order.

## 8. Output format

One continuous list, in English.

- One asset prompt is one paragraph. Never split a prompt into several paragraphs.
- Between prompts: one empty line when the control "Blank line between prompts" is on; otherwise one prompt per line with no blank lines.
- No categories or headings (CHARACTERS, ENVIRONMENTS, OBJECTS...), no numbers, no bullets, no comments or explanations inside the list.

**Deliver the list written out in your reply, inside one fenced code block,** so the chat panel shows it with a copy button and the person copies the whole list with one click:

- Open the block with ```` ```text ```` and close it with ```` ``` ````. The block holds the list and nothing else: no title, no notes, no numbering.
- The whole list goes in one single block. Never split it into several blocks, and never send only a file path or a summary in place of the list.
- Anything you need to say (what changed, what comes next) goes in one or two short sentences outside the block, before or after it.
- When the list is very long, still write it whole in the block; do not shorten or abbreviate prompts to fit.

When the workspace names a place for prompt files, also save the same list there as plain text.

**Whole production or scene by scene.** For a full production, write the complete list at once. When the person works scene by scene: show the narration of that scene, reuse what already exists, write only the new prompts that scene needs, and stop until told to continue. Even then, keep the whole story in mind (recurring characters, places, objects, motifs, callbacks, the ending), so an early image does not block a later scene. Delivered images are permanent references.

## 9. Check before delivering

- Every ID is unique, lower-case with underscores, and unchanged from earlier batches.
- Every `@id` is defined earlier in the list or already exists as a delivered image.
- No `@` on a declaration, and no colon inside any prompt text.
- `[no-bg]` on every independent layer and on no complete environment; no "transparent background" wording.
- Style is described in words only in the anchor.
- No prompt asks for text, typography, arrows or a simple diagram.
- Every character keeps the proportions of its reference; a pose that would not fit asks for the whole figure smaller, with no distortion.
- Every image with two or more people uses the wider ratio and asks for the side padding, figures that fill the height, and the proportions of the referenced character.
- Every asset has a scene that uses it; nothing reusable is requested twice.
- The whole list is in your reply, in one ```text code block, ready to copy.

## Do not

- Generate the images yourself unless the person asks.
- Rename or redesign an established asset.
- Request a flattened full scene where separate layers would let it move.
- Let a group of people fill the width of its image.
- Stretch, squash or crop a character to fit a pose in the frame. Make it smaller instead.