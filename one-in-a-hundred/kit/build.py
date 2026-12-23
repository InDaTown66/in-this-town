import json,re
K='../kit/'
lib=open(K+'lib.js').read().replace('/*LINES*/','const J='+open('lines.json').read()+';')
lib=lib.replace('const X=cv','let X=cv',1);assert 'let X' in lib
sh=open('shots.js').read();more=''
for part in open(K+'more.js').read().split('//@')[1:]:
    n=part.split('\n',1)[0].strip()
    if not re.search(r'\bconst '+n+r'\b|,'+n+r'=\(',sh):more+=part.split('\n',1)[1]
open('film.js','w').write(lib+open(K+'life.js').read()+'\n'+more+sh+'\n'+open(K+'tail.js').read())
