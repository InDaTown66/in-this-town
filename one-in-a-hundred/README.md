# One in a Hundred: video kit

- `kit/art.js` and `kit/fight.js`: characters, weapons, slimes, backgrounds and effects, all drawn in code
- `epNN/voice.py`: script and narration (Kokoro, runs offline; model files from github.com/thewh1teagle/kokoro-onnx releases, model-files-v1.0). Writes `lines.json` with the time of every line
- `epNN/shots.js`: every shot, timed to the lines
- `epNN/snd.py`: original music and effects, mixed under the voice
- Order: voice.py, build.py, `node run.cjs ev`, `node run.cjs still <times>`, all.sh, snd.py, then join with ffmpeg
- Voices: Levi bm_fable, Nib bm_daniel pitched up, Mr Tender bm_lewis pitched down
- Keep episodes under 3 minutes and files under 100 MB
