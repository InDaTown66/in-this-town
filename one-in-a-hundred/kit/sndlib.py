# from sndlib import *  then place effects and music, then finish()
import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
E=json.load(open('ev.json'));A,Z=E['A'],E['Z'];J=json.load(open('lines.json'))
S=44100;D=J['len'];N=int(S*D);t=np.arange(N)/S;r=np.random.RandomState(4);fx=np.zeros((N,2));mu=np.zeros((N,2))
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

def squish(p=1):q=q_(.2);return np.sin(2*np.pi*(260*p*q-420*p*q*q))*np.exp(-q*16)*.8+bp(r.randn(len(q)),300,2500)*np.exp(-q*28)

def kill(h,i,g=1):
    put(whoosh(.12,500,5000),max(0,h-.09),.4*g);put(squish(1+.07*(i%7)),h,.6*g);put(boom(85,.25,16),h,.45*g)
def chime(a,g=1,up=1):
    for i,f in enumerate((523,659,784,1047,1319,1568)):put(bell(f*up,1.8,2.4),a+i*.09,.18*g,(-.5,.5)[i%2])
# ---- music: a different feel for each part of the story
hz=lambda n:440*2**((n-69)/12)
def pl(f,d=.35):q=q_(d);return (np.sin(2*np.pi*f*q)+.45*np.sin(4*np.pi*f*q)*np.exp(-q*8)+.2*np.sin(6*np.pi*f*q)*np.exp(-q*14))*np.exp(-q*9)*np.minimum(1,q*400)
def bs(f):q=q_(.2);return np.tanh(2.2*(np.sin(2*np.pi*f*q)+.5*np.sin(4*np.pi*f*q)))*np.exp(-q*9)
def ld(f,d=.17):q=q_(d);return (np.sign(np.sin(2*np.pi*f*q))*.4+np.sin(2*np.pi*f*q)*.5)*np.exp(-q*8)*np.minimum(1,q*300)
def pad(ns,a,d,g):
    q=q_(d);w=sum(np.sin(2*np.pi*hz(n)*q+i)+.5*np.sin(2*np.pi*hz(n)*1.004*q) for i,n in enumerate(ns));put(w*np.minimum(1,q*1.2)*np.minimum(1,(d-q)*1.2),a,g,0,mu)
def hat(a,g,p=.3):q=q_(.04);put(bp(r.randn(len(q)),6000,12000)*np.exp(-q*80),a,g,p,mu)
def sn(a,g):q=q_(.16);put(bp(r.randn(len(q)),900,6000)*np.exp(-q*24),a,g,0,mu)
def battle(a,b,bpm=162,g=1):
    s=30/bpm;n=0;rt=[45,45,41,43];ml=[69,0,72,69,76,0,74,72,69,0,72,74,76,79,76,0]
    while a+n*s<b:
        x=a+n*s;put(bs(hz(rt[(n//8)%4]+(12 if n%2 else 0))),x,.30*g,0,mu)
        if ml[n%16]:put(ld(hz(ml[n%16])),x,.11*g,.2,mu)
        if n%2==0:put(boom(60,.2,18),x,.6*g,0,mu)
        if n%4==2:sn(x,.45*g)
        hat(x,.25*g,-.3);n+=1
def bounce(a,b,bpm=124,g=1,minor=0):
    s=30/bpm;n=0;ch=[(48,52,55),(45,48,52),(41,45,48),(43,47,50)] if not minor else [(45,48,52),(41,45,48),(43,46,50),(40,44,47)];ml=[79,76,0,79,81,79,76,0,81,76,0,72,74,76,0,0]
    while a+n*s<b:
        x=a+n*s;c=ch[(n//8)%4]
        if n%2==0:put(pl(hz(c[0]-12 if n%4==0 else c[2]-12),.4),x,.55*g,0,mu)
        else:[put(pl(hz(k+12)),x,.14*g,(-.3,0,.3)[j],mu) for j,k in enumerate(c)]
        if ml[n%16] and not minor:put(pl(hz(ml[n%16])),x,.2*g,.15,mu)
        if minor and n%4 in(0,3):put(pl(hz(c[n%3]+24)),x,.16*g,.15,mu)
        hat(x,.12*g);n+=1
def honk(a,g=.3):q=q_(.22);put(np.tanh(3*np.sin(2*np.pi*330*q)*(1+.4*np.sin(2*np.pi*70*q)))*np.minimum(1,q*70)*np.minimum(1,(.22-q)*40),a,g*.5)
def wood(a,g):
    q=q_(.6);put(r.randn(len(q))*np.exp(-q*40)+bp(r.randn(len(q)),200,2500)*np.exp(-q*9)*1.4,a,g);put(boom(80,.4,10),a,g)
def finish():
    for c in E.get('CUTS',[]):put(whoosh(.24,300,2600),c-.06,.20)
    ir=r.randn(int(S*1.1),2)*np.exp(-np.arange(int(S*1.1))/S*5)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
    v,sr=sf.read('voice.wav');assert sr==S;V=np.zeros(N);V[:min(N,len(v))]=v[:N];V=sosfilt(butter(2,85,'high',fs=S,output='sos'),V);V=V+.35*sosfilt(butter(1,[2200,6500],'band',fs=S,output='sos'),V);V/=np.percentile(abs(V),99.97);V=np.clip(V*.86,-.97,.97)
    env=np.clip(sosfilt(butter(1,5,fs=S,output='sos'),(abs(V)>.02).astype(float))*1.6,0,1)
    F1=np.tanh((fx+.14*wet))*.56*(1-.60*env)[:,None];M1=np.tanh(mu*1.1)*.40*(1-.55*env)[:,None];m=V[:,None]*.95+F1+M1
    m*=np.interp(t,[0,D-.35,D-.02],[1,1,0])[:,None];m/=max(1,abs(m).max()/.98);sf.write('mix.wav',m,S)
    sp=env>.6;db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('while speaking: voice',db(V[sp]*.95),'fx',db(F1[sp]),'music',db(M1[sp]))
