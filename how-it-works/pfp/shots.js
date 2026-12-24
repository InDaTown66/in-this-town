import{squint,film,THREE,glow,tor,mesh}from'../kit3d.js';
// pfp: head and shoulders, waving, one frame per background colour
const J={len:9,lines:[]};
const S=['#6c4bd8'].map((bg,i)=>({at:i*3,bg,z:1,lift:0,floor:null,sun:[-4,7,9],cam:[[i*3,0,1.55,5.7,.03,1.40,0,30],[i*3+3,0,1.55,5.7,.03,1.40,0,30]],build:g=>{const q=squint(g,0,0,0,1);return t=>{q.pose(.6,{turn:-.16,look:[.2,.06],lid:.2,low:.1,brow:-.35,tilt:.16,R:[1.25,1.1],L:[1.25,1.1],lean:-.05,pup:1.12})}}}));
film(J,S,{fx:[],mu:[]},/x^/);
