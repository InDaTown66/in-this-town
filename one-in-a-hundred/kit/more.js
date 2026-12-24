//@zz
const zz=(x,y,t,r=120,n=3)=>{const f=Math.floor(t*14);for(let i=0;i<n;i++)if(rnd(f*3+i*7)>.35){const a=rnd(f+i*5)*TAU;at(x+cos(a)*r,y+sin(a)*r*.8,1,()=>{P('M0 0 l22 -18 l4 20 l28 -14',null,15);X.strokeStyle='#fff2a8';X.lineWidth=7;X.beginPath();X.moveTo(0,0);X.lineTo(22,-18);X.lineTo(26,2);X.lineTo(54,-12);X.stroke()})}};
//@pk
const pk=(s,x,y,c='#7be0b4')=>{rr(x-170,y-80,340,160,24,'#241c36',8);tx('POWER',x,y-34,38,'#a99bc7');tx(s,x,y+30,s.length>5?62:74,c)};
//@flash
const flash=(t,a,d=.3)=>{const u=(t-a)/d;if(u>0&&u<1){X.fillStyle=`rgba(255,255,255,${1-u})`;X.fillRect(-90,-90,1300,2200)}};
//@bub
const bub=(x,y,s,z,t,t0,flip=1)=>{if(t<t0)return;at(x,y,pop(t,t0),()=>{const w=Math.max(120,s.length*z*.31+46);P(`M${-w} -70 Q0 -112 ${w} -70 Q${w+34} 0 ${w} 56 L${40*flip} 66 L${70*flip} 128 L${-10*flip} 72 Q${-w*.6} 84 ${-w} 56 Q${-w-34} 0 ${-w} -70Z`,'#fff',9);tx(s,0,-4,z,K)})};
//@sign
const sign=(x,y,s,z,t,t0,r=.03,c='#fbeccb')=>{if(t<t0)return;at(x,y,pop(t,t0),()=>{const w=s.length*z*.33+44;rr(-w,-z*.85,w*2,z*1.7,16,c,9);tx(s,0,4,z,K)},r+.012*sin(t*2+x))};
//@heart
const heart=(x,y,s,c='#ff6f91')=>at(x,y,s,()=>P('M0 40 Q-80 -14 -50 -54 Q-18 -80 0 -38 Q18 -80 50 -54 Q80 -14 0 40Z',c,8));
//@stairs
const stairs=(x,y,n=7)=>{for(let i=0;i<n;i++)P(`M-60 ${y+i*92} L${x+i*34} ${y+i*92} L${x+i*34} ${y+92+i*92} L-60 ${y+92+i*92}Z`,i%2?'#4d4872':'#5c5784',8)};
//@backhero
const backhero=(x,y,s,t,g=1)=>at(x,y-abs(sin(t*8))*8,s,()=>backTib(t*8,g));
//@endcard
const endcard=(t,end,n)=>{flat('#1c1535','#33245a','#5a3f7c');rays(540,820,'#ffc94a',20,t*.2,.05);at(540,560,pop(t,end,3),()=>{tx('ONE IN A',0,-90,120,'#fff','center',34);tx('HUNDRED',0,60,176,'#ffc94a','center',44)});at(540,980,pop(t,end+.35),()=>{rr(-350,-62,700,124,28,'#241c36',9);tx(`EPISODE ${n} OF 60`,0,5,64,'#7be0b4')});if(t>end+.7)at(540,1130,pop(t,end+.7),()=>tx(`Floor ${n+1} is next`,0,0,58,'#fff','center',18));at(338,1412,.85,()=>weapon(1),-.55);at(230,1800,1.05,()=>tib({e:'grin',mute:1,ar:[140,-280,104,-376]}));if(n>2){at(560,1810,.75,()=>latch({op:.5,eye:1,e:'happy',mute:1}));at(860,n>7?1350:1500,n>7?1.2:1.4,nib,.05*sin(t*6));if(n>7)at(830,1800,.78,()=>mab({sit:0,mute:1,ar:[110,-250,120,-330]}))}else at(800,1560,1.6,nib,.05*sin(t*6))};
//@latchlive
const latch0=latch;latch=function(o={}){const m=o.mute?0:envAt('C',TT),y=1+.02*sin(TT*3.1)+.05*m;X.save();X.scale(1/Math.sqrt(y),y);const e=o.eye||m>.06;latch0({...o,eye:e?1:0,op:e?Math.max(o.op||0,.62+.4*m):o.op});X.restore()};
//@batty
const batty=(t,o={})=>{const{sleep=0,leaf=0,fly=1,e=0}=o,f=sleep?0:sin(t*18)*.55*fly;for(const q of[-1,1]){X.save();X.scale(q,1);if(sleep)P('M14 -26 Q58 -40 52 10 Q40 44 6 36Z','#5d3f9a',8);else{X.rotate(f*.6);P('M20 -10 Q70 -76 128 -44 Q104 -22 110 8 Q80 -10 68 18 Q46 -4 20 20Z','#6c4fa3',8)}X.restore()}el(0,0,46,42,'#8a6ac9',9);P('M-36 -26 L-44 -70 L-10 -38Z M36 -26 L44 -70 L10 -38Z','#8a6ac9',8);if(sleep&&!e)P('M-26 -4 q10 9 20 0 M6 -4 q10 9 20 0',null,6);else if(e==1){P('M-26 -4 q10 9 20 0',null,6);el(16,-6,13,15,'#fff',5);el(16,-4,5,7,K,0)}else for(const q of[-1,1]){el(q*16,-6,13,15,'#fff',5);el(q*16+(o.look||0)*4,-4,6,8,K,0)}P('M-8 16 q8 8 16 0',null,5);P('M-5 18 l4 8 l4 -8','#fff',3);if(leaf)P('M-44 40 Q-20 4 30 14 Q58 24 50 44 Q10 66 -44 40Z','#6fb562',7),P('M-36 38 Q6 26 44 38',null,4)};
//@bell_
const bell_=(x,y,s,r=0)=>at(x,y,s,()=>{P('M0 -60 L0 -110',null,16);P('M-90 90 Q-70 40 -66 -10 Q-60 -66 0 -70 Q60 -66 66 -10 Q70 40 90 90Z','#d9a24a',10);P('M-96 90 L96 90 L88 112 L-88 112Z','#b8803a',9);el(0,124,18,18,'#8a5a2a',7);P('M-44 -20 Q-46 30 -56 66',null,6)},r);
//@sandwich
const sandwich=(n=0)=>{if(!n){P('M-62 26 L0 -58 L62 26Z','#e8c48a',8);P('M-66 26 L66 26 L62 44 L-62 44Z','#8fd06a',6);P('M-60 44 L60 44 L56 58 L-56 58Z','#e06a5a',6);P('M-64 58 L64 58 L60 78 L-60 78Z','#e8c48a',7)}else{P('M-62 26 L0 -58 L20 -30 Q2 -22 10 -4 Q-4 8 14 26Z','#e8c48a',8);P('M-66 26 L14 26 Q6 36 16 44 L-62 44Z','#8fd06a',6);P('M-60 44 L16 44 Q8 52 18 58 L-56 58Z','#e06a5a',6);P('M-64 58 L18 58 Q10 68 22 78 L-60 78Z','#e8c48a',7)}};
//@redsword
const redsword=()=>{limb([0,26],[0,0],[0,-24],15,'#2a2038');rr(-34,-40,68,18,6,'#ffc94a',7);P('M-17 -40 L-17 -250 L0 -290 L17 -250 L17 -40Z','#e0404f',8);P('M-4 -52 L-4 -240',null,0);X.strokeStyle='#ff9aa0';X.lineWidth=7;X.beginPath();X.moveTo(-5,-54);X.lineTo(-5,-236);X.stroke()};
//@rook
// Rook. ALWAYS drawn with this. Black hair with one red streak, sleepy eyes, black coat with red trim, red cape, red gloves, two red swords crossed on his back.
const rook=(o={})=>{const{e='calm',sit=0,al,ar,food=0,swords=1}=o,m=o.mute?0:envAt('R',TT),y=1+.010*sin(TT*1.9),AL=al||[-108,-150,-104,-84],AR=ar||[108,-150,104,-84],ll=sit?[-70,-30,-96,30]:[-34,-34,-38,34],lr=sit?[70,-30,96,30]:[34,-34,38,34],sk='#d9a982',bk='#2a2438',rd='#c93f4b';X.save();X.translate(0,34);X.scale(1/Math.sqrt(y),y);X.translate(0,-34);
 if(swords)for(const q of[-1,1])at(q*30,-170,.95,redsword,q*.62);
 P(`M-60 -240 Q-130 -100 ${-118+8*sin(TT*1.7)} 22 L${118+8*sin(TT*1.7+.6)} 22 Q130 -100 60 -240Z`,'#8f2a38',9);
 limb([-28,-74],[ll[0],ll[1]],[ll[2],ll[3]],26,'#1c1828');limb([28,-74],[lr[0],lr[1]],[lr[2],lr[3]],26,'#1c1828');for(const l of[ll,lr])P(`M${l[2]-20} ${l[3]+20} q-2 -34 22 -32 q42 2 46 32 z`,rd,8);
 limb([-60,-212],[AL[0],AL[1]],[AL[2],AL[3]],28,bk);el(AL[2],AL[3]+8,22,22,rd,8);
 P('M-66 -236 Q0 -262 66 -236 L86 -62 Q0 -38 -86 -62 Z',bk);P('M-86 -62 Q0 -38 86 -62 L83 -84 Q0 -60 -83 -84 Z',rd,6);P('M0 -246 L0 -60',null,5);P('M-66 -150 Q0 -132 68 -150 L70 -126 Q0 -108 -70 -126Z',rd,6);rr(-18,-152,36,34,6,'#ffc94a',6);
 P('M-60 -240 Q0 -204 60 -240 L54 -266 L-54 -266Z',rd,7);
 X.save();X.translate(0,-250);X.rotate(.02*sin(TT*1.3)+(o.tilt||0));X.translate(0,250-4*m);
 P('M-104 -330 Q-120 -470 -10 -470 Q120 -474 108 -320 Q90 -290 70 -300 L-80 -300 Q-100 -296 -104 -330Z','#1c1626',8);el(0,-334,94,88,sk);
 const b=blink(TT,9);if(e=='up'){for(const x of[-36,38]){el(x,-334,17,17*b,'#fff',6);if(b>.4)el(x,-332,8,9,K,0)}P('M-58 -376 l40 -6 M20 -384 l40 6',null,8)}else if(e=='smile'){P('M-54 -334 q20 -20 40 0 M20 -334 q20 -20 40 0',null,9)}else{for(const x of[-36,38])b<.35?P(`M${x-18} -328 l36 0`,null,8):(P(`M${x-19} -338 L${x+19} -338 Q${x+16} -316 ${x} -316 Q${x-16} -316 ${x-19} -338Z`,'#fff',6),el(x,-329,8,9,K,0),P(`M${x-22} -339 l44 0`,null,10));P('M-60 -362 l40 4 M22 -358 l40 -4',null,7)}
 if(food&&m<.1){const c=abs(sin(TT*7));P(`M-16 -286 q18 ${8+10*c} 36 0`,null,8);el(46,-292,18,13+5*c,'#e8b48c',0)}else if(m>.1)mouth(4,-284,m*.8,.95);else P(e=='smile'?'M-22 -292 q26 20 50 0':'M-18 -286 L20 -288',null,8);
 P('M-106 -330 Q-112 -396 -60 -404 Q-40 -370 -70 -356 Q-20 -360 -8 -412 Q20 -366 70 -372 Q104 -366 106 -322 Q128 -420 74 -462 Q0 -506 -72 -458 Q-126 -416 -106 -330Z','#1c1626',8);P('M-8 -412 Q4 -450 40 -474 Q58 -440 36 -374 Q8 -384 -8 -412Z',rd,6);
 X.restore();limb([60,-212],[AR[0],AR[1]],[AR[2],AR[3]],28,bk);if(food)at(AR[2]+4,AR[3]-26,.95,()=>sandwich(food-1));el(AR[2],AR[3]+8,22,22,rd,8);X.restore()};
