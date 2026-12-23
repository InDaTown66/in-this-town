import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
S=44100;D=63.6;N=int(S*D);t=np.arange(N)/S;r=np.random.RandomState(4)
fx=np.zeros((N,2));mu=np.zeros((N,2))
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=S,output='sos'),x)
def q_(d):return np.arange(int(d*S))/S
def put(x,at,g=1,pan=0,bus=None):
    b=fx if bus is None else bus;i=int(at*S)
    if i>=N:return
    x=x[:N-i];b[i:i+len(x),0]+=x*g*min(1,1-pan);b[i:i+len(x),1]+=x*g*min(1,1+pan)
def boom(f=50,d=.9,k=5):q=q_(d);return np.sin(2*np.pi*(f*q+f*1.2*(1-np.exp(-q*20))/20*2))*np.exp(-q*k)+.3*bp(r.randn(len(q)),80,600)*np.exp(-q*14)
def beep(f=1050,d=.17):q=q_(d);e=np.minimum(1,q*200)*np.minimum(1,(d-q)*90);return (np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*2*f*q)+.2*np.sin(2*np.pi*3*f*q))*e*.6
def pop(f=520,d=.11):q=q_(d);return np.sin(2*np.pi*(f*q+f*2.2*q*q*4))*np.exp(-q*34)
def whoosh(d=.4,a=400,b=3500):
    q=q_(d);n=r.randn(len(q));lo=bp(n,a,a*2.5);hi=bp(n,b*.5,b);u=q/d;return (lo*(1-u)+hi*u)*np.sin(np.pi*u)**1.5
