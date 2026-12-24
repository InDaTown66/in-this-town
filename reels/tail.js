const ST=S.map(([a,f,o],i)=>({s:a,f,o:o||{},i}));ST.forEach((s,i)=>s.d=(ST[i+1]?ST[i+1].s:J.len)-s.s);
if(typeof AUTOW!='undefined')ST.slice(1).forEach(s=>CUES.fx.push([s.s,'whoosh',AUTOW,1]));
window.STARTS=ST.map(x=>x.s);window.LEN=J.len;window.EV={...CUES,A,Z,CUTS:[]};
const B1=mk();
window.frame=t=>{TT=t;let s=ST[0];for(const k of ST)if(k.s<=t+1e-6)s=k;shake=0;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;STAGE(s,t);
 if(shake>.5){const c=B1.getContext('2d');c.drawImage(cv,0,0);const z=1+shake/420;X.setTransform(1,0,0,1,0,0);X.drawImage(B1,W/2-W*z/2+shake*.8*sin(t*97),H/2-H*z/2+shake*.8*cos(t*113),W*z,H*z)}
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;const k=CAPS.find(c=>t>=c.s-.02&&t<c.e);if(k)CAPTION(k,t);return cv.toDataURL('image/jpeg',.93)};window.ready=1;