//@mab
// Mab. ALWAYS drawn with this. Tiny girl, big eyes, white hair with three flowers, yellow dress. Draw her at about .62 of Levi's size.
// o.e: 'calm' | 'smile' (too calm) | 'shut' | 'angry' (hair floats up, eyes burn). o.al/o.ar arms [bend x,y, hand x,y]. o.fist = size of right fist.
const mab=(o={})=>{const{e='calm',sit=1,al=[-84,-150,-50,-104],ar=[84,-150,50,-104],fist=0}=o,ag=e=='angry',m=o.mute?0:envAt('M',TT),y=1+.014*sin(TT*(ag?9:2.2)),f=ag?7*sin(TT*21):0;X.save();X.translate(0,34);X.scale(1/Math.sqrt(y),y);X.translate(0,-34);
 if(ag){for(let i=0;i<9;i++){const v=(TT*1.1+i/9)%1;X.globalAlpha=(1-v)*.8;at(-150+i*38,-60-v*520,1-.5*v,()=>P('M0 40 Q-44 10 -14 -50 Q0 -20 14 -44 Q46 10 0 40Z',i%2?'#ff6f61':'#ffb45a',6));X.globalAlpha=1}}
 if(ag)P(`M-104 -330 Q-190 ${-300+f} -230 ${-430-f} Q-170 -400 -150 -420 Q-200 ${-500+f} -170 -590 Q-130 -520 -100 -520 Q-90 ${-600-f} -30 -650 Q-30 -580 10 -560 Q50 ${-640+f} 110 -640 Q90 -570 120 -530 Q170 ${-560-f} 200 -540 Q160 -480 160 -430 Q210 -400 236 ${-410+f} Q190 -290 104 -330 L104 -90 L-104 -90Z`,'#f3eefc',9);else P('M-108 -330 Q-140 -150 -104 -70 L104 -70 Q140 -150 108 -330Z','#f3eefc',9);
 if(sit){P('M-70 -30 L-96 24 L-44 30 L-20 -20Z M70 -30 L96 24 L44 30 L20 -20Z','#f0c9ae',7);el(-76,28,26,16,'#fff',6);el(76,28,26,16,'#fff',6)}else for(const q of[-1,1]){const w=ag?16:0;limb([q*26,-70],[q*(28+w),-30],[q*(30+w),24],22,'#f0c9ae');el(q*(34+w),30,26,14,'#fff',6)}
 P('M-50 -226 Q0 -246 50 -226 L100 -36 Q0 0 -100 -36Z','#ffd65a',9);P('M-94 -52 Q0 -18 94 -52',null,5);limb([-46,-204],[al[0],al[1]],[al[2],al[3]],22,'#ffd65a');el(al[2]+4,al[3]+6,ag?22:15,ag?22:15,'#f0c9ae',6);if(!fist){limb([46,-204],[ar[0],ar[1]],[ar[2],ar[3]],22,'#ffd65a');el(ar[2]-4,ar[3]+6,ag?22:15,ag?22:15,'#f0c9ae',6)}
 X.save();X.translate(0,-250);X.rotate(.03*sin(TT*1.2)+(o.tilt||0));X.translate(ag?2*sin(TT*60):0,250-5*m);el(0,-326,100,94,ag?'#f7b9a6':'#f7dcc6');X.globalAlpha=ag?.75:.4;el(-62,-284,ag?24:18,ag?15:11,ag?'#ff6f61':'#ff9a9a',0);el(64,-284,ag?24:18,ag?15:11,ag?'#ff6f61':'#ff9a9a',0);X.globalAlpha=1;const b=blink(TT,4);
 if(ag){for(const q of[-1,1]){el(1+q*41,-322,28,26,'#ffcf4a',7);el(1+q*37,-320,11,13,'#c9222a',5);P(`M${1+q*82} -376 L${1+q*12} -338`,null,17)}if(m>.08)mouth(2,-268,Math.max(.45,m),1.15);else{P('M-30 -278 Q2 -292 34 -278 L30 -252 Q2 -262 -26 -252Z','#fff',7);P('M-10 -284 l0 24 M12 -284 l0 24',null,5)}}
 else{if(e=='shut'||e=='smile')for(const x of[-40,42])P(e=='shut'?`M${x-22} -322 q22 14 44 0`:`M${x-22} -316 q22 -24 44 0`,null,9);else for(const x of[-40,42])b<.35?P(`M${x-22} -322 q22 9 44 0`,null,8):(el(x,-324,25,32*b,K,0),el(x+8+(o.look||0)*6,-336,9,10*b,'#fff',0),el(x-8+(o.look||0)*6,-312,5,5*b,'#fff',0));
  m>.1?mouth(2,-272,m*.7,.7):P(e=='smile'?'M-26 -278 q28 26 56 0':e=='sad'?'M-14 -264 q16 -14 32 0':'M-12 -274 q14 12 28 0',null,7);if(e=='smile'&&o.vein)at(74,-388,1,()=>P('M-20 -6 q14 0 14 -16 M6 -22 q0 16 16 16 M22 8 q-16 0 -16 16 M-6 24 q0 -16 -14 -16',null,8))}
 P('M-108 -318 Q-124 -436 0 -440 Q124 -436 108 -318 Q92 -382 30 -386 Q-60 -390 -108 -318Z','#f3eefc',9);for(const[x,yy,c,r]of[[-72,-404,'#ff8fb0',1],[2,-442,'#8fd8ff',1.15],[74,-402,'#ffb45a',1]])at(x,yy-(ag?6+4*sin(TT*30+x):0),r,()=>{for(let i=0;i<5;i++)el(cos(i*1.257)*17,sin(i*1.257)*17,13,13,c,5);el(0,0,10,10,'#fff2b0',4)});X.restore();
 if(fist){limb([46,-204],[ar[0],ar[1]],[ar[2],ar[3]],26,'#ffd65a');at(ar[2],ar[3],fist,()=>{rr(-34,-34,72,68,24,'#f0c9ae',8);P('M4 -30 L4 6 M22 -28 L22 4 M-14 -30 L-14 6',null,5);P('M-30 10 Q0 24 30 8',null,6)})}X.restore()};
