#!/bin/bash
# inside epNN: changes only the sound of a finished out.mp4 (about 1 minute). Use after moving or quietening effects in CUES.
set -e; python3 ../kit/build.py; node ../kit/run.cjs ev >/dev/null; python3 snd.py
ffmpeg -y -v error -i mix.wav -af "acompressor=threshold=0.25:ratio=2:attack=12:release=160:makeup=1.3:knee=6,aresample=192000,alimiter=limit=0.66:attack=4:release=60:level=false" -ar 48000 final.wav
ffmpeg -y -v error -i out.mp4 -i final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -aac_tns 0 -aac_is 0 -aac_pns 0 -movflags +faststart -shortest new.mp4; mv new.mp4 out.mp4
