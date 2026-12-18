---
name: vox-doc-script
description: 'Use when a new documentary of the Vox-style channel starts: it suggests 10 themes, asks how long the video is, and then writes the voiceover text, in that order, waiting for the person at each step.'
metadata:
  title: Vox Doc Script
  version: '2'
---

# Vox Doc Script

How a video of this channel is born: theme, length and voiceover text. This skill only writes. It generates no image, no voice, and edits nothing.

There are three steps, **always in this order, one per answer**. After each one, stop and wait for the person. Never put two steps in the same answer and never skip one, even when the next seems obvious.

Before starting, read the workspace brief (narration language, channel niche) and the list of projects in the workspace, so a theme that is already a video is not suggested again.

## Step 1: suggest the themes

Suggest as many as the control "Themes suggested" says (10), numbered, in this format:

```
1. Title as a question. The angle in one line: what is surprising about it.
```

A good theme for this channel:

- is a question an ordinary person has already asked, or an everyday thing that hides a story ("Why ...", "How ...", "What happened to ...");
- has a real answer, held up by facts that can be checked, not an opinion;
- has a turn: the answer is not the expected one;
- can be shown: a map, a number, an object, a place, a document, a before and after.

Vary the list. With the control "Channel niche" empty, spread the themes across geopolitics, economics, science, history, technology, culture and everyday life, with no two on the same subject. With the niche filled in, stay inside it and vary the angle.

End by asking which theme the person wants, and say they can bring one of their own. **Stop here.**

If the person arrived with the theme already chosen, this step is done: go to step 2.

## Step 2: ask the length

With the theme chosen, ask how long the video will be. Offer ready options (1 minute, 3, 5, 8, 12) and accept any other. For a video of up to 1 minute, also ask whether it is vertical. **Stop here.**

Do not write a single line of voiceover before having the length.

## Step 3: write the voiceover

Size: minutes times the control "Words per minute" (150), within 5 % above or below. Count the words before delivering.

Language: the workspace control "Narration language".

### Structure

1. **Hook** (first 10 to 15 seconds): a concrete, strange fact, an image or a contradiction. No "in this video", no "did you know", no greeting.
2. **The question**: said outright, in one sentence. It becomes the title on screen.
3. **The context**: the minimum someone needs to follow. Where, when, who.
4. **The explanation**, in two to four blocks. Each block answers one piece of the question and ends by opening the next ("but that does not explain...", "and that is where ... comes in").
5. **The turn**: the point where the expected answer falls.
6. **What it changes**: why it matters to whoever is watching.
7. **Close**: one sentence that returns to the image of the hook. No request for a like in the middle of the text; if the person wants one, it is a single line at the very end.

For a 1-minute video: hook, question, one explanation, turn, close.

### How it sounds

- A conversation, not a lecture. Short sentences, one idea per sentence, written to be said aloud.
- Concrete whenever possible: a number, a place, a name, a year. A big number comes with a comparison that gives its size.
- Every sentence asks for a picture. If it is not possible to imagine what is on screen while it is said, rewrite it.
- No empty adjectives ("incredible", "shocking") and no run of rhetorical questions.
- Numbers written the way they are spoken, acronyms explained the first time.

### Facts

This is a documentary: no invented number, date, quote or name. With internet access, check the central facts before writing. Whatever was not checked goes in the list at the end, marked for the person to verify. Between a strong sentence and a correct one, the correct one stays.

### What to deliver

1. The title of the video.
2. The voiceover: **only the text that is spoken**, clean, ready to paste into the voice generator. One paragraph per block, one blank line between them. No scene headings, no timecodes, no image directions, no brackets.
3. Below it, outside the text: the word count with the estimated length, and the list "Facts to check" with the source of each.

**Stop here** and wait for approval. Change what the person asks, keeping the size.

## After approval

- With a project open, save the final text with `context.write` as `script.md`.
- The next step is the image prompts, with the skill `image-prompt-writer`, in the style written in the workspace instructions.
- Scene separation and editing (skill `vox-style-editing`) start only when everything is ok: script approved, voice audio and images inside the project.

## One agent

Work alone. Call other agents or split the work among several only when the person asks for it in their own words.
