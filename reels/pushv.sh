#!/bin/bash
# pushv.sh ids... : puts full files on the videos branch as reels/<id>.mp4 on top of what is there. Uses its own small clone (/home/claude/vclone), because fetching videos into the main clone takes for ever.
set -e; V=/home/claude/vclone; [ -d $V ] || git clone -q --no-checkout --filter=blob:none --single-branch --branch videos "$(git -C /home/claude/in-this-town remote get-url origin)" $V; cd $V; git fetch -q origin videos; git read-tree FETCH_HEAD; P=$(git rev-parse FETCH_HEAD)
for k in "$@"; do b=$(git hash-object -w /home/claude/reels/$k/out.mp4); git update-index --add --cacheinfo 100644,$b,reels/$k.mp4; done
c=$(git commit-tree $(git write-tree --missing-ok) -p $P -m "Add $*" -m "${TRAILER:-}"); git push -q origin $c:refs/heads/videos; git fetch -q origin videos
for k in "$@"; do git ls-tree FETCH_HEAD reels/$k.mp4; git hash-object /home/claude/reels/$k/out.mp4; done; echo pushed
