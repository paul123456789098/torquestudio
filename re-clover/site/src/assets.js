// packed assets: from the page itself in the final file, from /pk while developing
const src=n=>{const e=document.getElementById('a:'+n);return e?'data:application/octet-stream;base64,'+e.textContent:'pk/'+n};
const raw=async n=>{const r=await fetch(src(n));if(!r.ok)throw 0;const b=await r.arrayBuffer();const e=document.getElementById('a:'+n);if(e)e.remove();return b};
export async function bin(n){const b=await raw(n);const s=new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'));return new Uint8Array(await new Response(s).arrayBuffer())}
export async function img(n){const b=new Blob([await raw(n)],{type:n.endsWith('avif')?'image/avif':'image/webp'});try{return await createImageBitmap(b,{colorSpaceConversion:'none',premultiplyAlpha:'none'})}catch(e){return createImageBitmap(b)}}
// 16 bit plane, gradient predictor, bytes split ; k = plane index
export function plane16(b,W,H,lo,hi,k=0){const n=W*H,o=k*n*2,q=new Int32Array(n),f=new Float32Array(n),m=(hi-lo)/65535;for(let y=0,i=0;y<H;y++)for(let x=0;x<W;x++,i++){let z=b[o+i]|b[o+n+i]<<8;z=(z>>1)^-(z&1);const p=y?x?q[i-1]+q[i-W]-q[i-W-1]:q[i-W]:x?q[i-1]:0;q[i]=(p+z)&65535;f[i]=lo+q[i]*m}return f}
