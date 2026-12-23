import json
K='../kit/'
lib=open(K+'lib.js').read().replace('/*LINES*/','const J='+open('lines.json').read()+';')
lib=lib.replace(',X=cv.getContext(',';let X=cv.getContext(',1).replace('const X=cv','let X=cv',1)
assert 'let X' in lib
open('film.js','w').write(lib+open(K+'life.js').read()+'\n'+open('shots.js').read()+'\n'+open(K+'tail.js').read())
