// depth picture -> light mesh: node mesh.mjs in.f32 w.u8 width height maxErr out.bin [limit]
import fs from 'fs'; import Delatin from './tin.mjs'; import {MeshoptEncoder,MeshoptSimplifier} from 'meshoptimizer';
const [,,fi,fw,W,H,E,out,lim]=process.argv; const w=+W,h=+H; const d=new Float32Array(fs.readFileSync(fi).buffer.slice(0)); const wt=fs.readFileSync(fw); const f32=new Float32Array(wt.length); for(let i=0;i<wt.length;i++) f32[i]=wt[i]/16;
const t=new Delatin(d,w,h,f32); const L=+(lim||60000)*3; while(t.getMaxError()>+E && t.triangles.length<L) t.refine();
const n=t.coords.length/2, m=t.triangles.length/3; let mx=0; for(let i=0;i<n;i++) mx=Math.max(mx,d[w*t.coords[2*i+1]+t.coords[2*i]]);
await MeshoptEncoder.ready;
const v=new Uint16Array(n*4); for(let i=0;i<n;i++){ const x=t.coords[2*i],y=t.coords[2*i+1]; v[4*i]=Math.round(x/(w-1)*65535); v[4*i+1]=Math.round(y/(h-1)*65535); v[4*i+2]=Math.round(d[w*y+x]/mx*65535); v[4*i+3]=0; }
let ix=new Uint32Array(t.triangles); const [remap,uniq]=MeshoptEncoder.reorderMesh(ix,true,true); const v2=new Uint16Array(uniq*4); for(let i=0;i<n;i++) if(remap[i]!==0xffffffff) for(let k=0;k<4;k++) v2[4*remap[i]+k]=v[4*i+k];
const ev=MeshoptEncoder.encodeVertexBuffer(new Uint8Array(v2.buffer),uniq,8), ei=MeshoptEncoder.encodeIndexBuffer(new Uint8Array(ix.buffer),ix.length,4);
const hd=new Uint32Array(4); hd[0]=uniq; hd[1]=ix.length; hd[2]=ev.length; hd[3]=ei.length; const zb=new Float32Array([mx]); fs.writeFileSync(out,Buffer.concat([Buffer.from(hd.buffer),Buffer.from(zb.buffer),Buffer.from(ev),Buffer.from(ei)]));
console.log(out,'verts',uniq,'tris',m,'err',t.getMaxError().toFixed(5),'bytes',ev.length+ei.length+20);