//@mum_
// Levi's mum, asleep in her chair-bed. Same as episode 1.
const mum_=(t)=>{rr(-240,-130,60,310,14,'#7a4a36',9);rr(390,-60,60,240,14,'#7a4a36',9);rr(-210,40,640,140,20,'#fbeccb',9);el(-100,10,110,56,'#fff',8);at(-88,-32,.98,()=>{P('M-96 10 Q-116 -92 0 -96 Q112 -92 96 20 Z','#8a4b32',9);el(8,18,80,72,'#f4d7b5',8);P('M-34 18 q16 14 32 0 M22 18 q16 14 32 0',null,8);P('M-6 52 q14 8 28 0',null,7);el(-60,-86,42,38,'#8a4b32',8)});const b=6*sin(t*1.6);P(`M-20 180 L-20 ${30-b} Q200 ${-40-b*2} 420 ${40-b} L420 180Z`,'#6c4fa3',9);for(let i=0;i<3;i++)rr(50+i*110,70,56,56,8,'#8a6cc4',6)};
//@mead
// floor 8, the meadow. o.flat = grass lying down 0-1, o.eve = evening
const mead=(t,o={})=>{const fl=o.flat||0;o.eve?flat('#33284f','#a45f86','#ffb277'):flat('#ffd9e6','#ffe9d0','#fff6e0');el(820,420,130,130,o.eve?'#ffe0a3':'#fff',0);for(let i=0;i<3;i++)el(((t*16+i*460)%1700)-300,480+i*150,190,60,'rgba(255,255,255,.8)',0);P('M-60 1180 Q260 1040 560 1160 Q840 1260 1140 1110 L1140 1990 L-60 1990Z',o.eve?'#6f9a72':'#a9d98a',10);P('M-60 1380 Q300 1290 620 1370 Q900 1430 1140 1340 L1140 1990 L-60 1990Z',o.eve?'#5a8566':'#8fca78',10);for(let i=0;i<26;i++){const x=rnd(i)*1100,y=1400+rnd(i+40)*520,q=6*sin(t*2+i)*(1-fl)+34*fl,h=1-.72*fl;P(`M${x} ${y} q${-6+q} ${-26*h} ${-12+q} ${-40*h} M${x} ${y} q${4+q} ${-30*h} ${2+q} ${-48*h} M${x} ${y} q${10+q} ${-20*h} ${16+q} ${-36*h}`,null,6);if(i%3==0)at(x+40+30*fl,y-30+20*fl,.8,()=>{for(let k=0;k<5;k++)el(cos(k*1.257)*15,sin(k*1.257)*15,11,11,['#ff8fb0','#8fd8ff','#ffb45a'][i%9/3|0],5);el(0,0,8,8,'#fff2b0',4)},fl)}if(o.d){X.fillStyle=`rgba(20,14,40,${o.d})`;X.fillRect(-90,-90,1300,2200)}};
//@bolty
// lightning on its way home, first seen in episode 2
const bolty=(t,e=1)=>{for(const x of[-22,26])limb([x,-20],[x,0],[x+14*sin(t*9+x),30],12,'#e8a93a');P('M30 -260 L-66 -110 L-8 -110 L-36 -8 L74 -160 L10 -160 L58 -260Z','#ffe07a',10);el(-10,-146,9,11,K,0);el(26,-150,9,11,K,0);P('M-6 -122 q14 12 28 0',null,6);at(94,-8,1,()=>{rr(-38,-54,76,58,8,'#9a5f38',8);P('M-14 -54 q14 -22 28 0',null,7)});limb([44,-120],[84,-110],[94,-66],11,'#e8a93a')};
//@house
const house=(x,y,s)=>at(x,y,s,()=>{rr(-130,-190,260,190,6,'#f4d7b5',9);P('M-160 -184 L0 -320 L160 -184Z','#d0604a',9);rr(-34,-110,68,110,6,'#7a4a36',8);rr(60,-140,46,46,4,'#ffe07a',7);rr(-106,-140,46,46,4,'#ffe07a',7)});
//@coinface
// a coin with Mr Tender's face, like banker(). o.sm smile 0-1, o.eye open eyes 0-1. Talks with his voice.
const coinface=(o={})=>{const{sm=1,eye=0}=o,m=o.mute?0:envAt('D',TT);el(0,0,140,140,'#e8a93a',11);el(0,0,112,112,'#ffc94a',7);for(let i=0;i<36;i++){const a=i/36*2*PI;X.beginPath();X.moveTo(cos(a)*120,sin(a)*120);X.lineTo(cos(a)*133,sin(a)*133);X.lineWidth=5;X.strokeStyle='#9b651c';X.stroke()}
 if(eye>.05)for(const q of[-1,1]){el(q*40,-32,22,24*eye,'#fff',7);if(eye>.4)el(q*40+(o.look||0)*8,-30,9,11,K,0)}else P('M-62 -34 q22 -22 44 0 M18 -34 q22 -22 44 0',null,11);
 if(sm>.03){const h=(38+34*m)*sm;P(`M${-74*sm} 16 Q0 ${16+h*2.5} ${74*sm} 16 Q0 ${16+h*1.15} ${-74*sm} 16 Z`,'#fff',8);for(let i=-3;i<4;i++){const f=1-Math.pow(i*17/74,2);P(`M${i*17*sm} ${16+h*.575*f} L${i*17*sm} ${16+h*1.25*f}`,null,4)}}else P('M-34 30 L34 30',null,9)};
