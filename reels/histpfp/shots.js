const HOT=/zzz/;
//KIT
const base=(sky,ray)=>{R(-200,-200,1500,2300,sky);for(let i=0;i<18;i++){const a=i*TAU/18+.09;F(`M540 960 L${540+cos(a)*1500} ${960+sin(a)*1500} L${540+cos(a+PI/18)*1500} ${960+sin(a+PI/18)*1500}Z`,ray)}};
const ring=()=>{OL(540,960,508,508,EDGE,30);OL(540,960,486,486,RE,26);OL(540,960,470,470,IN,6);OL(540,960,501,501,IN,5);for(let i=0;i<24;i++){const a=i*TAU/24;O(540+cos(a)*486,960+sin(a)*486,7,7,OC)}};
const S=[[0,()=>{base('#2f5285','#3d64a0');at(540,2305,3.15,()=>pup({c:RE,s:OC,hat:'jester',belt:BL,leg:BL,ruff:1,e:'wow'},{a1:.5,b1:-.5}));ring()},{z1:1,z0:1}],
[10,()=>{base('#dba032','#e6b455');at(540,2305,3.15,()=>pup({c:BL,s:RE,hat:'jester',belt:OC,leg:BL,ruff:1,e:'smug',look:.6},{a1:.5,b1:-.5}));ring()},{z1:1,z0:1,cut:1}],
[20,()=>{base('#8f2a1a','#a83a28');at(540,2370,3.3,()=>pup({f:1,c:BL,s:BL,hat:'crown',belt:OC,leg:RE,fur:1,e:'wow',beard:'#8a4a22'},{a1:.5,b1:-.5}));ring()},{z1:1,z0:1,cut:1}]];
window.CAPTION=0;
