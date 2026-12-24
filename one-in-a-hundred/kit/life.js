// ================= LIFE: everything that stops the drawings feeling like cut-outs.
// Every frame first replays the last few frames without drawing, so poses ease, follow through and lag properly.
let TT=0,CALLS={t:0,h:0,n:0},HIST=[],RECN=null;
const envAt=(w,t)=>{const e=(J.env||{})[w];if(!e)return 0;const f=t*30,i=Math.floor(f);return mix(e[i]||0,e[i+1]||0,f-i)};
const stubGrad={addColorStop(){}};
class Stub{constructor(){this.m=[1,0,0,1,0,0];this.st=[]}save(){this.st.push(this.m.slice())}restore(){if(this.st.length)this.m=this.st.pop()}
 setTransform(...a){this.m=a}getTransform(){const m=this.m;return{a:m[0],b:m[1],c:m[2],d:m[3],e:m[4],f:m[5]}}
 translate(x,y){const m=this.m;m[4]+=m[0]*x+m[2]*y;m[5]+=m[1]*x+m[3]*y}scale(x,y){const m=this.m;m[0]*=x;m[1]*=x;m[2]*=y;m[3]*=y}
 rotate(r){const m=this.m,c=Math.cos(r),s=Math.sin(r),[a,b,d,e]=m;m[0]=a*c+d*s;m[1]=b*c+e*s;m[2]=d*c-a*s;m[3]=e*c-b*s}
 createLinearGradient(){return stubGrad}createRadialGradient(){return stubGrad}measureText(){return{width:100}}}
