// the files travel inside the page; in development they come from the folder
import {gl,tex,texA,up,mips} from './gl.js';
export const META=window.__META; const PK=window.__PK; const W=/[?&]webp/.test(location.search),url=n=>(W?'pkw/':'pk/')+(W?n.replace('.avif','.webp'):n); // the second set is only for checking engines without avif
export const bytes=async n=>{ if(PK){ const e=document.getElementById('pk-'+PK[n]); if(!e) throw new Error('no '+n); const s=e.textContent; return Uint8Array.fromBase64?Uint8Array.fromBase64(s):Uint8Array.from(atob(s),c=>c.charCodeAt(0)) } const r=await fetch(url(n)); if(!r.ok) throw new Error('no '+n); return new Uint8Array(await r.arrayBuffer()) };
const O={colorSpaceConversion:'none',premultiplyAlpha:'none',imageOrientation:'flipY'};
// a phone keeps the big pictures at the size its screen can show
const SLIM=innerWidth/innerHeight<.82&&innerWidth*Math.min(2,devicePixelRatio||1)<=900?{hall_v:1080,mach_v:1080,torch_v_f:1080,mirror_v:1080,count_v_w:1080,pano:2048}:{};
export const pic=async(n,o={})=>{ const b=new Blob([await bytes(n)],{type:n.endsWith('.avif')?(W?'image/webp':'image/avif'):n.endsWith('.webp')?'image/webp':'image/png'}),w=SLIM[n.replace('.avif','')]; if(w) try{ return await createImageBitmap(b,{...O,...o,resizeWidth:w,resizeQuality:'high'}) }catch(e){} return createImageBitmap(b,{...O,...o}) };
let q=Promise.resolve(); const nap=()=>new Promise(r=>setTimeout(r,0));
// one upload at a time, so the scroll never waits for a big picture
const put=f=>{ const p=q.then(async()=>{ await nap(); return f() }); q=p.catch(()=>{}); return p };
export const pic2D=async(n,o={})=>{ const b=await pic(n); return put(()=>{ const t=tex(b.width,b.height,o); up(t,b); b.close(); return t }) };
export const picA=async(names,o={})=>{ const bs=await Promise.all(names.map(n=>pic(n))); return put(async()=>{ const t=texA(bs[0].width,bs[0].height,bs.length,o); for(let i=0;i<bs.length;i++){ up(t,bs[i],i); bs[i].close(); if(i%4===3) await nap() } if(o.mip) mips(t); return t }) };
export const station=async n=>{ const m=META[n]; const [hi,sh,z]=await Promise.all([pic2D(n+'.avif'),picA([...Array(m.n)].map((_,i)=>`${n}_${i}.avif`)),m.z?pic2D(n+'_z.avif'):null]); return {hi,sh,z,m} };
// the hall comes in two sheets: the lettering in front, the room behind it
export const sheets=async n=>{ const [A,p,a]=await Promise.all([station(n),station(n+'_p'),pic2D(n+'_a.avif',{mip:true})]); return Object.assign(A,{p,a}) };
