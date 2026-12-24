#!/bin/bash
# render.sh ID : full render (two halves at once), sound, final file out.mp4. Run in the background; "finished" appears at the end.
cd /home/claude/how/$1; rm -f finished p?.mp4 out.mp4; export QUAL=1; npx --prefix .. esbuild shots.js --bundle --minify --outfile=film.js >/dev/null 2>&1; node ../run.cjs ev; N=$(python3 -c "import json;print(int(json.load(open('lines.json'))['len']*30)+1)"); h=$((N/2))
node ../run.cjs render 0 $h p0.mp4 > a.log 2>&1 & node ../run.cjs render $h 99999 p1.mp4 > b.log 2>&1 & 
PYTHONPATH=../kit:.. python3 $([ -f snd.py ] && [ -f mus.json ] && echo ../gsnd.py || echo snd.py) > snd.log 2>&1; wait
ffmpeg -y -v error -i mix.wav -af "acompressor=threshold=0.25:ratio=2:attack=12:release=160:makeup=1.3:knee=6,aresample=192000,alimiter=limit=0.66:attack=4:release=60:level=false" -ar 48000 final.wav
printf "file p%d.mp4\n" 0 1 > l.txt; ffmpeg -y -v error -f concat -safe 0 -i l.txt -i final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -aac_tns 0 -aac_is 0 -aac_pns 0 -movflags +faststart -shortest out.mp4
cat a.log b.log snd.log; ffprobe -v error -show_entries format=duration,size -of csv=p=0 out.mp4; echo done > finished