for(const k of['beginPath','closePath','moveTo','lineTo','quadraticCurveTo','bezierCurveTo','arc','ellipse','rect','roundRect','fill','stroke','fillRect','strokeRect','clearRect','clip','fillText','strokeText','setLineDash','drawImage'])Stub.prototype[k]=function(){};
const REAL=X,WT=[1,1,.85,.6,.35];
const past=(k,i)=>HIST.map(h=>h[k][i]).filter(Boolean);
const ease=(cur,hs,f)=>{let s=f(cur)*WT[0],w=WT[0];hs.forEach((h,k)=>{const q=WT[k+1]||0;s+=f(h)*q;w+=q});return s/w};
const blink=(t,id)=>{const c=2.3+id*.37,k=Math.floor(t/c),a=k*c+rnd(k+id*7)*1.5+.2,u=(t-a)/.15;return u>0&&u<1?1-sin(u*PI):1};
const look=(t,id)=>{const k=Math.floor(t/1.3+id);return mix((rnd(k)-.5)*9,(rnd(k+1)-.5)*9,ss(.86,1,t/1.3+id-k))};
// talking mouth, m = 0-1
const mouth=(x,y,m,w=1)=>{const h=6+34*m,q=(20+9*sin(TT*23)*m)*w;P(`M${x-q} ${y-h*.35} Q${x} ${y-h*.6} ${x+q} ${y-h*.35} Q${x+q*.9} ${y+h*.75} ${x} ${y+h*.8} Q${x-q*.9} ${y+h*.75} ${x-q} ${y-h*.35}Z`,'#8a2f3a',7);if(m>.35){X.save();X.beginPath();X.ellipse(x,y+h*.62,q*.6,h*.28,0,0,7);X.fillStyle='#e58b8b';X.fill();X.restore()}};
// Miner's Lamp Hat, from episode 10. f = how scared he is, 0-1. It cannot be turned on or off.
const lamphat=(f=.2)=>{const fl=f+.04*sin(TT*19)*f;if(f>.1)for(const[r,a]of[[330,.06],[210,.09],[100,.22]]){X.fillStyle=`rgba(255,244,190,${a*fl})`;X.beginPath();X.arc(0,-432,r*(.45+.55*fl),0,7);X.fill()}P('M-108 -376 Q-116 -492 0 -496 Q116 -492 108 -376 Q0 -410 -108 -376Z','#ffc94a',8);P('M-28 -492 Q-34 -440 -30 -394 M28 -492 Q34 -440 30 -394',null,5);P('M-130 -368 Q0 -410 130 -368 L122 -344 Q0 -384 -122 -344Z','#e8a93a',8);el(0,-434,34,34,'#8b94a6',8);el(0,-434,22,22,f>.1?(f>.6?'#fffbe0':'#ffe9a0'):'#6a6f80',5);if(f>.6)for(let i=0;i<8;i++){const a=i*TAU/8+TT*.6;P(`M${cos(a)*48} ${-434+sin(a)*48} L${cos(a)*(70+8*sin(TT*17+i))} ${-434+sin(a)*(70+8*sin(TT*17+i))}`,null,14);X.strokeStyle='#fff6c9';X.lineWidth=7;X.stroke(new Path2D(`M${cos(a)*48} ${-434+sin(a)*48} L${cos(a)*(70+8*sin(TT*17+i))} ${-434+sin(a)*(70+8*sin(TT*17+i))}`))}};
// Rabbit Gloves, from episode 13. f = 0 ears up (dodge ready), 1 ears floppy (dodge used). window.GLOVES = time he puts them on, window.GFLOP = t=>0..1
const glove=(x,y,q,f=0)=>{X.save();X.translate(x,y);X.scale(q,1);for(const k of[-1,1]){X.save();X.translate(k*11,-20);X.rotate(k*(.16+2.1*f)+.09*sin(TT*(5-3*f)+k));P('M-9 6 Q-17 -34 0 -54 Q17 -34 9 6Z','#fff',6);P('M-2 -4 Q-6 -26 0 -38 Q6 -26 3 -4Z','#ff9fbd',0);X.restore()}rr(-22,14,44,20,8,'#a96fe0',6);el(0,0,31,28,'#fff',7);f>.5?P('M-15 -4 l10 0 M5 -4 l10 0',null,5):(el(-10,-4,4,5,K,0),el(10,-4,4,5,K,0));P('M-5 6 L5 6 L0 11Z','#ff6f91',0);X.restore()};
const gloved=()=>window.GLOVES!==undefined&&TT>=window.GLOVES&&!(window.OFFG&&window.OFFG(TT));
// Champion's Coat, from the end of episode 20. window.COAT = time he puts it on. window.OFFG / window.OFFL = t=>true while gloves / lamp hat are taken off him
const goldcoat=vx=>{for(const q of[-1,1]){P(`M${q*34} -250 Q${q*96} -262 ${q*104} -204 L${q*52} -206Z`,'#fff2b0',7);for(let i=0;i<4;i++)P(`M${q*(56+i*15)} -206 l${-vx*.3+3*sin(TT*4+i)} 34`,null,9),X.strokeStyle='#fff2b0',X.lineWidth=5,X.stroke(LP)}for(let i=0;i<7;i++)P(`M${-78+i*26} -62 l${-vx*.4+3*sin(TT*3+i)} 30`,null,10),X.strokeStyle='#c93f4b',X.lineWidth=6,X.stroke(LP);for(let i=0;i<9;i++){const g=.4+.6*abs(sin(TT*3+i*1.7));X.globalAlpha=g;at(-58+((i*47)%118),-215+((i*61)%130),.32,()=>P('M0 -26 L8 -8 L26 0 L8 8 L0 26 L-8 8 L-26 0 L-8 -8Z','#fff',0));X.globalAlpha=1}el(-34,-168,20,20,'#c93f4b',6);tx('1',-34,-166,28,'#fff')};
const hand=(x,y,q)=>gloved()?glove(x,y,q,window.GFLOP?window.GFLOP(TT):0):el(x,y,19,19,'#f4d7b5',7);
tib=function(o={}){const i=CALLS.t++,M=X.getTransform(),pose={al:o.al||[-96,-150,-104,-84],ar:o.ar||[96,-150,104,-84],ll:o.ll||[-34,-40,-38,34],lr:o.lr||[34,-40,38,34],e:o.e||'flat',x:M.e,y:M.f};
 if(RECN){RECN.t.push(pose);return}const hs=past('t',i),e=pose.e,sm=k=>o.raw?pose[k]:pose[k].map((_,j)=>ease(pose,hs,p=>p[k][j])),al=sm('al'),ar=sm('ar'),ll=pose.ll,lr=pose.lr;
 // how fast he is moving, in his own space
 const z2=M.a*M.a+M.b*M.b||1,old=hs[1]||hs[0]||pose,dx=(pose.x-old.x)/2,dy=(pose.y-old.y)/2,vx=cl((M.a*dx+M.b*dy)/z2,-40,40),vy=cl((M.c*dx+M.d*dy)/z2,-40,40),still=1-cl((abs(vx)+abs(vy))/14);
 const m=o.mute?0:envAt('T',TT),mm=(envAt('T',TT-.05)+m+envAt('T',TT-.1))/3,ph=i*1.9;
 const br=.013*sin(TT*2.6+ph)*(.4+.6*still),sy=1+br+cl(-vy*.006,-.12,.12)-.015*mm;X.save();X.translate(0,34);X.scale(1/Math.sqrt(sy),sy);X.translate(0,-34);X.transform?.(1,0,cl(-vx*.004,-.12,.12)+.012*sin(TT*1.3+ph)*still,1,0,0);
 const skin='#f4d7b5',CO=window.COAT!==undefined&&TT>=window.COAT&&!o.nocoat,coat=CO?'#ffc94a':'#3fa796',cd=CO?'#d9952a':'#2c7f76';
 limb([-28,-74],[ll[0],ll[1]],[ll[2],ll[3]],26,'#3b3357');limb([28,-74],[lr[0],lr[1]],[lr[2],lr[3]],26,'#3b3357');const bt=window.BOOTS!==undefined&&TT>=window.BOOTS;for(const l of[ll,lr]){if(bt){const f=6*sin(TT*13);P(`M${l[2]-8} ${l[3]-14} q-34 ${-22+f} -46 ${-4+f} q14 2 12 14 q14 -6 20 6Z`,'#c9a6ff',6);P(`M${l[2]-18} ${l[3]-16} L${l[2]+18} ${l[3]-16} L${l[2]+18} ${l[3]-2} q28 6 28 22 L${l[2]-20} ${l[3]+20} Z`,'#7a4fd0',8);P(`M${l[2]-18} ${l[3]-14} l36 0`,'#c9a6ff',6)}else P(`M${l[2]-20} ${l[3]+20} q-2 -34 22 -32 q42 2 46 32 z`,'#8a4b32')}
 const hb=5*sin(TT*2.6+ph+.7)*still;limb([-60,-212],[al[0],al[1]],[al[2],al[3]+hb],28,cd);hand(al[2],al[3]+8+hb,-1);
 P('M-66 -232 Q0 -262 66 -232 L88 -66 Q0 -40 -88 -66 Z',coat);P('M0 -244 L0 -52',null,6);P('M-88 -66 Q0 -40 88 -66 L84 -92 Q0 -66 -84 -92 Z',cd,6);rr(-62,-136,42,38,6,'#e8c25a',6);X.setLineDash([7,7]);rr(-56,-130,30,26,3,null,3);X.setLineDash([]);el(0,-206,7,7,'#fbeccb',5);el(0,-168,7,7,'#fbeccb',5);
 if(CO)goldcoat(vx);
 // scarf tail swings behind the movement
 X.save();X.translate(42,-240);X.rotate(cl(vx*.03-vy*.01,-.9,.9)+.07*sin(TT*2.1+ph));P('M-8 6 l34 52 l-26 6 l-20 -46 z','#d9574a',7);X.restore();P('M-58 -238 Q0 -206 58 -238 L52 -262 L-52 -262 Z','#d9574a');
 // head: tilts, nods with the words, lags behind the body
 X.save();X.translate(0,-250);X.rotate(cl(-vx*.006,-.16,.16)+(.03*sin(TT*1.5+ph)+.045*sin(TT*6.3)*mm)*(.5+.5*still));X.translate(0,250-7*mm+cl(vy*.35,-9,9));
 el(0,-336,98,90,skin);X.globalAlpha=.35;el(-62,-300,17,11,'#e88a78',0);el(66,-300,17,11,'#e88a78',0);X.globalAlpha=1;
 const b=blink(TT,i),lk=look(TT,i*3)*(e=='wow'?.6:1),dot=(x,y,rx,ry)=>{b<.35?P(`M${x-rx-4} ${y} q${rx+4} 7 ${2*rx+8} 0`,null,7):(el(x+lk,y,rx,ry*b,K,0),el(x+lk+rx*.3,y-ry*.35,rx*.32,rx*.32,'#fff',0))};const talk=m>.1;
 if(e=='flat'){dot(-34,-332,10,14);dot(38,-332,10,14);talk?mouth(4,-288,m):P('M-20 -292 L22 -294',null,8);const br2=-3-9*mm;P(`M-52 ${-364+br2} q16 -9 32 -2 M24 ${-366+br2} q16 -7 32 2`,null,6)}
 if(e=='wow'){for(const x of[-38,40]){el(x,-336,27,31*Math.max(.15,b),'#fff',6);if(b>.4)el(x+2+lk,-334,8,9,K,0)}talk?mouth(2,-280,Math.max(.4,m),1.05):el(2,-284,15,19+2*sin(TT*14),'#8a2f3a',6);P(`M-66 ${-392-6*mm} l34 -12 M68 ${-392-6*mm} l-34 -12`,null,7)}
 if(e=='grin'){P(`M-56 ${-336-4*mm} q20 -26 40 0 M20 ${-336-4*mm} q20 -26 40 0`,null,9);const h=talk?18+36*m:30+4*sin(TT*3);P(`M-38 -306 Q2 -300 42 -306 Q36 ${-306+h*1.45} 2 ${-306+h*1.45} Q-32 ${-306+h*1.45} -38 -306 Z`,'#8a2f3a',7);if(h>26){X.save();X.beginPath();X.ellipse(2,-306+h*1.15,17,h*.26,0,0,7);X.fillStyle='#e58b8b';X.fill();X.restore()}}
 if(e=='power'){for(const x of[-36,38])b<.35?P(`M${x-18} -334 l36 0`,null,8):el(x,-334,17,20*b,'#fff7c9',7);P('M-68 -372 l46 18 M70 -372 l-46 18',null,10);talk?mouth(4,-286,m):P('M-30 -290 Q4 -306 38 -288',null,8)}
 if(e=='gulp'){dot(-32,-334,10,14);dot(42,-334,10,14);talk?mouth(4,-284,m*.8,.85):P(`M-24 -286 q10 ${-10+4*sin(TT*16)} 20 0 t20 0 t16 -2`,null,7);P('M-60 -376 l36 -10 M74 -376 l-36 -10',null,7);const sw=(TT*.7)%1;X.globalAlpha=1-sw*sw;X.translate(0,34*sw);P('M86 -376 q20 34 0 42 q-20 -8 0 -42z','#8fd8ff',5);X.translate(0,-34*sw);X.globalAlpha=1}
 // hat, with a bobble that swings on its own
 X.save();if(o.back){X.scale(-1,1);X.rotate(-.12)}P('M-100 -352 Q-108 -444 -10 -448 Q92 -450 100 -352 Q0 -388 -100 -352 Z','#6c4fa3');X.save();X.translate(60,-430);X.rotate(cl(vx*.022-vy*.02,-.7,.7)+.05*sin(TT*2.4+ph)+.06*mm*sin(TT*8));X.translate(-60,430);P('M34 -444 Q120 -520 158 -420 Q166 -384 144 -372 Q132 -412 88 -416','#6c4fa3');el(146,-364,20,20,'#fbeccb',7);X.restore();P('M-102 -348 Q0 -386 102 -348 L98 -374 Q0 -414 -98 -374 Z','#4d3680',7);if(window.LAMP!==undefined&&TT>=window.LAMP&&!o.nolamp&&!(window.OFFL&&window.OFFL(TT)))lamphat({wow:1,gulp:.85,power:.4,flat:.2,grin:.06}[e]??.2);X.restore();
 X.restore();limb([60,-212],[ar[0],ar[1]],[ar[2],ar[3]+(o.raw?0:-hb)],28,cd);hand(ar[2],ar[3]+8+(o.raw?0:-hb),1);X.restore()};
