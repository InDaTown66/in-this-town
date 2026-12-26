#!/bin/bash
# sharper library copy for when the page is nearly full: two passes, slowest setting, 594 wide. usage: MB=9 library_copy_small.sh in out cover_seconds poster  (about 4 minutes)
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); K=$(python3 -c "print(int(${MB:-9}*1e6*8/$D/1000-64-6))"); T=$(mktemp -d)
V="-vf scale=594:1056:flags=lanczos -c:v libx264 -preset veryslow -b:v ${K}k -maxrate 1500k -bufsize 6000k -tune animation -pix_fmt yuv420p -passlogfile $T/p"
ffmpeg -y -v error -nostdin -i "$1" $V -pass 1 -an -f null - && ffmpeg -y -v error -nostdin -i "$1" $V -pass 2 -c:a aac -b:a 64k -movflags +faststart "$2"; rm -rf $T
ffmpeg -y -v error -ss $3 -nostdin -i "$1" -frames:v 1 -vf scale=432:-1 -q:v 4 "$4"
