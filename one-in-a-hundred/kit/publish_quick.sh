#!/bin/bash
# from one-in-a-hundred/: bash kit/publish_quick.sh NN   adds epNN/out.mp4 to branch "videos" (keeps every other file, no force). Uses a tiny separate copy of the branch, so it takes about a minute.
set -e; n=$1; O=$PWD/ep$n/out.mp4; U=$(git remote get-url origin); V=$HOME/vidbranch; f=episodes/ep$n.mp4
[ -d $V ] || git clone -q --filter=blob:none --no-checkout --depth 1 --single-branch --branch videos "$U" $V; cd $V
for k in 1 2 3; do git fetch -q --depth 1 --filter=blob:none origin videos; git read-tree FETCH_HEAD; b=$(git hash-object -w "$O"); git update-index --add --cacheinfo 100644,$b,$f; t=$(git write-tree --missing-ok)
c=$(git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit-tree $t -p FETCH_HEAD -m "Add ep$n"); git push -q origin $c:refs/heads/videos && break; done
sleep 5; curl -sI https://raw.githubusercontent.com/InDaTown66/in-this-town/videos/$f | grep -iE "^HTTP/2|content-length"; stat -c%s "$O"
