# Editing the Voto PR films

The four MP4s in `docs/films/` contain English closed captions, chapter markers and narration (mono AAC, 48 kHz). The site also uses WebVTT files for the transcript and a chapter index for navigation. Visitors need only the files in `docs/`.

## Rebuild

Use Node.js 22, Python 3.12 or newer, and FFmpeg with libx264. From the repository root, run

```sh
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install 'fonttools[woff]'
.venv/bin/python films-src/prepare.py
npm run films:proof
```

Review the contact sheets in `films-src/build/`. Then use `npm run films:render` for all four films or `npm run films:render -- paper-1` for one. The other keys are `overview`, `paper-2` and `paper-3`. Run `npm test` after rendering.

Keep the existing MP4 files in place. The renderer reads their audio tracks, creates replacement files in the build folder, then moves each successful encode into `docs/films/`. To use replacement narration, place an AAC file such as `films-src/build/paper-1.m4a` there first. Keep its duration in sync with the film timeline.

## Edit the content

- In `transcript.txt`, each film starts with a key and duration in seconds. Chapter lines start with `@`. Each caption begins at its timestamp and lasts until the next timestamp. A timestamp on its own starts a silent interval.
- `prepare.py` rebuilds the caption files and chapter index, converts the bundled fonts for the renderer and reads the replication datasets. The rank comparison counts the two allies together. The half-point test follows the paper’s separate-candidate calculation.
- `render.js` draws the scenes, charts and posters and calls FFmpeg. The overview and each paper have their own sequence of scenes. Adjust the corresponding scene times when changing the pacing.
- The map and film graphics share the vote scale in [share-scale.js](../docs/share-scale.js). Blue is associated with the PNP in Puerto Rico. Keep the default palette neutral, label parties by name and reserve the flag colors for the flag. Rebuild all four films if you change the scale.
- The MP4s and the web player share the same caption text and chapter names. Run preparation and rendering again after changing either one.

The original papers, films, data visualizations and code are by Ian Flores Siaca, © 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This edition replaces the narration, redraws the graphics and adds selectable captions and chapters. Third-party data and fonts retain their own terms.

With FFprobe and pytest installed, run `pytest -q tests/test_films.py` to compare caption timing and chapters across the website and MP4s and verify the stream formats and durations.
