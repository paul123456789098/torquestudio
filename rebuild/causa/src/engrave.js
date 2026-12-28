// cutting letters into stone: canvas in, one channel relief out
import * as THREE from 'three';
// draw(g,w,h): normal canvas coordinates, white = cut. order(g,w,h): optional second channel, grey = when the ink reaches it
export function engrave(w,h,draw,{blur=1.1,order}={}){
  const mk=()=>{const c=new OffscreenCanvas(w,h),g=c.getContext('2d',{willReadFrequently:true}); g.fillStyle='#000';g.fillRect(0,0,w,h);g.translate(0,h);g.scale(1,-1);g.fillStyle=g.strokeStyle='#fff';g.textBaseline='alphabetic';return g};
  const a=mk(); if(blur)a.filter=`blur(${blur}px)`; draw(a,w,h); a.setTransform(1,0,0,1,0,0); const A=a.getImageData(0,0,w,h).data, two=!!order; let B; if(two){const b=mk(); order(b,w,h); b.setTransform(1,0,0,1,0,0); B=b.getImageData(0,0,w,h).data}
  const n=w*h,o=new Uint8Array(two?n*2:n); if(two)for(let i=0;i<n;i++){o[i*2]=A[i*4];o[i*2+1]=B[i*4]} else for(let i=0;i<n;i++)o[i]=A[i*4];
  const t=new THREE.DataTexture(o,w,h,two?THREE.RGFormat:THREE.RedFormat,THREE.UnsignedByteType); t.unpackAlignment=1; t.generateMipmaps=true; t.minFilter=THREE.LinearMipmapLinearFilter; t.magFilter=THREE.LinearFilter; t.anisotropy=8; t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping; t.needsUpdate=true; return t;
}
export const font=(g,px,w=500,ls=0)=>{g.font=`${w} ${px}px Culture, sans-serif`; g.letterSpacing=ls+'px'};
export function wrap(g,text,max){const out=[];let l='';for(const w of text.split(' ')){const t=l?l+' '+w:w;if(g.measureText(t).width>max&&l){out.push(l);l=w}else l=t}if(l)out.push(l);return out}
