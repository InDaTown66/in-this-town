#!/bin/bash
# inside epNN: draws 2 pictures per shot and lays them out in look0.jpg, look1.jpg ... LOOK at them all
rm -rf st look?.jpg; T=$(node ../kit/run.cjs ev | python3 -c "
import json,sys
s=json.load(sys.stdin);L=json.load(open('lines.json'))['len'];s.append(L)
print(*[round(a+(b-a)*f,2) for a,b in zip(s,s[1:]) for f in((.45,.88) if b-a>1.2 else (.6,))])")
node ../kit/run.cjs still $T $@; python3 - <<'P'
import cv2,glob,numpy as np
fs=sorted(glob.glob('st/*.jpg'),key=lambda f:float(f[3:-4]))
for s in range(0,len(fs),30):
    o=[]
    for f in fs[s:s+30]:
        i=cv2.resize(cv2.imread(f),(216,384),interpolation=cv2.INTER_AREA);cv2.putText(i,f[3:-4],(5,380),0,.5,(255,255,255),1);o.append(i)
    while len(o)%10:o.append(o[0]*0)
    cv2.imwrite(f'look{s//30}.jpg',np.vstack([np.hstack(o[k:k+10]) for k in range(0,len(o),10)]))
print(len(fs),'pictures')
P
