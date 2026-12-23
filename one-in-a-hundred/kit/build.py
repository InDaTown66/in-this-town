import json
K='../kit/'
lib=open(K+'lib.js').read().replace('/*LINES*/','const J='+open('lines.json').read()+';')
open('film.js','w').write(lib+open('shots.js').read()+'\n'+open(K+'tail.js').read())
