#!/bin/bash
# usage: go.sh id  -> build, middle still of every shot, contact sheets
cd /home/claude/reels/$1 && python3 ../build.py && node ../kit/run.cjs ev > starts.txt && cat starts.txt && rm -rf st && node ../kit/run.cjs still $(python3 -c "
import json;s=json.loads(open('starts.txt').read().strip().split('\n')[-1]);L=json.load(open('lines.json'))['len'];e=s[1:]+[L]
print(*[round(a+(b-a)*.62,2) for a,b in zip(s,e)])") && python3 ../sheet2.py
