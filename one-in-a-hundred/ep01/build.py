import json
art=open('../loan/art.js').read(); head=art[:art.index('const scenes={')]
f=open('../loan/fight.js').read()
math=f[f.index("const sin=Math.sin"):f.index("const HITS=")]
lib=f[f.index("function slime("):f.index("const caps=")]
lib=lib.replace("const COL=","const COL2=")
film=open('shots.js').read()
open('film.js','w').write(head+math+lib+"const J="+open('lines.json').read()+";\n"+film)
