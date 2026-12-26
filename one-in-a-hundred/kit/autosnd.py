"""Sound from the cue list in shots.js: CUES.fx=[[time,'name',gain,pitch],...], CUES.mu=[['bounce'|'battle'|'pad'|'sad',start,end,...],...]
Each epNN/snd.py is just: import sys;sys.path.insert(0,'../kit');from autosnd import *"""
from sndlib import *
N_=lambda d:r.randn(int(d*S))
def clank(p=1):q=q_(.5);return sum(a*np.sin(2*np.pi*f*p*q)*np.exp(-q*k) for f,a,k in((430,.6,12),(1130,.5,9),(1870,.35,11),(2950,.25,15)))+.35*N_(.5)*np.exp(-q*90)
def zap(p=1):q=q_(.4);return np.tanh(3*bp(N_(.4),900,8000)*(np.sin(2*np.pi*47*q)>-.2))*np.exp(-q*8)*.6
def thunder(p=1):q=q_(2.4);n=N_(2.4);return bp(n,60,900)*np.exp(-q*1.9)*1.5+bp(n,1500,9000)*np.exp(-q*9)*1.6+np.sin(2*np.pi*32*q)*np.exp(-q*2)
def growl(p=1):q=q_(1.3);return np.tanh(3*np.sin(2*np.pi*(70*p+18*np.sin(2*np.pi*7*q))*q))*np.minimum(1,q*6)*np.exp(-q*1.8)*.5+bp(N_(1.3),80,700)*np.exp(-q*2)*.6
def screech(p=1):q=q_(1.1);return np.tanh(4*np.sin(2*np.pi*np.cumsum(p*(900+350*np.sin(2*np.pi*5*q)))/S))*np.minimum(1,q*20)*np.exp(-q*2.4)*.35+bp(N_(1.1),1500,7000)*np.exp(-q*3)*.4
def knock(p=1):q=q_(.35);return np.sin(2*np.pi*190*p*q)*np.exp(-q*26)+.6*np.sin(2*np.pi*410*p*q)*np.exp(-q*34)+.4*N_(.35)*np.exp(-q*130)
def crash(p=1):
    q=q_(.9);o=bp(N_(.9),200,3500)*np.exp(-q*5)*1.3
    for i in range(7):k=knock(p*(.7+r.rand()));a=int(r.rand()*.35*S);o[a:a+len(k)]+=k[:len(o)-a]*.6
    return o
def gulp(p=1):q=q_(.35);return np.sin(2*np.pi*np.cumsum(420*p-900*p*q+900*p*q*q)/S)*np.sin(np.pi*q/.35)*.9
def boing(p=1):q=q_(.6);return np.sin(2*np.pi*np.cumsum(p*(220+240*q+70*np.sin(2*np.pi*13*q)*np.exp(-q*4)))/S)*np.exp(-q*5)*.8
def crowd(p=1):
    q=q_(1.6);o=np.zeros(len(q))
    for i in range(9):f=(140+230*r.rand())*p;o+=np.sin(2*np.pi*f*q+3*np.sin(2*np.pi*(4+3*r.rand())*q))*np.sin(np.pi*q/1.6)*.12
    return o+bp(N_(1.6),500,2500)*np.sin(np.pi*q/1.6)*.25
def wind(p=1):q=q_(2);return bp(N_(2),200*p,900*p)*np.sin(np.pi*q/2)*.8
def squeak(p=1):return slide(1700*p,2700*p,.14)
def sneeze(p=1):q=q_(.5);return bp(N_(.5),700*p,7000)*np.exp(-q*9)*1.4+np.sin(2*np.pi*500*p*q)*np.exp(-q*22)*.5
def rumble(p=1):q=q_(2);return bp(N_(2),30,140)*np.sin(np.pi*q/2)*2.4
def crunch(p=1):
    q=q_(.45);n=bp(N_(.45),700*p,6000);return n*sum(np.exp(-np.abs(q-a)*70)*(q>=a) for a in(0,.07,.11,.2,.27))*1.3
