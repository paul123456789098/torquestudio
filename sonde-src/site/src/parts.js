// loads the packed models and hands out parts by name
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import { b64 } from './util.js';
export const PART={};
/** packed integers -> floats in the part's own space, so the shader can read real millimetres */
function plain(m){ const g=m.geometry.clone(),q=g.attributes.position,n=g.attributes.normal,M=m.matrixWorld,NM=new THREE.Matrix3().getNormalMatrix(M),v=new THREE.Vector3(),a=new Float32Array(q.count*3),b=new Float32Array(q.count*3); for(let i=0;i<q.count;i++){ v.fromBufferAttribute(q,i).applyMatrix4(M).toArray(a,i*3); v.fromBufferAttribute(n,i).applyMatrix3(NM).normalize().toArray(b,i*3) }
  g.setAttribute('position',new THREE.BufferAttribute(a,3)); const s=new Int8Array(q.count*4); for(let i=0;i<q.count;i++)for(let k=0;k<3;k++)s[i*4+k]=Math.round(b[i*3+k]*127); g.setAttribute('normal',new THREE.BufferAttribute(s,4,true)); if(!g.attributes.uv)g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(q.count*2),2)); else { const u=g.attributes.uv,c=new Float32Array(q.count*2); for(let i=0;i<q.count;i++){c[i*2]=u.getX(i);c[i*2+1]=u.getY(i)} g.setAttribute('uv',new THREE.BufferAttribute(c,2)) }
  if(g.attributes.uv1){ const u=g.attributes.uv1,c=new Float32Array(q.count*2); for(let i=0;i<q.count;i++){c[i*2]=u.getX(i);c[i*2+1]=1-u.getY(i)} g.setAttribute('uv1',new THREE.BufferAttribute(c,2)) }
  if(g.attributes.uv1&&g.index)outward(g);
  g.computeBoundingSphere(); m.geometry=g }
/** the honeycomb sheet was built facing into the unit: turn it round, so its rims stand in front of the light */
function outward(g){ const p=g.attributes.position,u=g.attributes.uv,n=g.attributes.normal,ix=g.index,hex=i=>u.getX(i)>1e-4&&Math.abs(p.getX(i))<1.655&&p.getY(i)>.04&&p.getY(i)<.404&&-p.getZ(i)>.009&&-p.getZ(i)<.048; const done=new Uint8Array(p.count); let k=0;
  for(let t=0;t<ix.count;t+=3){ const a=ix.getX(t),b=ix.getX(t+1),c=ix.getX(t+2); if(!(hex(a)&&hex(b)&&hex(c)))continue; ix.setX(t+1,c); ix.setX(t+2,b); k++; for(const i of [a,b,c])if(!done[i]){ done[i]=1; n.setXYZ(i,-n.getX(i),-n.getY(i),-n.getZ(i)) } } return k }
export async function load(material){
  await MeshoptDecoder.ready; const L=new GLTFLoader(); L.setMeshoptDecoder(MeshoptDecoder);
  for(const id of ['s1','s2']){
    const el=document.getElementById('a-'+id), g=await L.parseAsync(b64(el.textContent),''); el.remove();
    for(const o of [...g.scene.children]){ o.updateMatrixWorld(true); o.traverse(m=>{ if(m.isMesh){ m.material=material(m.material.name,o.name); plain(m); m.layers.enable(1) } }); o.position.set(0,0,0); o.quaternion.identity(); o.scale.set(1,1,1); o.traverse(m=>{m.position.set(0,0,0);m.quaternion.identity();m.scale.set(1,1,1)}); const w=new THREE.Group(); w.name=o.name; w.add(o); PART[w.name]=w }
  }
}
/** the same part again, sharing geometry */
export const copy=n=>PART[n].clone(true);
export const Z0=65.4,UU=44.45,uz=i=>Z0+i*UU;
export const SERV=['edge','gateway','checkout-api','auth','cart','pricing','receipts','payments'],SPAN={edge:4190,gateway:4184,'checkout-api':4176,auth:19,cart:43,pricing:49,receipts:19,payments:4040,'ledger-db':3912};
export const BED=13,CLOCK=10,BEDZ=uz(BED)+111.1;
