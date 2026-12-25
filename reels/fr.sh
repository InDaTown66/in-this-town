cd /home/claude/reels/$1; shift; rm -rf fr; mkdir fr; for s in $@; do ffmpeg -y -v error -ss $s -i out.mp4 -frames:v 1 -vf scale=270:-1 fr/$s.jpg; done; python3 -c "
import cv2,glob,numpy as np
i=[cv2.imread(f) for f in sorted(glob.glob('fr/*.jpg'),key=lambda f:float(f[3:-4]))]
while len(i)%7:i.append(i[0]*0)
cv2.imwrite('f.jpg',np.vstack([np.hstack(i[k:k+7]) for k in range(0,len(i),7)]))"
