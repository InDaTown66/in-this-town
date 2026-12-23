import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
S=44100;D=14.2;N=int(S*D);t=np.arange(N)/S;r=np.random.RandomState(4);fx=np.zeros((N,2));mu=np.zeros((N,2))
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

HITS=[.62,.98,1.34,1.66,1.96,2.24,2.5,2.74,3.35]
def squish(p=1):q=q_(.2);return np.sin(2*np.pi*(260*p*q-420*p*q*q))*np.exp(-q*16)*.8+bp(r.randn(len(q)),300,2500)*np.exp(-q*28)
for i,h in enumerate(HITS):
    put(whoosh(.12,500,5000),h-.09,.5);put(squish(1+.09*i),h,.75);put(boom(85,.25,16),h,.6);put(pop(420+45*i),h+.05,.28)
for a in np.arange(.1,3.2,.185):put(tick(),a,.10)
q=q_(1.5);put(np.sin(2*np.pi*np.cumsum(140+260*(q/1.5)**2)/S)*(q/1.5)**2*.5,3.62,.35)
for a in(3.9,4.35,4.7,4.95):put(boom(55,.3,12),a,.6)
put(whoosh(.2,400,5000),4.97,.8);put(boom(42,1.4,3.5),5.15,1.4);put(squish(.7),5.15,1);put(slide(300,1500,.5),5.3,.18)
for i,f in enumerate((523,659,784,1047,1319,1568)):put(bell(f,1.8,2.4),5.6+i*.09,.20,(-.5,.5)[i%2])
sh=q_(3.2);put(bp(r.randn(len(sh)),5000,11000)*np.sin(np.pi*sh/3.2)*(.6+.4*np.sin(2*np.pi*11*sh)),5.6,.12)
put(boom(60,.6,8),6.77,.9);put(whoosh(.25),6.65,.5)
for k in(261.6,329.6,392,523.3,659.3):q=q_(1.9);put(sum(np.sin(2*np.pi*k*m*q)/m for m in(1,2,3))*np.minimum(1,q*30)*np.exp(-q*1.7),6.8,.085)
put(slide(180,1400,.9),9.05,.2)
for i in range(14):put(tick(),9.27+i*.052,.4);
put(bell(1047,1.2,3),10.0,.3);put(bell(1568,1.2,3),10.06,.25)
put(slide(1300,140,.42),10.1,.2);put(boom(34,1.8,2.6),10.52,1.6);put(squish(.35),10.52,1.2)
for a in(11.0,11.25):put(boom(50,.3,12),a,.6)
q=q_(.5);put(np.sin(2*np.pi*np.cumsum(200+900*(q/.5)**2)/S)*(q/.5)**2,11.25,.3)
q=q_(1.7);th=r.randn(len(q));put(bp(th,60,900)*np.exp(-q*2.4)*1.6+bp(th,1500,9000)*np.exp(-q*9)*1.6,11.75,1.1);put(boom(30,1.8,2.4),11.75,1.6)
for i in range(16):put(squish(.8+r.rand()),12.05+r.rand()*.8,.10,r.uniform(-.7,.7))
for i,f in enumerate((392,523,659,784)):put(bell(f,1.4,2.4),12.75+i*.1,.28)
# driving battle loop, 162 bpm, drops out for the big moments
bt=60/162
def bass(f):q=q_(.2);return np.tanh(2.2*(np.sin(2*np.pi*f*q)+.5*np.sin(4*np.pi*f*q)))*np.exp(-q*9)
def lead(f,d=.17):q=q_(d);return (np.sign(np.sin(2*np.pi*f*q))*.45+np.sin(2*np.pi*f*q)*.5)*np.exp(-q*8)*np.minimum(1,q*300)
rt=[110,110,87.3,98];ml=[440,0,523.3,440,659.3,0,587.3,523.3,440,0,523.3,587.3,659.3,784,659.3,0]
n=0
while n*bt/2<D-.4:
    x=n*bt/2
    if x<3.35 or 9.3<x<10.05 or 12.2<x<14:
        b=rt[(n//8)%4];put(bass(b*(2 if n%2 else 1)),x,.34,0,mu)
        if ml[n%16]:put(lead(ml[n%16]),x,.13,.2,mu)
        if n%2==0:put(boom(60,.2,18),x,.7,0,mu)
        if n%4==2:q=q_(.16);put(bp(r.randn(len(q)),900,6000)*np.exp(-q*24),x,.55,0,mu)
        q=q_(.04);put(bp(r.randn(len(q)),6000,12000)*np.exp(-q*80),x,.3,-.3,mu)
    n+=1
ir=r.randn(int(S*1.1),2)*np.exp(-np.arange(int(S*1.1))/S*5)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
m=np.tanh((fx+.16*wet)*1.0)*.85+np.tanh(mu*1.1)*.42;m*=np.interp(t,[0,13.9,14.15],[1,1,0])[:,None];m/=abs(m).max()/.95;wavfile.write('m.wav',S,(m*32767).astype(np.int16))
