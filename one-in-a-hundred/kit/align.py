"""Newest way to share recordings (from episode 39): python3 kit/align.py TRANSCRIPTS.json plan.json RAWDIR
plan: {"T1":["transcript generation id","T",[39]], "N":["id","N",[39,40]], ...}  T3, T4 ... are matched to the lines that follow the ones before them.
Lines up the transcript with script.json even when it spells words differently (numbers, "the four fifteen"), then writes epNN/takes/."""
import json,sys,re,subprocess,os,difflib
TR={t['generation_id']:t for t in json.load(open(sys.argv[1]))['transcripts']};P=json.load(open(sys.argv[2]));RAW=sys.argv[3]
nm=lambda s:re.sub(r"[^a-z0-9]",'',s.lower());VID={k:v['id'] for k,v in json.load(open('canon.json'))['voices'].items()}
used={}
for name,(g,w,eps) in P.items():
    ws=[];b=0
    for x in TR[g]['words']:
        if x['type']!='word':continue
        if '[' in x['text']:b=1
        if not b:ws.append(x)
        if ']' in x['text']:b=0
    i=0
    for e in eps:
        d=f'ep{e:02d}';allt=[t for l in json.load(open(d+'/script.json'))['lines'] if l[1]==w for t in l[2].split()];u0=used.get((e,w),0);toks=allt[u0:]
        seg=ws[i:];sm=difflib.SequenceMatcher(None,[nm(t) for t in toks],[nm(x['text']) for x in seg],autojunk=False);out=[];last=0
        for op,a,b2,c,dd in sm.get_opcodes():
            if op=='equal':
                for k in range(b2-a):out.append(dict(type='word',text=toks[a+k],start=seg[c+k]['start'],end=seg[c+k]['end']));last=c+k+1
            elif a<b2 and c<dd and not(b2==len(toks) and b2-a>8):
                print(name,d,'fixed:',toks[a:b2],'heard as',[x['text'] for x in seg[c:dd]][:8]);s0=seg[c]['start'];s1=seg[min(dd,c+max(1,b2-a) if b2==len(toks) else dd)-1]['end'];L=[len(t)+1 for t in toks[a:b2]];q=0
                for t,l in zip(toks[a:b2],L):out.append(dict(type='word',text=t,start=s0+(s1-s0)*q/sum(L),end=s0+(s1-s0)*(q+l)/sum(L)));q+=l
                last=dd
            elif a<b2 and not b2==len(toks):print(name,d,'MISSING',toks[a:b2])
            elif c<dd and b2<len(toks):print(name,d,'EXTRA words',[x['text'] for x in seg[c:dd]])
            if b2==len(toks) and op!='equal':break
        used[(e,w)]=u0+len(out);n=i+last
        a=0 if i==0 else (ws[i-1]['end']+ws[i]['start'])/2;z=None if n>=len(ws) else (ws[n-1]['end']+ws[n]['start'])/2
        k=f"{w}{1+sum(os.path.exists(f'{d}/takes/{w}{j}.mp3') for j in range(1,9))}";os.makedirs(d+'/takes',exist_ok=True)
        subprocess.run(['ffmpeg','-y','-v','error','-ss',str(a),'-i',f'{RAW}/{name}.mp3']+(['-t',str(z-a)] if z else [])+['-b:a','192k',f'{d}/takes/{k}.mp3'],check=True)
        json.dump({'transcripts':[{'words':[dict(type='word',text=x['text'],start=max(0,x['start']-a),end=x['end']-a) for x in out]}]},open(f'{d}/takes/{k}.json','w'));i=n
        p=d+'/voices_used.json';v=json.load(open(p)) if os.path.exists(p) else {};v[w]=VID[w];json.dump(v,open(p,'w'));print(name,d,k,len(out),'words')
    if i!=len(ws):print(name,'LEFT OVER',[x['text'] for x in ws[i:]][:12])
for (e,w),n in used.items():
    m=sum(len(l[2].split()) for l in json.load(open(f'ep{e:02d}/script.json'))['lines'] if l[1]==w)
    if n!=m:print('PROBLEM',e,w,n,'of',m)
