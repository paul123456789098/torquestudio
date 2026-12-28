// raw meshes -> one compact binary (quantized, meshopt-coded, deflated) with levels of detail
import fs from 'fs';import zlib from 'zlib';
import {MeshoptEncoder,MeshoptSimplifier} from 'meshoptimizer';
await MeshoptEncoder.ready;await MeshoptSimplifier.ready;
const dir='web/raw/',man=JSON.parse(fs.readFileSync(dir+'raw.json'));
const f32=k=>new Float32Array(fs.readFileSync(dir+k).buffer.slice(0));const u32=k=>new Uint32Array(fs.readFileSync(dir+k).buffer.slice(0));
const rd=(k,T)=>{const b=fs.readFileSync(dir+k);return new T(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength));};
// extra levels: name -> [[suffix, triangle target, error]]
const LOD={coin:[['_m',5200,.004],['_l',1500,.02]],chip:[['_l',1500,.02]],plaque:[['_l',1700,.02]],B:[['_l',7000,.004]],O:[['_l',5000,.004]],M:[['_l',7000,.004]],neck:[['_l',9000,.01]],p_front:[['_l',2600,.01]],p_mid:[['_l',2000,.01]],p_up:[['_l',2000,.01]],p_low:[['_l',2000,.01]],plug:[['_l',1200,.01]],badge:[['_l',4500,.01]]};
for(const k of Object.keys(man))if(k.startsWith('r_'))LOD[k]=[['_m',2600,.01],['_l',900,.04]];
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
for(const k of Object.keys(man)){const P=rd(k+'.p',Float32Array),N=rd(k+'.n',Float32Array),A=rd(k+'.a',Float32Array),I=rd(k+'.i',Uint32Array);const t=emit(k,P,N,A,I.slice());tot+=t;const log=[t];
  for(const [suf,target,err] of LOD[k]||[]){
    // weld equal vertices of the same material so that the simplifier can walk over them
    const key=new Map(),map=new Uint32Array(P.length/3);for(let v=0;v<map.length;v++){const s=[P[v*3],P[v*3+1],P[v*3+2]].map(q=>Math.round(q*2e4)).join()+'|'+A[v*3+2]+'|'+[N[v*3],N[v*3+1],N[v*3+2]].map(q=>Math.round(q*8)).join();if(!key.has(s))key.set(s,v);map[v]=key.get(s);}
    const J=I.map(v=>map[v]);const [R,e]=MeshoptSimplifier.simplifyWithAttributes(new Uint32Array(J),P,3,N,3,[.35,.35,.35],null,target*3,err,[]);log.push(suf+':'+R.length/3+'@'+e.toFixed(4));tot+=emit(k+suf,P,N,A,new Uint32Array(R));}
  console.log(k,log.join(' '));}
const hj=new TextEncoder().encode(JSON.stringify(head)),h=new Uint8Array(4);new DataView(h.buffer).setUint32(0,hj.length,true);const pad=new Uint8Array((4-(hj.length%4))%4);
const all=Buffer.concat([h,hj,pad,...parts]);const z=zlib.deflateRawSync(all,{level:9});fs.mkdirSync('web/dist',{recursive:true});fs.writeFileSync('web/dist/mesh.bin',z);console.log('tris',tot,'raw',all.length,'packed',z.length);
