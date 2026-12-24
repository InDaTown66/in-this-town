# First save the LIVE library.json (read_file) to /home/claude/lib/site/library.json, and write blobs.json {"myth11":"<opaque_id>",...} with only the new ids.
import json,sys;sys.path.insert(0,'/home/claude/reels')
from meta import rec
b=json.load(open('/home/claude/reels/blobs.json'));P='/home/claude/lib/site/library.json';L=json.load(open(P))
for k in sorted(b):
    t,c,cap,d=rec(k);acc='myths' if k[0]=='m' else 'history'
    r=dict(id=k,account=acc,n=int(k[4:]),title=t,seconds=d,status='needs-yes',post_at=None,caption=cap,video='/_blob/'+b[k],poster=f'p/{k}.jpg',rev=1)
    L=[x for x in L if x['id']!=k]+[r]
for x in L:
    if x['id']=='myth01' and x['status']=='needs-yes':x['post_at']=None
o={'levi':0,'myths':1,'history':2};L.sort(key=lambda x:(o[x['account']],x['n']))
open(P,'w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in L)+'\n]\n');print(len(L))
