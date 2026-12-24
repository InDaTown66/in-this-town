"""addstat.py ids...  adds finished videos to reels/status.json (caption, cover) ready to post after his yes"""
import json,sys;sys.path.insert(0,'/home/claude/reels')
from meta import rec
P='/home/claude/in-this-town/reels/status.json';S=json.load(open(P))
for k in sys.argv[1:]:
    t,c,cap,d=__import__('meta').rec(k)
    S['reels']=[r for r in S['reels'] if r['id']!=k]+[dict(id=k,account='myths' if k[0]=='m' else 'history',title=t,file=f'reels/{k}.mp4',rev=1,cover_ms=int(c*1000),post_after=None,caption=cap,posted=None)]
json.dump(S,open(P,'w'),ensure_ascii=False,indent=1);print(len(S['reels']))
