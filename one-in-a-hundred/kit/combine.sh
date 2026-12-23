#!/bin/bash
# joins finished episodes into one YouTube video under 95 MB. usage: bash kit/combine.sh out.mp4 ep05.mp4 ep06.mp4
set -e; O=$(realpath -m "$1"); shift; T=$(mktemp -d); for f in "$@"; do echo "file '$(realpath "$f")'" >> $T/l.txt; done
L=0; for f in "$@"; do L=$(python3 -c "print($L+$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"))"); done
B=$(python3 -c "print(int(min(4500, 88e6*8/$L/1000-262)))"); echo "length $L s, video $B kbit/s"
P="-c:v libx264 -preset fast -b:v ${B}k -maxrate $((B*3))k -bufsize $((B*6))k -tune animation -pix_fmt yuv420p -r 30"
ffmpeg -y -v error -f concat -safe 0 -i $T/l.txt $P -pass 1 -passlogfile $T/p -an -f null -
ffmpeg -y -v error -f concat -safe 0 -i $T/l.txt $P -pass 2 -passlogfile $T/p -af volume=-1.5dB -c:a aac -b:a 256k -aac_tns 0 -aac_is 0 -aac_pns 0 -movflags +faststart "$O"
rm -r $T; ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$O"