//@penny
// Penny, the shopkeeper on floor 9. Tall, thin, grey bun with a pen through it, half-moon glasses. Drawn from the waist up, y=0 is the counter top.
const penny=(o={})=>{const{e='smile',lx=0,al=[-150,-150,-120,-20],ar=[150,-150,120,-20]}=o,m=o.mute?0:envAt('E',TT),y=1+.010*sin(TT*1.8),sk='#ecd3c0';X.save();X.scale(1/Math.sqrt(y),y);
 limb([-74,-290],[al[0],al[1]],[al[2],al[3]],34,'#2f5a4c');el(al[2],al[3]+4,22,20,sk,7);
 P('M-86 -300 Q0 -340 86 -300 L112 0 L-112 0Z','#3b6f5d',10);P('M0 -310 L0 0',null,6);for(let i=0;i<4;i++)el(0,-240+i*62,10,10,'#ffc94a',5);P('M-44 -318 L44 -318 L36 -380 L-36 -380Z','#fbeccb',8);for(let i=0;i<7;i++)el(-54+i*18,-300+18*sin(i/6*PI),11,11,'#fff',5);
 X.save();X.translate(0,-370);X.rotate(.02*sin(TT*1.2)+(o.tilt||0));X.translate(0,370-4*m);
 el(0,-640,62,66,'#b9b4c4',9);limb([-80,-690],[0,-640],[84,-600],9,'#ffc94a');P('M-92 -480 Q-108 -610 0 -616 Q108 -610 92 -480Z','#b9b4c4',9);P('M-82 -540 Q0 -580 82 -540 L70 -420 Q40 -356 0 -354 Q-40 -356 -70 -420Z',sk,9);P('M-88 -500 Q-92 -590 0 -594 Q92 -590 88 -500 Q50 -556 0 -556 Q-50 -556 -88 -500Z','#cfcad8',8);
 const b=blink(TT,11);for(const q of[-1,1]){P(`M${q*36-26} -482 L${q*36+26} -482 Q${q*36+24} -448 ${q*36} -448 Q${q*36-24} -448 ${q*36-26} -482Z`,'#eaf6ff',6);if(o.gl)at(q*36,-452,.16,()=>weapon(1),.5);else b<.35?P(`M${q*36-14} -478 l28 0`,null,6):el(q*36+lx*10,-474,7,9,K,0);P(e=='worry'?`M${q*36-q*22} -522 l${q*40} 14`:`M${q*36-20} ${-514-4*m} q20 -14 40 0`,null,7)}P('M-10 -480 L10 -480',null,6);P('M-4 -452 q-10 20 6 22',null,5);el(-52,-424,13,8,'#e88a78',0);el(52,-424,13,8,'#e88a78',0);
 if(m>.1)mouth(0,-398,m*.7,.75);else P(e=='worry'?'M-20 -392 q20 -12 40 0':'M-28 -402 q28 20 56 0',null,7);X.restore();
 limb([74,-290],[ar[0],ar[1]],[ar[2],ar[3]],34,'#2f5a4c');el(ar[2],ar[3]+4,22,20,sk,7);X.restore()};
