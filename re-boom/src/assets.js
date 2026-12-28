// Everything the page needs, from the page itself (final file) or from disk (development)
import * as THREE from 'three';
import {MeshoptDecoder} from 'meshoptimizer/decoder';
const BASE=window.__ASSETS||'dist/';
const mime={webp:'image/webp',avif:'image/avif',png:'image/png',jpg:'image/jpeg'};
export async function bytes(name){
  const el=document.getElementById('d-'+name);
  if(el){const s=el.textContent.trim();el.remove();if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u;}
  const r=await fetch(BASE+name);if(!r.ok)throw new Error('asset '+name);return new Uint8Array(await r.arrayBuffer());}
export const inflate=async u=>new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
// Safari before 17 ignores the options of createImageBitmap: there the picture is turned over on upload
const old=(navigator.userAgent.match(/Version\/(\d+)[\d.]* (?:Mobile\/\S+ )?Safari/)||[])[1]<17||typeof createImageBitmap!=='function';
export async function image(name){const u=await bytes(name),ext=name.split('.').pop(),b=new Blob([u],{type:mime[ext]});if(!old)return createImageBitmap(b,{imageOrientation:'flipY',premultiplyAlpha:'none',colorSpaceConversion:'none'});const im=new Image();im.src=URL.createObjectURL(b);await im.decode();return im;}
export async function texture(name,o={}){const im=await image(name),t=new THREE.Texture(im);t.flipY=old;t.wrapS=t.wrapT=o.repeat?THREE.RepeatWrapping:THREE.ClampToEdgeWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=o.aniso||8;if(o.srgb)t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true;return t;}
export async function meshes(name='mesh.bin'){
  const [z]=await Promise.all([bytes(name),MeshoptDecoder.ready]);const u=await inflate(z);const dv=new DataView(u.buffer,u.byteOffset);const hl=dv.getUint32(0,true),man=JSON.parse(new TextDecoder().decode(u.subarray(4,4+hl)));const base=4+hl+((4-hl%4)%4),out={};
  for(const k in man){const m=man[k],n=m.v,vb=new Uint8Array(n*16),ib=new Uint8Array(m.i*4);MeshoptDecoder.decodeVertexBuffer(vb,n,16,u.subarray(base+m.vb[0],base+m.vb[0]+m.vb[1]));MeshoptDecoder.decodeIndexBuffer(ib,m.i,4,u.subarray(base+m.ib[0],base+m.ib[0]+m.ib[1]));
    const s16=new Int16Array(vb.buffer),u16=new Uint16Array(vb.buffer),P=new Float32Array(n*3),N=new Float32Array(n*3),A=new Float32Array(n),S=new Float32Array(n),M=new Float32Array(n),e=m.e/32767,sk=m.s/65535;
    for(let v=0;v<n;v++){const o=v*8;P[v*3]=s16[o]*e+m.c[0];P[v*3+1]=s16[o+1]*e+m.c[1];P[v*3+2]=s16[o+2]*e+m.c[2];
      let x=s16[o+3]/32767,y=s16[o+4]/32767,q=1-Math.abs(x)-Math.abs(y);if(q<0){const X=(1-Math.abs(y))*(x>=0?1:-1),Y=(1-Math.abs(x))*(y>=0?1:-1);x=X;y=Y;}const l=Math.hypot(x,y,q)||1;N[v*3]=x/l;N[v*3+1]=y/l;N[v*3+2]=q/l;
      S[v]=u16[o+5]*sk;A[v]=vb[v*16+12]/255;M[v]=vb[v*16+13];}
    const g=new THREE.BufferGeometry(),at=(a,b,c)=>g.setAttribute(a,new THREE.BufferAttribute(b,c));at('position',P,3);at('normal',N,3);at('aAO',A,1);at('aS',S,1);at('aM',M,1);g.setIndex(new THREE.BufferAttribute(n<65536?new Uint16Array(new Uint32Array(ib.buffer)):new Uint32Array(ib.buffer),1));g.computeBoundingSphere();out[k]=g;}
  return out;}
