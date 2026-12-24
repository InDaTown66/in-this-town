// ---------- captions: 2-4 words at a time, spread across the spoken line by length
const CH=[];for(const l of J.lines){let g=[],n=0;const fl=()=>{if(g.length)CH.push({s:g[0][1],e:g[g.length-1][2],w:l.w,t:g.map(x=>x[0]).join(' ').replace(/\.\.\.$/,'').replace(/[.,]$/,'')});g=[];n=0};for(const w of l.words){g.push(w);n+=w[0].length+1;if(n>=15||/[.?!,]$/.test(w[0]))fl()}fl()}
CH.forEach((c,i)=>{const n=CH[i+1];c.e=n&&n.s-c.e<.35?n.s:c.e+.25});const KEYW=/ninety|hundred|nothing|legendary|ladle|lucky|one in|power|sword|drop|goose|sixty|fifty|king|once|sorry|wrong colour|indoors|mum|lightning|forty|metal|blinked|sock|faster|zap|ground|anchor|mirror|glass|cloud|sold|delivery|sandwich|parcel|champion|coat/i;
function captions(t){const c=CH.find(c=>t>=c.s-.02&&t<c.e);if(!c)return;const u=cl((t-c.s+.02)/.08);X.font='700 82px Poppins';const w=X.measureText(c.t).width,z=Math.min(82,82*960/w);at(540,1610,.86+.14*u,()=>tx(c.t,0,0,z,c.w=='N'?'#9fe0ff':c.w=='D'?'#ff9a6b':KEYW.test(c.t)?'#ffc94a':'#fff','center',22))}
// each shot: [start, draw, {cut:'hard'|'pop'|'push'|'whip', cam:0-1}]. Without a cut the kit picks one.
const KIND=['pop','whip','push','pop','whip','pop','push'];
const ST=S.map(([a,f,o],i)=>({s:typeof a=='function'?a():a,f,o:o||{},i,k:(o&&o.cut)||(i?KIND[i%KIND.length]:'hard')}));ST.forEach((s,i)=>s.d=(ST[i+1]?ST[i+1].s:J.len)-s.s);
window.STARTS=ST.map(x=>x.s);window.LEN=J.len;window.EV={...CUES,A,Z,CUTS:ST.filter(x=>x.k=='whip').map(x=>x.s),END_K:KV(J.len-.1),END_P:PV(J.len-.1)};
const io=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,outq=u=>1-Math.pow(1-cl(u),4);
// slow camera move inside every shot: some push in, some drift, some pull out
const cam=(s,t)=>{const u=cl((t-s.s)/s.d),a=(s.o.cam??1)*Math.min(1,s.d/2.2),k=s.i%4,e=u*(1.5-.5*u);let z=1.012+a*.05*(k==2?1-e:e),x=a*(k==1?-16+32*e:k==3?16-32*e:0),y=a*4*sin(t*.9+s.i);if(s.k=='pop')z*=1+.10*(1-outq((t-s.s)/.32));if(s.k=='push')z*=1+.42*(1-outq((t-s.s)/.36));return[z,x,y]};
function shot(s,t,dx=0){const draw=(tt)=>{const[z,x,y]=cam(s,tt),b=[z,0,0,z,540-540*z+x*z+dx,900-900*z+y];X.setTransform(...b);X.globalAlpha=1;CALLS={t:0,h:0,n:0};TT=tt;s.f(tt);X.setTransform(1,0,0,1,0,0);X.globalAlpha=1};
 HIST=[];const keep=X;for(let k=1;k<=4;k++){RECN={t:[],h:[],n:[]};X=new Stub();draw(Math.max(s.s,t-k/30));HIST.push(RECN)}RECN=null;X=keep;shake=0;draw(t)}
const tmp=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c},B1=tmp(),B2=tmp();
window.frame=t=>{X=REAL;let s=ST[0];for(const k of ST)if(k.s<=t+1e-6)s=k;const WH=.26,q=(t-s.s)/WH;
 if(s.k=='whip'&&q<1){const dir=s.i%2?1:-1,u=outq(q*.999),sp=Math.pow(1-q,3)*230,p=ST[s.i-1];
  X.save();shot(p,Math.min(t,s.s+.2),0);X.restore();B1.getContext('2d').drawImage(cv,0,0);X.save();shot(s,t,0);X.restore();B2.getContext('2d').drawImage(cv,0,0);X.setTransform(1,0,0,1,0,0);const n=sp>14?7:1;
  for(let i=0;i<n;i++){X.globalAlpha=1/(i+1);const o=dir*W*(1-u)+(n>1?(i/(n-1)-.5)*sp:0);X.drawImage(B2,o,0);X.drawImage(B1,o-dir*W,0)}X.globalAlpha=1;shake=0}
 else{shot(s,t);const k=shake;if(k>.5){const c=B1.getContext('2d');c.drawImage(cv,0,0);const z=1+k/420;X.drawImage(B1,W/2-W*z/2+k*.8*sin(t*97),H/2-H*z/2+k*.8*cos(t*113),W*z,H*z)}}
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;TT=t;if(showBar(t))bar2(t);captions(t);return cv.toDataURL('image/jpeg',.93)};window.ready=1;
