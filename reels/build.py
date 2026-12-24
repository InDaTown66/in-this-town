import base64,glob,sys
F={'medusa':[('Cz','cinzel-latin-900'),('Cz6','cinzel-latin-700')],'dance':[('Pi','pirata-one-latin'),('Fe','im-fell-english-sc-latin')]}
import os;n=os.path.basename(os.getcwd());o=''
for k,f in F[n]:
    b=base64.b64encode(open(glob.glob('../fonts/'+f+'*-normal.woff2')[0],'rb').read()).decode();o+=f"{{const f=new FontFace('{k}','url(data:font/woff2;base64,{b})');await f.load();document.fonts.add(f)}}\n"
open('film.js','w').write(o+'const J='+open('lines.json').read()+';\n'+open('../engine.js').read()+open('shots.js').read()+'\n'+open('../tail.js').read())
