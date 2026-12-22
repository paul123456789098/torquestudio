#!/usr/bin/env python3
"""Speed patches for Booming Games, lp/site/boom/ (run once on a clean main, from the repo root).
Needs numpy, Pillow, node and meshoptimizer (1.x) for the model step: MESHOPT_DIR=/path/to/node_modules/meshoptimizer

Nothing here changes what is drawn. What was wrong, by size of the waste, and what each patch does:

PHYSICS (the coins that the bomb throws)
  P1 the pile never falls asleep, so the engine runs for as long as the first screen is visible: 6 ms of processor time per
     step after one blast and 20 ms after a click on the bomb (this machine). 28 vertices were projected on up to 281 axes
     for every pair of bodies, the solver walked linked objects. Rewritten on flat arrays for all the shapes used here
     (coin, gem, box); a closed-form bound says which axes can still win. Same operations in the same order: positions
     are identical to the last bit (hash of 900 steps, one and two blasts, computer and phone).
  P2 the first blast comes 1.5 s after the first frame and ran the whole engine cold. It is now warmed while the models travel.
FIRST SCREEN
  G1 closed models were drawn double-sided: the hidden half of the triangles is dropped by the graphics card, same shader.
  G2 the gems are glass: for them three.js draws the scene a second time into a full-size 4x multisampled half-float buffer,
     even before the first gem exists. Now only when there are gems, and once they lie on the floor only the lower 30% of
     the screen, which is all they can show; the full buffer is given back.
  G3 matrices were rebuilt and uploaded for every mesh on every frame, also on the frames between two physics steps.
  G4 eleven fully transparent sprites (smoke, flash, ring), some larger than the screen, were blended on every frame for ever.
  G5 the reel was painted 60-120 times a second while standing still, reading layout and writing the hint's position.
START
  S1 26 shaders were compiled and 15 textures uploaded inside frames; now all of it happens before the first frame of each
     scene, in the driver's threads and in small pieces, with one hidden frame at the end.
  S2 the environment file (EXR) was decoded twice on the main thread, 60-150 ms each time, while the headline was coming in.
     Now once, in a background thread, by the loader's own functions (same 524 288 values); its prefilter goes level by level.
  S3 the text is painted first; the reel and the coins with numbers are prepared after the first screen, in idle moments and
     never during the blast, or at once when they come into view.
LOAD
  L2 the 1.2 MB prize model carried the three big coins of a lower section: split, that part is loaded later. Lossless,
     checked triangle by triangle. Coordinates of parts without a texture are dropped.
  L4 logo and beads are sunk into the coin: 2068 of 23 796 triangles of a small coin and 15 286 of 88 968 of a big one lie
     wholly inside another closed part and can never be seen (margin 0.3% of the coin's radius). They are not sent any more.
  L3 textures larger than any screen can show: the fuse map 1024 -> 256 (the mip level the card used anyway); phones up to
     600 px wide get every map from the first level they can reach, stored without loss.
PAGE
  D1 the scenes go on living under the open mobile menu, but are not painted.
  D2 canvases are re-allocated only when their size really changes.
  D3 the nine strips of the 3x3 slot kept a zero blur for ever, an extra buffer each on every composed frame.
  D4 every move of the mouse over the bomb tried 25 000 triangles (2.6 ms of processor time here).
  D5 an old fault that a quicker start brings out: the promo card has a CSS transition on transform, so its entrance read
     its own start (40 px lower) as the place to arrive at and hung there until the blast. Only where the start was one long
     block did it come out right. The place is now written down.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import hashlib, io, json, os, struct, subprocess, tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'lp', 'site', 'boom')
MESHOPT = os.environ.get('MESHOPT_DIR', '/home/claude/work/node_modules/meshoptimizer')

REPACK = r'''// node repack.js <in.glb> <out.glb> <meshoptimizer dir> <plan.json>
// plan: {nodes:[names to keep] or null, bare:[materials whose shader has no texture: their coordinates are dropped], images:{image name: replacement file}, plain:[materials that get their textures from the page],
//        solid:[closed opaque parts of one object: triangles of one that lie wholly inside another can never be seen and are dropped]}
const fs=require('fs');const [,,IN,OUT,DIR,PLAN]=process.argv;const D=require(DIR+'/meshopt_decoder.cjs'),P=JSON.parse(PLAN);
// which triangles of these closed parts lie inside another of them: its centre is inside (the walls above and below it balance) and no wall comes nearer to it than the margin
const inner=(parts,m)=>{const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],cl=x=>x<0?0:x>1?1:x,K=[0,1,2],H=.02;
 const S=parts.map(({pos:P,idx:I})=>{const T=[],B=[];for(let t=0;t<I.length;t+=3){const v=K.map(k=>K.map(c=>P[I[t+k]*3+c]));T.push(v);B.push(K.map(c=>[Math.min(v[0][c],v[1][c],v[2][c]),Math.max(v[0][c],v[1][c],v[2][c])]))}
  const lo=K.map(c=>B.reduce((a,b)=>Math.min(a,b[c][0]),9e9)),hi=K.map(c=>B.reduce((a,b)=>Math.max(a,b[c][1]),-9e9)),N=K.map(c=>Math.max(1,Math.ceil((hi[c]-lo[c])/H))),ci=(v,c)=>Math.max(0,Math.min(N[c]-1,Math.floor((v-lo[c])/H))),grid=[],col=[];
  B.forEach((b,t)=>{for(let x=ci(b[0][0],0);x<=ci(b[0][1],0);x++)for(let z=ci(b[2][0],2);z<=ci(b[2][1],2);z++){(col[x*N[2]+z]=col[x*N[2]+z]||[]).push(t);for(let y=ci(b[1][0],1);y<=ci(b[1][1],1);y++){const k=x+N[0]*(y+N[1]*z);(grid[k]=grid[k]||[]).push(t)}}});return{T,B,lo,hi,N,ci,grid,col}});
 const seg=(p,q,u,v)=>{const d=sub(q,p),f=sub(v,u),r=sub(p,u),a=dot(d,d),e=dot(f,f),h=dot(f,r);let s,t;if(a<1e-20&&e<1e-20)return dot(r,r);if(a<1e-20){s=0;t=cl(h/e)}else{const c=dot(d,r);if(e<1e-20){t=0;s=cl(-c/a)}else{const b=dot(d,f),n=a*e-b*b;s=n>1e-20?cl((b*h-c*e)/n):0;t=(b*s+h)/e;if(t<0){t=0;s=cl(-c/a)}else if(t>1){t=1;s=cl((b-c)/a)}}}const w=K.map(k=>r[k]+d[k]*s-f[k]*t);return dot(w,w)};
 const face=(p,v)=>{const u=sub(v[1],v[0]),w=sub(v[2],v[0]),n=cr(u,w),l=dot(n,n);if(l<1e-24)return 9e9;const q=sub(p,v[0]),h=dot(q,n),x=dot(cr(q,w),n)/l,y=dot(cr(u,q),n)/l;return x>=0&&y>=0&&x+y<=1?h*h/l:9e9};
 const cuts=(p,q,v)=>{const n=cr(sub(v[1],v[0]),sub(v[2],v[0])),a=dot(sub(p,v[0]),n),b=dot(sub(q,v[0]),n);if(a*b>0||a===b)return false;const t=a/(a-b);return face(K.map(k=>p[k]+(q[k]-p[k])*t),v)<9e9};
 const near=(a,b)=>K.some(i=>face(a[i],b)<m*m||face(b[i],a)<m*m)||K.some(i=>K.some(k=>seg(a[i],a[(i+1)%3],b[k],b[(k+1)%3])<m*m))||K.some(i=>cuts(a[i],a[(i+1)%3],b)||cuts(b[i],b[(i+1)%3],a));
 const within=(s,p)=>{if(K.some(c=>p[c]<s.lo[c]||p[c]>s.hi[c]))return false;const X=p[0]+1.7e-7,Z=p[2]+2.3e-7;let up=0,dn=0;for(const t of s.col[s.ci(X,0)*s.N[2]+s.ci(Z,2)]||[]){const v=s.T[t],x=v.map(q=>q[0]-X),z=v.map(q=>q[2]-Z),e=[x[1]*z[2]-x[2]*z[1],x[2]*z[0]-x[0]*z[2],x[0]*z[1]-x[1]*z[0]];if(e.every(q=>q>0)||e.every(q=>q<0)){const n=e[0]+e[1]+e[2],y=(e[0]*v[0][1]+e[1]*v[1][1]+e[2]*v[2][1])/n;if(y>p[1])up+=n>0?1:-1;else dn+=n>0?1:-1}}return up!==0&&up===-dn};
 return S.map((A,i)=>A.T.map((v,t)=>S.some((s,k)=>{if(k===i||!within(s,K.map(c=>(v[0][c]+v[1][c]+v[2][c])/3)))return false;const b=A.B[t],r=K.map(c=>[s.ci(b[c][0]-m,c),s.ci(b[c][1]+m,c)]),seen=new Set;
  for(let x=r[0][0];x<=r[0][1];x++)for(let y=r[1][0];y<=r[1][1];y++)for(let z=r[2][0];z<=r[2][1];z++)for(const q of s.grid[x+s.N[0]*(y+s.N[1]*z)]||[]){if(seen.has(q))continue;seen.add(q);if(K.some(c=>s.B[q][c][0]>b[c][1]+m||s.B[q][c][1]<b[c][0]-m))continue;if(near(v,s.T[q]))return false}return true})))};
(async()=>{const E=(await import(require('url').pathToFileURL(DIR+'/index.js'))).MeshoptEncoder;await D.ready;await E.ready;const b=fs.readFileSync(IN),jl=b.readUInt32LE(12),j=JSON.parse(b.slice(20,20+jl).toString()),bin=b.slice(20+jl+8);
 const raw=i=>{const e=j.bufferViews[i].extensions.EXT_meshopt_compression,src=new Uint8Array(bin.buffer,bin.byteOffset+(e.byteOffset||0),e.byteLength),t=new Uint8Array(e.count*e.byteStride);if(e.mode==='TRIANGLES')D.decodeIndexBuffer(t,e.count,e.byteStride,src);else D.decodeVertexBuffer(t,e.count,e.byteStride,src);return{e,t}},memo={},view=i=>memo[i]||(memo[i]=raw(i));
 // attributes stay in their stored (filtered) form, so writing them again loses nothing
 const keep=j.nodes.filter(n=>!P.nodes||P.nodes.includes(n.name)),ids=keep.map(n=>j.nodes.indexOf(n)),meshes=[],acc=[],cols={},idx=[];let ni=0;
 const plain=(i,A)=>{const a=j.accessors[i],e=j.bufferViews[a.bufferView].extensions.EXT_meshopt_compression,t=new Uint8Array(e.count*e.byteStride);D.decodeGltfBuffer(t,e.count,e.byteStride,new Uint8Array(bin.buffer,bin.byteOffset+(e.byteOffset||0),e.byteLength),e.mode,e.filter);const k=A===Uint16Array?1:3;return new A(t.buffer.slice(a.byteOffset||0,(a.byteOffset||0)+a.count*k*A.BYTES_PER_ELEMENT))};
 const gone=new Map;for(const L of P.solid||[]){const G=L.map(q=>j.nodes.find(n=>n.name===q)),pr=G.map(n=>{if(n.scale||n.rotation||n.translation||n.matrix||j.meshes[n.mesh].primitives.length!==1)throw'unexpected part '+n.name;return j.meshes[n.mesh].primitives[0]});inner(pr.map(p=>({pos:plain(p.attributes.POSITION,Float32Array),idx:plain(p.indices,Uint16Array)})),P.margin).forEach((d,i)=>{gone.set(pr[i],d);console.log('  ',L[i],'triangles',d.length,'never visible',d.filter(x=>x).length)})}
 for(const n of keep){if(n.children)n.children=n.children.map(c=>ids.indexOf(c));if(n.mesh===undefined)continue;const m=j.meshes[n.mesh];meshes.push(m);n.mesh=meshes.length-1;for(const p of m.primitives){if((P.bare||[]).includes(j.materials[p.material].name))delete p.attributes.TEXCOORD_0;
   const g=gone.get(p);let use=null,ix=null;if(g){const q=plain(p.indices,Uint16Array),id=new Map;use=[];ix=[];for(let t=0;t<q.length;t+=3)if(!g[t/3])for(let c=0;c<3;c++){const w=q[t+c];if(!id.has(w)){id.set(w,use.length);use.push(w)}ix.push(id.get(w))}}
   for(const k of Object.keys(p.attributes).sort()){const a=j.accessors[p.attributes[k]],v=view(a.bufferView),st=v.e.byteStride,o=a.byteOffset||0,key=k.split('_')[0]+st+a.componentType;const c=cols[key]=cols[key]||{e:v.e,parts:[],n:0};let rows=v.t.subarray(o,o+a.count*st),n=a.count;if(use){n=use.length;const w=new Uint8Array(n*st);use.forEach((q,i)=>w.set(rows.subarray(q*st,q*st+st),i*st));rows=w}c.parts.push(rows);acc.push({...a,count:n,bufferView:key,byteOffset:c.n*st});c.n+=n;p.attributes[k]=acc.length-1}
   const a=j.accessors[p.indices],v=view(a.bufferView),o=a.byteOffset||0;if(v.e.byteStride!==2)throw'index size';const I=ix?new Uint8Array(Uint16Array.from(ix).buffer):v.t.subarray(o,o+a.count*2);idx.push(I);acc.push({...a,count:I.length/2,bufferView:'I',byteOffset:ni*2});ni+=I.length/2;p.indices=acc.length-1}}
 const out=[],views=[];let off=0,fb=0;const pad=()=>{while(off%4){out.push(Buffer.alloc(1));off++}},at={};
 const usedM=[...new Set(meshes.flatMap(m=>m.primitives.map(p=>p.material)))].sort((x,y)=>x-y);j.materials=usedM.map(i=>j.materials[i]);meshes.forEach(m=>m.primitives.forEach(p=>{p.material=usedM.indexOf(p.material)}));
 for(const m of j.materials)if((P.plain||[]).includes(m.name)){delete m.normalTexture;delete m.pbrMetallicRoughness.baseColorTexture;delete m.pbrMetallicRoughness.metallicRoughnessTexture}
 const refs=[];j.materials.forEach(m=>[m.normalTexture,m.pbrMetallicRoughness.baseColorTexture,m.pbrMetallicRoughness.metallicRoughnessTexture].forEach(t=>t&&refs.push(t)));const usedT=[...new Set(refs.map(t=>t.index))].sort((x,y)=>x-y),imgs=[];
 j.textures=usedT.map(i=>{const t=j.textures[i],w=t.extensions.EXT_texture_webp,im=j.images[w.source],v=j.bufferViews[im.bufferView];const f=(P.images||{})[im.name],data=f?fs.readFileSync(f):bin.slice(v.byteOffset||0,(v.byteOffset||0)+v.byteLength);pad();views.push({buffer:0,byteOffset:off,byteLength:data.length});out.push(data);off+=data.length;imgs.push({...im,bufferView:views.length-1});w.source=imgs.length-1;return t});refs.forEach(t=>{t.index=usedT.indexOf(t.index)});j.images=imgs;
 const put=(buf,e)=>{pad();views.push({buffer:1,byteOffset:fb,byteLength:e.count*e.byteStride,...(e.mode==='ATTRIBUTES'?{byteStride:e.byteStride,target:34962}:{target:34963}),extensions:{EXT_meshopt_compression:{...e,buffer:0,byteOffset:off,byteLength:buf.length}}});out.push(Buffer.from(buf));off+=buf.length;fb+=e.count*e.byteStride;while(fb%4)fb++;return views.length-1};
 for(const k in cols){const c=cols[k],st=c.e.byteStride,t=new Uint8Array(c.n*st);let q=0;for(const s of c.parts){t.set(s,q);q+=s.length}at[k]=put(E.encodeVertexBufferLevel(t,c.n,st,3,P.v===undefined?1:P.v),{byteStride:st,count:c.n,mode:'ATTRIBUTES',...(c.e.filter&&c.e.filter!=='NONE'?{filter:c.e.filter}:{})})}
 {const t=new Uint8Array(ni*2);let q=0;for(const s of idx){t.set(s,q);q+=s.length}at.I=put(E.encodeIndexBuffer(t,ni,2),{byteStride:2,count:ni,mode:'TRIANGLES'})}
 for(const a of acc)a.bufferView=at[a.bufferView];j.accessors=acc;j.bufferViews=views;j.meshes=meshes;j.nodes=keep;j.scenes=[{nodes:keep.map((n,i)=>i).filter(i=>!keep.some(n=>n.children&&n.children.includes(i)))}];j.scene=0;if(!j.images.length){delete j.images;delete j.textures;delete j.samplers}
 const un=new Set((j.materials||[]).flatMap(m=>Object.keys(m.extensions||{})));for(const k of ['extensionsUsed','extensionsRequired'])if(j[k])j[k]=j[k].filter(x=>!/^KHR_materials_/.test(x)||un.has(x)).filter(x=>x!=='EXT_texture_webp'||j.images);
 pad();j.buffers=[{byteLength:off},{byteLength:fb,extensions:{EXT_meshopt_compression:{fallback:true}}}];let js=Buffer.from(JSON.stringify(j));js=Buffer.concat([js,Buffer.alloc((4-js.length%4)%4,32)]);const BIN=Buffer.concat(out);
 const h=Buffer.alloc(20);h.write('glTF',0);h.writeUInt32LE(2,4);h.writeUInt32LE(28+js.length+BIN.length,8);h.writeUInt32LE(js.length,12);h.write('JSON',16);const h2=Buffer.alloc(8);h2.writeUInt32LE(BIN.length,0);h2.write('BIN\0',4);
 fs.writeFileSync(OUT,Buffer.concat([h,js,h2,BIN]));console.log(OUT.split('/').pop(),b.length,'->',fs.statSync(OUT).size,'gzip',require('zlib').gzipSync(fs.readFileSync(OUT),{level:9}).length)})().catch(e=>{console.error(e);process.exit(1)});'''

PHYS = r'''var tqP=(()=>{
  /* the pile: same arithmetic in the same order as the engine's own code, so every position is identical to the last bit; only the waste is gone */
  const WA=new Float64Array(96),WB=new Float64Array(96),EA=new Float64Array(96),EB=new Float64Array(96),FA=new Uint8Array(32),FB=new Uint8Array(32),LO=new Float64Array(64),LE=new Float64Array(1024),PA=new Float64Array(2),PB=new Float64Array(2),NA=new Float64Array(96),B0=new Float64Array(4),B1=new Float64Array(4);
  let G=new Float64Array(192),H=new Float64Array(192);
  const flat=a=>{const r=new Float64Array(a.length*3);a.forEach((v,i)=>{r[i*3]=v.x;r[i*3+1]=v.y;r[i*3+2]=v.z});return r},memo=new Map;
  /* flat copies of a shape, shared by all shapes of the same size (the page makes a new shape for every coin) */
  const shape=s=>{if(s.tq!==void 0)return s.tq;const cy=s.numSegments>0,key=flat(s.vertices).join();let q=memo.get(key);if(q)return s.tq=q;
    const V=s.vertices,ax=s.uniqueAxes;if(!ax||V.length>32||s.uniqueEdges.length>32)return s.tq=null;
    const near=s.faces.map((f,x)=>{const c=[];s.faces.forEach((g,a)=>{a!==x&&g.some(v=>f.indexOf(v)!==-1)&&c.push(a)});return c});if(near.some((c,x)=>c.length<s.faces[x].length))return s.tq=null;
    /* parallel edges share one bound */
    const er=[],ec=s.uniqueEdges.map((v,i)=>{const l=v.length();let k=er.findIndex(j=>Math.abs(v.dot(s.uniqueEdges[j]))/l/s.uniqueEdges[j].length()>1-1e-12);k<0&&(k=er.push(i)-1);return k});
    const Y=cy&&ax.length-1;q={v:flat(V),a:flat(ax),na:ax.length,e:flat(s.uniqueEdges),n1:s.uniqueEdges.length,er:flat(er.map(i=>s.uniqueEdges[i])),ec,ne:er.length,n:flat(s.faceNormals),k:s.faces.map((f,x)=>s.getPlaneConstantOfFace(x)),f:s.faces.map(f=>f.slice()),near,cy,Y,
      hx:Math.max(...V.map(v=>Math.abs(v.x))),hy:Math.max(...V.map(v=>Math.abs(v.y))),hz:Math.max(...V.map(v=>Math.abs(v.z))),t:cy?s.radiusTop:0,b:cy?s.radiusBottom:0,m:cy?Math.cos(Math.PI/s.numSegments):0};
    /* the bounds below know two bodies: a round prism and a box */
    if(!cy&&(V.length!==8||V.some(v=>Math.abs(v.x)!==q.hx||Math.abs(v.y)!==q.hy||Math.abs(v.z)!==q.hz)))q=null;q&&memo.set(key,q);return s.tq=q};
  const rot=(q,s,n,d,at,fr)=>{const o=q.x,a=q.y,l=q.z,c=q.w;for(let k=0;k<n;k+=3){const x=s[fr+k],y=s[fr+k+1],z=s[fr+k+2],h=c*x+a*z-l*y,e=c*y+l*x-o*z,u=c*z+o*y-a*x,f=-o*x-a*y-l*z;
    d[at+k]=h*c+f*-o+e*-l-u*-a;d[at+k+1]=e*c+f*-a+u*-o-h*-l;d[at+k+2]=u*c+f*-l+h*-a-e*-o}};
  const project=(v,x,y,z,p,q,out)=>{let o=q.x,a=q.y,l=q.z,c=-q.w,h=c*x+a*z-l*y,e=c*y+l*x-o*z,u=c*z+o*y-a*x,f=-o*x-a*y-l*z;
    const ax=h*c+f*-o+e*-l-u*-a,ay=e*c+f*-a+u*-o-h*-l,az=u*c+f*-l+h*-a-e*-o;
    x=0-p.x;y=0-p.y;z=0-p.z;o=-q.x;a=-q.y;l=-q.z;c=q.w;h=c*x+a*z-l*y;e=c*y+l*x-o*z;u=c*z+o*y-a*x;f=-o*x-a*y-l*z;
    const t=(h*c+f*-o+e*-l-u*-a)*ax+(e*c+f*-a+u*-o-h*-l)*ay+(u*c+f*-l+h*-a-e*-o)*az;
    let mx=v[0]*ax+v[1]*ay+v[2]*az,mn=mx;for(let k=3;k<v.length;k+=3){const d=v[k]*ax+v[k+1]*ay+v[k+2]*az;if(d>mx)mx=d;if(d<mn)mn=d}
    mn-=t;mx-=t;if(mn>mx){const s=mn;mn=mx;mx=s}out[0]=mx;out[1]=mn};
  /* world directions of the prism's axis or of the box's three axes */
  const FR=new Float64Array(9),EY=new Float64Array([1,0,0,0,1,0,0,0,1]),D0=new Float64Array(9),D1=new Float64Array(9);
  /* how far the body reaches along +axis (o[0] at most, o[1] at least) and along -axis (o[2], o[3]) */
  const reach=(S,D,x,y,z,o)=>{if(S.cy){let c=x*D[3]+y*D[4]+z*D[5],s=1-c*c;s=s>0?Math.sqrt(s):0;const h=c*S.hy,t=S.t*s,b=S.b*s,m=S.m;let p=h+t,q=b-h;o[0]=p>q?p:q;p=h+t*m;q=b*m-h;o[1]=p>q?p:q;p=t-h;q=h+b;o[2]=p>q?p:q;p=t*m-h;q=h+b*m;o[3]=p>q?p:q}
    else{let a=x*D[0]+y*D[1]+z*D[2],b=x*D[3]+y*D[4]+z*D[5],c=x*D[6]+y*D[7]+z*D[8];o[0]=o[1]=o[2]=o[3]=(a<0?-a:a)*S.hx+(b<0?-b:b)*S.hy+(c<0?-c:c)*S.hz}};
  /* separating axis. A closed-form bound tells which of the ~280 axes can still win, only those get the full projection of every vertex */
  const sat=(sa,sb,pa,qa,pb,qb,out)=>{const A=shape(sa),B=shape(sb),dx=pa.x-pb.x,dy=pa.y-pb.y,dz=pa.z-pb.z;
    rot(qa,EY,9,D0,0,0);rot(qb,EY,9,D1,0,0);let U=1e9,up=0;
    const est=(x,y,z)=>{reach(A,D0,x,y,z,B0);reach(B,D1,x,y,z,B1);const d=x*dx+y*dy+z*dz,p=B0[0]+B1[2]+d,q=B1[0]+B0[2]-d,u=B0[1]+B1[3]+d,v=B1[1]+B0[3]-d;up=p<q?p:q;if(up<U)U=up;return u<v?u:v};
    const na=A.na,nb=B.na;
    /* the coin's own axis separates most pairs: ask it first, the answer "apart" does not depend on the order */
    if(A.cy){est(D0[3],D0[4],D0[5]);if(up<-1e-6)return!1}if(B.cy){est(D1[3],D1[4],D1[5]);if(up<-1e-6)return!1}
    rot(qa,A.a,na*3,WA,0,0);rot(qb,B.a,nb*3,WB,0,0);
    for(let i=0;i<na;i++){LO[i]=est(WA[i*3],WA[i*3+1],WA[i*3+2]);if(up<-1e-6)return!1}for(let i=0;i<nb;i++){LO[i+32]=est(WB[i*3],WB[i*3+1],WB[i*3+2]);if(up<-1e-6)return!1}
    const ma=A.ne,mb=B.ne;rot(qa,A.er,ma*3,EA,0,0);rot(qb,B.er,mb*3,EB,0,0);
    for(let g=0,i=0;g<ma;g++){const o=EA[g*3],a=EA[g*3+1],l=EA[g*3+2];for(let b=0;b<mb;b++,i++){const n=EB[b*3],e=EB[b*3+1],s=EB[b*3+2],x=a*s-l*e,y=l*n-o*s,z=o*e-a*n;
      if(Math.abs(x)<1.001e-6&&Math.abs(y)<1.001e-6&&Math.abs(z)<1.001e-6){LE[i]=-1e9;continue}
      const m=1/Math.sqrt(x*x+y*y+z*z);LE[i]=est(x*m,y*m,z*m);if(up<-1e-6)return!1}}
    U+=1e-6;let best=Number.MAX_VALUE,wx=0,wy=0,wz=0;
    const full=(x,y,z)=>{project(A.v,x,y,z,pa,qa,PA);project(B.v,x,y,z,pb,qb,PB);if(PA[0]<PB[1]||PB[0]<PA[1])return!0;const u=PA[0]-PB[1],f=PB[0]-PA[1],s=u<f?u:f;if(s<best){best=s;wx=x;wy=y;wz=z}return!1};
    for(let i=0;i<na;i++)if(LO[i]<=U&&full(WA[i*3],WA[i*3+1],WA[i*3+2]))return!1;
    for(let i=0;i<nb;i++)if(LO[i+32]<=U&&full(WB[i*3],WB[i*3+1],WB[i*3+2]))return!1;
    const n1=A.n1,n2=B.n1;FB.fill(0);for(let g=0;g<n1;g++){const row=A.ec[g]*mb;let ok=0;for(let b=0;b<n2;b++){if(LE[row+B.ec[b]]>U)continue;ok||(rot(qa,A.e,3,EA,0,g*3),ok=1);FB[b]||(rot(qb,B.e,3,WB,b*3,b*3),FB[b]=1);
      const o=EA[0],a=EA[1],l=EA[2],n=WB[b*3],e=WB[b*3+1],s=WB[b*3+2];let x=a*s-l*e,y=l*n-o*s,z=o*e-a*n;if(!(Math.abs(x)>1e-6||Math.abs(y)>1e-6||Math.abs(z)>1e-6))continue;const m=1/Math.sqrt(x*x+y*y+z*z);if(full(x*m,y*m,z*m))return!1}}
    out.x=wx;out.y=wy;out.z=wz;(pb.x-pa.x)*wx+(pb.y-pa.y)*wy+(pb.z-pa.z)*wz>0&&out.negate(out);return!0};
  /* contact points: the touching face of one body clipped by the sides of the other */
  const clip=(sa,sb,pa,qa,pb,qb,ax,maxD,res)=>{const S=shape(sa),T0=shape(sb);let d=-1,u=-Number.MAX_VALUE,x=-1,y=Number.MAX_VALUE;const F=S.n.length/3,F2=T0.n.length/3,ex=ax.x,ey=ax.y,ez=ax.z;
    rot(qb,T0.n,F2*3,NA,0,0);for(let p=0;p<F2;p++){const v=NA[p*3]*ex+NA[p*3+1]*ey+NA[p*3+2]*ez;if(v>u){u=v;d=p}}
    if(d<0)return;const fb=T0.f[d];let n=fb.length;for(let p=0;p<n;p++){const k=fb[p]*3;G[p*3]=T0.v[k];G[p*3+1]=T0.v[k+1];G[p*3+2]=T0.v[k+2]}
    rot(qb,G,n*3,G,0,0);for(let p=0;p<n;p++){G[p*3]+=pb.x;G[p*3+1]+=pb.y;G[p*3+2]+=pb.z}
    rot(qa,S.n,F*3,NA,0,0);for(let p=0;p<F;p++){const v=NA[p*3]*ex+NA[p*3+1]*ey+NA[p*3+2]*ez;if(v<y){y=v;x=p}}
    if(x<0)return;const T=S.f[x].length,tx=pa.x,ty=pa.y,tz=pa.z;
    for(let A=0;A<T;A++){const I=S.near[x][A],px=NA[I*3],py=NA[I*3+1],pz=NA[I*3+2],O=S.k[I]-(px*tx+py*ty+pz*tz);let m=0;
      if(n>=2){let l=(n-1)*3,s=px*G[l]+py*G[l+1]+pz*G[l+2]+O;
        for(let q=0;q<n*3;q+=3){const o=px*G[q]+py*G[q+1]+pz*G[q+2]+O;
          if(s<0&&o<0){H[m]=G[q];H[m+1]=G[q+1];H[m+2]=G[q+2];m+=3}
          else if(s<0||o<0){const w=s/(s-o);H[m]=G[l]+(G[q]-G[l])*w;H[m+1]=G[l+1]+(G[q+1]-G[l+1])*w;H[m+2]=G[l+2]+(G[q+2]-G[l+2])*w;m+=3;if(!(s<0)){H[m]=G[q];H[m+1]=G[q+1];H[m+2]=G[q+2];m+=3}}
          l=q;s=o}}
      n=m/3;const g=G;G=H;H=g}
    const px=NA[x*3],py=NA[x*3+1],pz=NA[x*3+2],E=S.k[x]-(px*tx+py*ty+pz*tz);let N=null;
    for(let A=0;A<n;A++){const Q=px*G[A*3]+py*G[A*3+1]+pz*G[A*3+2]+E;if(Q<=maxD&&Q<=1e-6){N=N||new L(px,py,pz);res.push({point:new L(G[A*3],G[A*3+1],G[A*3+2]),normal:N,depth:Q})}}};
  /* the iterative solver on flat numbers instead of a dozen small objects per equation; the inertia product is constant during a solve and is taken once */
  let Q=new Float64Array(0),BI=new Int32Array(0),FL=new Uint8Array(0),BV=new Float64Array(0);const ST=26;
  const solve=(eq,bd,lam,Bs,invC,iters,tol)=>{const a=eq.length,c=bd.length;if(Q.length<a*ST){Q=new Float64Array(a*ST*2);BI=new Int32Array(a*4);FL=new Uint8Array(a*2)}if(BV.length<c*6)BV=new Float64Array(c*12);
    for(let M=0;M<c*6;M++)BV[M]=0;for(let M=0;M<c;M++)bd[M].tqi=M*6;
    for(let M=0;M<a;M++){const T=eq[M],k=M*ST,A=T.jacobianElementA,B=T.jacobianElementB,s=A.spatial,r=A.rotational,t=B.spatial,q=B.rotational,I=T.bi.invInertiaWorldSolve.elements,J=T.bj.invInertiaWorldSolve.elements;
      Q[k]=s.x;Q[k+1]=s.y;Q[k+2]=s.z;Q[k+3]=r.x;Q[k+4]=r.y;Q[k+5]=r.z;Q[k+6]=t.x;Q[k+7]=t.y;Q[k+8]=t.z;Q[k+9]=q.x;Q[k+10]=q.y;Q[k+11]=q.z;
      Q[k+12]=I[0]*r.x+I[1]*r.y+I[2]*r.z;Q[k+13]=I[3]*r.x+I[4]*r.y+I[5]*r.z;Q[k+14]=I[6]*r.x+I[7]*r.y+I[8]*r.z;
      Q[k+15]=J[0]*q.x+J[1]*q.y+J[2]*q.z;Q[k+16]=J[3]*q.x+J[4]*q.y+J[5]*q.z;Q[k+17]=J[6]*q.x+J[7]*q.y+J[8]*q.z;
      Q[k+18]=T.bi.invMassSolve;Q[k+19]=T.bj.invMassSolve;Q[k+20]=T.eps;Q[k+21]=T.minForce;Q[k+22]=T.maxForce;Q[k+23]=Bs[M];Q[k+24]=invC[M];Q[k+25]=0;BI[M*2]=T.bi.tqi;BI[M*2+1]=T.bj.tqi;FL[M]=(Q[k+18]!==0||Q[k+12]!==0||Q[k+13]!==0||Q[k+14]!==0?1:0)|(Q[k+19]!==0||Q[k+15]!==0||Q[k+16]!==0||Q[k+17]!==0?2:0)}
    let n=0;for(;n!==iters;n++){let p=0;
      for(let M=0,k=0;M<a;M++,k+=ST){const i=BI[M*2],j=BI[M*2+1],m=Q[k+25],lo=Q[k+21],hi=Q[k+22];
        /* a body that cannot move (floor, wall, sleeping coin) stays at zero: its half is left out */
        const fl=FL[M];let _=0;
        if(fl&1)_=BV[i]*Q[k]+BV[i+1]*Q[k+1]+BV[i+2]*Q[k+2]+(BV[i+3]*Q[k+3]+BV[i+4]*Q[k+4]+BV[i+5]*Q[k+5]);
        if(fl&2)_+=BV[j]*Q[k+6]+BV[j+1]*Q[k+7]+BV[j+2]*Q[k+8]+(BV[j+3]*Q[k+9]+BV[j+4]*Q[k+10]+BV[j+5]*Q[k+11]);
        let f=Q[k+24]*(Q[k+23]-_-Q[k+20]*m);if(m+f<lo)f=lo-m;else if(m+f>hi)f=hi-m;Q[k+25]+=f;p+=f>0?f:-f;
        if(fl&1){const e=Q[k+18]*f;BV[i]+=e*Q[k];BV[i+1]+=e*Q[k+1];BV[i+2]+=e*Q[k+2];BV[i+3]+=f*Q[k+12];BV[i+4]+=f*Q[k+13];BV[i+5]+=f*Q[k+14]}
        if(fl&2){const e=Q[k+19]*f;BV[j]+=e*Q[k+6];BV[j+1]+=e*Q[k+7];BV[j+2]+=e*Q[k+8];BV[j+3]+=f*Q[k+15];BV[j+4]+=f*Q[k+16];BV[j+5]+=f*Q[k+17]}}
      if(p*p<tol)break}
    for(let M=0;M<c;M++){const T=bd[M],k=M*6;T.vlambda.set(BV[k],BV[k+1],BV[k+2]);T.wlambda.set(BV[k+3],BV[k+4],BV[k+5])}
    for(let M=0;M<a;M++)lam[M]=Q[M*ST+25];return n};
  return{sat,clip,solve,ok:(a,b)=>shape(a)!==null&&shape(b)!==null}})();'''

LIB = r'''var tqAt=-1e9;addEventListener("scroll",()=>{tqAt=performance.now()},{passive:!0});
/* let the browser breathe between two pieces of work; a message, because chained timers are clamped to 4 ms */
var tqMc=new MessageChannel,tqMq=[];tqMc.port1.onmessage=()=>tqMq.shift()();var tqTick=()=>new Promise(r=>{tqMq.push(r);tqMc.port2.postMessage(0)});
/* nothing heavy before the first paint of the text */
var tqPaint=new Promise(r=>{requestAnimationFrame(()=>setTimeout(r,0));setTimeout(r,400)});
/* one small background job at a time: in the idle part of a frame if enough of it is left, held back a little while the page is being scrolled and altogether while things fly */
var tqBusy=0,tqIdle=()=>new Promise(r=>{let k=0,w=0,ask=()=>window.requestIdleCallback?requestIdleCallback(f,{timeout:400}):setTimeout(f,15),f=d=>{if(performance.now()<tqBusy)setTimeout(ask,150);else if(performance.now()-tqAt<160&&!w++)setTimeout(ask,120);else if(d&&!d.didTimeout&&d.timeRemaining()<4&&k++<6)ask();else r()};ask()});
/* the lower scenes wait for the first screen, unless they are close to the window already */
var tqGo,tqStage=new Promise(r=>{tqGo=r;setTimeout(r,12e3)}),tqGo2,tqReel=new Promise(r=>{tqGo2=r;setTimeout(r,16e3)});
var tqNear=(el,after,margin)=>{let n=0,p=new Promise(r=>{let o=new IntersectionObserver(e=>{if(e[e.length-1].isIntersecting)n=1,o.disconnect(),r()},{rootMargin:margin});o.observe(el)}),f=()=>n?tqTick():Promise.race([tqIdle(),p]);f.go=Promise.race([p,after]);return f};
/* compile in the driver's own threads, then read the uniform tables one program at a time, so that no frame waits for a shader; a job is [object, camera, target, scene with the lights]. The page's own part (building the shader text) is cut into pieces of a few milliseconds */
var tqWarm=async(r,jobs,step=tqTick)=>{let w=new Set,t0=performance.now();for(let [o,c,t,s] of jobs){let L=[];o.traverse(k=>{k.material&&L.push(k)});for(let k of L){if(performance.now()-t0>4)await step(),t0=performance.now();let a=r.getRenderTarget();r.setRenderTarget(t||null);r.compile(k,c,s||o).forEach(m=>w.add(m));r.setRenderTarget(a)}}
  for(;[...w].some(m=>{let p=r.properties.get(m).currentProgram;return p&&!p.isReady()});)await new Promise(z=>setTimeout(z,10));
  for(let p of [...r.info.programs]){await step();p.getUniforms();p.getAttributes()}};
/* the environment file (EXR) is decoded in a background thread by the loader's own functions, handed over as text; on the main thread it took 60-150 ms in one piece, twice */
var tqHdr={},tqExr=b=>new Promise((y,n)=>{let F={El,hR,Is,lR,oR,a0,rR,fh,o0,Rs,bM,wM,zt,Ms},T={aR,iR,sR,eR,Gy,Yy,nR,Wy,l0,yr,ri,In,Qt,si,Pr,ki,gn},
    s=Object.keys(F).map(k=>"var "+k+"="+F[k]).join(";\n")+";\nvar fs=Uint8Array,Ml=Uint16Array,pt=()=>{},P=({"+fd.prototype.parse+"}).parse;onmessage=e=>{Object.assign(self,e.data.T);let r=P.call({type:ri,outputFormat:In,part:0},e.data.b);postMessage({width:r.width,height:r.height,format:r.format,type:r.type,data:r.data},[r.data.buffer])}",
    u=URL.createObjectURL(new Blob([s],{type:"text/javascript"})),w=new Worker(u),z=()=>{w.terminate();URL.revokeObjectURL(u)};w.onmessage=e=>{z();y(e.data)};w.onerror=e=>{z();n(e)};w.postMessage({b,T})}).catch(()=>new fd().parse(b));
/* the prefilter of the environment, level by level */
var tqGgx=async(r,o,a,step)=>{for(let s=1;s<o._lodMeshes.length;s++){await step();let c=r.autoClear;r.autoClear=!1;o._applyGGXFilter(a,s-1,s);r.autoClear=c;r.setRenderTarget(null)}a.scissorTest=!1,xl(a,0,0,a.width,a.height)};
/* the studio room around the coins with numbers, same calls as fromScene, shaders ahead and one step at a time */
var tqRoom=async(r,l,step)=>{let o=new mo(r);o._setSize(256);let a=o._allocateTargets(),c=new yn(90,1,.1,100),q=x=>new qt(o._lodMeshes[0].geometry,x);a.depthBuffer=!0;o._backgroundBox=new qt(new Ws,new ti({name:"PMREM.Background",side:ii,depthWrite:!1,depthTest:!1}));
  await tqWarm(r,[[o._backgroundBox,c,a],[l,c,a],[q(o._blurMaterial),lh,a],[q(o._ggxMaterial),lh,a]],step).catch(()=>{});await step();o._sceneToCubeUV(l,.1,100,a,WT);r.setRenderTarget(null);await step();o._blur(a,0,0,.02);await tqGgx(r,o,a,step);o.dispose();return a.texture};
/* the reel is one scroll away: its files start to travel as soon as the first screen has all of its own */
var tqSoon=()=>{$y("glb_reelframe").catch(()=>{});A0.forEach(c=>jy("game_"+String(c).padStart(2,"0")))};
/* textures go to the graphics card one by one, before the frame that needs them */
var tqUp=async(r,list,step=tqTick)=>{for(let t of new Set(list))t&&(await step(),r.initTexture(t))};
var tqMaps=o=>{let l=[];o.traverse(m=>{let k=m.material;if(k)for(let q in k)k[q]&&k[q].isTexture&&l.push(k[q])});return l};
/* the models are drawn double-sided although most of them are closed: side 1 = the outside is made of front faces, -1 = of back faces. Only the hidden side is dropped, the shader stays the same */
var tqSide=(m,v)=>{m.onBeforeRender=(a,b,c,d,k)=>{k.tqC=v};m.onBeforeShadow=(a,b,c,d,e,k)=>{k.tqC=v}},tqSides={BombBody:1,CoinLow:-1,CoinMarkLow:1,Seven:1,CoinBody:-1,CoinMark:1,CoinBeads:1,Lever:1,LeverBase:-1,ReelFrame:1,ReelLip:1,Rivets:1};
/* is the pointer over the bomb: a ray through the ball that fits inside the closed body has certainly hit it, no need to try 25 000 triangles on every move of the mouse */
var tqV=new K,tqBall=(ray,m,r)=>{let e=m.matrixWorld.elements,s=r*Math.min(Math.hypot(e[0],e[1],e[2]),Math.hypot(e[4],e[5],e[6]),Math.hypot(e[8],e[9],e[10]));return ray.distanceSqToPoint(tqV.set(e[12],e[13],e[14]))<s*s};
/* the open mobile menu covers the whole window: the scenes go on living but are not painted */
var tqCov=()=>ca&&performance.now()-tqMenu>900,tqMenu=0;
/* true if anything moved by more than a hundredth of a pixel since the last painted frame */
var tqMoved=(a,b)=>{let y=a.length!==b.length;for(let i=0;i<b.length;i++)Math.abs(a[i]-b[i])>1e-5&&(y=!0);if(y){a.length=b.length;for(let i=0;i<b.length;i++)a[i]=b[i]}return y};
/* the physics engine is cold code: the first blast ran it in the interpreter, right in the frame of the explosion. A small pile is thrown in memory while the models travel; its contact objects stay in the engine's pool */
var tqJit=async step=>{let w=new Fd({gravity:new L(0,-24,0)}),S=[new xh(.36,.36,.056,14),new xh(.24,.09,.315,8),new Nl(new L(.3,.4,.1))],B=[],f=new It({mass:0,shape:new Nd}),k=new It({mass:0,shape:new Ld(1.5),type:It.KINEMATIC});w.allowSleep=!0,w.broadphase=new Md(w),w.solver.iterations=8,f.quaternion.setFromEuler(-Math.PI/2,0,0),k.collisionResponse=!1,w.addBody(f),w.addBody(k),k.position.set(0,1,0);
  for(let i=0;i<16;i++){let b=new It({mass:1,shape:S[i%7===3?1:i%7===5?2:0],sleepSpeedLimit:.25,sleepTimeLimit:.6,linearDamping:.04,angularDamping:.06});w.addBody(b),B.push(b)}
  for(let r=0;r<2;r++){B.forEach((b,i)=>{let a=i*2.4,q=.25+.05*i;b.position.set(Math.cos(a)*q,1.2+Math.sin(a)*q,Math.sin(i)*.5),b.quaternion.setFromEuler(i,i*2,i*3),b.velocity.set(Math.cos(a)*6,Math.sin(a)*4,0),b.angularVelocity.set(i%5*4-8,i%3*6-6,3),b.wakeUp()});for(let i=0;i<10;i++){await step();w.step(1/60,1/60,1)}}
  for(let i=0;i<8;i++){await step();for(let j=0;j<75;j++)CI.push(new Ll(f,k)),RI.push(new Rd(f,k,1),new Rd(f,k,1))}};
/* glass that finds its place in a buffer that holds only the lower part of the screen */
var tqGem=(y,o)=>{let m=new Kn(o);m.onBeforeCompile=s=>{s.uniforms.tqY=y;s.fragmentShader="uniform float tqY;\n"+s.fragmentShader.replace("#include <transmission_pars_fragment>",$E.replace("fragCoord.xy, lod","vec2( fragCoord.x, fragCoord.y * tqY ), lod"))};return m};'''


class Page:
    def __init__(self):
        self.path = os.path.join(SITE, 'index.html')
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{tag}: anchor found {n} times: {old[:90]}'
        self.s = self.s.replace(old, new)


def images(glb):
    """name -> webp bytes of every texture in a .glb"""
    b = open(glb, 'rb').read()
    n = struct.unpack('<I', b[12:16])[0]
    j, body = json.loads(b[20:20 + n]), b[28 + n:]
    out = {}
    for im in j['images']:
        v = j['bufferViews'][im['bufferView']]
        out[im['name']] = body[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']]
    return out


def smaller(data, size, colour):
    """exactly the mip level the graphics card would have made itself: 2x2 averages, colour in linear light"""
    a = np.asarray(Image.open(io.BytesIO(data)).convert('RGB')).astype(np.float64)
    if colour:
        a = a / 255
        a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
    while a.shape[0] > size:
        a = (a[0::2, 0::2] + a[1::2, 0::2] + a[0::2, 1::2] + a[1::2, 1::2]) / 4
    if colour:
        a = 255 * np.where(a <= .0031308, a * 12.92, 1.055 * np.maximum(a, 0) ** (1 / 2.4) - .055)
    o = io.BytesIO()
    Image.fromarray(np.clip(np.rint(a), 0, 255).astype(np.uint8)).save(o, 'WEBP', method=6, lossless=True)
    return o.getvalue()


def model(src, tex=None, **plan):
    """a lossless selection from a packed model; tex: texture name -> new bytes. New content, new file name"""
    with tempfile.TemporaryDirectory() as d:
        js, out = os.path.join(d, 'r.js'), os.path.join(d, 'o.glb')
        open(js, 'w').write(REPACK)
        plan['v'] = 0
        plan['images'] = {}
        for k, v in (tex or {}).items():
            f = os.path.join(d, f'{len(plan["images"])}.webp')
            open(f, 'wb').write(v)
            plan['images'][k] = f
        subprocess.run(['node', js, src, out, MESHOPT, json.dumps(plan)], check=True)
        data = open(out, 'rb').read()
    new = 'x/' + hashlib.sha1(data).hexdigest()[:12] + '.glb'
    open(os.path.join(SITE, new), 'wb').write(data)
    return new


def models():
    x = os.path.join(SITE, 'x')
    bomb, loot = os.path.join(x, 'f7127d525ce8.glb'), os.path.join(x, '491cd83183e3.glb')
    B, L = images(bomb), images(loot)
    s = lambda src, name, size: {name: smaller(src[name], size, '_base' in name)}
    hero = dict(nodes=['CoinLow', 'CoinMarkLow', 'Dynamite', 'Gem', 'Seven'], bare=['Tape', 'SevenRed', 'SevenGold', 'CoinFrost.001'],
                solid=[['CoinLow', 'CoinMarkLow']], margin=.003)
    out = dict(
        # the fuse is a thin tube: even the largest display shows its 1024 map four times smaller
        bomb=model(bomb, s(B, 'bomb_fuse_normal', 256)),
        loot=model(loot, **hero),
        big=model(loot, nodes=['CoinBody', 'CoinMark', 'CoinBeads'], bare=['CoinBead', 'CoinFrost'], plain=['CoinGold'],
                  solid=[['CoinBody', 'CoinMark', 'CoinBeads']], margin=.003),
        # phones up to 600 px wide: every map from the most detailed level such a screen can reach (worked out from the texel
        # density of every triangle at the nearest point), stored without loss
        bomb_p=model(bomb, {**s(B, 'bomb_body_normal', 512), **s(B, 'bomb_body_metal-bomb_body_rough', 512), **s(B, 'bomb_body_base', 1024),
                            **s(B, 'bomb_collar_normal', 128), **s(B, 'bomb_collar_metal-bomb_collar_rough', 128),
                            **s(B, 'bomb_fuse_normal', 64), **s(B, 'bomb_fuse_rough', 64), **s(B, 'bomb_fuse_base', 256)}),
        loot_p=model(loot, {**s(L, 'coin_base', 768), **s(L, 'coin_rough', 384), **s(L, 'coin_normal', 384),
                            **s(L, 'dyn_base', 256), **s(L, 'dyn_rough', 256), **s(L, 'dyn_normal', 256)}, **hero))
    os.remove(bomb)
    os.remove(loot)
    return out


def main():
    p = Page(); r = p.rep
    m = models()
    # ---- files
    phone, desk = '(max-width:599.98px) and (max-device-width:599px)', '(min-width:600px), (min-device-width:600px)'
    pl = lambda f, q: f'<link rel="preload" as="fetch" crossorigin href="{f}" media="{q}">'
    r('<link rel="preload" as="fetch" crossorigin href="x/f7127d525ce8.glb"><link rel="preload" as="fetch" crossorigin href="x/491cd83183e3.glb">',
      pl(m['bomb'], desk) + pl(m['loot'], desk) + pl(m['bomb_p'], phone) + pl(m['loot_p'], phone), 'L2 first screen only')
    r('"glb_bomb": "x/f7127d525ce8.glb", "glb_loot": "x/491cd83183e3.glb",', f'"glb_bomb": "{m["bomb"]}", "glb_loot": "{m["loot"]}", "glb_big": "{m["big"]}",', 'L2 names')
    r('};window.__GAMES=', '};matchMedia("%s").matches&&(__A.glb_bomb="%s",__A.glb_loot="%s");window.__GAMES=' % (phone, m['bomb_p'], m['loot_p']), 'L3 phone textures')

    # ---- physics
    r('findSeparatingAxis(e,t,n,i,s,o,a,l){let c=new L', 'findSeparatingAxis(e,t,n,i,s,o,a,l){if(!a&&!l&&tqP.ok(this,e))return tqP.sat(this,e,t,n,i,s,o);let c=new L', 'P1 separating axis')
    r('clipAgainstHull(e,t,n,i,s,o,a,l,c){let h=new L', 'clipAgainstHull(e,t,n,i,s,o,a,l,c){if(a===-100&&tqP.ok(this,n)){tqP.clip(this,n,e,t,i,s,o,l,c);return}let h=new L', 'P1 contact points')
    r('if(a!==0){for(let M=0;M!==c;M++){let T=l[M],w=T.vlambda,R=T.wlambda;w.set(0,0,0),R.set(0,0,0)}for(n=0;n!==i;n++){p=0;for(let M=0;M!==a;M++){let T=o[M];f=x[M],u=g[M],m=A[M],_=T.computeGWlambda(),d=u*(f-_-T.eps*m),m+d<T.minForce?d=T.minForce-m:m+d>T.maxForce&&(d=T.maxForce-m),A[M]+=d,p+=d>0?d:-d,T.addToWlambda(d)}if(p*p<s)break}',
      'if(a!==0){n=tqP.solve(o,l,A,x,g,i,s);', 'P1 solver')
    r('planeConvex(e,t,n,i,s,o,a,l,c,h,f){let u=lI,d=cI;d.set(0,0,1),s.vmult(d,d);let p=0,_=hI;', 'planeConvex(e,t,n,i,s,o,a,l,c,h,f){let u=lI,d=cI;d.set(0,0,1),s.vmult(d,d);let p=0,_=hI;i.vsub(n,_);if(d.dot(_)>t.boundingSphereRadius+1e-6)return;', 'P1 walls')
    r(',this.bodyOverlapKeeper.set(H.id,G.id),this.shapeOverlapKeeper.set(W.id,Q.id)}', '}', 'P1 lists that only feed begin/end contact events, which nobody listens to')
    r('function NI(){', PHYS + '\n' + LIB + '\nfunction NI(){', 'helpers')

    # ---- renderer
    r('function Me(Y,se){Y.side===Ui?Pe(r.CULL_FACE):ae(r.CULL_FACE);', 'function Me(Y,se){Y.side===Ui?Y.tqC?Ge(Y.tqC>0?Um:yx):Pe(r.CULL_FACE):Ge(Um);', 'G1 drop the hidden side of closed models')
    r('if(M.state.transmissionRenderTarget[N.id]===void 0){let le=_t.has("EXT_color_buffer_half_float")||_t.has("EXT_color_buffer_float");M.state.transmissionRenderTarget[N.id]=new Fi(1,1,{generateMipmaps:!0,type:le?ri:zi,minFilter:hs,samples:Math.max(4,V.samples),stencilBuffer:s,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:Ot.workingColorSpace})}let F=M.state.transmissionRenderTarget[N.id],ee=N.viewport||re;F.setSize(ee.z*I.transmissionResolutionScale,ee.w*I.transmissionResolutionScale);',
      'let tq=I.tqB,ee=N.viewport||re,sl=M.state.transmissionRenderTarget,F;if(tq){tq.h>0?(F=tq.band||(tq.band=tqRT()),F.setSize(ee.z,tq.h),F.viewport.set(0,0,ee.z,ee.w),tq.y.value=ee.w/tq.h):(F=tq.full||(tq.full=tqRT()),F.setSize(ee.z,ee.w),tq.y.value=1);sl[N.id]=F}else F=sl[N.id]||(sl[N.id]=tqRT()),F.setSize(ee.z*I.transmissionResolutionScale,ee.w*I.transmissionResolutionScale);', 'G2 the picture behind the glass only where glass is')
    r('function Ke(v,E,P,N){', 'function tqRT(){let le=_t.has("EXT_color_buffer_half_float")||_t.has("EXT_color_buffer_float");return new Fi(1,1,{generateMipmaps:!0,type:le?ri:zi,minFilter:hs,samples:Math.max(4,V.samples),stencilBuffer:s,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:Ot.workingColorSpace})}'
      'this.tqPre=(k,h)=>{let F=I.tqB[k]||(I.tqB[k]=tqRT());F.setSize(re.z,h||re.w);I.initRenderTarget(F)};function Ke(v,E,P,N){', 'G2 buffers')
    r('gt(v,P,N),ce.updateMultisampleRenderTarget(F)', 'gt(tq&&tq.skip?v.filter(q=>!tq.skip.includes(q.object)):v,P,N),ce.updateMultisampleRenderTarget(F)', 'G2 the bomb is not behind the glass')
    r('n.setPixelRatio(Math.min(window.devicePixelRatio||1,window.innerWidth<760?1.5:1.75)),', 'n.debug.checkShaderErrors=!1,n.setPixelRatio(Math.min(window.devicePixelRatio||1,window.innerWidth<760?1.5:1.75)),', 'S1 no status query')
    r('e(l,a/1e3),n=requestAnimationFrame(s)', 'e(l,a/1e3,!tqCov()),n=requestAnimationFrame(s)', 'D1 nothing is painted under the open menu')
    r('ca=!ca,I0.setAttribute("aria-expanded",ca)', 'ca=!ca,tqMenu=performance.now(),I0.setAttribute("aria-expanded",ca)', 'D1 menu clock')
    r('async function pd(r,e="hdr_studio"){let t=await $y(e),i=new fd().parse(t),s=', 'async function pd(r,e="hdr_studio",step=tqTick){let t=tqHdr[e]||(tqHdr[e]=$y(e).then(tqExr)),o=new mo(r);o._setSize(128);let a=o._allocateTargets();o._equirectMaterial=hy();let w=tqWarm(r,[o._equirectMaterial,o._ggxMaterial].map(z=>[new qt(o._lodMeshes[0].geometry,z),lh,a]),step).catch(()=>{}),i=await t,s=', 'S2 environment decoded once, in a background thread; its shaders ahead')
    r('s.needsUpdate=!0;let o=new mo(r),a=o.fromEquirectangular(s);return o.dispose(),s.dispose(),a.texture}', 's.needsUpdate=!0;await w;await step();if(i.width===512)o._textureToCubeUV(s,a),r.setRenderTarget(null),await tqGgx(r,o,a,step);else a=o.fromEquirectangular(s);return o.dispose(),s.dispose(),a.texture}', 'S2 prefilter in steps')
    r('function jy(r){return new Promise(e=>{', 'var tqI={};function jy(r){return tqI[r]||(tqI[r]=new Promise(e=>{', 'L1 one image per cover')
    r('let t=new Image;t.onload=()=>e(t),t.onerror=()=>e(null),t.src=Js[r]})}', 'let t=new Image;t.onload=()=>t.decode().then(()=>e(t),()=>e(t)),t.onerror=()=>e(null),t.src=Js[r]}))}', 'L1 end; decoded before it is drawn, not while')

    # ---- first screen
    r('i=Cl(e,{shadows:!0}),s=new ws,o=await pd(i,"hdr_studio");', 'i=(await tqPaint,$y("glb_bomb"),$y("glb_loot"),Cl(e,{shadows:!0})),s=new ws,o=await pd(i,"hdr_studio");i.tqB={h:0,y:{value:1}};', 'S1 text first, then the scene')
    r('A.traverse(pe=>pe.isMesh&&T.push(pe));', 'A.traverse(pe=>pe.isMesh&&(T.push(pe),tqSide(pe,tqSides[pe.name]||0)));', 'G1 bomb')
    r('s.add(Be),H.push(Be)}let G=await oa("glb_loot"),', 's.add(Be),H.push(Be)}let RT=new Fi(1,1,{type:ri}),W0=(async()=>{await tqWarm(i,[[s,a],[A,a,RT,s]]);await tqUp(i,tqMaps(s))})().catch(()=>{}),G=await oa("glb_loot");tqSoon();G.scene.getObjectByName("CoinLow").material.map.anisotropy=8;let ', 'S1 compile the bomb while the rest travels')
    r('function Le(pe,Be,Je,Ke,gt){let vt=Be.map(Ht=>{let nn=new Mr(Ht.geo,Ht.mat,Ke);return nn.castShadow=!0,nn.receiveShadow=!0,nn.frustumCulled=!1,nn.count=0,',
      'function Le(pe,Be,Je,Ke,gt,sd=[]){let m0,s0,gf=gt;gt=()=>s0||(s0=gf());let vt=Be.map((Ht,q0)=>{let nn=new Mr(Ht.geo,Ht.mat,Ke);return m0?nn.instanceMatrix=m0:m0=nn.instanceMatrix,tqSide(nn,sd[q0]||0),nn.visible=!1,nn.boundingSphere=new Oi,nn.castShadow=!0,nn.receiveShadow=!0,nn.frustumCulled=!1,nn.count=0,', 'G3 one matrix buffer and one shape per kind, nothing drawn before the first blast')
    r('let st=Pe.map(pe=>new Kn({', 'let st=Pe.map(pe=>tqGem(i.tqB.y,{', 'G2 glass')
    r('()=>new xh(Re,Re,.156*Re,14))', '()=>new xh(Re,Re,.156*Re,14),[-1,1])', 'G1 coins')
    r('()=>new Nl(Ge(Me,Ze)))', '()=>new Nl(Ge(Me,Ze)),[1,1])', 'G1 sevens')
    r('()=>new Nl(Ge(Z,rt)))', '()=>new Nl(Ge(Z,rt)),[-1,0])', 'G1 dynamite')
    r('pe.meshes.forEach(ln=>{ln.count=Math.max(ln.count,Ke+1)})}', 'pe.meshes.forEach(ln=>{ln.count=Math.max(ln.count,Ke+1),ln.visible=!0}),tqD=!0}', 'G3 visible once thrown')
    r('function Oe(){let pe=r.clientWidth,Be=r.clientHeight;i.setSize(pe,Be,!1),', 'let sw=0,sh=0;function Oe(){let pe=r.clientWidth,Be=r.clientHeight;(pe!==sw||Be!==sh)&&i.setSize(sw=pe,sh=Be,!1),', 'D2 buffers only on a real change of size')
    r('function se(pe){if(J||!b.visible)return;J=!0,qe();', 'function se(pe){if(J||!b.visible)return;J=!0;if(!Kt){J=!1;return}tqBusy=performance.now()+2300,i.tqPre("full"),tqN=0,qe();', 'G2 full buffer is back before the blast')
    r('pn=new Et,Rt=new gi,jt=new K,vn=new K,Zt=new K,Kt=!1;Rl(r,', '''pn=new Et,Rt=new gi,jt=new K,vn=new K,Zt=new K,Kt=!1,tqD=!0,tqS=-1,tqN=0,gemR=.6,bandH=()=>4*Math.ceil(i.domElement.height*.3/4);
/* the glass shows what is behind it: how high on the screen can that be. A sample lands at most .49 from the middle of a gem (every facet, 20 000 random turns) */
let tqGlass=()=>{let q=i.tqB,n=0,k=a.projectionMatrix.elements[5]/2,H0=i.domElement.height;a.updateMatrixWorld();for(let t of mt)for(let y of t.bodies)jt.set(y.position.x,y.position.y,y.position.z).applyMatrix4(a.matrixWorldInverse),n=Math.max(n,.5-(k*jt.y+k*gemR)/jt.z);
  if(!n)return;n+=8/H0;tqN=n<.3?tqN+1:0;q.h=tqN>20?bandH():0;tqN===140&&q.full&&(q.full.dispose(),q.full=null);
  jt.set(0,-.3,0).applyEuler(S.rotation).multiply(b.scale).add(b.position).applyMatrix4(a.matrixWorldInverse);q.skip=.5-(k*jt.y-k*1.04*Math.max(b.scale.x,b.scale.y))/jt.z>n?T:null};
/* one hidden frame with a piece of everything: vertex buffers, shadow shaders and driver states are made before the first real frame */
await(async()=>{await W0;let dm=new nf;dm.side=Ui;dm.map=T[0].material.map;let di=new Mr(Q[0].geo,dm,1);await tqWarm(i,[[s,a],...$e.filter(q=>q.kind!=="gem").flatMap(q=>q.meshes).map(q=>[q,a,RT,s]),[new qt(T[0].geometry,dm),h.shadow.camera,RT,s],[di,h.shadow.camera,RT,s]]);await tqUp(i,tqMaps(s));
$e.forEach(q=>{q.meshes[0].setMatrixAt(0,pn.makeTranslation(0,1e4,0)),q.meshes[0].instanceMatrix.needsUpdate=!0,q.meshes.forEach(y=>{y.count=1,y.visible=!0})});I[0].visible=!0;i.render(s,a),i.clear(),i.tqPre("band",bandH()),Ln&&i.tqB.full&&(i.tqB.full.dispose(),i.tqB.full=null)})().catch(q=>console.warn("warm-up",q));
I[0].visible=!1;$e.forEach(q=>q.meshes.forEach(y=>{y.count=0,y.visible=!1}));RT.dispose();
Rl(r,''', 'S1 warm-up')
    r('je.step(1/60,pe,3);for(let Ke of $e){for(', 'je.step(1/60,pe,3);if(tqD||je.stepnumber!==tqS){tqD=!1,tqS=je.stepnumber;for(let Ke of $e){if(!Ke.bodies.length)continue;for(', 'G3 matrices only after a step')
    r('pn.compose(jt,Rt,vn);for(let lt of Ke.meshes)lt.setMatrixAt(gt,pn)}for(let gt of Ke.meshes)gt.instanceMatrix.needsUpdate=!0}a.position.copy(l),', 'pn.compose(jt,Rt,vn),Ke.meshes[0].setMatrixAt(gt,pn)}Ke.meshes[0].instanceMatrix.needsUpdate=!0}}a.position.copy(l),', 'G3 one upload')
    r('ye.a*=.88),a.lookAt(c),Je&&i.render(s,a)}),', 'ye.a*=.88),a.lookAt(c),Je&&(B.visible=B.material.opacity>0,z.visible=z.material.opacity>0,H.forEach(q=>{q.visible=q.material.opacity>0}),tqGlass(),i.render(s,a))}),', 'G4 fully transparent smoke, ring and flash are not painted')

    r('ht=()=>b.visible&&Fe.intersectObjects(T,!1).length>0;', 'ht=()=>b.visible&&(tqBall(Fe.ray,T[0],.965)||Fe.intersectObjects(T,!1).length>0);', 'D4 pointer over the bomb')

    # ---- reel
    r('a=eS(),l=Cl(t),c=new ws;c.environment=await pd(l,"hdr_studio"),', 'a=eS(),NR=tqNear(e,tqStage,"-5% 0px"),l=(await tqPaint,await tqTick(),Cl(t)),c=new ws;await NR.go;c.environment=await pd(l,"hdr_studio",NR),', 'S3 context early, the rest after the first screen')
    r('Me.material.envMapIntensity=2.4)});let b={body:', 'Me.material.envMapIntensity=2.4)});for(let Me of m.children)Me.traverse(Z=>{Z.isMesh&&tqSide(Z,tqSides[Me.name]||0)});let b={body:', 'G1 reel')
    r('async function ES(r){', 'async function ES(r,step){', 'S3 picture sheets')
    r('.fillRect(0,0,s.width,s.height),(await Promise.all(A0.map(c=>jy("game_"+String(c).padStart(2,"0"))))).forEach((c,h)=>{let f=h%4*400+12,', '.fillRect(0,0,s.width,s.height);let L=await Promise.all(A0.map(c=>jy("game_"+String(c).padStart(2,"0"))));for(let h=0;h<L.length;h++){await step();let c=L[h],f=h%4*400+12,', 'S3 picture sheets, one cover at a time')
    r('else o.drawImage(c,f,u,376,250);o.restore()});let l=new Er(s);', 'else o.drawImage(c,f,u,376,250);o.restore()}let l=new Er(s);', 'S3 picture sheets')
    r('I=await ES(!1),U=await ES(!0),', 'I=await ES(!1,NR),U=await ES(!0,NR),', 'S3 picture sheets')
    r('l.setSize(Me,Z,!1),h.aspect=Me/Z,', '(Me!==rw||Z!==rh)&&(l.setSize(rw=Me,rh=Z,!1),last.length=0),h.aspect=Me/Z,', 'D2 reel size')
    r('let tt={w:10,h:6};function Ze(){', 'let tt={w:10,h:6},rw=0,rh=0,last=[];function Ze(){', 'D2 reel size state')
    r('mt=!0}}),Rl(e,(Me,Z,Ge=!0)=>{if(m.updateMatrixWorld(),', 'mt=!0}});await tqWarm(l,[[c,h]],NR);await tqUp(l,[I.tex,U.tex,...tqMaps(c)],NR);await NR();l.render(c,h);let hOn=!1,zl=0;t.addEventListener("webglcontextrestored",()=>{last.length=0});Rl(e,(Me,Z,Ge=!0)=>{Z-zl>.4&&(last.length=0),zl=Z;if(m.updateMatrixWorld(),', 'S3 reel warm-up')
    r('Ve.mat.map=X,Ve.mat.emissiveMap=X,Ve.mat.needsUpdate=!0)', 'Ve.mat.map=X,Ve.mat.emissiveMap=X)', 'G5 both atlases use the same shader')
    r('Ve.mesh.rotation.x=Ve.angle}),g&&mt&&!$e&&!O){', 'Ve.mesh.rotation.x=Ve.angle}),Ge=Ge&&tqMoved(last,[_.rotation.x,_.rotation.y,g?g.rotation.x:0,...D.flatMap(Ve=>[Ve.angle,Ve.mat.map===U.tex?1:0])]),g&&mt&&!$e&&!O){if(!hOn||Ge){hOn=!0;', 'G5 a reel at rest is not painted again')
    r('+46+"px",s.classList.add("on")}else s.classList.remove("on");Ge&&l.render(c,h)})', '+46+"px",s.classList.add("on")}}else hOn=!1,s.classList.remove("on");Ge&&l.render(c,h)})', 'G5 hint')

    # ---- 3x3 slot
    r('{filter:"blur(6px)"},{filter:"blur(0px)",duration:u*.85,ease:"power3.in"}', '{filter:"blur(6px)"},{filter:"blur(0px)",duration:u*.85,ease:"power3.in",clearProps:"filter"}', 'D3 no filter left on the nine strips once they stand')

    # ---- coins with numbers
    r('s=Cl(e),o=new ws,a=new mo(s),l=new Ud,', 'NR=tqNear(r,tqReel,"100% 0px"),s=(await tqPaint,await tqTick(),await tqTick(),Cl(e)),o=new ws,l=(await NR.go,await NR(),new Ud),', 'S3 coins: context early, the rest after the reel')
    r('o.environment=a.fromScene(l,.02).texture,a.dispose(),o.environmentIntensity=1,', 'o.environment=await tqRoom(s,l,NR),o.environmentIntensity=1,', 'S2 room in steps')
    r('u.position.set(600,200,-500),o.add(u);let d=await oa("glb_loot"),p=d.scene.getObjectByName("CoinBody"),', 'u.position.set(600,200,-500),o.add(u);let d=await oa("glb_big"),p=d.scene.getObjectByName("CoinBody");p.material=(await oa("glb_loot")).scene.getObjectByName("CoinLow").material;let ', 'S3 coins after the reel, L2 their model apart')
    r('M.rotation.x=Math.PI/2,b.add(M),o.add(b),{holder:b,', 'M.children.forEach(T=>tqSide(T,tqSides[T.name]||0)),M.rotation.x=Math.PI/2,b.add(M),o.add(b),{holder:b,', 'G1 big coins')
    r('function x(){let b=r.clientWidth,M=r.clientHeight;s.setSize(b,M,!1),', 'let cw=0,ch=0;function x(){let b=r.clientWidth,M=r.clientHeight;(b!==cw||M!==ch)&&s.setSize(cw=b,ch=M,!1),', 'D2 coins size')
    r('Ln?g.forEach((b,M)=>{b.done=!0,t[M].classList.add("lock")}):yt.create({trigger:r,start:"top 70%",once:!0,onEnter:S}),', 'await tqWarm(s,[[o,h]],NR);await tqUp(s,tqMaps(o),NR);await NR();o.traverse(b=>{b.isMesh&&(b.frustumCulled=!1)}),s.render(o,h),o.traverse(b=>{b.isMesh&&(b.frustumCulled=!0)});Ln?g.forEach((b,M)=>{b.done=!0,t[M].classList.add("lock")}):yt.create({trigger:r,start:"top 70%",once:!0,onEnter:S}),', 'S3 coins warm-up, before the fall can start')

    # ---- start
    r('Promise.all([Ol(MS,"hero"),Ol(TS,"reel"),Ol(RS,"coins")]).then(()=>yt.refresh())', 'Promise.all([Ol(MS,"hero").finally(tqGo),Ol(TS,"reel").finally(tqGo2),Ol(RS,"coins")]).then(()=>yt.refresh(!0))', 'S3 order; the measuring after it waits for the end of a scroll')
    r('ct.from(".promo",{y:40,opacity:0,duration:1,delay:.6,ease:"power3.out"})', 'ct.fromTo(".promo",{y:40,opacity:0},{y:0,opacity:1,duration:1,delay:.6,ease:"power3.out"})', 'D5 the promo card arrives at its place')
    r('Ol(CS,"features");', 'tqPaint.then(()=>tqJit(tqIdle)).catch(()=>{});Ol(CS,"features");', 'P2 warm the physics while the models travel')
    open(p.path, 'w', encoding='utf-8').write(p.s)
    print('index.html', os.path.getsize(p.path) // 1024, 'KB')


if __name__ == '__main__':
    main()
