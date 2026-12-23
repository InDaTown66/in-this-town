"""Free offline check that every word can be understood over the music. Run inside epNN after render.sh: python3 ../kit/check_words.py"""
import json,re,os,subprocess,difflib,numpy as np,soundfile as sf
M=os.path.expanduser('~/asr/sherpa-onnx-whisper-small.en')
if not os.path.isdir(M):
    os.makedirs(os.path.dirname(M),exist_ok=True)
    subprocess.run('curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.en.tar.bz2 | tar xj -C ~/asr',shell=True,check=True)
import sherpa_onnx
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'/small.en-encoder.int8.onnx',decoder=M+'/small.en-decoder.int8.onnx',tokens=M+'/small.en-tokens.txt',num_threads=2)
subprocess.run('ffmpeg -y -v error -i out.mp4 -vn -ac 1 -ar 16000 chk.wav',shell=True,check=True)
a,sr=sf.read('chk.wav',dtype='float32');J=json.load(open('lines.json'))['lines'];n=lambda s:re.sub(r"[^a-z0-9' ]",' ',s.lower()).split();ok=tot=0
for l in J:
    st=r.create_stream();st.accept_waveform(sr,np.concatenate([np.zeros(3200,'f'),a[int(max(0,l['s']-.1)*sr):int((l['e']+.15)*sr)],np.zeros(8000,'f')]));r.decode_stream(st)
    h=n(st.result.text);w=n(l['t']);k=sum(b.size for b in difflib.SequenceMatcher(None,w,h).get_matching_blocks());ok+=k;tot+=len(w)
    if k<len(w):print(l['id'],'SCRIPT:',' '.join(w),'| HEARD:',' '.join(h))
print(f'{ok}/{tot} words understood (numbers written as digits count as misses; ignore those)')
