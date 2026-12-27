# addlib2.py LIVE.json OUT.json id=video_opaque,poster_opaque ... : adds new records (both files in asset storage), touches nothing else
import json,sys;sys.path.insert(0,'/home/claude/reels')
from meta import rec
s=open(sys.argv[1]).read();L=json.loads(s);n=len(L)
for a in sys.argv[3:]:
    k,v=a.split('=');v,p=v.split(',');assert not any(x['id']==k for x in L),k
    t,c,cap,d=rec(k);L.append(dict(id=k,account='myths' if k[0]=='m' else 'history',n=int(k[4:]),title=t,seconds=d,status='needs-yes',post_at=None,caption=cap,video='/_blob/'+v,poster='/_blob/'+p,rev=1))
o=json.dumps(L,ensure_ascii=False,indent=1);open(sys.argv[2],'w').write(o);print(n,'->',len(L),len(s.encode()),len(o.encode()))
