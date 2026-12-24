"""usage: takes.py  (reads flows.json {"flow_id":"myth11",...}; finds the saved run-status results, downloads audio, writes script.json, runs voice.py)"""
import json,glob,os,re,subprocess
M=json.load(open('flows.json'))
for f in glob.glob('/tmp/claude-tool-results/*/*.txt'):
    try:d=json.load(open(f))
    except Exception:continue
    if not isinstance(d,dict):continue
    k=M.get(d.get('flow_id'))
    if not k or not d.get('transcripts'):continue
    os.makedirs(k+'/takes',exist_ok=True);json.dump(d,open(k+'/takes/L1.json','w'))
    t=d['transcripts'][0]
    if not os.path.exists(k+'/takes/L1.mp3'):subprocess.run(['curl','-sf','-o',k+'/takes/L1.mp3',t['source']['url']],check=True)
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
    for x in('snd.py',):subprocess.run(['cp',('medusa/' if k[0]=='m' else 'dance/')+x,k])
    r=subprocess.run(['python3','../kit/voice.py'],cwd=k,capture_output=True,text=True)
    print('##',k,r.stdout.strip().split('\n')[-1],r.stderr[-300:])
