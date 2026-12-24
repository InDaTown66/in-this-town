cd /home/claude/reels/$1;shift;python3 ../build.py;rm -rf st;node ../kit/run.cjs still $@;python3 ../sheet2.py
