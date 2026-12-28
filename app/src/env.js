import {toHalf} from './sdf.js';import {shIrr,powder} from './room.js';
// pictures live inside the file: unpack them without a request, some previews forbid fetch
const bytes=s=>{if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);const b=atob(s),n=b.length,a=new Uint8Array(n);for(let i=0;i<n;i++)a[i]=b.charCodeAt(i);return a;};
async function blobOf(src){if(src.startsWith('data:')){const c=src.indexOf(',');return new Blob([bytes(src.slice(c+1))],{type:src.slice(5,src.indexOf(';'))});}return (await fetch(src)).blob();}
export async function img(src){const b=await blobOf(src);try{return await createImageBitmap(b,{colorSpaceConversion:'none',premultiplyAlpha:'none'});}catch(e){return createImageBitmap(b);}}
export async function pixels(src){const b=await img(src);const c=new OffscreenCanvas(b.width,b.height);const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(b,0,0);return {W:b.width,H:b.height,d:x.getImageData(0,0,b.width,b.height).data};}
export async function loadRoom(src){const p=await pixels(src);const L=new Float32Array(256);for(let i=0;i<256;i++)L[i]=2**(i/255*13-7);const lh=new Uint16Array(256);for(let i=0;i<256;i++)lh[i]=toHalf(L[i]);for(let i=0;i<p.d.length;i+=4){const r=L[p.d[i]],g=L[p.d[i+1]],b=L[p.d[i+2]];const m=Math.max(r,g,b),q=Math.min(r,g,b),sat=(m-q)/(m+1e-6);{const k=.10;const l=.3*r+.6*g+.1*b;const E=v=>Math.max(0,Math.min(255,Math.round((Math.log2(Math.max(l+(v-l)*k,1/128))+7)/13*255)));p.d[i]=E(r);p.d[i+1]=E(g);p.d[i+2]=E(b);}}
 const n=p.W*p.H*4;const h=new Uint16Array(n);const one=toHalf(1);for(let i=0;i<n;i+=4){h[i]=lh[p.d[i]];h[i+1]=lh[p.d[i+1]];h[i+2]=lh[p.d[i+2]];h[i+3]=one;}
 const w=256,hh=128,f=new Float32Array(w*hh*4);const sx=p.W/w;for(let y=0;y<hh;y++)for(let x=0;x<w;x++){let r=0,g=0,b=0,c=0;for(let j=0;j<sx;j+=2)for(let i=0;i<sx;i+=2){const o=((y*sx+j|0)*p.W+(x*sx+i|0))*4;r+=L[p.d[o]];g+=L[p.d[o+1]];b+=L[p.d[o+2]];c++;}const q=(y*w+x)*4;const back=x<w*.25||x>=w*.75;f[q]=back?0:r/c;f[q+1]=back?0:g/c;f[q+2]=back?0:b/c;}
 return {W:p.W,H:p.H,half:h,sh:shIrr({W:w,H:hh,data:f})};}
export {powder};
// the narrow board takes only its own piece of the big pictures. Fractions of the source: x, y, w, h; the pitch is turned over its diagonal so the chalk runs across and the sun stays top left
const CUT={m_court_c:['court_c',(880+372-392)/1760,0,784/1760,1],m_court_p:['court_p',(880+372-392)/1760,0,784/1760,1],m_sand_a:['sand_a',0,0,2480/3605,1],m_sand_s:['sand_s',0,0,2480/3605,1],m_grass_a:['grass_a',277/2580,0,1640/2580,1,1],m_grass_s:['grass_s',277/2580,0,1640/2580,1,1]};
async function piece(b,[,x,y,w,h,turn]){const X=Math.round(x*b.width),Y=Math.round(y*b.height),W=Math.round(w*b.width),H=Math.round(h*b.height);if(!turn){try{return await createImageBitmap(b,X,Y,W,H,{colorSpaceConversion:'none',premultiplyAlpha:'none'});}catch(e){return createImageBitmap(b,X,Y,W,H);}}
 const c=new OffscreenCanvas(H,W),g=c.getContext('2d');g.setTransform(0,1,1,0,0,0);g.drawImage(b,X,Y,W,H,0,0,W,H);return c.transferToImageBitmap();}
export async function loadTex(R,A,names,small){const one=async n=>{if(R.tx[n])return;const k=CUT[n],f=k?k[0]:small&&A['m_'+n]?'m_'+n:n;const b=await img(A[f]||('assets/'+f+'.webp'));const p=k?await piece(b,k):b;if(!R.tx[n])R.texImg(n,p,{r:/_n$/.test(n),mir:/(grass|court)/.test(n)});b.close&&b.close();if(p!==b&&p.close)p.close();};
 // one after another on a phone: two unpacked pictures at a time are enough for its memory
 if(small)for(const n of names)await one(n);else await Promise.all(names.map(one));}
