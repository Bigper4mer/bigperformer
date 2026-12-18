---
name: sfx-designer
description: 'Use when the person asks for sound effects or sound design: whooshes on moves, impacts on hits, risers into reveals, pops on text, placed in sync with what moves on screen.'
metadata:
  title: SFX Designer
  version: '3'
---

# SFX Designer

Sound that makes movement felt. The picture is already edited; this skill finds what moves and
gives each move the sound it should have, in sync.

## Find what moves

1. `scene.list`, then `element.list` for each scene: every clip, with its start and length.
2. For each clip that is not plain footage, `keyframe.list` gives the exact times something
   starts and stops moving. `transition.list` gives every transition and its length.
3. Build a list of **events**, each with a time on the scene and a kind:
   - a move — something slides, flies or wipes (a transition, a title entering)
   - a hit — something lands, appears at once, or the picture cuts hard on a beat
   - a build — the seconds before a reveal
   - a small thing — a word, a badge or an icon popping in
4. Look at what you are not sure about: `frame.sheet` across the event shows the move.

Say the list to the person before placing anything when it is longer than about fifteen events.

## Which sound for which event

The skill brings nineteen sounds, in `assets/`. Pick by what happens on screen:

| Event | Sound | Length | Where it sits |
|---|---|---|---|
| A quick slide, swipe or snappy transition | `whoosh-short.mp3` | 0.57 s | On the move |
| A fast reveal or a hard transition | `whoosh.mp3` | 0.57 s | On the move |
| A sweeping change of scene | `whoosh-cinematic.mp3` | 5.54 s | Its swell peaks **on the cut** — it starts well before |
| A logo, a headline or a hero landing | `impact-bass-1.mp3` | 2.12 s | Its first sample on the landing; the tail carries into the next shot |
| A reveal that deserves a breath first | `impact-bass-2.mp3` | 2.59 s | A short swell, then the hit: the **peak** on the reveal |
| The long build to the climax | `riser.mp3` | 10.03 s | It crests at its end: start it 10.03 s before the reveal |
| A word, a badge, a chip or an icon appearing | `pop.mp3` | 0.72 s | On the frame it appears |
| A button press, a toggle, a selection | `click.mp3` | 0.37 s | Exactly on the action |
| The same, quieter | `click-soft.mp3` | 0.37 s | Exactly on the action |
| One keystroke | `key-press.mp3` | 0.40 s | On the typed character |
| Text being typed | `typing.mp3` | 1.50 s | Starts as the text starts typing |
| A message, an alert, a toast coming in | `notification.mp3` | 2.46 s | On the element entering |
| A number or a data point that matters | `ping.mp3` | 1.32 s | On the beat |
| Success, a confirmation, a light transition | `chime.mp3` | 2.50 s | On the moment |
| A magical reveal, a shine on a hero element | `sparkle.mp3` | 1.80 s | On the highlight |
| Something failing, a "wrong" beat | `error.mp3` | 1.62 s | On the moment |
| A hard cut or a sudden reveal, digital | `glitch-1.mp3` | 2.64 s | On the hit; the tail runs into the next shot |
| A chaotic or distorted transition | `glitch-2.mp3` | 3.50 s | Across the transition |
| A subtle digital shift, under other sound | `glitch-3.mp3` | 3.10 s | Across the change, low |

Three of them are placed **backwards** from where they end or peak — `riser`, `whoosh-cinematic`
and `impact-bass-2` — so work out the reveal's time first and subtract. The rest start on the
frame of the event. A sound with a tail (the impacts, the glitches) is allowed to run over the
cut into the next shot; trim it only if it reaches a word.

## Where the sounds come from

In this order:

1. **The person's own sounds.** `asset.list` for audio already in the project, and the workspace's
   assets in the brief. If they have a sound library, use it — it is their sound.
2. **The nineteen this skill brings.** Bring one in with
   `skill.asset.import { id: "sfx-designer", path: "assets/whoosh-short.mp3" }` — once per
   sound; it answers an assetId to use for every placement after. Import only the ones the edit
   uses. They come from Pixabay; `assets/CREDITS.md` has the licence.

3. **The internet, when neither has it** — a camera shutter, a cash register, rain, a crowd.
   This skill is the go-ahead to search the internet for it. Rights are part of the search: use only
   what is public domain, CC0 or under a licence that allows this use and says so on its page; no
   watermark, nothing marked editorial-only. Keep `credits.md` in the project context
   (`context.write`) as you go — for each file its title, author, source address and licence.
   Places that state their licence: Pixabay's sound effects, Freesound (filter by CC0), Mixkit,
   Wikimedia Commons. Choose by what the page says the sound is and how long it is — you cannot
   hear it — download it, and bring it in with `asset.importFile`.

If the sound cannot be found either, say which one is missing and where it would go. Do not put
a wrong sound in its place.

## Placing

- Put all effects on audio rows of their own, apart from voice and music (`track.add`). Name the
  row so the person finds it.
- One `element.create` per placement — type `media.audio`, on an audio row — with the asset, the
  start, and the volume. A sound longer than the build it is for, like the riser before a quick
  reveal, is trimmed from its **start** (`offsetMicros`), so its end still lands on the frame. Many at once go
  in one `edit.batch`, so they are one undo step.
- **Volume is the craft.** Effects sit under the voice: start every effect around a third of full
  volume (0.35), an impact a little above, a click or a pop a little below, then compare with the voice clip's own volume. An effect
  the viewer notices as an effect is too loud.
- Never two effects on the same frame. When two events collide, keep the bigger one.
- Not every cut gets a sound. A talking-head edit with a whoosh on each cut is noise; save them
  for moves the viewer should feel. Three to six per minute is a busy video.
- Under speech, prefer the short sounds and lower them further. Never cover a word.
- Vary: the same whoosh four times in ten seconds is a pattern the ear catches. Alternate
  `whoosh` and `whoosh-short`, and change the volume by a little each time.
- One riser and one cinematic whoosh per video is usually all it takes. They are the loud
  moments; a second one halves the first.

## Check

Read back what you placed (`element.list` on the effects rows) and tell the person how many of
each sound went in and where the loudest moments are, so they know what to listen for. You cannot
hear the result — say so, and ask them to play it once.
