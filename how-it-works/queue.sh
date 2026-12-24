#!/bin/bash
# renders each id written to q.txt, one at a time, then checks words and makes the check sheet; stops when STOP exists
cd /home/claude/how; touch q.txt done.txt
while [ ! -f STOP ]; do k=$(grep -vxFf done.txt q.txt | head -1); if [ -z "$k" ]; then sleep 4; continue; fi
./render.sh $k > $k/all.log 2>&1; (cd $k; python3 ../kit/check_words.py > words.log 2>&1; rm -rf ck; mkdir ck; ffmpeg -v error -i out.mp4 -vf "fps=1/1.4,scale=216:-1" ck/%03d.jpg; python3 -c "
import cv2,glob,numpy as np
i=[cv2.imread(f) for f in sorted(glob.glob('ck/*'))]
while len(i)%10:i.append(i[0]*0)
cv2.imwrite('ck.jpg',np.vstack([np.hstack(i[k:k+10]) for k in range(0,len(i),10)]))"); echo $k >> done.txt; done
