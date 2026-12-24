#!/bin/bash
# renders every id added to q.txt, one at a time, until STOP appears
cd /home/claude/reels; touch q.txt done.txt
while [ ! -f STOP ]; do k=$(grep -vxFf done.txt q.txt | head -1); if [ -z "$k" ]; then sleep 4; continue; fi
(cd $k; rm -rf r; python3 ../build.py; node ../kit/run.cjs ev >/dev/null; bash ../kit/render.sh > all.log 2>&1; python3 ../kit/check_words.py > words.log 2>&1); echo $k >> done.txt; done
