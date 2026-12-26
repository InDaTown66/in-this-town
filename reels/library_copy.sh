#!/bin/bash
# library copy: 720p, under about 10 MB (MB=3.4 PRE=slow CRF=26 makes a small one for when the page is nearly full). usage: enc.sh in out cover_seconds poster
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); M=$(python3 -c "print(int(min(2500,${MB:-9.5}*1e6*8/$D/1000-100)))")
ffmpeg -y -v error -nostdin -i "$1" -vf scale=720:-2 -c:v libx264 -preset ${PRE:-fast} -crf ${CRF:-23} -maxrate ${M}k -bufsize $((M*3))k -tune animation -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "$2.t.mp4" && mv "$2.t.mp4" "$2"
ffmpeg -y -v error -ss $3 -nostdin -i "$1" -frames:v 1 -vf scale=432:-1 -q:v 4 "$4"
