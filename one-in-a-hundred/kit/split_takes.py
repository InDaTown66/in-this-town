"""Share recordings between episodes. usage: python3 split_takes.py plan.json
plan: {"files":[saved transcript json,...], "takes":{"generation id":["mp3 path","letter",[episodes in order]]}}"""
import json,sys,re,subprocess,os
P=json.load(open(sys.argv[1]));TR={t['generation_id']:t for f in P['files'] for t in json.load(open(f))['transcripts']}
nm=lambda s:re.sub(r"[^a-z0-9']",'',s.lower());VID={k:v['id'] for k,v in json.load(open('canon.json'))['voices'].items()}
for g,(mp3,w,eps) in P['takes'].items():
    ws=[];b=0
    for x in TR[g]['words']:
        if x['type']!='word':continue
        t=x['text']
        if '[' in t:b=1
        if not b:ws.append(x)
        if ']' in t:b=0
    i=0
    for e in eps:
        d=f'ep{e:02d}';toks=[t for l in json.load(open(d+'/script.json'))['lines'] if l[1]==w for t in l[2].split()];seg=ws[i:i+len(toks)]
        bad=[(a,x['text']) for a,x in zip(toks,seg) if nm(a)!=nm(x['text'])]
        if bad or len(seg)<len(toks):print(d,w,'MISMATCH',bad[:8],len(seg),len(toks))
        a=0 if i==0 else (ws[i-1]['end']+seg[0]['start'])/2;j=i+len(toks);z=1e9 if j>=len(ws) else (seg[-1]['end']+ws[j]['start'])/2
        subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a),'-i',mp3]+(['-t',str(z-a)] if z<1e8 else [])+['-b:a','192k',f'{d}/takes/{w}1.mp3'],check=True)
        json.dump({'transcripts':[{'words':[dict(type='word',text=x['text'],start=max(0,x['start']-a),end=x['end']-a) for x in seg]}]},open(f'{d}/takes/{w}1.json','w'));i=j
        p=d+'/voices_used.json';v=json.load(open(p)) if os.path.exists(p) else {};v[w]=VID[w];json.dump(v,open(p,'w'))
    if i!=len(ws):print(w,eps,'left over',len(ws)-i)
