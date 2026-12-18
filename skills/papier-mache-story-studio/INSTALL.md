# Use this package

Already installed in this Codex environment as `$papier-mache-story-studio`. A newly created skill may need a fresh chat or skill rescan before its name appears; the direct `SKILL.md` path also works.

For another Codex setup, copy the entire `papier-mache-story-studio/` folder to `../` or the project's `.agents/skills/` folder. Do not overwrite an existing version without reviewing it. Restart/rescan skills as required by the host. For another chat app, attach the ZIP or extracted folder and paste `PASTE-INTO-ANY-CHAT.md`; capabilities depend on that app's tools and filesystem access. The standalone prompt can be used without the ZIP, with less implementation detail.

Example invocation:

> Use $papier-mache-story-studio with the attached PDF. Make an educational papier-mâché film set in a veterinary clinic. Keep the same tactile materials, natural rigging, micro-actions, cinematic focus and sound craft. Create regular and pause-trimmed versions. Use whole-body masters/cutting or manual fitting only if they help. Prepare local review exports and metadata; do not upload yet.

For an existing project, name its path and accepted assets to preserve. For an empty project, the agent can run:

```sh
python3 /path/to/papier-mache-story-studio/scripts/studio_job.py init /path/to/project --brief /path/to/brief.pdf
python3 /path/to/papier-mache-story-studio/scripts/studio_job.py check /path/to/project/paper-film
```

The helper creates one safe new subfolder, copies the brief, and records inputs. It does not generate media or parse the brief. The skill guides the agent through the available generation/render tools. Optional asset methods stay optional. No external provider accounts, paid credits, credentials, media rights or upload authorization are included.

Check the reusable package itself:

```sh
python3 /path/to/papier-mache-story-studio/scripts/check-helpers.py
node /path/to/papier-mache-story-studio/scripts/check-motion.mjs
```

The original source-code snapshots are mechanisms for adaptation, not a standalone film. Read `references/source-case.md` before using them. The original delivered V011 films remained listening candidates with human acceptance pending; that distinction is preserved throughout this kit.
