// "How it works" look: shiny toy models in real 3D, one flat bright colour behind each scene, host = Squint the magnifying glass.
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
export {THREE};
export const W=1080,H=1920,PI=Math.PI,TAU=PI*2,INK='#1d1433',{sin,cos,abs,min,max,floor,pow}=Math;
export const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
export const cl=(x,a=0,b=1)=>min(b,max(a,x)),mix=(a,b,u)=>a+(b-a)*u,ss=(a,b,t)=>{const u=cl((t-a)/(b-a));return u*u*(3-2*u)},out=u=>1-pow(1-cl(u),3),back=u=>{u=cl(u);const c=1.7;return 1+(c+1)*pow(u-1,3)+c*pow(u-1,2)};
export const pop=(t,a,d=.35)=>t<a?0.0001:max(.0001,back((t-a)/d));
export const rnd=i=>{const x=sin(i*127.1+3)*43758.5;return x-floor(x)};
const Q=window.QUAL||1;
const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setPixelRatio(1);r.setSize(W*Q,H*Q);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;
const scene=new THREE.Scene();scene.environment=new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;scene.environmentIntensity=.42;
const hemi=new THREE.HemisphereLight('#ffffff','#c9a0b8',1.25);scene.add(hemi);
const sun=new THREE.DirectionalLight('#fff4e4',2.35);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.radius=5;sun.shadow.bias=-.0004;sun.shadow.normalBias=.02;Object.assign(sun.shadow.camera,{left:-8,right:8,top:8,bottom:-8,near:.5,far:40});scene.add(sun,sun.target);
const cam=new THREE.PerspectiveCamera(30,W/H,.05,200);
export const mat=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.42,metalness:0,...o});
export const glow=(c,o={})=>new THREE.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:.55,roughness:.35,...o});
export const metal=(c='#c9cfdb',o={})=>mat(c,{metalness:.55,roughness:.32,...o});
export const glass=(c='#bfeaff',o=.22)=>new THREE.MeshStandardMaterial({color:c,transparent:true,opacity:o,roughness:.05,metalness:.1,depthWrite:false});
const m_=c=>typeof c=='string'?mat(c):c;
export const mesh=(g,c,x=0,y=0,z=0,p)=>{const m=new THREE.Mesh(g,m_(c));m.position.set(x,y,z);m.castShadow=!m.material.transparent;m.receiveShadow=true;p&&p.add(m);return m};
export const box=(w,h,d,c,x,y,z,p,rad=.08)=>mesh(new RoundedBoxGeometry(w,h,d,4,min(rad,w/2.01,h/2.01,d/2.01)),c,x,y,z,p);
export const sph=(R,c,x,y,z,p)=>mesh(new THREE.SphereGeometry(R,32,24),c,x,y,z,p);
export const cyl=(a,b,h,c,x,y,z,p,n=40)=>mesh(new THREE.CylinderGeometry(a,b,h,n),c,x,y,z,p);
export const cap=(R,h,c,x,y,z,p)=>mesh(new THREE.CapsuleGeometry(R,h,8,20),c,x,y,z,p);
export const tor=(R,q,c,x,y,z,p)=>mesh(new THREE.TorusGeometry(R,q,18,56),c,x,y,z,p);
export const lathe=(pts,c,x,y,z,p)=>mesh(new THREE.LatheGeometry(pts.map(a=>new THREE.Vector2(...a)),56),c,x,y,z,p);
export const grp=(p,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);p&&p.add(g);return g};
export const plate=(w,h,holes,d,c,x,y,z,p,rad=.15)=>{const s=new THREE.Shape(),a=w/2,b=h/2;s.moveTo(-a+rad,-b);s.lineTo(a-rad,-b);s.quadraticCurveTo(a,-b,a,-b+rad);s.lineTo(a,b-rad);s.quadraticCurveTo(a,b,a-rad,b);s.lineTo(-a+rad,b);s.quadraticCurveTo(-a,b,-a,b-rad);s.lineTo(-a,-b+rad);s.quadraticCurveTo(-a,-b,-a+rad,-b);s.holes=holes;return mesh(new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelThickness:.03,bevelSize:.03,bevelSegments:3,curveSegments:18}),c,x,y,z,p)};
export const hole=(x,y,R)=>{const h=new THREE.Path();h.absarc(x,y,R,0,TAU,true);return h};
export const rhole=(w,h,x=0,y=0)=>{const p=new THREE.Path(),a=w/2,b=h/2;p.moveTo(x-a,y-b);p.lineTo(x-a,y+b);p.lineTo(x+a,y+b);p.lineTo(x+a,y-b);p.lineTo(x-a,y-b);return p};
export const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
// a wave that travels along a list of points. set(points,{a:from,b:to (0..1), amp, len, ph, up})
export const wave=(p,c,R=.07)=>{const m=mesh(new THREE.BufferGeometry(),typeof c=='string'?glow(c):c,0,0,0,p);m.receiveShadow=false;m.set=(pts,o={})=>{const{a=0,b=1,amp=.3,len=1,ph=0,up=V(0,1,0),n=150,k=1}=o;m.visible=b-a>.004;if(!m.visible)return;const L=[0];for(let i=1;i<pts.length;i++)L.push(L[i-1]+pts[i].distanceTo(pts[i-1]));const T=L[L.length-1],q=[];for(let i=0;i<=n;i++){const u=i/n,s=mix(a,b,u)*T;let j=1;while(j<L.length-1&&L[j]<s)j++;const v=(s-L[j-1])/(L[j]-L[j-1]),c=pts[j-1].clone().lerp(pts[j],v),e=min(1,u*8,(1-u)*8);q.push(c.addScaledVector(up,amp*k*sin((s/len)*TAU-ph)*pow(max(0,e),.7)))}m.geometry.dispose();m.geometry=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q),n,R,10)};return m};
export const puff=(p,n=6,c='#ffffff',R=.16)=>{const g=grp(p);const A=[...Array(n)].map(()=>{const m=sph(R,new THREE.MeshStandardMaterial({color:c,transparent:true,opacity:.6,depthWrite:false,roughness:1}),0,0,0,g);return m});g.upd=(t,h=1.2,k=1)=>A.forEach((m,i)=>{const u=(t*.45+i/n)%1;m.position.set((rnd(i)-.5)*.7+.12*sin(t*2+i),u*h,(rnd(i+.4)-.5)*.5);m.scale.setScalar((.4+u)*k+.001);m.material.opacity=.55*sin(u*PI)});return g};
// ---------- Squint
export const squint=(p,x=0,y=0,z=0,s=1)=>{const g=grp(p,x,y,z);const RIM=mat('#ff4a36',{roughness:.3}),HAN=mat('#ffc62e'),BOOT=mat('#2b2350');
 const B=grp(g);const bod=grp(B,0,.42,0);cap(.17,.3,HAN,0,.2,0,bod);tor(.175,.045,RIM,0,.38,0,bod).rotation.x=PI/2;
 const head=grp(bod,0,.98,0);tor(.52,.115,RIM,0,0,0,head);const E=grp(head);const w=sph(.5,mat('#fffdf6',{roughness:.12}),0,0,0,E);w.scale.z=.44;w.receiveShadow=false;
 const ir=grp(E);const i1=sph(.27,mat('#16a6a0',{roughness:.1}),0,0,0,ir);i1.scale.z=.26;const i2=sph(.155,mat('#130c22',{roughness:.05}),0,0,.045,ir);i2.scale.z=.3;const hl=sph(.055,new THREE.MeshBasicMaterial({color:'#fff'}),.09,.1,.085,ir);hl.castShadow=false;
 const LG=grp(E);LG.scale.set(1,1,.5);const half=()=>new THREE.SphereGeometry(.515,36,18,0,TAU,0,PI/2);const lm=mat('#ff7a5e',{side:THREE.DoubleSide});const lt=mesh(half(),lm,0,0,0,LG),lb=mesh(half(),lm,0,0,0,LG);
 const br=cap(.045,.34,BOOT,0,.74,.05,head);br.rotation.z=PI/2;
 const lim=(d)=>{const a=grp(bod,d*.17,.3,0);const u=cap(.048,.2,HAN,0,-.13,0,a);const e=grp(a,0,-.27,0);cap(.045,.18,HAN,0,-.12,0,e);sph(.1,RIM,0,-.27,0,e);return[a,e]};const AL=lim(-1),AR=lim(1);
 const lg=d=>{const a=grp(B,d*.12,.42,0);cap(.055,.24,BOOT,0,-.16,0,a);const f=sph(.13,BOOT,0,-.33,.06,a);f.scale.set(.9,.62,1.35);return a};const LL=lg(-1),LR=lg(1);g.scale.setScalar(s);
 // look [x,y] -1..1, lid 0 open..1 shut, brow -1..1, L/R arm [out,bend] , walk 0..1 
 g.pose=(t,o={})=>{const{look=[0,0],lid=.12,low=.05,brow=0,tilt=0,L=[.25,.2],R=[.25,.2],Lz=0,Rz=0,walk=0,hop=0,sq=0,lean=0,pup=1,nod=0,turn=null}=o;const bl=(t*.37+x*.31+10)%1<.035?1:0;const k=max(lid,bl);const yaw=look[0]*.75,pi_=look[1]*.6;ir.position.set(.44*sin(yaw),.44*sin(pi_),.205*cos(yaw)*cos(pi_));ir.rotation.set(-pi_*.8,yaw*.8,0);i2.scale.set(pup,pup,.3);ir.visible=k<.8;
 lt.rotation.x=mix(-1.45,1.5,k*.98);lb.rotation.x=PI-mix(-1.45,1.0,bl?0:low);br.position.y=.70+.09*brow+(bl?-.03:0);br.rotation.z=PI/2+tilt;
 const br_=.018*sin(t*3.1+x);B.scale.set(1+sq*.35-br_*.4,1-sq*.5+br_,1+sq*.35);B.position.y=hop;B.rotation.z=lean;head.rotation.set(nod+.02*sin(t*2.3),0,.03*sin(t*1.7+x));
 AL[0].rotation.set(Lz,0,-L[0]);AL[1].rotation.set(0,0,-L[1]);AR[0].rotation.set(Rz,0,R[0]);AR[1].rotation.set(0,0,R[1]);const wk=walk*sin(t*13);LL.rotation.x=wk*.8;LR.rotation.x=-wk*.8;if(turn!=null)g.rotation.y=turn};g.pose(0);return g};
