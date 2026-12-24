#!/bin/bash
# save sources to the clone and push
R=/home/claude/in-this-town; cd /home/claude/how; cp kit3d.js props.js common.js run.cjs sheet.py pv.sh render.sh queue.sh snd_kit.py gsnd.py meta.py save.sh $R/how-it-works/; for k in how??; do mkdir -p $R/how-it-works/$k/takes; cp $k/{shots.js,snd.py,script.json,lines.json} $R/how-it-works/$k/; [ -f $k/mus.json ] && cp $k/mus.json $R/how-it-works/$k/; cp $k/takes/L1.mp3 $R/how-it-works/$k/takes/; done
cd $R; git add how-it-works; git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MSyWpCZkMrQm5W14PBXRgc"; git pull -q --rebase origin town-kit; timeout 100 git push origin town-kit 2>&1 | tail -1
