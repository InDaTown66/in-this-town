import base64,glob,sys
F={'medusa':[('Cz','cinzel-latin-900'),('Cz6','cinzel-latin-700')],'dance':[('Pi','pirata-one-latin'),('Fe','im-fell-english-sc-latin')]}
import os;n=os.path.basename(os.getcwd());K={'m':'myth','h':'hist'}.get(n[0]);F.setdefault(n,F['medusa' if n[0]=='m' else 'dance']);o='';new=n not in('medusa','dance')
for k,f in F[n]:
    b=base64.b64encode(open(glob.glob('/home/claude/reels/fonts/*/package/files/'+f+'*-normal.woff2')[0],'rb').read()).decode();o+=f"{{const f=new FontFace('{k}','url(data:font/woff2;base64,{b})');await f.load();document.fonts.add(f)}}\n"
if n[0]=='h':
    # Pirata's 0 looks like an 8: digits come from a clearer font
    b=base64.b64encode(open(glob.glob('/home/claude/reels/fonts/*/package/files/uncial-antiqua-latin-400-normal.woff2')[0],'rb').read()).decode();o+=f"{{const f=new FontFace('Pi','url(data:font/woff2;base64,{b})',{{unicodeRange:'U+24,U+30-39'}});await f.load();document.fonts.add(f)}}\n"
open('film.js','w').write(o+'const J='+open('lines.json').read()+';\n'+open('../engine.js').read()+(open('shots.js').read().split('//KIT')[0] if new and '//KIT' in open('shots.js').read() else '')+(open('../'+K+'kit.js').read() if new else '')+open('shots.js').read().split('//KIT')[-1]+'\n'+open('../tail.js').read())
