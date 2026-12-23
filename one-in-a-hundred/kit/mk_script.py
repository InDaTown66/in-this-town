import json,sys
o=[]
for l in open(sys.argv[1]):
    l=l.strip()
    if not l:continue
    i,w,p,t=l.split('|');o.append([i,w,t,float(p)])
json.dump({"lines":o},open(sys.argv[2],'w'),indent=0,ensure_ascii=False)
from collections import Counter
print(sum(len(x[2].split()) for x in o),'words',sum(x[3] for x in o),'pauses');c=Counter()
for x in o:c[x[1]]+=len(x[2])
print(c)
