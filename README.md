# Plank Emoji Wrapped 2026

A story-style "Wrapped" page for every custom Slack emoji announced in #new-emoji during 2026.
Plain HTML/CSS/JS with no build step. Emoji images are local copies in `emoji/`.

- `emoji/`: one image per emoji, named `<emoji-name>.<png|gif|jpg|webp>`.
- `emoji.json`: the dataset (name, first-announced time, original Slack `url`, local `file`, animated, uploader `by`, and a hand-checked `pet`: `cat` or `dog`).
- `emoji-data.js`: the same data as `window.EMOJI`, so the page also works without a server.
- `app.js`: computes stats (busiest month and day, uploaders, monthly MVPs, awards, name "squads") and builds the slides. Per-person titles live in `MAKERS`.
- `tools/build_data.py`: merges Slack's custom-emoji admin list (copy/paste export) into `emoji.json` and rebuilds `emoji-data.js`.

Controls: tap right or press → for the next slide, tap left or press ← to go back, Space to pause.
The last slide is a grid of every emoji. Hover to see its name. Click to copy it.

## Refresh the data

1. Add any new emoji to `emoji.json` (name, `added`, Slack `url`, local `file`, `animated`) and save the image in `emoji/`.
2. Copy the custom emoji list from Slack's admin page into a text file, then run:

```bash
python3 tools/build_data.py ~/Desktop/custom-list.txt
```

It fills in each emoji's uploader, warns about any emoji that are in one source but not the other, and rewrites `emoji-data.js`. The raw list is not committed.
