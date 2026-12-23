#!/bin/bash
# run inside epNN: renders everything in two parallel halves, mixes sound, writes out.mp4 (about 7 minutes)
# start it in the background and wait for the file "finished"; never touches out.mp4 if a part failed
rm -f finished p?.mp4 out.mp4; N=$(python3 -c "import json;print(int(json.load(open('lines.json'))['len']*30)+1)"); q=$((N/4))
(node ../kit/run.cjs render 0 $q p0.mp4; node ../kit/run.cjs render $q $((2*q)) p1.mp4)>a.log 2>&1 &
(node ../kit/run.cjs render $((2*q)) $((3*q)) p2.mp4; node ../kit/run.cjs render $((3*q)) 99999 p3.mp4)>b.log 2>&1 &
python3 snd.py >snd.log 2>&1; wait
ffmpeg -y -v error -i mix.wav -af "acompressor=threshold=0.25:ratio=2:attack=12:release=160:makeup=1.3:knee=6,aresample=192000,alimiter=limit=0.66:attack=4:release=60:level=false" -ar 48000 final.wav
printf "file p%d.mp4\n" 0 1 2 3 > l.txt
ffmpeg -y -v error -f concat -safe 0 -i l.txt -i final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -aac_tns 0 -aac_is 0 -aac_pns 0 -movflags +faststart -shortest out.mp4
if [ $(stat -c%s out.mp4) -gt 88000000 ]; then ffmpeg -y -v error -i out.mp4 -c:v libx264 -preset fast -b:v 3600k -maxrate 6500k -bufsize 9000k -pix_fmt yuv420p -c:a copy -movflags +faststart small.mp4 && mv small.mp4 out.mp4; fi
cat a.log b.log snd.log; ffprobe -v error -show_entries format=duration,size -of csv=p=0 out.mp4
ffmpeg -hide_banner -nostats -i out.mp4 -af ebur128=peak=true:framelog=quiet -vn -f null - 2>&1 | grep -E "I:|Peak:"; echo done > finished
