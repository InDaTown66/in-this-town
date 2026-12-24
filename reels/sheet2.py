import cv2,glob,numpy as np,sys
i=[cv2.resize(cv2.imread(x),(243,432),interpolation=3) for x in sorted(glob.glob('st/*.jpg'),key=lambda f:float(f[3:-4]))]
while len(i)%8:i.append(i[0]*0)
cv2.imwrite('s.jpg',np.vstack([np.hstack(i[k:k+8]) for k in range(0,len(i),8)]))
