import {Reel} from './reel.js'; import {Lens,held} from './lens.js';
const get=(n,x)=>async()=>new Uint8Array(await (await fetch(`data/${n}.${x}`)).arrayBuffer());
(async()=>{ const q=new URLSearchParams(location.search),names=(q.get('s')||'hero').split(','); const cv=document.querySelector('canvas'),L=new Lens(cv); L.size(innerWidth,innerHeight,+(q.get('d')||1)); const shots=[]; for(const n of names)shots.push({name:n,meta:await (await fetch(`data/${n}.json`)).json(),ivf:get(n,'ivf'),trk:get(n,'trk')});
  const R=new Reel(L.gl,shots,()=>{}); window.R=R;window.L=L;
  window.show=async(p,o={})=>{ const i=Math.floor(p),j=Math.min(i+1,R.n-1),t=p-i; R.want([i,j]); const t0=performance.now(); while(!(R.has(i)&&R.has(j))){await new Promise(r=>setTimeout(r,20)); if(performance.now()-t0>60000)throw 'no picture '+i} const P=R.F[i].m,Q=R.F[j].m; const a=t===0; let cam=Lens.mid(P,a?P:Q,t); if(o.held)cam=held(cam,...o.held); L.draw({P,Q:a?P:Q,ei:R.tex.get(i),ej:a?R.tex.get(i):R.tex.get(j),t,cam:o.held?cam:(a?P:cam),spd:o.spd||0,time:o.time||1,grain:o.grain??.022}); return performance.now()-t0 };
  window.ready=true })();
