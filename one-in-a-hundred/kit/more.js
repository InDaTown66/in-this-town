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
const endcard=(t,end,n)=>{flat('#1c1535','#33245a','#5a3f7c');rays(540,820,'#ffc94a',20,t*.2,.05);at(540,560,pop(t,end,3),()=>{tx('ONE IN A',0,-90,120,'#fff','center',34);tx('HUNDRED',0,60,176,'#ffc94a','center',44)});at(540,980,pop(t,end+.35),()=>{rr(-350,-62,700,124,28,'#241c36',9);tx(`EPISODE ${n} OF 60`,0,5,64,'#7be0b4')});if(t>end+.7)at(540,1130,pop(t,end+.7),()=>tx(`Floor ${n+1} is next`,0,0,58,'#fff','center',18));at(338,1412,.85,()=>weapon(1),-.55);at(230,1800,1.05,()=>tib({e:'grin',mute:1,ar:[140,-280,104,-376]}));if(n>2){at(560,1810,.75,()=>latch({op:.5,eye:1,e:'happy',mute:1}));at(860,1500,1.4,nib,.05*sin(t*6))}else at(800,1560,1.6,nib,.05*sin(t*6))};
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
const mab=(o={})=>{const{e='calm',sit=1}=o,m=o.mute?0:envAt('M',TT),y=1+.014*sin(TT*2.2);X.save();X.translate(0,34);X.scale(1/Math.sqrt(y),y);X.translate(0,-34);P('M-108 -330 Q-140 -150 -104 -70 L104 -70 Q140 -150 108 -330Z','#f3eefc',9);
 if(sit){P('M-70 -30 L-96 24 L-44 30 L-20 -20Z M70 -30 L96 24 L44 30 L20 -20Z','#f0c9ae',7);el(-76,28,26,16,'#fff',6);el(76,28,26,16,'#fff',6)}else for(const q of[-1,1]){limb([q*26,-70],[q*28,-30],[q*30,24],22,'#f0c9ae');el(q*34,30,26,14,'#fff',6)}
 P('M-50 -226 Q0 -246 50 -226 L100 -36 Q0 0 -100 -36Z','#ffd65a',9);P('M-94 -52 Q0 -18 94 -52',null,5);limb([-46,-204],[-84,-150],[-50,-104],22,'#ffd65a');limb([46,-204],[84,-150],[50,-104],22,'#ffd65a');el(-44,-98,15,15,'#f0c9ae',6);el(44,-98,15,15,'#f0c9ae',6);
 X.save();X.translate(0,-250);X.rotate(.03*sin(TT*1.2)+(o.tilt||0));X.translate(0,250-5*m);el(0,-326,100,94,'#f7dcc6');X.globalAlpha=.4;el(-62,-284,18,11,'#ff9a9a',0);el(64,-284,18,11,'#ff9a9a',0);X.globalAlpha=1;const b=blink(TT,4);for(const x of[-40,42])b<.35?P(`M${x-22} -322 q22 9 44 0`,null,8):(el(x,-324,25,32*b,K,0),el(x+8,-336,9,10*b,'#fff',0),el(x-8,-312,5,5*b,'#fff',0));
 m>.1?mouth(2,-272,m*.7,.7):P('M-12 -274 q14 12 28 0',null,7);
 P('M-108 -318 Q-124 -436 0 -440 Q124 -436 108 -318 Q92 -382 30 -386 Q-60 -390 -108 -318Z','#f3eefc',9);for(const[x,yy,c,r]of[[-72,-404,'#ff8fb0',1],[2,-442,'#8fd8ff',1.15],[74,-402,'#ffb45a',1]])at(x,yy,r,()=>{for(let i=0;i<5;i++)el(cos(i*1.257)*17,sin(i*1.257)*17,13,13,c,5);el(0,0,10,10,'#fff2b0',4)});X.restore();X.restore()};