//@cleaner
// the cleaner on floor 11, power 11,000. Old, calm, grey moustache, flat cap, blue overalls, big broom.
const cleaner=(t,o={})=>{const s=o.sweep===0?0:sin(t*3.4);guy({coat:'#4f6f9f',cd:'#3b557d',pants:'#4f6f9f',hs:'bald',skin:'#d9a27a',e:o.e||'smug',al:[-90,-190,30+30*s,-170],ar:[130,-180,70+46*s,-110],...o});P('M-108 -374 Q-104 -452 0 -454 Q104 -452 106 -378 L150 -366 Q140 -350 100 -354 Q0 -384 -106 -358Z','#6a6f80',9);const m=envAt('F',TT);if(m>.08)mouth(2,-286,m,.9);P(`M-44 ${-300-5*m} Q-20 ${-322-5*m} 2 ${-306-5*m} Q24 ${-322-5*m} 50 ${-300-5*m} Q24 -284 2 -296 Q-20 -284 -44 ${-300-5*m}Z`,'#d9d5de',7);X.save();X.translate(50+38*s,-140);X.rotate(-.12-.16*s);limb([0,-120],[0,-20],[0,120],13,'#c79a5a');P('M-26 116 L26 116 L64 190 L-64 190Z','#e8c25a',8);for(let i=-2;i<3;i++)P(`M${i*14} 122 L${i*24} 186`,null,4);X.restore();el(70+46*s,-104,19,19,'#d9a27a',7)};

