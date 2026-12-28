import {THREE,bytes} from './core.js';
/* reads geo.bin: header, then streams that are delta coded per component with their bytes split */
const A={u8:Uint8Array,i8:Int8Array,u16:Uint16Array,i16:Int16Array,u32:Uint32Array};
export async function loadGeo(){
  const b=await bytes('geo.bin'); const raw=new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); const n=new DataView(raw.buffer).getUint32(0,true), h=JSON.parse(new TextDecoder().decode(raw.subarray(4,4+n))), base=4+n, out={};
  for(const m in h){ const g=out[m]=new THREE.BufferGeometry(); for(const k in h[m]){ const q=h[m][k], w=A[q.t].BYTES_PER_ELEMENT, U=w===1?Uint8Array:w===2?Uint16Array:Uint32Array, d=new U(q.n*q.c); let p=base+q.o; for(let c=0;c<q.c;c++){ let s=0; for(let i=0;i<q.n;i++){ let v=0; for(let j=0;j<w;j++) v|=raw[p+i+j*q.n]<<(8*j); s+=v; d[i*q.c+c]=s; } p+=q.n*w; }
      const a=new A[q.t](d.buffer); if(k==='index') g.setIndex(new THREE.BufferAttribute(a,1)); else if(k==='position'){ const f=new Float32Array(a.length); for(let i=0;i<f.length;i++) f[i]=a[i]*q.s+q.lo[i%3]; g.setAttribute(k,new THREE.BufferAttribute(f,3)); } else g.setAttribute(k,new THREE.BufferAttribute(a,q.c,k!=='mat')); } }
  return out;
}
