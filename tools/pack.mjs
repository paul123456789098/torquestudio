// raw dump -> compact pack: [u32 header length][header json][meshopt streams], gzip on top
import {MeshoptEncoder} from 'meshoptimizer'; import fs from 'fs'; import zlib from 'zlib'; await MeshoptEncoder.ready;
const [,,a,b]=process.argv; const H=JSON.parse(fs.readFileSync(a+'.json')); const B=fs.readFileSync(a+'.bin'); const out=[]; let off=0;
for(const h of H){ const vb=new Uint8Array(B.buffer.slice(B.byteOffset+h.off,B.byteOffset+h.off+h.verts*16)); const ib=new Uint32Array(B.buffer.slice(B.byteOffset+h.off+h.verts*16,B.byteOffset+h.off+h.verts*16+h.tris*12));
  const [remap,unique]=MeshoptEncoder.reorderMesh(ib,true,true); const vr=new Uint8Array(unique*16); for(let i=0;i<h.verts;i++){const r=remap[i]; if(r!==0xffffffff)vr.set(vb.subarray(i*16,i*16+16),r*16);} h.verts=unique;
  const ev=MeshoptEncoder.encodeVertexBuffer(vr,unique,16), ei=MeshoptEncoder.encodeIndexBuffer(new Uint8Array(ib.buffer),ib.length,4); h.v=[off,ev.length]; out.push(ev); off+=ev.length; h.i=[off,ei.length]; out.push(ei); off+=ei.length; delete h.off; }
const hj=Buffer.from(JSON.stringify(H)); const pad=Buffer.alloc((4-hj.length%4)%4,32); const len=Buffer.alloc(4); len.writeUInt32LE(hj.length+pad.length); const all=Buffer.concat([len,hj,pad,...out]); const z=zlib.gzipSync(all,{level:9}); fs.writeFileSync(b,z);
console.log(b,'raw',all.length,'gz',z.length,'tris',H.reduce((s,h)=>s+h.tris,0));
