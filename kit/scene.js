import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const mats={}; export const M=(c,o={})=>{const k=c+JSON.stringify(o); return mats[k]??=new T.MeshStandardMaterial({color:c,roughness:.72,...o})};
const geos={}; export const box=(w,h,d,c,r=.06,o)=>{const k=[w,h,d,r].join(); const m=new T.Mesh(geos[k]??=(r?new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.01,h/2.01,d/2.01)):new T.BoxGeometry(w,h,d)),M(c,o)); m.castShadow=m.receiveShadow=true; return m};
export const cyl=(a,b,h,c,n=24,o)=>{const m=new T.Mesh(new T.CylinderGeometry(a,b,h,n),M(c,o)); m.castShadow=m.receiveShadow=true; return m};
export const at=(m,x,y,z,ry=0)=>{m.position.set(x,y,z); m.rotation.y=ry; return m};
export const add=(g,...a)=>{a.forEach(x=>g.add(x)); return g};
const R=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(77);
export function tex(w,h,f){const c=document.createElement('canvas'); c.width=w;c.height=h; f(c.getContext('2d'),w,h); const t=new T.CanvasTexture(c); t.colorSpace=T.SRGBColorSpace; t.anisotropy=8; return t}
export function sign(txt,w,h,bg,fg,emissive=0){const t=tex(1024,Math.round(1024*h/w),(x,W,H)=>{x.fillStyle=bg;x.fillRect(0,0,W,H);x.strokeStyle=fg;x.lineWidth=H*.05;x.strokeRect(H*.08,H*.08,W-H*.16,H-H*.16);x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';let s=H*.62;do{x.font=`700 ${s}px Poppins`;s*=.95}while(x.measureText(txt).width>W*.86);x.fillText(txt,W/2,H*.54)});
 const g=new T.Group(); const b=box(w+.12,h+.12,.16,fg,.03); const p=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,roughness:.7,emissive:emissive?0xffffff:0,emissiveMap:emissive?t:null,emissiveIntensity:emissive})); p.position.z=.09; return add(g,b,p)}
