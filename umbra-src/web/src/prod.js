import {start} from './main.js'; import {SCENES,IMAGES,ui} from './scenes.js';
const take=n=>{ const e=document.getElementById('a:'+n), s=e.textContent; e.remove(); if(Uint8Array.fromBase64) return Uint8Array.fromBase64(s); const b=atob(s),u=new Uint8Array(b.length); for(let i=0;i<b.length;i++) u[i]=b.charCodeAt(i); return u; };
const un=async n=>new Uint8Array(await new Response(new Blob([take(n)]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
const q=new URLSearchParams(location.hash.slice(1)), n=k=>q.has(k)?+q.get(k):undefined;
const app=await start({debug:{d:n('d'),k:n('k'),q:n('q')},blob:async f=>new Blob([take(f)],{type:f.endsWith('avif')?'image/avif':'image/webp'}),bytes:un,scenes:SCENES,images:IMAGES}); ui(app);