def slide(f0,f1,d):q=q_(d);u=q/d;f=f0*(f1/f0)**u;return np.sin(2*np.pi*np.cumsum(f)/S+.25*np.sin(2*np.pi*6*q))*np.minimum(1,q*60)*np.minimum(1,(d-q)*30)*.7
def splash(d=.8):q=q_(d);return bp(r.randn(len(q)),500,6500)*np.exp(-q*5.5)*(1+.5*np.sin(2*np.pi*23*q))+sum(np.sin(2*np.pi*(300+90*i)*q*(1+q*2))*np.exp(-q*12)*(q>.03*i) for i in range(4))*.12
def splat():q=q_(.45);return bp(r.randn(len(q)),150,1800)*np.exp(-q*13)*1.4+np.sin(2*np.pi*(180*q-120*q*q))*np.exp(-q*11)*.7
def bonk():q=q_(.7);return sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,a,k in((310,.7,16),(622,.4,7),(1330,.35,6),(2210,.2,8)))+.5*r.randn(len(q))*np.exp(-q*220)
def bell(f=880,d=1.4,k=3):q=q_(d);return sum(a*np.sin(2*np.pi*f*m*q)*np.exp(-q*k*j) for m,a,j in((1,.6,1),(2.76,.3,1.8),(5.4,.15,3)))
def tick():q=q_(.05);return r.randn(len(q))*np.exp(-q*300)*.6+np.sin(2*np.pi*1800*q)*np.exp(-q*160)*.4
# ---- effects on the action
for a in(11.18,11.43,11.74,61.95,62.14,62.45):put(beep(),a,.30)
for a in(26.0,26.25):put(beep(900),a,.22)
for a in np.arange(.15,3.2,.4545):put(beep(1050,.10),a,.035,.5)
for a in np.arange(37.2,41.2,.4545):put(beep(1050,.10),a,.05,-.4)
put(pop(),3.75,.35,-.4);put(pop(620),3.82,.35,.4)
put(bell(990,.7,5),8.05,.22);put(bell(784,.9,5),8.27,.22)
for a in np.arange(8.6,10.3,.21):put(tick(),a,.18)
for a in(14.05,16.36):put(boom(90,.35,14),a,.35)
for a in(15.62,17.0,17.54):put(splat()*.3+np.pad(tick(),(0,len(splat())-len(tick()))),a,.55)
put(boom(70,.5,9),19.21,.45)
for a in(21.42,21.8,22.15):put(tick(),a,.35)
put(bonk(),22.46,.55);put(slide(400,900,.38),23.05,.2);put(splash(),23.46,.42);put(slide(420,1250,.62),24.08,.2);put(slide(1250,380,.62),24.72,.2);put(splat(),25.37,.9);put(boom(60,.5,8),25.37,.5)
put(splat(),26.64,1.0);put(whoosh(.3),27.92,.3);put(boom(75,.6,8)+0,28.22,.7);put(bonk(),28.22,.14)
q=q_(2.4);put(bp(r.randn(len(q)),250,900)*np.sin(np.pi*q/2.4),29.18,.25) # roof breeze
put(slide(500,1500,.16),32.2,.28);put(boom(55,.6,6),32.22,.4)
for a in(33.35,33.6,33.84,34.06):q=q_(.2);put(bp(np.sign(np.sin(2*np.pi*(70+40*q)*q)),300,1500)*np.sin(np.pi*q/.2),a,.16)
put(slide(1100,300,.78),34.22,.22);put(boom(42,1.3,4),35.0,1.1)
rum=bp(r.randn(N),35,170)*(1+.45*np.sin(2*np.pi*5.2*t));rum*=np.interp(t,[35.2,35.5,37.1,37.15,41.2,41.27,42.25,43.05,44.1,44.16],[0,.7,1.0,.35,1.15,.6,1.3,.7,1.3,0]);fx+=rum[:,None]*.75
for a in np.arange(41.3,43.05,.165):put(tick(),a,.32);
put(whoosh(.25),43.12,.4);put(bonk(),43.27,.25);put(boom(65,.6,8),43.62,.8);put(boom(48,.8,6),44.14,.9);put(whoosh(.7,300,4000),44.15,.5);put(slide(300,1300,1.1),44.6,.13);put(slide(1300,420,1.0),45.75,.13)
put(boom(45,1.2,4),46.98,1.2);put(bell(523,2,2),46.99,.35);put(bell(784,1.8,2),47.5,.22);put(bell(1047,2,2),48.0,.22)
for a in(49.0,49.3,49.6):put(tick(),a,.2)  # clock in the silence
put(whoosh(.5),50.4,.3);put(pop(420),50.95,.4)
for a in np.arange(51.5,54.1,.71):put(tick(),a,.25)
q=q_(1.5);ch=sum(bp(r.randn(len(q)),f,f*1.25)*(1+.5*np.sin(2*np.pi*(5+i)*q+i)) for i,f in enumerate((420,560,760,980,1350)));put(ch*np.minimum(1,q*9)*np.exp(-q*1.5),56.95,.42)
for i in range(16):put(pop(700+r.randint(900),.06),56.95+r.uniform(0,.6),.12,r.uniform(-.6,.6))
# ---- original bouncy tune, 132 bpm. pizzicato + tuba + shaker; breaks follow the story
bt=60/132;M={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11};hz=lambda n,o:261.63*2**((M[n]+12*(o-4))/12)
def piz(f):q=q_(.32);return (np.sin(2*np.pi*f*q)+.45*np.sin(4*np.pi*f*q)*np.exp(-q*8)+.2*np.sin(6*np.pi*f*q)*np.exp(-q*14))*np.exp(-q*11)*np.minimum(1,q*400)
def tuba(f):q=q_(.26);return (np.sin(2*np.pi*f*q)+.4*np.sin(4*np.pi*f*q)+.18*np.sin(6*np.pi*f*q))*np.minimum(1,q*90)*np.exp(-q*6)
ch_=[('C','E','G'),('A','C','E'),('F','A','C'),('G','B','D')];mel=['G5','E5','.','G5','A5','G5','E5','.','A5','E5','.','C5','D5','E5','.','.','F5','A5','.','F5','E5','D5','C5','.','D5','G5','.','B4','D5','G5','.','.']
def on(x):return not(20.25<x<21.2 or 25.4<x<27.5 or 31.5<x<37.1 or 46.35<x<54.1)
n=0
while n*bt/2<D-.6:
    x=n*bt/2;c=ch_[(n//8)%4]
    if on(x):
        tense=37.1<=x<46.35
        if n%2==0:put(tuba(hz(c[0] if n%4==0 else c[2],2)),x,.5 if not tense else .6,0,mu)
        else:
            for j,k in enumerate(c):put(piz(hz(k,4)),x,.13,(-.3,0,.3)[j],mu)
        m=mel[n%32]
        if m!='.' and not tense:put(piz(hz(m[0],int(m[1]))),x,.27,.15,mu)
        if tense:put(piz(hz(c[n%3],5)),x,.22,.2,mu);put(piz(hz(c[(n+1)%3],5)),x+bt/4,.16,-.2,mu)
        q=q_(.05);put(bp(r.randn(len(q)),5000,11000)*np.exp(-q*70),x,.22 if n%2 else .12,.3,mu)
        if n%4==2:q=q_(.12);put(bp(r.randn(len(q)),1200,5000)*np.exp(-q*32),x,.25,0,mu)
        if n%4==0:put(boom(62,.2,20),x,.35,0,mu)
    n+=1
for a,b in((29.2,31.5),):pass
# tension under the wobble and turnaround
for a,b,f in((31.7,35.0,98),(50.0,51.2,110)):
    q=q_(b-a);put(sum(np.sin(2*np.pi*f*k*q+np.sin(2*np.pi*5*q)) for k in(1,1.189,1.5))*(q/(b-a))*.3,a,.35,0,mu)
# proud chord progression for the mayor's first forward steps
for a,c in((51.35,('C','E','G')),(52.75,('F','A','C')),(53.55,('G','B','D'))):
    q=q_(1.3)
    for k in c:put((np.sin(2*np.pi*hz(k,4)*q)+.3*np.sin(4*np.pi*hz(k,4)*q))*np.minimum(1,q*5)*np.exp(-q*1.4),a,.13,0,mu)
_,v=wavfile.read('vo.wav');v=v.astype(float)/32768;V=np.zeros(N);V[:len(v)]=v[:N];V=sosfilt(butter(2,85,'high',fs=S,output='sos'),V);V*=.9/abs(V).max()
env=sosfilt(butter(1,6,fs=S,output='sos'),(abs(V)>.02).astype(float));dk=1-.45*np.clip(env*1.6,0,1)
fx=np.tanh(fx*1.1)*.75;mu=np.tanh(mu*1.2)*.42
wavfile.write('dry.wav',S,(np.clip(fx,-1,1)*32767).astype(np.int16))
mix=V[:,None]*.95+fx*(1-.25*np.clip(env*1.6,0,1))[:,None]*.62+mu*dk[:,None]*.47
mix/=max(1,abs(mix).max()/.98);wavfile.write('mix.wav',S,(mix*32767).astype(np.int16))
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('voice',rms(V*.95),'fx',rms(fx*.5),'music',rms(mu*dk[:,None]*.47),mix.shape)
