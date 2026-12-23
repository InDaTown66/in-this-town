"""script.json: {"lines":[[id,who,text,pause_after],...]}  who = one letter: T Levi, N Nib, D Mr Tender, others for guests.
takes/ holds one mp3 + one transcript json per recording: T1.mp3 T1.json T2.mp3 ... N1.mp3 D1.mp3 (first letter = who, in script order).
The json is the saved creative_get_flow_run_status result (has transcripts[0].words). Writes voice.wav + lines.json, always under 178.8 s."""
import json,glob,os,re,subprocess,sys,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d
SR=44100
MP={os.path.basename(f)[:-4]:f for f in sorted(glob.glob('takes/*.mp3'))};TR={k:f'takes/{k}.json' for k in MP}
L=json.load(open('script.json'))['lines']
def words(k):
    d=json.load(open(TR[k]));o=[];b=0
    for w in d['transcripts'][0]['words']:
        if w['type']!='word':continue
        x=w['text']
        if '[' in x:b=1
        if not b:o.append((x,w['start'],w['end']))
        if ']' in x:b=0
    for i,(x,u,v) in enumerate(o): # very short timings are wrong: give the word the room it has
        n=o[i+1][1] if i+1<len(o) else v+1
        if v-u<.08 and n-v>.3:o[i]=(x,u,min(n-.1,u+.6))
    return o
def load(k,tp):
    subprocess.run(['ffmpeg','-y','-v','error','-i',MP[k],'-af',f'atempo={tp}','-ac','1','-ar',str(SR),f'{k}.wav'],check=True);return sf.read(f'{k}.wav')[0]
def build(tp):
    A={};W={};E_={}
    for k in MP:
        q=tp if k[0]=='T' else 1.12 if k[0]=='N' else 1.0;A[k]=load(k,q);W[k]=[(x,a/q,b/q) for x,a,b in words(k)];E_[k]=np.sqrt(uniform_filter1d(A[k]**2,int(.012*SR))+1e-12)
    st={w:[(k,i) for k in sorted(MP) if k[0]==w for i in range(len(W[k]))] for w in {l[1] for l in L}};pos={w:0 for w in st}
    t=.10;out=[];J=[]
    nm=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
    for i,w,s,p in L: # pause null = recorded but left out
        toks=s.split();seg=st[w][pos[w]:pos[w]+len(toks)];pos[w]+=len(toks);k=seg[0][0];assert all(x[0]==k for x in seg),i
        ws=[W[k][x[1]] for x in seg];assert [nm(x[0]) for x in ws]==[nm(x) for x in toks],(i,[x[0] for x in ws],toks)
        if p is None:continue
        # split between lines at the quietest moment, then shorten ONLY real silence (never speech)
        x_=A[k];env=E_[k];j=seg[0][1];z_=seg[-1][1]
        def quiet(u,v):
            i0,i1=int(max(0,min(u,v)-.10)*SR),int(min(len(x_)/SR,max(u,v)+.10)*SR);q=env[i0:i1];return i0+int(np.argmin(q))
        i0=quiet(W[k][j-1][2],ws[0][1]) if j else 0;i1=quiet(ws[-1][2],W[k][z_+1][1]) if z_+1<len(W[k]) else len(x_)
        c=x_[i0:i1].copy();e=env[i0:i1];ref=np.percentile(e,85);on=np.where(e>ref*.05)[0];lo=max(0,on[0]-int(.04*SR));hi=min(len(c),on[-1]+int(.12*SR));c=c[lo:hi];e=e[lo:hi];s0=(i0+lo)/SR
        sil=np.concatenate([[0],(e<ref*.05).astype(int),[0]]);d=np.diff(sil);cuts=[]
        for u,v in zip(np.where(d==1)[0],np.where(d==-1)[0]):
            if u==0 or v>=len(c):continue
            keep=int(.24*SR)
            if v-u>keep+int(.04*SR):cuts.append((u+int(.15*SR),v-int(.09*SR)))
        parts=[];p0=0;zf=int(.01*SR)
        for u,v in cuts:parts.append(c[p0:u].copy());p0=v
        parts.append(c[p0:].copy())
        for n in range(len(parts)):
            if n:parts[n][:zf]*=np.linspace(0,1,zf)
            if n<len(parts)-1:parts[n][-zf:]*=np.linspace(1,0,zf)
        c=np.concatenate(parts);mp_=lambda u:max(0,u-sum(max(0,min(int(u*SR),q)-p)/SR for p,q in cuts))
        rel=[[x,mp_(u-s0),mp_(v-s0)] for (x,u,v) in ws]
        f=int(.005*SR);c[:f]*=np.linspace(0,1,f);c[-f*3:]*=np.linspace(1,0,f*3);c=c/np.sqrt((c[abs(c)>.02]**2).mean())*.14
        J.append(dict(id=i,w=w,t=s,s=round(t,3),e=round(t+len(c)/SR,3),words=[[x,round(t+max(0,u),3),round(t+min(len(c)/SR,v),3)] for (x,u,v) in rel]));out.append((t,c));t+=len(c)/SR+p
    return t,out,J
tp=1.0
while 1:
    T,out,J=build(round(tp,3));print('speed',round(tp,3),'length',round(T,1))
    if T<=178.8:break
    tp+=max(.01,(T-178.4)/170)
    if tp>1.12:sys.exit(f'TOO LONG: cut lines from script.json (about {T-178.5:.0f} s too much at this speed). Never go faster than 1.12, it sounds rushed and unclear.')
N=int(T*SR);m=np.zeros(N)
for s,c in out:
    q=int(s*SR);c=c[:N-q];m[q:q+len(c)]+=c
sf.write('voice.wav',np.clip(m,-1,1),SR);# how open each speaker's mouth is, 30 times a second
ENV={}
for (st_,c),j in zip(out,J):
    w=j['w'] if j['w']!='L' else 'T';v=ENV.setdefault(w,np.zeros(int(T*30)+3));n=int(len(c)/SR*30)
    for f in range(n):
        x=np.sqrt((c[int(f/30*SR):int((f+1)/30*SR)]**2).mean());i=int(round(st_*30))+f
        if i<len(v):v[i]=min(1,max(0,(x-.02)/.16))
json.dump(dict(len=round(T,2),lines=J,env={k:[round(float(x),2) for x in v] for k,v in ENV.items()}),open('lines.json','w'))
for x in J:print(x['id'],x['s'],x['e'],end=' | ')
