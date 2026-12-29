import {META} from './meta.gen.js';export {META};
export async function read(n){if(__DEV__){const r=await fetch('media/'+n);if(!r.ok)throw 0;return new Uint8Array(await r.arrayBuffer())}
  const el=document.getElementById('a:'+n);if(!el)throw 0;const s=el.textContent;await new Promise(r=>setTimeout(r,0));if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);
  const b=atob(s),a=new Uint8Array(b.length);for(let i=0;i<a.length;i++)a[i]=b.charCodeAt(i);return a}
export function NOISE(){const a=new Uint8Array(512*512*4);let s=1234567;const r=()=>(s=(s*1664525+1013904223)>>>0)/4294967296;for(let i=0;i<a.length;i++)a[i]=(r()+r()+r())/3*255;return a}
