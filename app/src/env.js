import {toHalf} from './sdf.js';import {shIrr,powder} from './room.js';
export async function img(src){const r=await fetch(src);const b=await r.blob();return createImageBitmap(b,{colorSpaceConversion:'none',premultiplyAlpha:'none'});}
export async function pixels(src){const b=await img(src);const c=new OffscreenCanvas(b.width,b.height);const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(b,0,0);return {W:b.width,H:b.height,d:x.getImageData(0,0,b.width,b.height).data};}
export async function loadRoom(src){const p=await pixels(src);const L=new Float32Array(256);for(let i=0;i<256;i++)L[i]=2**(i/255*13-7);const lh=new Uint16Array(256);for(let i=0;i<256;i++)lh[i]=toHalf(L[i]);for(let i=0;i<p.d.length;i+=4){const r=L[p.d[i]],g=L[p.d[i+1]],b=L[p.d[i+2]];const m=Math.max(r,g,b),q=Math.min(r,g,b),sat=(m-q)/(m+1e-6);{const k=.28;const l=.3*r+.6*g+.1*b;const E=v=>Math.max(0,Math.min(255,Math.round((Math.log2(Math.max(l+(v-l)*k,1/128))+7)/13*255)));p.d[i]=E(r);p.d[i+1]=E(g);p.d[i+2]=E(b);}}
 const n=p.W*p.H*4;const h=new Uint16Array(n);const one=toHalf(1);for(let i=0;i<n;i+=4){h[i]=lh[p.d[i]];h[i+1]=lh[p.d[i+1]];h[i+2]=lh[p.d[i+2]];h[i+3]=one;}
 const w=256,hh=128,f=new Float32Array(w*hh*4);const sx=p.W/w;for(let y=0;y<hh;y++)for(let x=0;x<w;x++){let r=0,g=0,b=0,c=0;for(let j=0;j<sx;j+=2)for(let i=0;i<sx;i+=2){const o=((y*sx+j|0)*p.W+(x*sx+i|0))*4;r+=L[p.d[o]];g+=L[p.d[o+1]];b+=L[p.d[o+2]];c++;}const q=(y*w+x)*4;const back=x<w*.25||x>=w*.75;f[q]=back?0:r/c;f[q+1]=back?0:g/c;f[q+2]=back?0:b/c;}
 return {W:p.W,H:p.H,half:h,sh:shIrr({W:w,H:hh,data:f})};}
export {powder};
export async function loadTex(R,A,names){await Promise.all(names.map(async n=>{if(R.tx[n])return;const b=await img(A[n]||('assets/'+n+'.webp'));R.texImg(n,b,{r:/_n$/.test(n)});b.close&&b.close();}));}
