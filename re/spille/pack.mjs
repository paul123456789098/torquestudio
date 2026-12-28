import fs from 'fs'; import zlib from 'zlib'; import {MeshoptEncoder as E} from 'meshoptimizer'; await E.ready;
for(const a of process.argv.slice(2)){ const J=JSON.parse(fs.readFileSync(`gen/m/${a}.raw.json`)), B=fs.readFileSync(`gen/m/${a}.raw`); const parts=[]; let off=0;
  for(const m of J.meshes){ let vb=new Uint8Array(B.subarray(m.vo,m.vo+m.nv*20)), ib=new Uint32Array(new Uint8Array(B.subarray(m.io,m.io+m.ni*4)).buffer); 
    const [remap,uniq]=E.reorderMesh(ib,true,true); const nv=new Uint8Array(uniq*20); for(let i=0;i<m.nv;i++){const r=remap[i]; if(r!==0xffffffff) nv.set(vb.subarray(i*20,i*20+20),r*20)}
    const ev=E.encodeVertexBuffer(nv,uniq,20), ei=E.encodeIndexBuffer(new Uint8Array(ib.buffer),m.ni,4); m.nv=uniq; m.v=[off,ev.length]; off+=ev.length; m.i=[off,ei.length]; off+=ei.length; delete m.vo; delete m.io; parts.push(ev,ei) }
  const bin=Buffer.concat(parts.map(p=>Buffer.from(p))); const z=zlib.deflateRawSync(bin,{level:9}); fs.writeFileSync(`gen/m/${a}.bin`,z); fs.writeFileSync(`gen/m/${a}.json`,JSON.stringify(J)); console.log(a,'packed',(z.length/1024).toFixed(0),'KB') }
