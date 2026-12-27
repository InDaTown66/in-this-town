#!/bin/bash
# save.sh ids... : copies finished sources and kit changes back to the clone and updates status.json (commit and push afterwards)
R=/home/claude/in-this-town/reels; cd /home/claude/reels; for k in "$@"; do mkdir -p $R/$k; cp $k/{shots.js,script.json,lines.json,snd.py} $R/$k/; done; cp mythkit.js histkit.js meta.py pub.sh save.sh tiny.sh addlib2.py $R/; python3 addstat.py "$@"
