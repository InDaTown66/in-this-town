#!/bin/bash
# pushv.sh ids... : puts full files on the videos branch as reels/<id>.mp4 on top of what is there, checks sizes
set -e; cd /home/claude/in-this-town; git fetch -q origin +videos:refs/remotes/origin/videos; export GIT_INDEX_FILE=$(git rev-parse --absolute-git-dir)/vidx; rm -f "$GIT_INDEX_FILE"; git read-tree origin/videos
for k in "$@"; do b=$(git hash-object -w /home/claude/reels/$k/out.mp4); git update-index --add --cacheinfo 100644,$b,reels/$k.mp4; done; t=$(git write-tree); rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
c=$(git commit-tree $t -p origin/videos -m "Add $*

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MSyWpCzJjKfaPWHQ4UX5VY"); git push -q origin $c:refs/heads/videos; git fetch -q origin +videos:refs/remotes/origin/videos
for k in "$@"; do git ls-tree -r -l --full-tree origin/videos -- reels/$k.mp4; stat -c%s /home/claude/reels/$k/out.mp4; done
