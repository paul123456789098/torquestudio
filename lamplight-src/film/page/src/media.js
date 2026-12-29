// bytes out of the page, film frames out of bytes, pictures out of frames
import {gl,tex,fbo,bind,use,U,full,target} from './gl.js';
import {T} from './look.js';
const un64=s=>{ if(Uint8Array.fromBase64) return Uint8Array.fromBase64(s); const b=atob(s),n=b.length,o=new Uint8Array(n); for(let i=0;i<n;i++) o[i]=b.charCodeAt(i); return o };
const got=new Map(); export const bytes=n=>{ let p=got.get(n); if(!p){ p=(async()=>{ const e=document.getElementById('f:'+n); if(e){ const s=e.textContent; e.remove(); return un64(s) } const r=await fetch('raw/'+n); if(!r.ok) throw new Error(n+' '+r.status); return new Uint8Array(await r.arrayBuffer()) })(); got.set(n,p); p.catch(()=>got.delete(n)) } return p }
export const json=async n=>JSON.parse(new TextDecoder().decode(await bytes(n)));
const LV=(w,h)=>{ const a=w*h; return a<=1100000?'05':a<=2400000?'08':'12' };
export const can=()=>typeof VideoDecoder!=='undefined'&&typeof DecompressionStream!=='undefined';
// one decoder at work at a time per stream; frames come out in order
export function decode(chunks,w,h,each){ return new Promise((ok,no)=>{ let k=0,busy=Promise.resolve(),dead=false; const d=new VideoDecoder({output:f=>{ const i=k++; busy=busy.then(async()=>{ try{ if(!dead) await each(f,i) } finally { f.close() } }) },error:e=>{ dead=true; no(e) }}); d.configure({codec:`av01.0.${LV(w,h)}M.10`,codedWidth:w,codedHeight:h,hardwareAcceleration:'prefer-software',optimizeForLatency:true}); chunks.forEach((data,i)=>d.decode(new EncodedVideoChunk({type:i?'delta':'key',timestamp:i*1000,data}))); d.flush().then(()=>busy).then(()=>{ d.close(); ok(k) },no) }) }
const pool={}; let spare=[];
function raw(w,h,slot){ const k=w+'x'+h+'.'+slot; return pool[k]??=tex(w,h,{fmt:'r16ui',mag:gl.NEAREST,min:gl.NEAREST,mips:0}) }
const grab=n=>{ const i=spare.findIndex(b=>b.byteLength>=n); return i>=0?spare.splice(i,1)[0]:new ArrayBuffer(n) };
// planes of a frame into a texture of our own, all ten bits of them
export async function lay(look,f,w,h,mono,out){ const n=f.allocationSize(),b=grab(n); const L=await f.copyTo(new Uint8Array(b,0,n)); const put=(slot,i,a,c)=>{ const t=raw(a,c,slot); gl.activeTexture(gl.TEXTURE0+slot); gl.bindTexture(gl.TEXTURE_2D,t); gl.pixelStorei(gl.UNPACK_ALIGNMENT,2); gl.pixelStorei(gl.UNPACK_ROW_LENGTH,L[i].stride/2); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,a,c,gl.RED_INTEGER,gl.UNSIGNED_SHORT,new Uint16Array(b,L[i].offset,(L[i].stride/2)*(c-1)+a)); return t }; const y=put(0,0,w,h),u=put(1,1,w>>1,h>>1),v=put(2,2,w>>1,h>>1); gl.pixelStorei(gl.UNPACK_ROW_LENGTH,0); gl.pixelStorei(gl.UNPACK_ALIGNMENT,1); if(spare.length<4) spare.push(b); gl.disable(gl.BLEND); look.pass(look.p.yuv,out,{y:T(y),u:T(u),w:T(v),uM:mono?1:0}); return out }
export const levels=(w,h)=>Math.floor(Math.log2(Math.max(w,h)))+1;
export async function still(look,data,w,h,{mono=false,mips=true}={}){ const o=fbo(tex(w,h,{fmt:'rgb10',mips:mips?Math.min(6,levels(w,h)):1})); await decode([data],w,h,f=>lay(look,f,w,h,mono,o)); if(mips){ gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,o.t); gl.generateMipmap(gl.TEXTURE_2D) } return o }
// distance: 1/z in whole steps, every point told from its three neighbours
export async function far(data,w,h,bits,zn){ const s=new Blob([data]).stream().pipeThrough(new DecompressionStream('deflate-raw')); const a=new Uint8Array(await new Response(s).arrayBuffer()),n=w*h,q=new Uint16Array(n),o=new Float32Array(n),k=1/(zn*((1<<bits)-1)); for(let y=0,i=0;y<h;y++) for(let x=0;x<w;x++,i++){ const r=a[i]<<8|a[n+i],e=(r>>>1)^-(r&1),l=x?q[i-1]:0,u=y?q[i-w]:0,c=x&&y?q[i-w-1]:0; const v=(l+u-c+e)&65535; q[i]=v; o[i]=v*k } const lin=gl.getExtension('OES_texture_float_linear'); const t=tex(w,h,{fmt:'r32f',data:o,mag:lin?gl.LINEAR:gl.NEAREST,min:lin?gl.LINEAR:gl.NEAREST}); return t }
export const cut=(buf,sizes,at=0)=>sizes.map(n=>{ const c=buf.subarray(at,at+n); at+=n; return c });
