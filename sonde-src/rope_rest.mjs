import { Ropes,NC,NN } from './site/src/ropes.js'; import fs from 'fs';
const r=new Ropes(); let t=Date.now(); for(let i=0;i<900;i++){r.awake=1;r.t=0;r.step(1/60,0)} let mv=0; for(let i=0;i<r.p.length;i++)mv=Math.max(mv,Math.abs(r.p[i]-r.q[i])); console.log('settled',mv.toFixed(3),Date.now()-t,'ms');
let mx=[1e9,1e9,1e9],Mx=[-1e9,-1e9,-1e9]; for(let i=0;i<r.p.length;i++){const a=i%3;mx[a]=Math.min(mx[a],r.p[i]);Mx[a]=Math.max(Mx[a],r.p[i])} console.log(mx.map(x=>x.toFixed(0)),Mx.map(x=>x.toFixed(0)));
fs.writeFileSync('site/src/rest.json',JSON.stringify([...r.p].map(x=>Math.round(x*50))));
// unplug test
for(let c=0;c<NC;c++)if(![3,9,26,34].includes(c))r.unplug(c); t=Date.now(); let k=0; while(r.awake&&k<900){r.step(1/60,0);k++} console.log('fell in',k,'frames',((Date.now()-t)/k).toFixed(2),'ms/frame','max z of free plugs',Math.max(...[...Array(NC).keys()].filter(c=>!r.on[c]).map(c=>r.p[c*NN*3+2])).toFixed(1));
fs.writeFileSync('fell.json',JSON.stringify([...r.p].map(x=>+x.toFixed(2)))); for(let c=0;c<NC;c++)r.replug(c); k=0; while((r.awake||[...r.back].some(b=>b>=0))&&k<900){r.step(1/60,0);k++} console.log('back in',k,'frames, plugged',r.on.reduce((a,b)=>a+b,0));
