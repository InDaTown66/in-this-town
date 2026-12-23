from kokoro_onnx import Kokoro
import numpy as np, json, subprocess, soundfile as sf
from scipy.signal import butter,sosfilt
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
V={'T':('bm_fable',1.17,1.0),'N':('bm_daniel',1.12,1.22),'D':('bm_lewis',.92,.93)}
# id, who, text, pause after (seconds)
L=[('h1','T',"I've killed ninety-nine slimes today. And I got nothing.",.12),('h2','T',"Not a coin. Not a sock.",.15),('h3','T',"And number one hundred is about to change my life.",.55),
('n1','T',"Here's how it works for normal people.",.10),('n2','T',"You hit a monster. You hit about ten of them. Something falls out.",.12),('n3','T',"A sword. A hat. It's a good system. Everyone loves it.",.30),
('m1','T',"Here's how it works for me.",.25),('m2','N',"No drop.",.16),('m3','N',"No drop.",.12),('m4','N',"No drop.",.12),('m5','N',"Still no drop.",.35),
('b1','T',"That's Nib. He's my test result.",.18),('b2','T',"When I was six, they measured my drop rate. One in a hundred. Ten times worse than anyone alive.",.15),('b3','T',"The man doing the test asked if I'd considered baking.",.18),('b4','T',"Then the paper folded itself into a bird. And it's been disappointed in me ever since.",.40),
('u1','T',"I did consider baking. But then my mum fell asleep. And she didn't wake up.",.30),('u2','T',"That was forty days ago.",.45),
('s1','T',"There's only one thing that can wake her. It's in a chest, at the bottom of the Stack.",.15),('s2','T',"Sixty floors. Every one is worse than the last. And nobody has ever come back from floor fifty nine.",.40),
('p1','T',"My power is three. A goose is four.",.35),('p2','T',"So I took her soup spoon. And I went in.",.45),
('g1','T',"Slime one. Nothing. Slime ten. Nothing.",.12),('g2','T',"The boy next to me got a sword on his second one. He already had a sword. He said it was the wrong colour.",.30),
('g3','T',"Slime fifty. My spoon cracked.",.16),('g4','T',"Slime eighty. It started raining. We were indoors.",.25),('g5','T',"By slime ninety, people had stopped to watch. Somebody was selling snacks.",.35),
('k1','T',"Ninety seven.",.14),('k2','N',"No drop.",.14),('k3','T',"Ninety eight.",.14),('k4','N',"No drop.",.14),('k5','T',"Ninety nine.",.55),
('o1','T',"And then there was one left. It looked as tired as I was.",.25),('o2','T',"I said sorry. And I swung.",1.05),
('d1','T',"The whole floor went quiet.",.95),('d2','T',"See, there's one thing nobody ever tested. Not how often I get loot. How good it is.",.20),('d3','T',"For normal people, a legendary is one in a thousand.",.14),('d4','T',"For me? It's one in ten.",.85),
('l1','T',"It was a ladle.",.65),('l2','T',"It was a legendary ladle.",.40),('l3','N',"Oh. Oh no.",.40),
('e1','T',"Plus eight hundred and forty power. My hair stood up. My hat stood up.",.12),('e2','T',"Somewhere, a goose felt threatened.",.50),
('q1','T',"Then the ground moved.",.45),('q2','T',"Because if you hit a hundred slimes in one afternoon, somebody comes to ask why.",1.05),('q3','T',"The Slime King. Power, eight hundred.",.35),
('r1','T',"The boy with two swords ran past me. Then back the other way. Then past me again.",.35),
('f1','T',"The King hit me once.",.55),('f2','T',"I went through a tree. Then a second tree. I'd like to apologise to the second tree.",.40),('f3','T',"He swallowed the path. He swallowed the snack stall. And then he looked at me.",.45),
('w1','T',"But the ladle was humming. And the tighter I held it, the louder it got.",.30),('w2','T',"So I stopped running.",.75),('w3','T',"I only swung it once.",2.9),
('a1','T',"When I could see again, there was a hole where the King used to be. And stairs, going down.",.35),('a2','T',"The boy offered me both his swords.",.20),('a3','T',"I told him they were the wrong colour.",.50),
('c1','N',"The King counts as fifty. Fifty more, and you get another one.",.30),('c2','T',"Floor one. Done. Fifty nine to go.",.65),
('v1','T',"And a very long way below me, a man with a coin for a face put down his tea.",.45),('v2','D',"Oh, how interesting.",.45),('v3','D',"He's lucky.",2.6)]
SR=24000;t=.12;out=[];T=[]
for i,w,s,p in L:
    v,sp,pi=V[w];a,_=k.create(s,voice=v,speed=sp/pi,lang='en-gb');a=np.trim_zeros(a);n=np.where(abs(a)>.012)[0];a=a[max(0,n[0]-300):n[-1]+700]
    if pi!=1: a=np.interp(np.arange(0,len(a),pi),np.arange(len(a)),a)
    a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.13
    if w=='N':a=sosfilt(butter(2,[350,5200],'band',fs=SR,output='sos'),a)*1.25
    if w=='D':d=int(.11*SR);b=np.zeros(len(a)+4*d);b[:len(a)]+=a;[b.__setitem__(slice(j*d,j*d+len(a)),b[j*d:j*d+len(a)]+a*.32*.5**(j-1)) for j in(1,2,3)];a=b;p=max(.1,p-.44)
    T.append(dict(id=i,w=w,t=s,s=round(t,3),e=round(t+len(a)/SR,3)));out.append((t,a));t+=len(a)/SR+p
N=int(t*SR);m=np.zeros(N)
for s,a in out:q=int(s*SR);m[q:q+len(a)]+=a[:N-q]
sf.write('voice.wav',np.clip(m,-1,1),SR);json.dump(dict(len=round(t,2),lines=T),open('lines.json','w'))
print(round(t,1),'s',sum(len(x[2].split())for x in L),'words');print(' '.join(f"{x['id']}:{x['s']:.1f}" for x in T))
