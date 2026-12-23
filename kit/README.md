# In this town: video kit

- `scene.js`: the town, props and character builder (original cube-headed cast; every townsperson wears a reversing beacon)
- `run.cjs`: opens the page in headless Chromium. `still <times>` saves check pictures, `render <from> <to> <file>` renders frames
- `sheet.py`: puts check stills on one sheet
- `episodes/NNN-name/film.js`: shots for one video, timed to `words.json` (word times from the narration)
- `episodes/NNN-name/sound.py`: original music and effects, mixed with the narration

Build: copy the kit and one episode into a folder, `npm i three@0.169 playwright-core esbuild`,
`npx esbuild film.js --bundle --format=esm --target=es2022 --outfile=film.out.js`, then `run.cjs`.
Narration: ElevenLabs v4, voice "Axell" (2mltbVQP21Fq8XgIfRQJ), sped up 1.12x.