//@SP
// the empty suit of armour, floors 11 and 12, power 8,000. SP = its 22 bits, each drawn round its own middle. suit() puts them together.
// o.a1/a2 left arm (shoulder, elbow), o.b1/b2 right arm, o.l1/l2 r1/r2 legs, o.vis visor open 0-1, o.ch full of lightning 0-1, o.eye glow in the dark inside, o.nod, o.lean
const SPc=ch=>ch>.05?['#ffd75a','#c99a2e','#fff3b0']:['#8b94a6','#5d6578','#c3cad6'];
const SP=[
 (c,o={})=>{const v=o.vis||0;P('M-78 40 Q-96 -70 -60 -112 Q0 -150 60 -112 Q96 -70 78 40 Q0 66 -78 40Z',c[0],10);P('M-10 -132 Q-60 -210 -120 -170 Q-90 -150 -76 -120 Q-40 -150 -10 -120Z','#8f2a38',8);P('M-62 -34 Q0 -56 62 -34 L58 34 Q0 54 -58 34Z','#120d1c',7);if(o.eye)for(const q of[-1,1])el(q*24,-2,9,11*(o.bl??1),'#ff6f61',0);X.save();X.translate(0,-40);X.scale(1,1-1.75*v);P('M-74 -14 Q0 -44 74 -14 L66 78 Q0 104 -66 78Z',c[0],9);P('M-52 16 L-10 22 M52 16 L10 22',null,13);for(let i=-2;i<3;i++)P(`M${i*18} 52 l0 18`,null,6);X.restore();el(-76,-40,11,11,c[1],6);el(76,-40,11,11,c[1],6)},
 c=>{P('M-60 -20 Q0 -36 60 -20 L70 22 Q0 40 -70 22Z',c[1],9)},
 c=>{P('M-100 -70 Q0 -104 100 -70 L88 56 Q0 86 -88 56Z',c[0],11);P('M0 -90 L0 70',null,6);P('M-70 -50 Q-40 -66 -20 -66',null,0);X.strokeStyle=c[2];X.lineWidth=9;X.stroke(new Path2D('M-74 -44 Q-50 -62 -26 -64'))},
 c=>{for(let i=0;i<3;i++)P(`M${-76+i*4} ${-34+i*24} Q0 ${-18+i*24} ${76-i*4} ${-34+i*24} L${72-i*4} ${-8+i*24} Q0 ${8+i*24} ${-72+i*4} ${-8+i*24}Z`,c[i%2],8)},
 c=>{rr(-76,-16,152,32,8,'#7a4a36',8);rr(-20,-20,40,40,6,'#ffc94a',7)},
 c=>{for(let i=-1;i<2;i++)P(`M${i*48-28} -22 L${i*48+28} -22 L${i*52+22} 40 L${i*52-22} 40Z`,c[i?0:1],8)},
 ...[-1,1].map(q=>c=>{P('M-50 26 Q-56 -44 0 -48 Q56 -44 50 26 Q0 44 -50 26Z',c[0],10);P('M-40 -2 Q0 12 40 -2',null,5)}),
 ...[-1,1].map(q=>c=>rr(-24,-42,48,84,16,c[1],9)),...[-1,1].map(q=>c=>P('M-28 -44 L28 -44 L22 44 L-22 44Z',c[0],9)),
 ...[-1,1].map(q=>c=>{P('M-32 -34 L32 -34 L36 14 Q34 44 0 46 Q-34 44 -36 14Z',c[1],9);for(let i=-1;i<2;i++)P(`M${i*18} 10 l0 30`,null,5)}),
 ...[-1,1].map(q=>c=>P('M-34 -46 L34 -46 L28 46 L-28 46Z',c[0],9)),...[-1,1].map(q=>c=>{el(0,0,36,34,c[1],9);el(0,0,12,12,c[2],5)}),...[-1,1].map(q=>c=>P('M-30 -46 L30 -46 L24 46 L-24 46Z',c[0],9)),
 ...[-1,1].map(q=>c=>P('M-32 -30 L28 -30 Q34 -4 62 10 L62 32 L-36 32Z',c[1],9))];
