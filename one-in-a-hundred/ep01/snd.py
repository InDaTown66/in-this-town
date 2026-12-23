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

HITS=[.62,.98,1.34,1.66,1.96,2.24,2.5,2.74,3.35]
def squish(p=1):q=q_(.2);return np.sin(2*np.pi*(260*p*q-420*p*q*q))*np.exp(-q*16)*.8+bp(r.randn(len(q)),300,2500)*np.exp(-q*28)

def kill(h,i,g=1):
    put(whoosh(.12,500,5000),max(0,h-.09),.4*g);put(squish(1+.07*(i%7)),h,.6*g);put(boom(85,.25,16),h,.45*g)
def chime(a,g=1,up=1):
    for i,f in enumerate((523,659,784,1047,1319,1568)):put(bell(f*up,1.8,2.4),a+i*.09,.18*g,(-.5,.5)[i%2])
for i,h in enumerate(E['H_h']+E['H_m']+E['H_g']+E['H_k']):kill(h,i,.9)
put(slide(420,170,.5),A['h2']+.55,.18)
q=q_(2.4);put(np.sin(2*np.pi*np.cumsum(140+300*(q/2.4)**2)/S)*(q/2.4)**2*.5,A['h3']+.5,.35);put(boom(45,1.0,4),Z['h3']+.1,1.0)
for i in range(9):put(squish(.9+.04*i),A['n2']+.25+i*.22,.28)
put(pop(500),A['n2']+2.35,.5);chime(A['n2']+2.35,.5);put(pop(640),A['n3']+.4,.5)
for i in range(8):put(pop(700+r.randint(700),.07),A['n3']+.75+i*.09,.18,r.uniform(-.6,.6))
for k in('m2','m3','m4','m5','k2','k4'):put(boom(110,.3,14),A[k]+.08,.5);put(tick(),A[k]+.08,.7)
put(pop(380),A['b1']+.12,.4);put(bell(660,1.2,3),A['b2']+3.15,.35);put(bell(440,1.2,3),A['b2']+3.35,.35);put(boom(90,.4,12),A['b2']+4.85,.6);put(pop(450),A['b3']+.7,.4)
q=q_(1.0);put(bp(r.randn(len(q)),1500,7000)*(np.sin(2*np.pi*11*q)>0)*np.sin(np.pi*q),A['b4']+.5,.35);put(pop(700),A['b4']+1.45,.6)
q=q_(1.6);put(bp(r.randn(len(q)),200,1200)*np.sin(np.pi*q/1.6),A['u1'],.10)
for i in range(16):put(tick(),A['u2']+.06*i,.28)
put(whoosh(4.2,200,2200),A['s2']+.1,.35);put(boom(38,2.2,2),Z['s2']-1.0,.8)
put(pop(420),A['p1']+.1,.35);
def honk(a,g=.3):q=q_(.22);put(np.tanh(3*np.sin(2*np.pi*(330-40*q/.22)*q))*bp(np.ones(len(q)),1,9000)*0+np.tanh(3*np.sin(2*np.pi*330*q)*(1+.4*np.sin(2*np.pi*70*q)))*np.minimum(1,q*70)*np.minimum(1,(.22-q)*40),a,g*.5)
honk(A['p1']+1.3);honk(A['p1']+1.6,.2);honk(A['e2']+1.0,.3)
put(whoosh(.4),A['p2']+.1,.3)
for a in np.arange(A['p2']+1.5,Z['p2']+.4,.26):put(tick(),a,.3)
chime(A['g2']+1.15,.5,1.1);put(bell(300,.5,8),A['g2']+4.9,.25)
q=q_(.25);put(r.randn(len(q))*np.exp(-q*50)+bp(r.randn(len(q)),500,3000)*np.exp(-q*20),A['g3']+1.15,.9)
ra=np.interp(t,[A['g4']+.8,A['g4']+1.0,Z['g4'],Z['g4']+.3],[0,1,1,0]);fx+=(bp(r.randn(N),900,8000)*ra*.11)[:,None]
for i in range(4):kill(A['g4']+.35+i*.6,i,.5);kill(A['g5']+.3+i*.55,i+3,.5)
put(pop(560),A['g5']+2.5,.4)
for a in np.arange(A['o1']+.2,E['HIT']-.5,.62):put(boom(52,.3,12),a,.55);put(boom(48,.25,14),a+.17,.35)
put(whoosh(.2,400,5000),E['HIT']-.18,.8);put(boom(42,1.4,3.5),E['HIT'],1.4);put(squish(.7),E['HIT'],1.0);chime(E['HIT']+.5,1.1)
q=q_(3.6);put(bp(r.randn(len(q)),5000,11000)*np.sin(np.pi*q/3.6),E['HIT']+.5,.09)
for i in range(10):put(tick(),A['d3']+i*.09,.3)
put(bell(1047,.8,5),A['d3']+1.2,.2)
for i in range(10):put(pop(420+45*i,.07),A['d4']+.35+i*.04,.22)
chime(A['d4']+.9,.5,1.2)
C=E['CARDT'];put(whoosh(.25),C-.1,.5);put(boom(60,.7,7),C,1.1)
for k in(261.6,329.6,392,523.3,659.3):q=q_(1.7);put(sum(np.sin(2*np.pi*k*m*q)/m for m in(1,2,3))*np.minimum(1,q*30)*np.exp(-q*1.9),C,.08)
for k in(392,493.9,587.3,784):q=q_(1.5);put(sum(np.sin(2*np.pi*k*m*q)/m for m in(1,2,3))*np.minimum(1,q*30)*np.exp(-q*2),A['l2']+.45,.07)
put(slide(180,1400,.9),A['e1'],.22)
for i in range(18):put(tick(),A['e1']+.1+i*.062,.35)
put(bell(1047,1.2,3),A['e1']+1.35,.3)
for a in(.5,1.25,2.0,2.75,3.4,4.0,4.5,4.9):put(boom(38,.7,6),A['q1']+a,.55+.1*a)
L=E['LAND'];put(slide(1300,140,.42),L-.42,.2);put(boom(34,1.8,2.6),L,1.7);put(squish(.35),L,1.2);put(boom(60,.5,8),A['q3']+.05,.7);put(boom(50,.5,8),A['q3']+1.05,.7)
for a,b,p0 in((.1,1.55,-1),(1.75,2.95,1),(3.1,4.3,-1)):
    for k in np.arange(a,b,.11):u=(k-a)/(b-a);put(tick(),A['r1']+k,.5*np.sin(np.pi*u)+.05,p0*(1-2*u)*.8)
    put(slide(700,520,b-a),A['r1']+a,.07)
