import {MeshoptEncoder as E,MeshoptSimplifier as S} from 'meshoptimizer'; import fs from 'fs'; import zlib from 'zlib';
await E.ready; await S.ready; const D=new URL('./geo_raw/',import.meta.url).pathname,m=JSON.parse(fs.readFileSync(D+'meta.json')),parts=[],out={}; let off=0;
const add=b=>{const o=off;const pad=(4-b.length%4)%4;parts.push(Buffer.from(b),Buffer.alloc(pad));off+=b.length+pad;return[o,b.length]};
for(const k in m){const q=m[k]; let v=new Uint8Array(fs.readFileSync(D+k+'.v')),i=new Uint32Array(new Uint8Array(fs.readFileSync(D+k+'.i')).buffer);
  const pos=new Float32Array(q.nv*3),u=new Uint16Array(v.buffer); for(let j=0;j<q.nv;j++)for(let c=0;c<3;c++)pos[j*3+c]=u[j*8+c]/8191;
  // level 1 for mirrors and small views
  const [l1]=S.simplify(i,pos,3,Math.floor(i.length*.22/3)*3,.02,[]);
  const i0=i.slice(),[remap,uniq]=E.reorderMesh(i0,true,true); const nv=new Uint8Array(uniq*16); for(let j=0;j<q.nv;j++)if(remap[j]!==0xffffffff)nv.set(v.subarray(j*16,j*16+16),remap[j]*16);
  const i1=l1.slice(); for(let j=0;j<i1.length;j++)i1[j]=remap[i1[j]];
  const V=E.encodeVertexBuffer(nv,uniq,16),I0=E.encodeIndexBuffer(new Uint8Array(i0.buffer),i0.length,4),I1=E.encodeIndexBuffer(new Uint8Array(i1.buffer),i1.length,4);
  out[k]={lo:q.lo,ex:q.ex,nv:uniq,v:add(V),i:[[i0.length,...add(I0)],[i1.length,...add(I1)]]}; console.log(k,uniq,i0.length/3|0,i1.length/3|0,V.length,I0.length,I1.length)}
const raw=Buffer.concat(parts); const h=Buffer.from(JSON.stringify(out)); const hd=Buffer.alloc(4); hd.writeUInt32LE(h.length); const pad=Buffer.alloc((4-h.length%4)%4,32); hd.writeUInt32LE(h.length+pad.length);
const z=zlib.deflateRawSync(Buffer.concat([hd,h,pad,raw]),{level:9}); fs.writeFileSync('assets/geo.bin',z); console.log('raw',raw.length,'deflated',z.length);
