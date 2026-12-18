---
name: b-roll-finder
description: 'Use when a video needs B-roll: finding footage and images on the internet for what is being said, checking they are free to use, and cutting them in on the words they illustrate.'
metadata:
  title: B-Roll Finder
  version: '3'
---

# B-Roll Finder

B-roll is the picture of what the voice is saying. This skill finds it — on the internet, with
its rights in order — and cuts it in where it belongs.

## Read where it is needed

Transcribe the speech (`asset.transcribe`) and read it (`transcript.get`). Go through it and mark
every place that wants a picture (`marker.add`, named by the picture):

- a **thing** named — a place, an object, a product, an animal: show it
- an **action** described — "we shipped it", "she walked away": show someone doing it
- a **number or a claim**: that is a graphic, not B-roll; leave it to a title
- a **long stretch of one shot** — anything past eight seconds — whatever is being said

The picture is of the noun or the action **in the sentence being said**. A sentence that names
nothing to see gets no B-roll: a shot the voice did not announce reads as another video.

Not everything is covered. The speaker stays on screen for the hook, for anything personal, and
for the line that matters most: a face is what sells a sentence.

## Find it

For every mark, in this order:

1. **What the person has**: `asset.list`, `reference.list`, the workspace's assets.
2. **The editor's own search**, when your tool list has it (`stock.search`, `stock.import`).
3. **The internet.** This skill is the go-ahead to search the internet for it. Rights are part of the search: use only
what is public domain, CC0 or under a licence that allows this use and says so on its page; no
watermark, nothing marked editorial-only. Keep `credits.md` in the project context
(`context.write`) as you go — for each file its title, author, source address and licence.

Where to look: Pexels, Pixabay, Mixkit and Coverr for footage of the present day; Wikimedia
Commons, the Internet Archive, NASA and national archives for history, science and places;
Unsplash for stills. Search in plain words for what is **in the frame** ("hands typing on laptop
close-up", "container ship leaving port aerial"), not for the idea ("productivity", "trade").

Choose by this order: the literal thing, then the thing in its context, and only last a mood shot
that fits the feeling. Take:

- the highest resolution there is, and never below the project's
- a shot that holds for the time you need without a cut or a zoom of its own
- the same orientation as the project — a vertical clip cannot fill a wide frame
- movement that agrees with the shots around it: not three pans to the left in a row

Download the file and bring it in with `asset.importFile { path }`. Tell the person what you
found for each mark, and which marks have nothing yet, before cutting.

## Cut it in

B-roll is a picture **beside** the voice, not a change of video. There are two ways to show it,
and the first is the default:

- **Inset** — the shot on a card over part of the speaker's picture: a third to a half of the
  frame, on the side the speaker is not (over the listener, the wall, the empty half). Rounded
  corners (`cornerRadius`), a light border — a `shape.rect` a few pixels larger behind it, with a
  soft `shadow` — and the pair tilted a degree or two. The speaker stays on screen, still
  talking, and nobody wonders whose video this is. Use it whenever a face is on screen.
- **Cutaway** — the shot fills the frame. Only when the voice describes a scene for several
  seconds — a place, a process — never for a single word, and never as the first picture after
  a cut. A full-frame shot is A-roll to whoever is watching: it has to earn that.

Either way:

- It **arrives on the word that names it**, a few frames early, and stays for one and a half to
  four seconds. One idea, one shot; a list of three things is three cards, each on its word.
- **The word goes with it.** The caption of the sentence stays on screen under it, or a small
  label on the card names the thing, so picture and sentence are tied even with the sound off.
- A card pops or slides in over 8 to 10 frames and leaves the same way; a cutaway is a hard cut.
  A dissolve on B-roll reads as a wedding video.
- Its own sound is off (`volume` 0), or very low when the sound is the point — waves, a crowd.
- Trim to the best two seconds of the clip (`offsetMicros` picks where it starts in the file),
  not its first two.
- A still image moves the whole time it is up: a slow push of 4–8 % (`keyframe.set` on scale).
- Come back to the speaker alone on a sentence's end, never in the middle of a word.
- A cutaway hides a jump cut: a shot laid across the cut makes two takes one.
- Match it to the footage: if the video wears a look, the B-roll wears it too (`filter.use`).
- A small credit on the card when the licence asks for one; `credits.md` always.

## Check

`frame.sheet` over each covered stretch: is the picture the thing being said, at the moment it
is said? Is the speaker back for the lines that are theirs? `document.check`. Report what was
covered and with what, the marks still empty, and where `credits.md` is.