hero2=function(x,y,s,o){const i=CALLS.h++,p0={a:o.a??-.4,l:o.lean||0};if(RECN)RECN.h.push(p0);const hs=RECN?[]:past('h',i),a=ease(p0,hs,p=>p.a),le=ease(p0,hs,p=>p.l),run=!!o.run,r=o.run??0,bob=run&&!o.jump?abs(sin(r))*20:0;
 at(x,y,s,()=>{X.fillStyle='rgba(12,8,24,.32)';X.beginPath();X.ellipse(0,(o.air||0)/s+34,96-bob*.7,20,0,0,7);X.fill();X.translate(0,-bob);X.rotate(le+(run?.035*sin(r*2):0));
 const ll=o.jump?[-70,-60,-96,-14]:run?[-30+44*sin(r),-46,-34+66*sin(r),34-44*Math.max(0,cos(r))+bob]:[-34,-40,-38,34],lr=o.jump?[60,-70,54,-20]:run?[30-44*sin(r),-46,34-66*sin(r),34-44*Math.max(0,-cos(r))+bob]:[34,-40,38,34];const idle=run?0:3*sin(TT*2.6),hx=62+cos(a-.5)*78,hy=-196+sin(a-.5)*92+idle;
 X.save();X.translate(hx,hy+8);X.rotate(a+PI/2-.2+(run?.10*sin(r*2):.02*sin(TT*2.1)));if(!o.nog)weapon(o.gold);X.restore();tib({e:o.e||'power',raw:1,mute:o.mute,back:o.back,al:run?[-112,-176,-104-46*sin(r),-122-24*Math.abs(sin(r))]:[-120,-170,-124,-104+4*sin(TT*2.2)],ar:[62+cos(a-.5)*30+22,-206+sin(a-.5)*28,hx,hy],ll,lr})},0)};
