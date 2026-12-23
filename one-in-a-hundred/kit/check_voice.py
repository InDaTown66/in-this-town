"""Same as check_words.py but on the voice alone (voice.wav): python3 ../kit/check_voice.py. If a word is wrong here too it is how it was said; if only check_words is wrong, a sound effect is covering it."""
import json,re,os,numpy as np,soundfile as sf,sherpa_onnx,subprocess,sys
M=os.path.expanduser('~/asr/sherpa-onnx-whisper-small.en');r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'/small.en-encoder.int8.onnx',decoder=M+'/small.en-decoder.int8.onnx',tokens=M+'/small.en-tokens.txt',num_threads=2)
subprocess.run('ffmpeg -y -v error -i voice.wav -ac 1 -ar 16000 chkv.wav',shell=True,check=True);a,sr=sf.read('chkv.wav',dtype='float32')
for l in json.load(open('lines.json'))['lines']:
    if len(sys.argv)>1 and l['id'] not in sys.argv[1:]:continue
    st=r.create_stream();st.accept_waveform(sr,np.concatenate([np.zeros(3200,'f'),a[int(max(0,l['s']-.1)*sr):int((l['e']+.15)*sr)],np.zeros(8000,'f')]));r.decode_stream(st);print(l['id'],l['t'],'| HEARD:',st.result.text)
