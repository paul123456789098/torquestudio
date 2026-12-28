// cutting letters into stone: canvas in, one channel relief out
import * as THREE from 'three';
// draw(g,w,h): normal canvas coordinates, white = cut. order(g,w,h): optional second channel, grey = when the ink reaches it
const soft=(p,w,h,sd)=>{ // one blur for the whole sheet: a canvas filter would run once per word and take seconds
  const r=Math.max(1,Math.ceil(sd*2.3)),K=[]; let q=0; for(let i=-r;i<=r;i++){const v=Math.exp(-i*i/(2*sd*sd));K.push(v);q+=v} for(let i=0;i<K.length;i++)K[i]=K[i]/q; const t=new Float32Array(w*h),o=new Uint8Array(w*h),live=new Uint8Array(h);
  for(let y=0;y<h;y++){const y0=y*w; let any=0; for(let x=0;x<w;x++)any|=p[y0+x]; if(!any)continue; live[y]=1; for(let k=-r;k<=r;k++){const c=K[k+r],a=Math.max(0,-k),b=Math.min(w,w-k); for(let x=a;x<b;x++)t[y0+x]+=p[y0+x+k]*c}}
  const l=new Float32Array(w); for(let y=0;y<h;y++){let any=false; l.fill(0); for(let k=-r;k<=r;k++){const Y=y+k; if(Y<0||Y>=h||!live[Y])continue; any=true; const c=K[k+r],j=Y*w; for(let x=0;x<w;x++)l[x]+=t[j+x]*c} if(any){const j=y*w; for(let x=0;x<w;x++)o[j+x]=l[x]+.5}} return o };
export function engrave(w,h,draw,{blur=1.1,order}={}){
  const mk=()=>{const c=new OffscreenCanvas(w,h),g=c.getContext('2d',{willReadFrequently:true}); g.fillStyle='#000';g.fillRect(0,0,w,h);g.translate(0,h);g.scale(1,-1);g.fillStyle=g.strokeStyle='#fff';g.textBaseline='alphabetic';return g};
  const n=w*h, read=f=>{const g=mk();f(g,w,h);g.setTransform(1,0,0,1,0,0);const d=new Uint32Array(g.getImageData(0,0,w,h).data.buffer),o=new Uint8Array(n);for(let i=0;i<n;i++)o[i]=d[i];return o};
  let A=read(draw); if(blur)A=soft(A,w,h,blur); const two=!!order; let o=A; if(two){const B=read(order); o=new Uint8Array(n*2); for(let i=0;i<n;i++){o[i*2]=A[i];o[i*2+1]=B[i]}}
  const t=new THREE.DataTexture(o,w,h,two?THREE.RGFormat:THREE.RedFormat,THREE.UnsignedByteType); t.unpackAlignment=1; t.generateMipmaps=true; t.minFilter=THREE.LinearMipmapLinearFilter; t.magFilter=THREE.LinearFilter; t.anisotropy=8; t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping; t.needsUpdate=true; return t;
}
export const font=(g,px,w=500,ls=0)=>{g.font=`${w} ${px}px Culture, sans-serif`; g.letterSpacing=ls+'px'};
export function wrap(g,text,max){const out=[];let l='';for(const w of text.split(' ')){const t=l?l+' '+w:w;if(g.measureText(t).width>max&&l){out.push(l);l=w}else l=t}if(l)out.push(l);return out}
