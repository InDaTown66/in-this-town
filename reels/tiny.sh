#!/bin/bash
# tiny.sh ids... : about 1 MB library copy and a 25 kB poster, for when the page is nearly full. MB=1.03 by default. Full quality file is untouched. About 1 minute each.
cd /home/claude/reels; mkdir -p /home/claude/lib/{v,p}
for k in "$@"; do i=$k/out.mp4; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $i); K=$(python3 -c "print(int(${MB:-1.03}*1e6*8/$D/1000-32-5))"); T=$(mktemp -d)
V="-vf scale=486:864:flags=lanczos,fps=24 -c:v libx264 -preset veryslow -b:v ${K}k -tune animation -pix_fmt yuv420p -passlogfile $T/p"
ffmpeg -y -v error -nostdin -i $i $V -pass 1 -an -f null - && ffmpeg -y -v error -nostdin -i $i $V -pass 2 -c:a aac -ac 1 -b:a 32k -movflags +faststart /home/claude/lib/v/$k.mp4; rm -rf $T
C=$(python3 -c "import meta;print(meta.M['$k'][1])"); ffmpeg -y -v error -ss $C -nostdin -i $i -frames:v 1 -vf scale=360:-1 -q:v 7 /home/claude/lib/p/$k.jpg; ls -l /home/claude/lib/v/$k.mp4 /home/claude/lib/p/$k.jpg; done
