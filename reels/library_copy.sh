#!/bin/bash
# library copy: 1080p, under about 29 MB. usage: enc.sh in out cover_seconds poster
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); M=$(python3 -c "print(int(min(4500,28.5e6*8/$D/1000-170)))")
ffmpeg -y -v error -i "$1" -c:v libx264 -preset fast -crf 23 -maxrate ${M}k -bufsize $((M*3))k -tune animation -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$2.t.mp4" && mv "$2.t.mp4" "$2"
ffmpeg -y -v error -ss $3 -i "$1" -frames:v 1 -vf scale=432:-1 -q:v 4 "$4"
