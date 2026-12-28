import {sdfOf,packRG} from './sdf.js';
onmessage=e=>{const j=e.data;const r=sdfOf(j.geo,j.W,j.H,j.ds,j.x0,0);const p=j.pins?sdfOf(j.pins,j.W,j.H,j.ds,j.x0,0).S:null;const rg=packRG(r.S,p);let C=r.S;if(p){C=new Float32Array(j.W*j.H);for(let i=0;i<C.length;i++)C[i]=Math.min(p[i],r.S[i]);}
 const o={k:j.k,S:r.S,L:r.L,P:p,C:p?C:null,rg};postMessage(o,[r.S.buffer,r.L.buffer,rg.buffer,...(p?[p.buffer,C.buffer]:[])]);};
