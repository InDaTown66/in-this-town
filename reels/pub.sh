#!/bin/bash
# pub.sh SCRATCH live_library.json  -> adds the ids in blobs.json, writes SCRATCH/library.json, shows only the changed lines
mkdir -p /home/claude/lib/site; cp "$2" /home/claude/lib/site/library.json; python3 /home/claude/reels/addlib.py; cp /home/claude/lib/site/library.json $1/library.json; diff "$2" $1/library.json
