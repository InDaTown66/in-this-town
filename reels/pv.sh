#!/bin/bash
# pv.sh id : preview sheet with three moments of every shot (early, middle, late), s.jpg
cd /home/claude/reels/$1 && python3 ../build.py && node ../kit/run.cjs ev > starts.txt && T=$(python3 -c "
import json;s=json.loads(open('starts.txt').read().strip().split('\n')[-1]);L=json.load(open('lines.json'))['len'];e=s[1:]+[L]
print(*[round(a+(b-a)*q,2) for a,b in zip(s,e) for q in(.22,.55,.92)])") && rm -rf st && node ../kit/run.cjs still $T && python3 ../sheet2.py
