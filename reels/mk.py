# mk.py id result.json : audio, word timings -> script.json, voice.wav, lines.json
import json,re,sys,subprocess,os
k,f=sys.argv[1:3];s=open(f).read();d=json.loads(s[s.index('{'):])
if 'transcripts' not in d:m=d['media'][0];d['transcripts']=[dict(words=m['words'],source=dict(url=m['url']))]  # the finished run status already holds free word timings
os.makedirs(k+'/takes',exist_ok=True);json.dump(d,open(k+'/takes/L1.json','w'));t=d['transcripts'][0]
if not os.path.exists(k+'/takes/L1.mp3'):subprocess.run(['curl','-sSf','-o',k+'/takes/L1.mp3',t['source']['url']],check=True)
w=[];b=0;br=[]
for x in t['words']:
    if x['type']!='word':continue
    s=x['text']
    if '[' in s:b=1
    if not b:w.append(s)
    if ']' in s:b=0;br.append(len(w))
L=[];c=[]
for i,s in enumerate(w):
    c.append(s)
    if re.search(r'[.?!]["”\']?$',s):L.append([str(len(L)+1),'L',' '.join(c),.42 if i+1 in br else .2]);c=[]
assert not c,c
L[-1][3]=2.2;json.dump({'lines':L},open(k+'/script.json','w'),indent=0)
subprocess.run(['cp','myth16/snd.py',k]);subprocess.run(['python3','../kit/voice.py'],cwd=k,check=True);print()
for l in L:print(l[0],l[2])