const suit=(t,o={})=>{const c=SPc(o.ch||0),dk='#14101f',R=(x,y,r,f)=>{X.save();X.translate(x,y);X.rotate(r);f();X.restore()},pc=(i,x,y,r=0,q={})=>R(x,y,r,()=>SP[i](c,q)),br=3*sin(t*2);
 X.save();X.rotate(o.lean||0);
 for(const[q,a,b,i]of[[-1,o.l1||0,o.l2||0,0],[1,o.r1||0,o.r2||0,1]])R(q*44,-206,a,()=>{limb([0,0],[0,40],[0,84],40,dk);R(0,88,b,()=>{limb([0,0],[0,40],[0,80],36,dk);pc(18+i,0,44);X.save();if(q<0)X.scale(1,1);pc(20+i,4,92);X.restore()});pc(14+i,0,34);pc(16+i,0,88)});
 limb([0,-480],[0,-340],[0,-210],90,dk);pc(5,0,-196);pc(3,0,-290+br*.4);pc(4,0,-232);
 X.save();X.translate(0,br);pc(1,0,-466);R(0,-486,(o.nod||0),()=>pc(0,0,-52,0,o));pc(2,0,-388);
 for(const[q,a,b,i]of[[-1,o.a1??.15,o.a2??-.2,0],[1,o.b1??-.15,o.b2??.2,1]])R(q*112,-430,a,()=>{limb([0,0],[0,40],[0,86],34,dk);R(0,88,b,()=>{limb([0,0],[0,40],[0,90],30,dk);pc(10+i,0,44);pc(12+i,0,112);if(q>0&&o.item)R(0,124,o.ia||0,o.item)});pc(8+i,0,46);pc(6+i,0,0)});X.restore();
 if(o.ch>.05)for(let i=0;i<5;i++){const a=rnd(Math.floor(t*14)+i*3)*TAU;zz(cos(a)*150,-330+sin(a)*230,t,40,1)}X.restore()};