nib=function(){const i=CALLS.n++;if(RECN){RECN.n.push(0);return}const f=sin(TT*11+i),m=envAt('N',TT),b=blink(TT,i+5);X.save();X.translate(0,-5*f);X.rotate(.03*sin(TT*2.2)+.05*m*sin(TT*17));
 X.save();X.translate(-6,-44);X.rotate(.20*f);X.translate(6,44);P('M-10 -40 L-96 -118 L-40 -20 Z','#e9d3a4',7);X.restore();P('M-70 -10 L10 -70 L60 -30 L30 20 Z','#fbeccb',7);X.save();X.translate(28,-48);X.rotate(-.24*f);X.translate(-28,48);P('M10 -70 L-20 -150 L60 -30 Z','#fff6df',7);X.restore();
 if(m>.08){P(`M56 -20 L${96} ${-14+26*m} L46 -4 Z`,'#c9782a',6)}P(`M60 -34 L104 ${-26-12*m} L56 ${-10-6*m} Z`,'#e8a93a',7);b<.35?P('M32 -32 l16 0',null,5):el(40,-32,6,8*b,K,0);P(`M24 ${-50-4*m} l24 8`,null,6);P('M-52 -14 l54 -40 M-40 -6 l58 -42',null,3);P('M-4 14 l-4 30 M14 12 l0 32',null,6);el(4,-4,13,13,'#c93f4b',5);X.restore()};
// everyone else breathes and sways too
const guy0=guy;guy=function(o={}){const ph=(o.coat||'').length+((o.hair||'x').charCodeAt(3)||0),y=1+.014*sin(TT*2.5+ph);X.save();X.translate(0,34);X.scale(1/Math.sqrt(y),y);X.rotate(.014*sin(TT*1.4+ph));X.translate(0,-34);guy0(o);X.restore()};
const banker0=banker;banker=function(o={}){const m=envAt('D',TT);X.save();X.rotate(.012*sin(TT*.9)+.02*m*sin(TT*5));X.scale(1,1+.01*sin(TT*1.7)+.012*m);banker0(o);X.restore()};
