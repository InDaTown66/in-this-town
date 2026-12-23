import json,glob,os,re,subprocess,numpy as np,soundfile as sf
R='/tmp/claude-tool-results/e6a30736-e95e-5a04-8799-34b1766af84f/'
F={'T1':'5c0a9df6','T2':'63dbdbae','T3':'6760b64e','N':'a0bfe597','D':'fa4e28f1'}
SR=44100
def words(k):
    d=json.load(open(glob.glob(R+f'*{F[k]}.txt')[0]));o=[];b=0
    for w in d['transcripts'][0]['words']:
        if w['type']!='word':continue
        x=w['text']
        if '[' in x:b=1
        if not b:o.append((x,w['start'],w['end']))
        if ']' in x:b=0
    return o
src=open('voice.py').read();ns={};exec(src[src.index('L=['):src.index("SR=24000")],ns);L=ns['L']
fix={'s2':"Sixty floors. Every one is worse than the last. And nobody has ever come back from floor fifty-nine.",'k1':'Ninety-seven.','k3':'Ninety-eight.','k5':'Ninety-nine.','c2':'Floor one. Done. Fifty-nine to go.','v2':'Levi. Oh, how interesting.'}
gap={'n1':.08,'h2':.12,'o2':1.05,'v2':.55,'d4':.80,'v3':2.5,'l1':.55,'w3':2.7,'q2':.95,'d1':.75}
L=[(i,w,fix.get(i,s),gap.get(i,p)) for i,w,s,p in L]
def load(k,tp):
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'el/{k}.mp3','-af',f'atempo={tp}','-ac','1','-ar',str(SR),f'el/{k}.wav'],check=True);return sf.read(f'el/{k}.wav')[0]
def build(tp):
    A={};W={}
    for k in F:
        q=tp if k[0]=='T' else 1.12 if k=='N' else 1.0;A[k]=load(k,q);W[k]=[(x,a/q,b/q) for x,a,b in words(k)]
    st={'T':[('T1',i) for i in range(len(W['T1']))]+[('T2',i) for i in range(len(W['T2']))]+[('T3',i) for i in range(len(W['T3']))],'N':[('N',i) for i in range(len(W['N']))],'D':[('D',i) for i in range(len(W['D']))]};pos=dict(T=0,N=0,D=0)
    t=.10;out=[];J=[]
    nm=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
    for i,w,s,p in L:
        toks=s.split();seg=st[w][pos[w]:pos[w]+len(toks)];pos[w]+=len(toks);k=seg[0][0];assert all(x[0]==k for x in seg),i
        ws=[W[k][x[1]] for x in seg];assert [nm(x[0]) for x in ws]==[nm(x) for x in toks],(i,[x[0] for x in ws],toks)
        a,b=ws[0][1],ws[-1][2];j=seg[0][1];prev=W[k][j-1][2] if j else 0;nx=W[k][seg[-1][1]+1][1] if seg[-1][1]+1<len(W[k]) else len(A[k])/SR
        s0=max(prev,a-.06);e0=min(nx,b+.14);c=A[k][int(s0*SR):int(e0*SR)].copy();lev=np.where(abs(c)>.012)[0];lo=max(0,lev[0]-int(.02*SR));hi=min(len(c),lev[-1]+int(.06*SR));c=c[lo:hi];s0+=lo/SR
        rel=[[x,u-s0,v-s0] for (x,u,v) in ws]
        for n in range(len(rel)-1):
            u,v=rel[n][2],rel[n+1][1];keep=.20 if rel[n][0][-1] in '.?!' else .10
            if v-u>keep+.05:
                cut=v-u-keep;m0=int((u+keep/2)*SR);m1=m0+int(cut*SR);z=int(.008*SR)
                a_,b_=c[:m0].copy(),c[m1:].copy();a_[-z:]*=np.linspace(1,0,z);b_[:z]*=np.linspace(0,1,z);c=np.concatenate([a_,b_])
                for r in rel[n+1:]:r[1]-=cut;r[2]-=cut
        f=int(.006*SR);c[:f]*=np.linspace(0,1,f);c[-f*2:]*=np.linspace(1,0,f*2);c=c/np.sqrt((c[abs(c)>.02]**2).mean())*.14
        J.append(dict(id=i,w=w,t=s,s=round(t,3),e=round(t+len(c)/SR,3),words=[[x,round(t+max(0,u),3),round(t+min(len(c)/SR,v),3)] for (x,u,v) in rel]));out.append((t,c));t+=len(c)/SR+p
    return t,out,J
tp=1.06
for _ in range(4):
    T,out,J=build(round(tp,3));print(round(tp,3),round(T,1))
    if T<=177.2:break
    tp*=1+ (T-176.6)/140
N=int(T*SR);m=np.zeros(N)
for s,c in out:
    q=int(s*SR);c=c[:N-q];m[q:q+len(c)]+=c
sf.write('voice.wav',np.clip(m,-1,1),SR);json.dump(dict(len=round(T,2),lines=J),open('lines.json','w'))
for x in J:print(x['id'],x['s'],x['e'],end=' | ')
