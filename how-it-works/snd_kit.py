# music for the "how it works" videos: warm electric piano, round bass, soft drums. groove(start,end,level 1..3)
import sys;sys.path.insert(0,'../kit')
from sndlib import *
def ep(f,d=1.4):q=q_(d);return (np.sin(2*np.pi*f*q+1.1*np.exp(-q*5)*np.sin(2*np.pi*2*f*q))+.12*np.sin(2*np.pi*7*f*q)*np.exp(-q*30))*np.exp(-q*2.6)*np.minimum(1,q*300)*np.minimum(1,(d-q)*20)
def sub(f,d=.42):q=q_(d);return np.tanh(1.6*np.sin(2*np.pi*f*q)+.5*np.sin(4*np.pi*f*q))*np.exp(-q*3.2)*np.minimum(1,q*200)*np.minimum(1,(d-q)*30)
BPM=104;B=60/BPM;CH=[(50,57,60,64,65),(43,53,59,62,64),(48,55,59,62,64),(45,55,60,61,64)];ML=[76,0,79,81,0,79,76,0,74,0,76,0,72,74,0,0]
def groove(a,b,lv=2):
    n0=int(np.ceil(a/(B/2)-1e-6));n=n0
    while n*B/2<b-.05:
        x=n*B/2;c=CH[(n//8)%4];k=n%8;sw=.045 if n%2 else 0
        if k in(0,3,6):[put(ep(hz(z)),x+sw+.008*i,.085,(-.3,.3,-.15,.2)[i],mu) for i,z in enumerate(c[1:])]
        if k in(0,3,5):put(sub(hz(c[0]-12)),x+sw,.34,0,mu)
        if lv>1:
            if k in(0,4):put(boom(58,.26,15),x,.55,0,mu)
            if k in(2,6):sn(x,.22)
            hat(x+sw,.13 if n%2 else .08)
        if lv>2 and ML[n%16]:put(pl(hz(ML[n%16]+0)),x+sw,.13,.2,mu)
        n+=1
