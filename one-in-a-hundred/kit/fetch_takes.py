"""python3 kit/fetch_takes.py epNN AUDIO_STATUS.json NAME=generation_id ...  downloads finished recordings from a saved creative_get_flow_run_status file into epNN/takes/NAME.mp3
python3 kit/fetch_takes.py epNN words TRANSCRIPT_STATUS.json  saves each transcript next to the recording whose words fit it best"""
import json,sys,subprocess,re,glob,os
ep=sys.argv[1]
if sys.argv[2]!='words':
    M={m['generation_id']:m for m in json.load(open(sys.argv[2]))['media']}
    for a in sys.argv[3:]:
        n,g=a.split('=');m=M[g];subprocess.run(['curl','-sSfL','-o',f'{ep}/takes/{n}.mp3',m['master_url']],check=True)
        json.dump(m.get('words') or [{'text':x,'type':'word'} for x in re.sub(r'\[[^\]]*\]','',m['prompt']).split()],open(f'{ep}/takes/{n}.tts','w'));print(n,os.path.getsize(f'{ep}/takes/{n}.mp3'),m['duration_secs'],m['voice']['name'])
else:
    nm=lambda s:re.sub(r"[^a-z' ]",'',re.sub(r'\[[^\]]*\]','',s.lower())).split()
    T=json.load(open(sys.argv[3]))['transcripts'];K={f:set(nm(' '.join(w['text'] for w in json.load(open(f))))) for f in glob.glob(ep+'/takes/*.tts')}
    for t in T:
        s=set(nm(' '.join(w['text'] for w in t['words'])));f=max(K,key=lambda f:len(K[f]&s)/len(K[f]|s));json.dump({'transcripts':[t]},open(f[:-4]+'.json','w'));print(f,round(len(K[f]&s)/len(K[f]|s),2),' '.join(w['text'] for w in t['words'] if w['type']=='word'))