// ---- faces: drawn, one texture per expression
const faceC={};
export function faceTex(e){return faceC[e]??=tex(512,512,(x)=>{
 x.lineCap='round';x.lineJoin='round';const K='#23191c';x.strokeStyle=x.fillStyle=K;
 const eye=(cx,o={})=>{const{w=34,h=54,cy=232,lid=0,pup=1}=o; x.fillStyle='#fff';x.beginPath();x.ellipse(cx,cy,w+14,h+10,0,0,7);x.fill(); x.fillStyle=K;x.beginPath();x.ellipse(cx+(o.dx||0),cy+(o.dy||0),w*pup,h*pup*.82,0,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(cx+(o.dx||0)+w*.3*pup,cy-h*.32*pup+(o.dy||0),11*pup,0,7);x.fill(); if(lid){x.save();x.globalCompositeOperation='destination-out';x.fillRect(cx-80,cy-h-30,160,(2*h+30)*lid);x.restore();x.strokeStyle=K;x.lineWidth=13;x.beginPath();x.moveTo(cx-w-18,cy-h-30+(2*h+30)*lid);x.lineTo(cx+w+18,cy-h-30+(2*h+30)*lid);x.stroke()}};
 const brow=(cx,y,a,l=52)=>{x.strokeStyle=K;x.lineWidth=20;x.beginPath();x.moveTo(cx-l,y+a);x.lineTo(cx+l,y-a);x.stroke()};
 const arc=(cx)=>{x.strokeStyle=K;x.lineWidth=20;x.beginPath();x.arc(cx,250,40,Math.PI*1.08,Math.PI*1.92);x.stroke()};
 const smile=(w,d,y=345)=>{x.strokeStyle=K;x.lineWidth=17;x.beginPath();x.moveTo(256-w,y);x.quadraticCurveTo(256,y+d,256+w,y);x.stroke()};
 const open=(w,h,y=340)=>{x.fillStyle='#7a1f2b';x.beginPath();x.moveTo(256-w,y);x.quadraticCurveTo(256,y-8,256+w,y);x.quadraticCurveTo(256+w*.8,y+h,256,y+h);x.quadraticCurveTo(256-w*.8,y+h,256-w,y);x.fill();x.fillStyle='#fff';x.fillRect(256-w*.7,y-3,w*1.4,15);x.fillStyle='#f0707c';x.beginPath();x.ellipse(256,y+h*.78,w*.45,h*.2,0,0,7);x.fill()};
 if(e=='bored'){eye(150,{lid:.42});eye(362,{lid:.42});brow(150,140,-2);brow(362,128,6);smile(46,-4,352)}
 if(e=='happy'){arc(150);arc(362);open(82,82,322)}
 if(e=='smug'){eye(150,{lid:.36,dx:10});eye(362,{lid:.36,dx:10});brow(150,140,-12);brow(362,122,14);x.strokeStyle=K;x.lineWidth=17;x.beginPath();x.moveTo(200,358);x.quadraticCurveTo(290,378,330,330);x.stroke()}
 if(e=='shock'){eye(146,{w:44,h:60,pup:.42});eye(366,{w:44,h:60,pup:.42});brow(146,112,10);brow(366,112,-10);x.fillStyle='#7a1f2b';x.beginPath();x.ellipse(256,384,40,56,0,0,7);x.fill()}
 if(e=='angry'){eye(150);eye(362);brow(150,158,-24);brow(362,158,24);x.strokeStyle=K;x.lineWidth=17;x.beginPath();x.moveTo(196,372);x.quadraticCurveTo(256,330,316,372);x.stroke()}
 if(e=='smile'){eye(150);eye(362);smile(58,44)}
 if(e=='det'){eye(150,{dy:6});eye(362,{dy:6});brow(150,150,-18);brow(362,150,18);x.fillStyle='#fff';x.strokeStyle=K;x.lineWidth=13;x.beginPath();x.roundRect(186,328,140,46,16);x.fill();x.stroke();x.beginPath();for(let i=1;i<4;i++){x.moveTo(186+35*i,330);x.lineTo(186+35*i,372)}x.stroke()}
})}
// ---- characters (own design: cube heads, short legs, mitten hands)
export function person(o){
 const g=new T.Group(),b=new T.Group(); g.add(b); const p={g,b}; const sk=o.skin||'#f0b88c';
 const S=o.shirt||'#4f8fd8',P=o.pants||'#34405e';
 p.torso=add(new T.Group(),at(box(1.25,1.25,.72,S,.16),0,.62,0)); p.torso.position.y=1.0; b.add(p.torso);
 p.head=new T.Group(); p.head.position.y=1.28; p.torso.add(p.head); p.head.add(at(box(1.42,1.3,1.26,sk,.26),0,.66,0));
 p.face=new T.Mesh(new T.PlaneGeometry(1.16,1.16),new T.MeshStandardMaterial({map:faceTex(o.face||'smile'),transparent:true,roughness:.8})); p.face.position.set(0,.60,.64); p.head.add(p.face);
 for(const s of[-1,1])p.head.add(at(box(.16,.3,.3,sk,.07),s*.75,.6,0));
 const H=o.hair||'#5b3524';
 if(o.style!=='bald'){p.head.add(at(box(1.54,.42,1.4,H,.18),0,1.2,-.03),at(box(1.54,.82,.42,H,.16),0,.86,-.52));
  if(o.style=='tuft')[[-.4,.25,.35],[0,.4,.1],[.38,.28,-.3]].forEach(([x,r,rz],i)=>{const t=box(.42,.44,.5,H,.14);t.position.set(x,1.5+r*.2,.22);t.rotation.set(.25,0,rz);p.head.add(t)});
  if(o.style=='long')for(const s of[-1,1])p.head.add(at(box(.24,1.25,.9,H,.1),s*.76,.42,-.2));
  if(o.style=='bun')p.head.add(at(new T.Mesh(new T.SphereGeometry(.36,20,16),M(H)),0,1.62,-.35)); }
 if(o.hat=='top')p.head.add(at(cyl(.98,.98,.1,'#26222e'),0,1.42,0),at(cyl(.62,.66,.95,'#26222e'),0,1.9,0),at(cyl(.67,.67,.18,'#c23b45'),0,1.55,0));
 if(o.hat=='chef')p.head.add(at(cyl(.7,.68,.5,'#fff'),0,1.6,0),at(box(1.65,.6,1.55,'#fff',.29),0,2.0,0));
 if(o.hat=='post')p.head.add(at(cyl(.8,.76,.34,'#2c4f9b'),0,1.45,0),at(box(1.1,.08,.55,'#1d3569',.03),0,1.32,.8));
 if(o.hat=='cap')p.head.add(at(box(1.58,.42,1.44,o.hatc||'#2fa36b',.18),0,1.26,0),at(box(1.2,.09,.62,o.hatc||'#2fa36b',.04),0,1.14,.92));
 const limb=(x,y,w,l,c,end,ec)=>{const q=new T.Group();q.position.set(x,y,0);q.add(at(box(w,l,w*1.05,c,.12),0,-l/2+.08,0),at(box(...end,ec,.12),0,-l+.02,end[2]>.6?.09:0));return q};
 p.al=limb(-.84,1.12,.42,.95,S,[.4,.36,.42],sk); p.ar=limb(.84,1.12,.42,.95,S,[.4,.36,.42],sk); p.torso.add(p.al,p.ar);
 p.ll=limb(-.32,1.02,.52,.86,P,[.54,.26,.76],o.shoes||'#f4f1ea'); p.lr=limb(.32,1.02,.52,.86,P,[.54,.26,.76],o.shoes||'#f4f1ea'); b.add(p.ll,p.lr);
 if(o.hood){p.torso.add(at(box(1.1,.34,.5,o.hood,.15),0,1.2,-.36),at(box(.62,.34,.1,o.hood,.05),0,.32,.37));
  const t=tex(256,256,x=>{x.fillStyle='#fff';x.beginPath();x.moveTo(128,30);x.lineTo(222,132);x.lineTo(164,132);x.lineTo(164,226);x.lineTo(92,226);x.lineTo(92,132);x.lineTo(34,132);x.fill()}); const e=new T.Mesh(new T.PlaneGeometry(.56,.56),new T.MeshStandardMaterial({map:t,transparent:true})); e.position.set(0,.82,.372); p.torso.add(e)}
 if(o.sash){const s=box(.26,1.55,.76,'#e8b93a',.03);s.rotation.z=.72;s.position.set(0,.64,0);p.torso.add(s)}
 if(o.apron)p.torso.add(at(box(.9,1.0,.08,'#fff',.03),0,.5,.37));
 { p.pack=new T.Group(); p.torso.add(p.pack); p.pack.visible=!o.hero;
  p.pack.add(at(box(.86,.8,.3,'#3a3f4c',.08),0,.66,-.5)); p.beacon=new T.Mesh(new T.SphereGeometry(.2,18,12),new T.MeshStandardMaterial({color:'#ff9a1f',emissive:'#ff7a00',emissiveIntensity:1.6})); p.beacon.position.set(0,1.16,-.52); p.pack.add(p.beacon);
  for(const s of[-1,1])p.pack.add(at(box(.2,.2,.06,'#ff3b30',.03,{emissive:'#ff1a10',emissiveIntensity:1.1}),s*.26,.5,-.66)); }
 p.cream=new T.Group();p.cream.visible=false;p.head.add(p.cream);[[0,1.45,.1,.6],[-.5,1.3,.4,.36],[.55,1.25,.3,.4],[.3,1.0,.62,.2],[-.62,.75,.5,.24],[.1,.12,.66,.2],[.6,.3,.5,.2]].forEach(([x,y,z,q])=>{const m=new T.Mesh(new T.SphereGeometry(q,16,12),M('#fff6ee',{roughness:.5}));m.scale.y=.7;m.castShadow=true;m.position.set(x,y,z);p.cream.add(m)});
 p.setFace=e=>{p.face.material.map=faceTex(e)};
 p.walk=(ph,a=.7)=>{p.ll.rotation.x=Math.sin(ph)*a;p.lr.rotation.x=-Math.sin(ph)*a;p.al.rotation.x=-Math.sin(ph)*a*.8;p.ar.rotation.x=Math.sin(ph)*a*.8;p.b.position.y=Math.abs(Math.cos(ph))*.09};
 return p}
// ---- town
export const scene=new T.Scene();
export const cam=new T.PerspectiveCamera(58,9/16,.1,400);
export const hillY=z=>z>-34?0:Math.min(11,(-34-z)*.30); // street climbs to the bakery
export function doughnut(r=2.2){const g=new T.Group(); const a=new T.Mesh(new T.TorusGeometry(r,r*.46,28,64),M('#d99a55'));a.castShadow=a.receiveShadow=true; const ic=new T.TorusGeometry(r,r*.475,72,160); const p=ic.attributes.position; for(let i=0;i<p.count;i++){const z=p.getZ(i),x=p.getX(i),y=p.getY(i);const an=Math.atan2(y,x),rr=Math.hypot(x,y);const lim=r*.02+Math.sin(an*9)*r*.06+Math.sin(an*5+1)*r*.05;const w=Math.max(0,Math.min(1,(lim-z)/(r*.09)));if(w>0){const k=1-.10*w*w*(3-2*w);const cx=Math.cos(an)*r,cy=Math.sin(an)*r;p.setXYZ(i,cx+(x-cx)*k,cy+(y-cy)*k,z*k)}} ic.computeVertexNormals(); const b=new T.Mesh(ic,M('#ff78b0',{roughness:.32}));b.castShadow=true; g.add(a,b);
 const cs=['#fff','#ffe14d','#5fd3ff','#8be36b','#ff5a4d']; for(let i=0;i<90;i++){const an=R()*6.28,th=(R()-.5)*2.1;const q=r*.475;const s=new T.Mesh(geos.spr??=new T.CapsuleGeometry(.055,.2,4,8),M(cs[i%5]));const rad=r+Math.sin(th)*q;s.position.set(Math.cos(an)*rad,Math.sin(an)*rad,Math.cos(th)*q+.01);s.rotation.set(R()*3,R()*3,R()*3);g.add(s)} return g}
export function win(w,h){return add(new T.Group(),box(w+.22,h+.22,.12,'#fffaf0',.03),at(box(w,h,.14,'#ffdf94',.02,{emissive:'#ffb84a',emissiveIntensity:.35,roughness:.25}),0,0,.02),at(box(.09,h,.18,'#fffaf0',0),0,0,.02),at(box(w,.09,.18,'#fffaf0',0),0,0,.02))}
export function house(c,rc,w=6.4,h=5.6,d=6){const g=new T.Group(); g.add(at(box(w,h,d,c,.08),0,h/2,0)); const s=new T.Shape();s.moveTo(-w/2-.5,0);s.lineTo(0,2.9);s.lineTo(w/2+.5,0);s.closePath(); const r=new T.Mesh(new T.ExtrudeGeometry(s,{depth:d+.9,bevelEnabled:false}),M(rc));r.castShadow=r.receiveShadow=true;r.position.set(0,h-.04,-d/2-.45);g.add(r);
 const z=d/2+.05; g.add(at(win(1.2,1.3),-1.75,h-1.5,z),at(win(1.2,1.3),1.75,h-1.5,z),at(win(1.3,1.5),-1.75,1.75,z),at(win(.8,.8),0,h+1.1,z+.42)); g.add(at(box(1.35,2.5,.14,shade(rc,.8),.04),1.55,1.25,z),at(box(1.9,.25,1.1,'#d9d4c8',.05),1.55,.12,z+.5),at(box(2.1,.16,1.2,rc,.04),1.55,2.85,z+.5)); g.add(at(box(.7,1.8,.7,'#b5604c',.04),-w*.27,h+2.2,-1)); const kn=new T.Mesh(new T.SphereGeometry(.08),M('#ffd35a'));kn.position.set(2,1.25,z+.12);g.add(kn); return g}
const shade=(c,k)=>'#'+new T.Color(c).multiplyScalar(k).getHexString();
export function shop(name,c,aw,w=8,h=5.4){const g=new T.Group(),d=6,z=d/2; g.add(at(box(w,h,d,c,.08),0,h/2,0),at(box(w+.4,.4,d+.4,'#fff7ea',.06),0,h,0)); g.add(at(win(3.9,2.1),-1.45,1.75,z+.05),at(box(1.5,2.7,.14,shade(aw,.75),.04),2.6,1.35,z+.05),at(box(.95,1.4,.16,'#cfeeff',.03,{roughness:.2}),2.6,1.75,z+.06)); for(let i=0;i<10;i++){const q=box(w/10,.12,1.7,i%2?'#fffaf0':aw,.02);q.position.set(-w/2+w/20+i*w/10,3.25,z+.75);q.rotation.x=.38;g.add(q)} g.add(at(sign(name,w*.72,1.05,'#fff7ea',aw),0,4.45,z+.14)); return g}
export function tree(s=1,c='#5fae57'){const g=new T.Group();g.add(at(cyl(.22*s,.3*s,2*s,'#8a5a3c',10),0,s,0));[[0,2.9,0,1.35],[.7,2.5,.2,.9],[-.7,2.6,-.1,.95],[.1,3.7,-.1,.9]].forEach(([x,y,z,r],i)=>{const m=new T.Mesh(new T.IcosahedronGeometry(r*s,2),M(i%2?c:shade(c,1.12),{flatShading:true}));m.castShadow=m.receiveShadow=true;m.position.set(x*s,y*s,z*s);g.add(m)});return g}
export function lamp(){const g=new T.Group();g.add(at(cyl(.09,.13,4.6,'#2f3a4a',12),0,2.3,0),at(cyl(.28,.34,.3,'#2f3a4a',12),0,.15,0),at(new T.Mesh(new T.SphereGeometry(.36,18,14),M('#fff2c4',{emissive:'#ffd98a',emissiveIntensity:.8})),0,4.8,0),at(cyl(.12,.42,.2,'#2f3a4a',12),0,5.15,0));return g}
export const obj={};
export function build(){
 const sky=tex(16,512,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#3f8fe0');g.addColorStop(.5,'#8cc8f5');g.addColorStop(.78,'#ffe3bd');g.addColorStop(1,'#ffd3a0');x.fillStyle=g;x.fillRect(0,0,w,h)}); scene.background=sky; scene.fog=new T.Fog('#cfe3ee',70,190);
 scene.add(new T.HemisphereLight('#d6ebff','#b99a78',1.55)); const sun=new T.DirectionalLight('#ffe2b0',3.1);sun.position.set(-26,38,30);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-34,right:34,top:46,bottom:-34,near:1,far:130});sun.shadow.bias=-.0004;sun.shadow.normalBias=.04;sun.shadow.radius=4;scene.add(sun,sun.target);obj.sun=sun;
 // ground strips follow the hill
 const strip=(x0,x1,c,y)=>{const n=60,pos=[],ix=[];for(let i=0;i<=n;i++){const z=40-i*130/n;pos.push(x0,hillY(z)+y,z,x1,hillY(z)+y,z);if(i<n){const a=i*2;ix.push(a,a+1,a+2,a+1,a+3,a+2)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(ix);g.computeVertexNormals();const m=new T.Mesh(g,M(c,{side:T.DoubleSide,roughness:.95}));m.receiveShadow=true;scene.add(m)};
 strip(-90,90,'#86c665',-.05);strip(-7.4,7.4,'#e2d8c6',.06);strip(-4.4,4.4,'#6b7280',.10);
 for(let z=36;z>-80;z-=5){const q=box(.24,.04,2.1,'#f7f1d8',0);q.position.set(0,hillY(z)+.12,z);if(z<-34)q.rotation.x=Math.atan(.30)*(hillY(z)<11?1:0);q.castShadow=false;scene.add(q)}
 for(const s of[-1,1])for(let z=37;z>-34;z-=3.02){const q=box(.3,.16,2.95,z%2?'#cfc6b4':'#d8cfbd',.04);q.position.set(s*4.45,.1,z);scene.add(q)}
 const L=[['h','#f4a6a0','#8c4a5c'],['h','#8ed0c4','#3d6f7d'],['h','#f7cf7a','#b2604a'],['h','#a9b8ee','#4b5590']],Rr=[['s','FLOWERS','#9ad6b0','#2f8f68'],['h','#f0b48a','#7d5048'],['s','TOYS','#a7c9f7','#d9574a'],['h','#d6b4ec','#69508f']];
 obj.right=[];obj.furn=[];let z=14;L.forEach((a,i)=>{scene.add(at(house(a[1],a[2]),-12.2,0,z-i*10.5,Math.PI/2))});Rr.forEach((a,i)=>{const o=a[0]=='s'?shop(a[1],a[2],a[3]):house(a[1],a[2]);obj.right.push(at(o,12.2,0,z-i*10.5,-Math.PI/2));scene.add(o)});
 for(const s of[-1,1])for(let k=0;k<5;k++){const l=at(lamp(),s*5.6,.05,18-k*13);scene.add(l);if(s>0)obj.furn.push(l)} for(let k=0;k<4;k++){const q=at(tree(.95,'#79bb55'),6.9,0,3.8-k*10.5);obj.furn.push(q);scene.add(at(tree(1.05),-6.9,0,8.8-k*10.5),q)}
 for(let k=0;k<26;k++){const s=k%2?1:-1,zz=20-k*4.2,x=s*(21+R()*18);scene.add(at(tree(1.3+R()*.8,k%3?'#5fae57':'#7cbf5a'),x,hillY(zz)-.1,zz))}
 // bakery at the top of the hill, doughnut on the roof
 const bk=shop('BAKERY','#ffd9b0','#e0567f',11,6);bk.position.set(0,11,-80);bk.scale.setScalar(1.5);scene.add(bk); obj.dough=doughnut();scene.add(obj.dough);obj.dough.position.set(0,24.2,-78);obj.dough.scale.setScalar(1.6);
 // clock tower
 const tw=new T.Group();tw.add(at(box(4.2,17,4.2,'#e9d6b5',.1),0,8.5,0),at(box(4.8,.6,4.8,'#b2604a',.08),0,17.2,0),at(box(4.8,.5,4.8,'#b2604a',.08),0,11.4,0));const cone=new T.Mesh(new T.ConeGeometry(3.3,5,4),M('#4b6f9f'));cone.rotation.y=Math.PI/4;cone.position.y=20;cone.castShadow=true;tw.add(cone);const ck=tex(512,512,x=>{x.fillStyle='#fffaf0';x.beginPath();x.arc(256,256,250,0,7);x.fill();x.lineWidth=22;x.strokeStyle='#3b3340';x.beginPath();x.arc(256,256,238,0,7);x.stroke();for(let i=0;i<12;i++){x.save();x.translate(256,256);x.rotate(i*Math.PI/6);x.fillStyle='#3b3340';x.fillRect(-9,-215,18,i%3?28:50);x.restore()}x.lineCap='round';x.lineWidth=24;x.beginPath();x.moveTo(256,256);x.lineTo(160,180);x.stroke();x.lineWidth=15;x.beginPath();x.moveTo(256,256);x.lineTo(330,90);x.stroke()});const cf=new T.Mesh(new T.CircleGeometry(1.75,48),new T.MeshStandardMaterial({map:ck}));cf.position.set(0,14.3,2.13);tw.add(cf,at(win(1.1,2),0,8,2.13));scene.add(at(tw,-13.5,0,-31));obj.tower=tw;
 // fountain
 const f=new T.Group();f.add(at(cyl(2.7,2.9,.8,'#d8d2c4',40),0,.4,0),at(cyl(2.4,2.4,.1,'#6cc7f0',40,{roughness:.1}),0,.8,0),at(cyl(.32,.5,2,'#d8d2c4'),0,1.4,0),at(cyl(1.15,.3,.45,'#d8d2c4'),0,2.4,0));obj.fountain=f;scene.add(at(f,0,0,-60));f.visible=false;
}
