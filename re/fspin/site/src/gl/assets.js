import * as THREE from 'three'; import {MeshoptDecoder} from 'meshoptimizer/decoder';
// every file sits in the page itself: <script type="x/b" id="a:name">base64</script>; in development it comes from the folder
const dev=!!window.__DEV;
async function raw(n){
  if(dev)return new Uint8Array(await (await fetch('assets/'+n)).arrayBuffer());
  const e=document.getElementById('a:'+n),s=e.textContent; if(!n.startsWith('c_')){e.textContent='';e.remove()}  // covers come back later on other tyres
  if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);
  return new Uint8Array(await (await fetch('data:application/octet-stream;base64,'+s)).arrayBuffer());
}
export const bytes=raw;
export async function bitmap(n,o={}){const b=new Blob([await raw(n)],{type:'image/webp'});return createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none',...o})}
export async function inflate(n){const b=await raw(n);const s=new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'));return new Uint8Array(await new Response(s).arrayBuffer())}
export async function geometry(){
  await MeshoptDecoder.ready; const u=await inflate('geo.bin'),dv=new DataView(u.buffer),hl=dv.getUint32(0,true),M=JSON.parse(new TextDecoder().decode(u.subarray(4,4+hl))),B=4+hl,out={};
  for(const k in M){const m=M[k],v=new Uint8Array(m.nv*16); MeshoptDecoder.decodeVertexBuffer(v,m.nv,16,u.subarray(B+m.v[0],B+m.v[0]+m.v[1]));
    const n=m.nv,s=new Uint16Array(v.buffer),i=new Int16Array(v.buffer),P=new Uint16Array(n*4),N=new Int16Array(n*2),A=new Uint8Array(n*4);
    for(let j=0;j<n;j++){P[j*4]=s[j*8];P[j*4+1]=s[j*8+1];P[j*4+2]=s[j*8+2];P[j*4+3]=s[j*8+3];N[j*2]=i[j*8+4];N[j*2+1]=i[j*8+5];A[j*4]=v[j*16+12];A[j*4+1]=v[j*16+13]}
    const ap=new THREE.BufferAttribute(P,4),an=new THREE.BufferAttribute(N,2),aa=new THREE.BufferAttribute(A,4);
    out[k]=m.i.map(q=>{const a=new Uint32Array(q[0]);MeshoptDecoder.decodeIndexBuffer(new Uint8Array(a.buffer),q[0],4,u.subarray(B+q[1],B+q[1]+q[2]));const g=new THREE.BufferGeometry();
      g.setAttribute('position',ap);g.setAttribute('normal',an);g.setAttribute('ao',aa);
      g.setIndex(new THREE.BufferAttribute(a,1));g.boundingSphere=new THREE.Sphere(new THREE.Vector3(),1e9);g.userData={q:new THREE.Vector4(...m.lo,m.ex/8191)};return g});}
  return out}
