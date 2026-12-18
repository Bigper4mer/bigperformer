---
name: youtube-downloader
description: 'Use when the person asks to download a video from YouTube, gives a YouTube link to bring into the project, or wants a sound effect found on YouTube: videos come in as mp4, sound effects are converted to mp3, whole or cut to a stretch.'
metadata:
  title: YouTube Downloader
  version: '1'
---

# YouTube Downloader

Brings picture and sound from YouTube into the project. Three things: search, download a
video, download a sound effect. Everything runs in the terminal with `yt-dlp`; `ffmpeg` does
the conversion.

## The one rule about format

- **A video stays a video.** It comes in as mp4. Never turn a video into mp3.
- **A sound effect becomes mp3.** Audio only, nothing else is kept.

If the person asks for "the audio of this video" and it is not a sound effect (a song, a
speech, a whole soundtrack), ask before converting.

## Before the first download

Check the tool is there: `yt-dlp --version`. If it is not, install it once — this downloads
the official build and refuses it when it does not match the published checksum:

```bash
mkdir -p ~/.local/bin && cd ~/.local/bin
B=https://github.com/yt-dlp/yt-dlp/releases/latest/download
curl -fsSL -o yt-dlp.new "$B/yt-dlp_macos" && curl -fsSL -o /tmp/yt-sums "$B/SHA2-256SUMS"
[ "$(grep ' yt-dlp_macos$' /tmp/yt-sums | cut -d' ' -f1)" = "$(shasum -a 256 yt-dlp.new | cut -d' ' -f1)" ] \
  && chmod +x yt-dlp.new && mv yt-dlp.new yt-dlp && ./yt-dlp --version \
  || { rm -f yt-dlp.new; echo "checksum mismatch, nothing installed"; }
```

The same lines update it. `ffmpeg` must be on the machine too (`brew install ffmpeg`).

## Search

When the person gives no link. Each line of the answer is a link, the length, the channel and
the title:

```bash
yt-dlp "ytsearch8:camera shutter sound effect" --flat-playlist \
  --match-filter "duration <= 30" \
  --print "https://youtu.be/%(id)s | %(duration_string)s | %(channel)s | %(title)s"
```

- The number after `ytsearch` is how many results to look at.
- `--match-filter "duration <= 30"` keeps only the short ones. Use it for sound effects (30 or
  60 seconds); leave it out for videos.
- For a sound effect, search in English and end with "sound effect".
- You cannot hear or watch the results. Choose by title, channel and length, show the person
  three to five options and let them pick — unless they told you to decide.

## Download a video

```bash
yt-dlp "LINK" --no-playlist --js-runtimes node \
  -S "res:1080,vcodec:h264,acodec:m4a" --merge-output-format mp4 \
  -o "$HOME/Downloads/youtube/video/%(title).80s [%(id)s].%(ext)s" \
  --print after_move:filepath
```

- The last line printed is the path of the file.
- `res:1080` is the largest height wanted. Change it to 720, 1440 or 2160 when the person asks
  for another quality; match the project's size when they do not say.
- It asks for H.264 picture and AAC sound, which the editor plays without converting.
- Only a stretch of a long video: add `--download-sections "*1:30-2:10" --force-keyframes-at-cuts`.

## Download a sound effect

```bash
yt-dlp "LINK" --no-playlist --js-runtimes node \
  -x --audio-format mp3 --audio-quality 0 \
  -o "$HOME/Downloads/youtube/sfx/%(title).80s [%(id)s].%(ext)s" \
  --print after_move:filepath
```

- The last line printed is the path of the mp3.
- **One sound out of a compilation**: most uploads hold several effects in a row. Take only the
  stretch wanted by adding `--download-sections "*0:12-0:15" --force-keyframes-at-cuts`, with
  the start and the end as minutes:seconds. Give each stretch its own file name (put the name
  of the sound in place of `%(title).80s`), or the second one overwrites the first.
- When the times are not in the title or the description, download the whole file and trim it
  on the timeline.

## Bring it into the project

The file is on the computer, not yet in the project. Import it with `asset.importFile` and the
path that was printed; it answers the assetId. Place it on the timeline only when the person
asked for that — a video on a video row, a sound effect on an audio row of its own, apart from
voice and music, starting around a third of full volume.

Tell the person the name of what was downloaded, its length and where it went.

## Rights

Downloading is not permission to publish. Prefer what the person can use: their own uploads,
Creative Commons, channels that say "no copyright" or "free to use" in the title or the
description. When the material is plainly someone else's — a commercial song, a film, a
music video, a broadcast — say so in one sentence before downloading, and go on if the person
confirms. Keep the link of everything downloaded in the project context (`context.write`,
`credits.md`), so the credits can be written later.

## When it fails

- **A video that opens in the browser fails to download**: YouTube changed something. Update
  `yt-dlp` with the install lines above and try once more.
- **Age-restricted, private or members-only**: it cannot be downloaded without the person's
  login. Say so; do not try to get around it.
- **A warning about a JavaScript runtime**: `--js-runtimes node` needs Node on the machine. With
  `deno` installed instead, drop that flag.
- **The file has no sound, or the picture is not H.264**: the upload does not have that
  format. Download it as it comes (remove the `-S` line) and say what it is.
