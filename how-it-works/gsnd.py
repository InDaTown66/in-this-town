# generic sound: music follows the sentence starts listed in mus.json [[line,level],...]; run inside howNN
import sys;sys.path.insert(0,'..')
from snd_kit import *
M=json.load(open('mus.json'))
for (l,v),n in zip(M,M[1:]+[None]):
    a=0 if l=='1' else A[l]-.1;b=A[n[0]]-.1 if n else D-.6
    if v:groove(a,b,v)
from autosnd import *