// ---------- film
export const film=(J,shots,CUES,HOT)=>{
 const A={},Z={};J.lines.forEach(l=>{A[l.id]=l.s;Z[l.id]=l.e});const S=shots.map((s,i)=>({...s,g:null}));S.forEach((s,i)=>s.end=S[i+1]?S[i+1].at:J.len);
 const cv=document.createElement('canvas');cv.width=W;cv.height=H;const X=cv.getContext('2d');X.lineJoin='round';X.lineCap='round';
 const caps=[];J.lines.forEach(l=>{let g=[];l.words.forEach((w,i)=>{g.push(w);const s=g.map(x=>x[0]).join(' '),nx=l.words[i+1];if(/[,.?!]$/.test(w[0])||s.length>12||(nx&&(s+' '+nx[0]).length>19)||!nx){caps.push({w:g,s:g[0][1],e:l.e});g=[]}})});caps.forEach((c,i)=>{const n=caps[i+1];c.e=min(max(c.e,c.w[c.w.length-1][2])+.15,n?n.s:99)});
 const pr=v=>{const q=v.clone().project(cam);return[(q.x+1)/2*W,(1-q.y)/2*H]};
 const rr=(x,y,w,h,q)=>{X.beginPath();X.roundRect(x,y,w,h,q)};
 // tag: label pill; at = Vector3 it points to; (x,y) = where the pill sits
 const tag=(s,x,y,t,a,o={})=>{const u=pop(t,a,.3);if(u<.01||t>(o.out??1e9))return;const z=o.z||60;X.font=`bold ${z}px Poppins`;const w=X.measureText(s).width+z*.9,h=z*1.55;if(o.to){const[p,q]=pr(o.to),v=out((t-a)/.3);X.strokeStyle='#fff';X.lineWidth=9;X.beginPath();X.moveTo(x,y);{const d=Math.hypot(p-x,q-y),e=o.ring?1-44/d:1;X.lineTo(mix(x,p,v*e),mix(y,q,v*e))}X.stroke();if(o.ring){X.fillStyle='rgba(255,255,255,.28)';X.beginPath();X.arc(p,q,44*v,0,TAU);X.fill();X.lineWidth=8;X.stroke()}else{X.fillStyle='#fff';X.beginPath();X.arc(mix(x,p,v),mix(y,q,v),15,0,TAU);X.fill()}}X.save();X.translate(x,y);X.scale(u,u);X.fillStyle='rgba(29,20,51,.22)';rr(-w/2+6,-h/2+11,w,h,h/2);X.fill();X.fillStyle=o.c||'#fff';rr(-w/2,-h/2,w,h,h/2);X.fill();X.fillStyle=o.ink||INK;X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,z*.05);X.restore()};
 const big=(s,x,y,z,t,a,c='#fff',rot=0)=>{const u=pop(t,a,.28);if(u<.01)return;X.save();X.translate(x,y);X.rotate(rot);X.scale(u,u);X.font=`bold ${z}px Poppins`;X.textAlign='center';X.textBaseline='middle';X.strokeStyle=INK;X.lineWidth=z*.2;X.strokeText(s,0,0);X.fillStyle=c;X.fillText(s,0,0);X.restore()};
 const ui={X,tag,big,pr};
 let shake=0;const api={shake:v=>shake=v,ui};
 const caption=t=>{const k=caps.find(c=>t>=c.s-.03&&t<c.e);if(!k)return;const z=88;X.font=`bold ${z}px Poppins`;const ws=k.w.map(w=>w[0].replace(/[,.]+$/,'')),wd=ws.map(w=>X.measureText(w).width),sp=24,T=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1),f=min(1,960/T),u=.86+.14*out((t-k.s+.03)/.12);X.save();X.translate(W/2,1410);X.scale(f*u,f*u);X.textAlign='left';X.textBaseline='middle';let x=-T/2;ws.forEach((w,i)=>{const on=HOT.test(w),said=t>=k.w[i][1]-.04;X.strokeStyle=INK;X.lineWidth=22;X.strokeText(w,x,0);x+=wd[i]+sp});x=-T/2;ws.forEach((w,i)=>{const on=HOT.test(w),said=t>=k.w[i][1]-.04;X.fillStyle=on&&said?'#ffd42e':'#fff';X.globalAlpha=said?1:.62;X.fillText(w,x,0);x+=wd[i]+sp});X.restore()};
 const built=i=>{const s=S[i];if(!s.g){s.g=grp(scene);const f=mesh(new THREE.PlaneGeometry(80,80),new THREE.ShadowMaterial({opacity:.24,color:INK}),0,s.floor??0,0,s.g);f.rotation.x=-PI/2;f.castShadow=false;if(s.floor===null)f.visible=false;s.u=s.build(s.g,api)}return s};
 window.STARTS=S.map(s=>s.at);window.LEN=J.len;window.EV={...CUES,A,Z,CUTS:S.slice(1).filter(s=>!s.quiet).map(s=>s.at)};
 window.frame=t=>{let i=0;S.forEach((s,k)=>{if(s.at<=t+1e-6)i=k});const s=built(i);S.forEach((k,j)=>k.g&&(k.g.visible=j==i));shake=0;scene.background=new THREE.Color(s.bg);
  const K=s.cam;let j=0;while(j<K.length-2&&K[j+1][0]<=t)j++;const a=K[j],b=K[min(j+1,K.length-1)],u=a===b?0:ss(a[0],b[0],t),c=a.map((v,n)=>mix(v,b[n],u));cam.fov=c[7]||30;const dr=.012;{const z=s.z??1.2;cam.position.set(c[4]+(c[1]-c[4])*z,c[5]+(c[2]-c[5])*z,c[6]+(c[3]-c[6])*z)}const dist=cam.position.distanceTo(V(c[4],c[5],c[6]));cam.position.x+=dist*dr*sin(t*.9);cam.position.y+=dist*dr*.6*sin(t*.7+1);
  const lx=c[4],ly=c[5],lz=c[6];cam.lookAt(lx,ly,lz);cam.setViewOffset(W,H,0,s.lift??120,W,H);cam.updateMatrixWorld();cam.updateProjectionMatrix();sun.target.position.set(lx,ly,lz);sun.position.set(lx+(s.sun?.[0]??-4),ly+(s.sun?.[1]??9),lz+(s.sun?.[2]??7));sun.intensity=s.si??2.0;hemi.intensity=s.hi??1.08;scene.environmentIntensity=s.ei??.42;
  X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.clearRect(0,0,W,H);const post=s.u(t,t-s.at,s.end-t);cam.updateMatrixWorld();if(shake){cam.setViewOffset(W,H,shake*sin(t*91),(s.lift??120)+shake*cos(t*77),W,H)}r.render(scene,cam);X.drawImage(r.domElement,0,0,W,H);post&&post();caption(t);return cv.toDataURL('image/jpeg',.93)};
 window.ready=1};
