# big.sh id times... : chosen moments at a larger size, b.jpg
cd /home/claude/reels/$1;shift;python3 ../build.py;rm -rf st;node ../kit/run.cjs still $@ >/dev/null;python3 -c "
import cv2,glob,numpy as np
i=[cv2.resize(cv2.imread(x),(405,720),interpolation=3) for x in sorted(glob.glob('st/*.jpg'),key=lambda f:float(f[3:-4]))]
while len(i)%5:i.append(i[0]*0)
cv2.imwrite('b.jpg',np.vstack([np.hstack(i[k:k+5]) for k in range(0,len(i),5)]))"
