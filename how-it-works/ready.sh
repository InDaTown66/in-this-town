#!/bin/bash
# ready.sh ID : small copy + poster for the page, full file to the videos branch
SP=/tmp/claude-0/-home-claude-in-this-town/94a215f4-54fb-5f34-ab82-d37ad5111a8d/scratchpad/pub; cd /home/claude/how; mkdir -p $SP/p
bash /home/claude/in-this-town/reels/library_copy.sh $1/out.mp4 $SP/$1.mp4 $(python3 meta.py cover $1) $SP/p/$1.jpg; python3 meta.py status $1
cd /home/claude/vids && cp /home/claude/how/$1/out.mp4 how/$1.mp4 && git add how && git commit -qm "Add $1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MSyWpCZkMrQm5W14PBXRgc"; git fetch -q --depth 5 origin videos; git rebase -q FETCH_HEAD 2>&1 | tail -1; timeout 250 git push -q origin HEAD:videos 2>&1 | tail -1; git ls-remote origin videos | cut -c1-9; git rev-parse --short HEAD; ls -la $SP/$1.mp4
