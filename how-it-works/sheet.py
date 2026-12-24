import cv2,glob,numpy as np
i=[cv2.resize(cv2.imread(x),(270,480),interpolation=3) for x in sorted(glob.glob('st/*.jpg'),key=lambda f:float(f[3:-4]))]
while len(i)%7:i.append(i[0]*0)
cv2.imwrite('s.jpg',np.vstack([np.hstack(i[k:k+7]) for k in range(0,len(i),7)]))
