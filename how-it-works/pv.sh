#!/bin/bash
# pv.sh ID [times...] : preview sheet s.jpg (three moments of every shot if no times given)
cd /home/claude/how/$1; shift; npx --prefix .. esbuild shots.js --bundle --minify --loader:.json=json --outfile=film.js 2>&1 | grep -iE "error|✘" ; export QUAL=.5; node ../run.cjs ev > starts.txt; cat starts.txt
T="$@"; [ -z "$T" ] && T=$(python3 -c "
import json;s=json.loads(open('starts.txt').read().strip().split('\n')[-1]);L=json.load(open('lines.json'))['len'];e=s[1:]+[L]
print(*[round(a+(b-a)*q,2) for a,b in zip(s,e) for q in(.15,.55,.92)])")
node ../run.cjs still $T; python3 ../sheet.py
