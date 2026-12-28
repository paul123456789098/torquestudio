// packed assets: from the page itself in the final file, from /pk while developing
// base64 is read without a request, so a strict preview or a page opened from disk cannot block it
const b64=t=>{if(Uint8Array.fromBase64)return Uint8Array.fromBase64(t);const s=atob(t),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u};
// kept, because a phone may throw the graphics away in the background and the scene is then built again
const kept=new Map();
const raw=async n=>{if(kept.has(n))return kept.get(n);let u;const e=document.getElementById('a:'+n);if(e){u=b64(e.textContent).buffer;e.remove()}else{const r=await fetch('pk/'+n);if(!r.ok)throw 0;u=await r.arrayBuffer()}kept.set(n,u);return u};
export async function bin(n){const b=await raw(n);const s=new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'));return new Uint8Array(await new Response(s).arrayBuffer())}
export async function img(n){const b=new Blob([await raw(n)],{type:n.endsWith('avif')?'image/avif':'image/webp'});try{return await createImageBitmap(b,{colorSpaceConversion:'none',premultiplyAlpha:'none'})}catch(e){}try{return await createImageBitmap(b)}catch(e){}const i=new Image(),u=URL.createObjectURL(b);i.src=u;try{await i.decode()}finally{URL.revokeObjectURL(u)}return i}
// 16 bit plane, gradient predictor, bytes split ; k = plane index
export function plane16(b,W,H,lo,hi,k=0){const n=W*H,o=k*n*2,q=new Int32Array(n),f=new Float32Array(n),m=(hi-lo)/65535;for(let y=0,i=0;y<H;y++)for(let x=0;x<W;x++,i++){let z=b[o+i]|b[o+n+i]<<8;z=(z>>1)^-(z&1);const p=y?x?q[i-1]+q[i-W]-q[i-W-1]:q[i-W]:x?q[i-1]:0;q[i]=(p+z)&65535;f[i]=lo+q[i]*m}return f}
