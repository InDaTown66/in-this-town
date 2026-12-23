import cv2,glob,numpy as np,sys
fs=sorted(glob.glob('st/*.jpg')); n=int(sys.argv[1]) if len(sys.argv)>1 else 7
ims=[]
for f in fs:
    i=cv2.resize(cv2.imread(f),(270,480),interpolation=cv2.INTER_AREA); cv2.putText(i,f[3:-4],(6,20),0,.6,(0,0,0),4); cv2.putText(i,f[3:-4],(6,20),0,.6,(255,255,255),1); ims.append(i)
while len(ims)%n: ims.append(ims[0]*0)
rows=[np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]
for j in range(0,len(rows),3): cv2.imwrite(f'sheet{j//3}.jpg',np.vstack(rows[j:j+3]))
print(len(fs))
