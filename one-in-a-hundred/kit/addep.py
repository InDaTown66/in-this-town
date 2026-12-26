"""python3 kit/addep.py LIVE_library.json OUT_library.json NN blob_url seconds "YYYY-MM-DD HH:MM"   adds (or replaces) one Levi episode in the library list; title and caption come from status.json. Touches no other record."""
import json,sys
src,out,n,url,sec,post=sys.argv[1:7];L=json.load(open(src));e=[x for x in json.load(open('status.json'))['episodes'] if x['n']==int(n)][0]
r=dict(id=f'ep{int(n):02d}',account='levi',n=int(n),title=e['title'],seconds=int(sec),status='needs-yes',post_at=post,caption=e['instagram_caption'],video=url,poster=f'p/ep{int(n):02d}.jpg',rev=1)
taken=[x['id'] for x in L if x.get('account')=='levi' and x['id']!=r['id'] and x.get('post_at')==post];assert not taken,taken
assert not any(x['id']==r['id'] for x in L),'already there: raise rev by hand';L.append(r)
json.dump(L,open(out,'w'),ensure_ascii=False,indent=1);print(len(L),r)
