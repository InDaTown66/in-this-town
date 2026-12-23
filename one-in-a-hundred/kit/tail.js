// ---------- captions: 2-4 words at a time, spread across the spoken line by length
const CH=[];for(const l of J.lines){let g=[],n=0;const fl=()=>{if(g.length)CH.push({s:g[0][1],e:g[g.length-1][2],w:l.w,t:g.map(x=>x[0]).join(' ').replace(/\.\.\.$/,'').replace(/[.,]$/,'')});g=[];n=0};for(const w of l.words){g.push(w);n+=w[0].length+1;if(n>=15||/[.?!,]$/.test(w[0]))fl()}fl()}
CH.forEach((c,i)=>{const n=CH[i+1];c.e=n&&n.s-c.e<.35?n.s:c.e+.25});const KEYW=/ninety|hundred|nothing|legendary|ladle|lucky|one in|power|sword|drop|goose|sixty|fifty|king|once|sorry|wrong colour|indoors|mum/i;
function captions(t){const c=CH.find(c=>t>=c.s-.02&&t<c.e);if(!c)return;const u=cl((t-c.s+.02)/.08);X.font='700 82px Poppins';const w=X.measureText(c.t).width,z=Math.min(82,82*960/w);at(540,1610,.86+.14*u,()=>tx(c.t,0,0,z,c.w=='N'?'#9fe0ff':c.w=='D'?'#ff9a6b':KEYW.test(c.t)?'#ffc94a':'#fff','center',22))}
const ST=S.map(([a,f])=>[typeof a=='function'?a():a,f]);window.STARTS=ST.map(x=>x[0]);window.LEN=J.len;window.EV={...CUES,A,Z};
window.frame=t=>{X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;shake=0;let s=ST[0];for(const k of ST)if(k[0]<=t+1e-6)s=k;
 // draw once to learn the shake, then shift the finished picture
 s[1](t);const k=shake;if(k>.5){const c=document.createElement('canvas');c.width=W;c.height=H;c.getContext('2d').drawImage(cv,0,0);X.setTransform(1,0,0,1,0,0);const z=1+k/420;X.drawImage(c,W/2-W*z/2+k*.8*sin(t*97),H/2-H*z/2+k*.8*cos(t*113),W*z,H*z)}
 X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;if(showBar(t))bar2(t);captions(t);return cv.toDataURL('image/jpeg',.93)};window.ready=1;