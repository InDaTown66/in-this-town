#!/bin/bash
# from one-in-a-hundred/: bash kit/publish_video.sh NN   adds epNN/out.mp4 to branch "videos" as episodes/epNN.mp4 on top of what is there (no force), keeping every other file
set -e; f=episodes/ep$1.mp4; git fetch -q origin +videos:refs/remotes/origin/videos; export GIT_INDEX_FILE=$(git rev-parse --absolute-git-dir)/vidx; rm -f "$GIT_INDEX_FILE"
git read-tree origin/videos; b=$(git hash-object -w ep$1/out.mp4); git update-index --add --cacheinfo 100644,$b,$f; t=$(git write-tree); rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
c=$(git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit-tree $t -p origin/videos -m "Add ep$1"); git push --progress origin $c:refs/heads/videos 2>&1 | tr '\r' '\n' | grep -vE "[0-9]%.*[^e]$" | tail -5; git fetch -q origin +videos:refs/remotes/origin/videos
git ls-tree -r -l --full-tree origin/videos -- $f; sleep 5; curl -sI https://raw.githubusercontent.com/InDaTown66/in-this-town/videos/$f | grep -iE "^HTTP/2|content-length"; stat -c%s ep$1/out.mp4