B=E['BLOW'];put(boom(40,1.0,4),B,1.4);put(squish(.5),B,1.0);put(slide(900,300,.7),B+.05,.25)
def wood(a,g):
    q=q_(.6);put(r.randn(len(q))*np.exp(-q*40)+bp(r.randn(len(q)),200,2500)*np.exp(-q*9)*1.4,a,g);put(boom(80,.4,10),a,g)
wood(A['f2']+.65,.7);wood(A['f2']+1.75,.8)
for i in range(4):put(bell(1700+160*i,.5,7),A['f2']+2.4+i*.13,.12)
for a in(.6,2.0):put(whoosh(.35,300,1500),A['f3']+a-.3,.5);put(squish(.4),A['f3']+a+.1,1.0);put(boom(60,.4,10),A['f3']+a+.12,.8)
put(boom(36,1.2,3),A['f3']+3.2,.9)
hu=np.interp(t,[A['w1'],Z['w1'],A['w2'],E['STR']-.05,E['STR']],[0,.8,.5,1,0]);ff=np.interp(t,[A['w1'],E['STR']],[110,440]);ph=2*np.pi*np.cumsum(ff)/S;fx+=((np.sin(ph)+.5*np.sin(1.5*ph)+.3*np.sin(2.01*ph))*(1+.5*np.sin(2*np.pi*17*t))*hu*.10)[:,None]
for a in np.arange(A['w2']+.5,E['STR']-.5,.5):put(boom(42,.5,8),a,.8)
q=q_(2.6);X=E['STR'];th=r.randn(len(q));put(bp(th,60,900)*np.exp(-q*1.8)*1.6+bp(th,1500,9000)*np.exp(-q*8)*1.6,X,1.2);put(boom(30,2.2,2),X,1.8)
for i in range(22):put(squish(.8+r.rand()),X+.3+r.rand()*1.2,.10,r.uniform(-.7,.7))
q=q_(1.5);cr=sum(bp(r.randn(len(q)),f,f*1.25)*(1+.5*np.sin(2*np.pi*(5+i)*q+i)) for i,f in enumerate((420,560,760,980,1350)));put(cr*np.sin(np.pi*q/1.5),A['a2']+.1,.25)
put(pop(480),A['c1']+.4,.4)
for a in np.arange(A['c2']+.2,Z['c2']+.5,.33):put(tick(),a,.35)
q=q_(.5);put(bell(2300,.5,9)+bell(3100,.5,11)*.6,Z['v1']-.42,.35);put(boom(33,2,2.2),A['v3']-.1,.8)
F=Z['v3']+.45;put(boom(45,1.4,4),F,1.2);chime(F,.9)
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
battle(0,A['h3']-.1);bounce(A['n1'],A['m1']-.1);bounce(A['m2'],A['b1']-.2,132,.9,1);bounce(A['b1'],Z['b4']+.2,108,.8,1)
for i,n in enumerate([(57,60,64),(53,57,60),(48,52,55)]):pad(n,A['u1']+i*2.05,2.5,.055)
for i,n in enumerate([76,72,69,71,72,69,64]):put(pl(hz(n),1.2),A['u1']+1.9+i*.55,.22,0,mu)
for i,n in enumerate([(45,52,57),(41,48,53),(43,50,55),(40,47,52)]):pad(n,A['s1']+i*2.35,2.7,.07)
bounce(A['p1'],Z['p2']+.3,118,.9);battle(A['g1'],A['g3']-.05,150,.75);battle(A['g4'],A['k5']-.1,160,.85)
pad((45,52,57,60),A['o1'],5.2,.05);pad((53,57,60,64,67),E['HIT']+.7,3.1,.075);bounce(A['d2'],Z['d4']+.1,118,.65,1)
bounce(A['e1'],Z['e2'],138,.9);pad((33,34,40),A['q1'],LAND-A['q1'] if 0 else L-A['q1'],.11);bounce(A['r1'],A['f1']+.3,168,.9,1);battle(A['f1']+1.2,A['f3']+3.0,166,.85)
pad((45,46,52),A['w1'],E['STR']-A['w1'],.07);pad((48,55,60,64),A['a1'],4.6,.07);bounce(A['a2'],Z['c2']+.3,124,.9)
for i,n in enumerate([(33,40,45,46),(31,38,43,44)]):pad(n,A['v1']+i*3.2,3.7,.09)
for i,n in enumerate([69,68,64,69,68,63]):put(pl(hz(n),1.4),A['v1']+.6+i*.95,.2,0,mu)
battle(F+.05,D-.1,162,.8)
ir=r.randn(int(S*1.1),2)*np.exp(-np.arange(int(S*1.1))/S*5)[:,None];ir/=np.sqrt((ir**2).sum(0));wet=np.stack([fftconvolve(fx[:,c],ir[:,c])[:N] for c in(0,1)],1)
v,sr=sf.read('voice.wav');v=resample_poly(v,147,80);V=np.zeros(N);V[:min(N,len(v))]=v[:N];V=sosfilt(butter(2,85,'high',fs=S,output='sos'),V);V/=np.percentile(abs(V),99.95);V=np.tanh(V*.95)*.9
env=np.clip(sosfilt(butter(1,5,fs=S,output='sos'),(abs(V)>.02).astype(float))*1.6,0,1)
F1=np.tanh((fx+.14*wet))*.62*(1-.42*env)[:,None];M1=np.tanh(mu*1.1)*.43*(1-.50*env)[:,None];m=V[:,None]*.95+F1+M1
m*=np.interp(t,[0,D-.35,D-.02],[1,1,0])[:,None];m/=max(1,abs(m).max()/.98);sf.write('mix.wav',m,S)
sp=env>.6;db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('while speaking: voice',db(V[sp]*.95),'fx',db(F1[sp]),'music',db(M1[sp]))
