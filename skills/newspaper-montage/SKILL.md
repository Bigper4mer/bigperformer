---
name: newspaper-montage
description: 'Use when a news article, headline or document must be shown as evidence: a pile of newspaper sheets as the ground with one sheet featured, a blur over the rest of a news screenshot so only the featured phrase stays sharp, a highlighter stroke over the one word or short stretch that matters inside it, and a hand-drawn circle around a number or a name.'
metadata:
  title: Newspaper Montage
  version: '2'
---

# Newspaper Montage

How to show a piece of news as evidence: many newspaper sheets on the table, one of them featured, and the reader's eye taken to the exact words the voice is saying — with a blur over everything else, and a highlighter or a hand-drawn circle on the word that matters most inside them.

It is four techniques that work together. Use one alone or all four in the same scene, in this order: the pile, the featured sheet, the blur, then the highlighter or the circle.

Colours, fonts and where the sheets come from are in the workspace instructions and panel. Where they say something different, they win. This skill generates no image and searches for nothing: the sheets are the news screenshots and pages already in the project (`asset.list`). If the scene needs a sheet that is not there, say which one.

## Before building

1. Read the sentence of the narration this scene covers and take its word times from the transcript (`transcript.get`). Every step below lands on a word.
2. Decide the **one phrase** on the sheet the viewer must read: the exact words the voice says or backs up. It is short — one line, two at most. Everything else in this skill exists to point at it.
3. Inside that phrase, decide the **key words**: the one word or short stretch (four or five words at most) that carries the point. The blur features the whole phrase; the highlighter marks only the key words.
4. Look at the featured sheet at full size (`frame.snapshot`) and write down where that phrase sits on it: left, top, width and height of each of its lines, in the sheet's own pixels, and the same for the key words inside it. The blur, the highlighter and the circle are all placed from these numbers.

## 1. The pile: many sheets as the ground

A ground made of newspaper sheets thrown on a table, covering the whole frame.

- Use as many sheets as the control "Sheets in the pile" says. Real ones first: other headlines on the same subject, front pages, the same article from other outlets. When there are not enough, repeat sheets at another scale, crop and angle, far from each other, so the repetition is not seen.
- Scatter them so that no ground shows through: each one at a different scale (35 to 70 % of the frame height), turned to a different side up to the control "Pile tilt", overlapping its neighbours by a third. Sheets cross the edges of the frame; none sits fully inside it.
- Each sheet is a piece of paper: a thin white margin and a short soft `shadow` under it.
- **The pile is not read.** Desaturate it, darken it by the control "Pile dim" and blur it slightly (`effect.apply` with `lulBlur`, a small radius), so it is texture and the featured sheet is the only thing in focus.
- Nest the whole pile into one compound (`element.compound`). It is dimmed, blurred and moved as one picture, and it sits on the row under the featured sheet.
- Entrance: the sheets land one after the other, 2 to 3 frames apart, each from the edge nearest to it, arriving from 108 % to 100 % with a small turn, decelerating. The whole pile is down in under a second.
- While the scene holds, the pile drifts a little slower than the featured sheet when the camera moves, so the two separate in depth.

## 2. The featured sheet

One sheet on top of the pile, the one the voice is talking about.

