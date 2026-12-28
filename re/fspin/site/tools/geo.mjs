import {MeshoptEncoder as E,MeshoptSimplifier as S} from 'meshoptimizer'; import fs from 'fs'; import zlib from 'zlib';
/* Packs the parts baked in Blender into one file. Every part keeps one set of points and three lists of triangles:
   0 for a still picture, 1 for a picture on the move (same shading, a third of the triangles), 2 for mirrors and the sides seen through a gap. */
await E.ready; await S.ready; const D=new URL('./geo_raw/',import.meta.url).pathname,m=JSON.parse(fs.readFileSync(D+'meta.json')),parts=[],out={}; let off=0;
const L1={rim:.34,caliper:.4,disc:.45},L2={rim:.22,plate:.12,lamp:.08};
const add=b=>{const o=off;const pad=(4-b.length%4)%4;parts.push(Buffer.from(b),Buffer.alloc(pad));off+=b.length+pad;return[o,b.length]};
for(const k in m){const q=m[k]; const v=new Uint8Array(fs.readFileSync(D+k+'.v')),i0=new Uint32Array(new Uint8Array(fs.readFileSync(D+k+'.i')).buffer);
  const [remap,n]=E.reorderMesh(i0,true,true),nv=new Uint8Array(n*16); for(let j=0;j<q.nv;j++)if(remap[j]!==0xffffffff)nv.set(v.subarray(j*16,j*16+16),remap[j]*16);
  const u=new Uint16Array(nv.buffer),s=new Int16Array(nv.buffer),pos=new Float32Array(n*3),at=new Float32Array(n*6);
  for(let j=0;j<n;j++){for(let c=0;c<3;c++)pos[j*3+c]=u[j*8+c]/8191;const a=s[j*8+4]/1023,b=s[j*8+5]/1023;let x=a,y=b,z=1-Math.abs(a)-Math.abs(b);if(z<0){const t=-z;x+=x>=0?-t:t;y+=y>=0?-t:t}const l=Math.hypot(x,y,z)||1;at.set([x/l,y/l,z/l,u[j*8+3]/63,nv[j*16+12]/63,nv[j*16+13]/63],j*6)}
  const cut=r=>Math.floor(i0.length*r/3)*3,[i1,e1]=S.simplifyWithAttributes(i0,pos,3,at,6,[.55,.55,.55,.25,.25,.25],null,cut(L1[k]||.32),.006,[]),lists=[i0,i1];
  if(L2[k])lists.push(S.simplify(i0,pos,3,cut(L2[k]),.03,[])[0]);
  out[k]={lo:q.lo,ex:q.ex,nv:n,v:add(E.encodeVertexBuffer(nv,n,16)),i:lists.map(a=>[a.length,...add(E.encodeIndexBuffer(new Uint8Array(a.slice().buffer),a.length,4))])};
  console.log(k,n,lists.map(a=>a.length/3|0).join(' '),'error',e1.toFixed(5))}
const raw=Buffer.concat(parts); const h=Buffer.from(JSON.stringify(out)); const hd=Buffer.alloc(4); hd.writeUInt32LE(h.length); const pad=Buffer.alloc((4-h.length%4)%4,32); hd.writeUInt32LE(h.length+pad.length);
const z=zlib.deflateRawSync(Buffer.concat([hd,h,pad,raw]),{level:9}); fs.writeFileSync('assets/geo.bin',z); console.log('raw',raw.length,'deflated',z.length);