def up(p=1):return slide(250*p,1100*p,.6)
def down(p=1):return slide(1000*p,240*p,.6)
def ring(p=1):return bell(880*p,1.6,2.4)
def gong(p=1):return bell(150*p,2.8,1.3)*1.5
def splash_(p=1):return splash(.9)
def buzz_(p=1):t=q_(1.3);f=190*p*(1+.06*np.sin(2*np.pi*5*t));return np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/S))*np.sin(np.pi*t/1.3)**.6*(.7+.3*np.sin(2*np.pi*23*t))*.5
def meow(p=1):q=q_(.75);u=q/.75;f=p*(430+430*np.sin(np.pi*u**.7)-120*u);w=np.cumsum(f)/S;o=sum(np.sin(2*np.pi*k*w)/k**.8*np.exp(-((k*f-1100-900*np.sin(np.pi*u))/900)**2) for k in range(1,8));return o*np.sin(np.pi*u**.6)**.7*1.1
def purr(p=1):q=q_(1.6);return bp(N_(1.6),60,420)*(.5+.5*np.sign(np.sin(2*np.pi*25*p*q)))*np.sin(np.pi*q/1.6)*1.6
def ting(p=1):q=q_(3.2);return sum(a*np.sin(2*np.pi*f*p*q)*np.exp(-q*k) for f,a,k in((2093,.5,1.5),(5490,.28,2.1),(3322,.12,2.6),(7900,.08,4)))*np.minimum(1,q*900)
def brs(f,d,b=1):q=q_(d);w=np.cumsum(f*(1+.004*np.sin(2*np.pi*5.5*q)))/S;return sum(np.sin(2*np.pi*k*w)*np.exp(-k*(.34+.5*np.exp(-q*9))/b)/k**.4 for k in range(1,9))*np.minimum(1,q*35)*np.minimum(1,(d-q)*18)
def trom(p=1):q=q_(.75);return brs(150*p*(1-.42*np.minimum(1,np.maximum(0,q-.12)*1.9)),.75,1.6)*1.1
def parp(p=1):return brs(98*p,.5,1.8)*1.3
def stab(p=1):return sum(brs(f*p,.55,1.3) for f in(220,261.6,329.6,440))*.5
F_=dict(ting=ting,trom=trom,parp=parp,stab=stab,meow=meow,purr=purr,clank=clank,zap=zap,thunder=thunder,growl=growl,screech=screech,knock=knock,crash=crash,gulp=gulp,boing=boing,crowd=crowd,wind=wind,squeak=squeak,sneeze=sneeze,rumble=rumble,crunch=crunch,up=up,down=down,ring=ring,gong=gong,splash=splash_,
 boom=lambda p=1:boom(42*p,1.2,4),thud=lambda p=1:boom(80*p,.4,11),pop=lambda p=1:pop(520*p),whoosh=lambda p=1:whoosh(.3),tick=lambda p=1:tick(),squish=lambda p=1:squish(p),bonk=lambda p=1:bonk(),honk=None,heart=lambda p=1:boom(62*p,.45,9),zip=lambda p=1:slide(500*p,1500*p,.22),slither=lambda p=1:wind(p),page=lambda p=1:whoosh(.25),stone=lambda p=1:rumble(p),buzz=lambda p=1:buzz_(p))
G_=dict(ting=.5,trom=.5,parp=.55,stab=.4,meow=.6,purr=.5,thunder=1.1,boom=1.1,clank=.5,ring=.16,gong=.5,up=.14,down=.14,squeak=.14,crowd=.5,wind=.4,screech=.35,tick=.35,pop=.4,whoosh=.35,knock=.7,crash=.9,growl=.6,rumble=.7,zap=.4,zip=.2,buzz=.22,slither=.5,page=.4,stone=.6,heart=.9)
for c in E.get('fx',[]):
    a,n,g=c[0],c[1],(c[2] if len(c)>2 and c[2] is not None else 1);p=c[3] if len(c)>3 else 1
    if n=='chime':chime(a,.5*g,p)
    elif n=='honk':honk(a,.3*g)
    elif a>=0:put(F_[n](p),a,G_.get(n,.7)*g,r.uniform(-.25,.25))
def sad(a,b,g=1):
    ns=[(57,60,64),(53,57,60),(48,52,55),(50,53,57)];ml=(76,72,69,71,72,69,64,67);k=0
    while a+k*2.1<b-.5:pad(ns[k%4],a+k*2.1,min(2.6,b-a-k*2.1),.05*g);k+=1
    for i in range(int((b-a)/.62)):put(pl(hz(ml[i%8]),1.2),a+.3+i*.62,.18*g,0,mu)
def orch(a,b,bpm=138,g=1): # floor 39: a big brass band march, our own tune
    s=30/bpm;n=0;rt=[45,40,41,43,45,38,40,45];ml=[69,0,69,72,76,0,72,76,77,0,76,74,72,71,0,0,69,0,72,74,76,79,0,76,74,0,71,68,69,0,0,0]
    while a+n*s<b:
        x=a+n*s;c=rt[(n//8)%8]
        if n%4==0:put(brs(hz(c),.26,1.3),x,.22*g,-.2,mu);put(boom(58,.4,9),x,.55*g,0,mu)
        if n%4==2:put(brs(hz(c+7),.2,1.2),x,.16*g,-.2,mu);sn(x,.4*g)
        if ml[n%32]:put(brs(hz(ml[n%32]),min(.42,s*1.7),1.5),x,.17*g,.2,mu);put(brs(hz(ml[n%32]-12),min(.42,s*1.7),1.1),x,.10*g,-.1,mu)
        if n%32==0:put(bp(r.randn(int(1.4*S)),3000,11000)*np.exp(-q_(1.4)*3),x,.30*g,0,mu)
        hat(x,.14*g);n+=1
for m in E.get('mu',[]):
    k,a,b=m[:3];x=m[3:]
    if b-a<.4:continue
    if k=='bounce':bounce(a,b,*(x or [124]))
    if k=='minor':bounce(a,b,(x or [112])[0],.85,1)
    if k=='battle':battle(a,b,*(x or [160]))
    if k=='orch':orch(a,b,*(x or [138]))
    if k=='sad':sad(a,b)
    if k=='pad':pad(x[0] if x else (45,52,57),a,b-a,.08)
    if k=='dread':pad((33,40,45,46),a,b-a,.10)
    if k=='warm':pad((48,55,60,64),a,b-a,.075)
finish()