- In the centre, 60 to 80 % of the frame height, almost straight (2° at most), sharp, at full brightness and full colour, with a wider white margin and a stronger shadow than the sheets of the pile.
- It lands last, on the word that introduces it ("a report", "the headline", the outlet's name), the same way as the others but bigger: 112 % to 100 % in 8 frames.
- Then the camera (`camera.main`) pushes in until the phrase fills about two thirds of the frame width. Aim before zooming, and check the frame at the peak (`frame.snapshot`).
- The headline, the outlet's name and the date stay inside the frame at least once before the push, so the viewer knows what they are looking at.
- Several articles on the same point: each new featured sheet lands over the previous one, slightly offset and turned the other way, on its own word. The one underneath joins the pile: it dims and blurs as the new one arrives.

## 3. The blur: only the phrase stays sharp

For a news screenshot or a page of a document, when the eye must go to one phrase and nothing else.

Build it with two copies of the same sheet, one exactly over the other:

1. **Under**: the sheet, blurred. `effect.apply` with `lulBlur` at the control "Blur radius"; apply it up to three times if once is not enough to make the text unreadable. Darken this copy by the control "Blur dim".
2. **Over**: a copy of the same clip, at the same position, scale and rotation, with a rectangular mask (`mask.add`) around the phrase only — the numbers written down in "Before building", plus a margin of about a third of the line height on every side. This copy is not blurred and not dimmed.
3. More than one line: one mask shape per line, each as wide as its own line, not one tall box around the block.

- The blur **arrives**, it is not there from the start: the sheet is first seen sharp and whole, then, on the word that starts the phrase, the under copy goes from sharp to blurred in 10 to 12 frames. Do it by fading in the blurred copy over a sharp one, not by animating the radius.
- Both copies move together. Nest them (`element.compound`) before turning, scaling or pushing the camera, or the sharp window slides off its text.
- The outlet's name stays readable somewhere in the scene, before the blur or in a small label, so the phrase keeps its source.
- Use the same technique to hide what must not be shown on a screenshot — an ad, a name of a private person, a browser bar that could not be cropped: a masked copy, blurred, over the area.

## 4. The highlighter

A marker stroke over the key words, drawn as they are said.

- **A phrase the blur already features is not highlighted whole.** The sharp window is its highlight; a stroke over all of it says the same thing twice and leaves nothing to stand out. Inside a featured phrase the highlighter marks only the key words — one word or a short stretch, four or five words at most — and the rest of the phrase stays bare.
- Only when the sheet has no blur (the pile and the featured sheet alone) may the stroke cover the whole phrase, because then it is the only thing pointing at it.
- One stroke, as wide as the words it marks and about 1.2 times the line height; when the stretch breaks across two lines, one stroke per line, each as wide as its own part, in the control "Highlighter colour" at the control "Highlighter opacity", so the letters stay black and readable under it. Rounded ends, and a tilt of half a degree: a stroke that is perfectly level looks printed.
- It is **drawn**, left to right: `lulInWipe` over the control "Stroke time", or `scale.x` from 0 to 100 with the anchor on the left edge, decelerating. It starts on the first of the words it marks and ends on the last, as the voice says them; a second line starts when the voice reaches it. When the voice paraphrases the sheet, it is drawn on the spoken word that carries the same point.
- It sits on the row above the sheet, inside the same compound, so it stays glued to the words under every camera move.
- Never more than one stroke of highlight per featured phrase. Two highlights are zero highlights.
- A highlighter on on-screen typography (a key word of a title) is the band behind the text (`background.enabled`) in the same colour, entering the same way.
- The stroke is a sticker (`sticker.define`) with controls for colour and opacity. Draw it once, with a slightly uneven edge like a real marker, and reuse it at other widths.

## 5. The hand-drawn circle

A pen circle around a word, a number or a name.

- An ellipse a little larger than what it surrounds (about 15 % wider, 40 % taller), drawn by hand: the line does not close perfectly, the end overshoots the start. Colour and thickness from the controls "Circle colour" and "Circle thickness". No fill.
- It **draws itself** around the target on the word that names it: `lulInClock` over the control "Stroke time".
- Use it for a single short thing — a number, a name, a date, two or three words. A whole sentence takes the blur window, not a circle.
- It is a sticker (`sticker.define`) with controls for colour and thickness. Make two or three shapes (wide, round, tall) and pick the one that fits; never stretch one out of proportion, the line gets thick on one side and thin on the other.
- An arrow or an underline in the same pen follows the same rules.

Blur, highlighter and circle together: the blur window takes the phrase, the highlighter takes the key words inside it, the circle takes the one number or name inside or beside it, and the circle is drawn after the stroke has finished. Never the highlighter and the circle on the same words.

## Order in a scene

On the words of one sentence, typically:

1. the pile lands (under a second);
2. the featured sheet lands on the word that introduces it;
3. the camera pushes in to the phrase;
4. the blur arrives as the phrase begins;
5. the highlighter is drawn across the key words inside the phrase as they are said;
6. the circle closes around the number or the name;
7. hold long enough to read the phrase twice, then leave: a hard cut, or the camera diving into the highlighter colour.

One move at a time: while the camera travels, nothing is drawn; while something is drawn, the camera only drifts.

## Sound

Paper thrown down for each sheet (lighter for the pile, heavier for the featured one), a marker squeak on the highlighter, a pen scratch on the circle. Each on its event, quieter than the voice.

## Honesty

- Only real articles and documents, exactly as published. Never write, retouch or rearrange the text of a sheet.
- The highlight never changes the meaning: do not highlight half of a sentence so that it says what the whole sentence does not, and do not blur the word that contradicts the point.
- Keep the source visible at some moment of the scene: outlet and date.

## Check

`frame.sheet` across the scene, and `frame.snapshot` at the peak of the push:

- the phrase is sharp, fully inside the sharp window, and readable at the size it is shown;
- the highlighter and the circle sit exactly on their words at every frame, including during the camera move;
- no phrase is both featured by the blur and highlighted from end to end: the stroke covers only the key words inside it;
- nothing in the pile can be read, and no ground shows between the sheets;
- nothing in the blurred area can still be read;
- the stroke ends when the voice finishes the words it marks, not before and not after;
- no ad, banner or browser window is visible on any sheet.

Then `document.check`. Say which sheets were used, which phrase was featured on each and which words inside it were highlighted.
