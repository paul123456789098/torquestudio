// raw meshes -> one compact binary (quantized, meshopt-coded, deflated) with levels of detail
import fs from 'fs';import zlib from 'zlib';
import {MeshoptEncoder} from 'meshoptimizer';
await MeshoptEncoder.ready;
let dir='web/raw/';
const rd=(k,T)=>{const b=fs.readFileSync(dir+k);return new T(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength));};
const parts=[],head={};let off=0;const push=b=>{const o=off;parts.push(b);off+=b.length;const pad=(4-off%4)%4;if(pad){parts.push(new Uint8Array(pad));off+=pad;}return[o,b.length];};
const emit=(name,P,N,A,I)=>{const nv=P.length/3;
  // drop unused, reorder for the cache
  const [remap,unique]=MeshoptEncoder.reorderMesh(I,true,true);
  const p=new Float32Array(unique*3),n=new Float32Array(unique*3),a=new Float32Array(unique*3);
  for(let v=0;v<nv;v++){const r=remap[v];if(r===0xffffffff)continue;for(let c=0;c<3;c++){p[r*3+c]=P[v*3+c];n[r*3+c]=N[v*3+c];a[r*3+c]=A[v*3+c];}}
  const mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];for(let v=0;v<unique;v++)for(let c=0;c<3;c++){mn[c]=Math.min(mn[c],p[v*3+c]);mx[c]=Math.max(mx[c],p[v*3+c]);}
  const ce=mn.map((q,i)=>(q+mx[i])/2),ex=Math.max(...mx.map((q,i)=>(q-mn[i])/2))||1;let sm=0;for(let v=0;v<unique;v++)sm=Math.max(sm,a[v*3+1]);sm=sm||1;
  const buf=new ArrayBuffer(unique*16),dv=new DataView(buf);
  for(let v=0;v<unique;v++){const o=v*16;for(let c=0;c<3;c++)dv.setInt16(o+c*2,Math.round((p[v*3+c]-ce[c])/ex*32767),true);
    let x=n[v*3],y=n[v*3+1],z=n[v*3+2];const l=Math.abs(x)+Math.abs(y)+Math.abs(z)||1;x/=l;y/=l;z/=l;if(z<0){const X=(1-Math.abs(y))*(x>=0?1:-1),Y=(1-Math.abs(x))*(y>=0?1:-1);x=X;y=Y;}
    dv.setInt16(o+6,Math.round(x*32767),true);dv.setInt16(o+8,Math.round(y*32767),true);dv.setUint16(o+10,Math.round(Math.max(0,a[v*3+1])/sm*65535),true);dv.setUint8(o+12,Math.round(Math.min(1,Math.max(0,a[v*3]))*255));dv.setUint8(o+13,a[v*3+2]);}
  const vb=MeshoptEncoder.encodeVertexBuffer(new Uint8Array(buf),unique,16),ib=MeshoptEncoder.encodeIndexBuffer(new Uint8Array(I.buffer,I.byteOffset,I.byteLength),I.length,4);
  head[name]={v:unique,i:I.length,c:ce.map(q=>+q.toFixed(6)),e:ex,s:sm,vb:push(vb),ib:push(ib)};return I.length/3;};
let tot=0;
// three levels: dense for the still picture, _l for moving frames, _s for shadows, reflections and crowds
for(const [d,suf] of [['web/raw/',''],['web/raw_l/','_l'],['web/raw_s/','_s'],['web/raw_x/','_x']]){dir=d;const man=JSON.parse(fs.readFileSync(d+'raw.json'));let t=0;for(const k of Object.keys(man)){t+=emit(k+suf,rd(k+'.p',Float32Array),rd(k+'.n',Float32Array),rd(k+'.a',Float32Array),rd(k+'.i',Uint32Array).slice());}console.log(d,Math.round(t));tot+=t;}
const hj=new TextEncoder().encode(JSON.stringify(head)),h=new Uint8Array(4);new DataView(h.buffer).setUint32(0,hj.length,true);const pad=new Uint8Array((4-(hj.length%4))%4);
const all=Buffer.concat([h,hj,pad,...parts]);const z=zlib.deflateRawSync(all,{level:9});fs.mkdirSync('web/dist',{recursive:true});fs.writeFileSync('web/dist/mesh.bin',z);console.log('tris',tot,'raw',all.length,'packed',z.length);
