#!/usr/bin/env python3
"""Speed patches for Formula Spin, lp/site/fspin/ (run once on a clean main, from the repo root).
Needs node and meshoptimizer (1.x) for the model step: MESHOPT_DIR=/path/to/node_modules/meshoptimizer

Nothing here changes what is drawn. What was wrong, by size of the waste, and what each patch does:

PHYSICS (the "hold to win" coins)
  P1 one physics step of the full pile cost 5-10 frames of time: 55% of it re-projected 28 vertices on 272 axes for every
     pair of coins, another third walked linked objects in the solver and the face clipper. The three hot functions are
     rewritten on flat arrays; a closed-form bound says which axes can still win, only those are projected in full.
     Same operations in the same order: positions are identical to the last bit (hash of 1200 steps is equal).
  P2 the pile was drawn on every display frame although it only moves at 60 steps a second (every second frame of a 120 Hz
     screen drew the same picture, shadow map included). Now a frame is drawn when a step ran, a coin was added or the size
     changed. 7 meshes per coin became 3 (one per material).
FIRST SCREEN AND THE FOUR PILLARS (one scene)
  G1 the red jewels are glass: for three of them the renderer drew the whole machine a second time, into a second
     full-size 4x multisampled buffer. The first pass already holds exactly that picture, so it is copied at the right moment.
  G2 95 meshes in 7 moving parts: merged to one mesh per material and part, 28 draws.
  G3 the composer alternated between two 4x multisampled half-float buffers and wrote the bloom back into one of them
     (a second multisample write and resolve, with depth). Now one buffer; the bloom is added in the last shader.
  G4 the lever hint's position was written into the page on every frame while the hint was invisible.
START
  S1 shaders were compiled inside the first frame, and the slot and coin shaders inside the first frame of their sections.
     Now all are compiled in the driver's threads while files travel, uniform tables are read one program at a time.
  S2 the 2048x1024 environment was decoded twice (two scenes) with two powers and four float conversions per pixel;
     now once, through a table with the same values. The prefilter runs in small pieces instead of one block.
  S3 textures and the first draw of the lower scenes happen ahead of time, one small job per idle moment.
  S4 every reel cell that was already drawn was redrawn and the 512x4592 strips uploaded again while images decoded.
LOAD
  L1 the 44 covers were requested twice and uploaded 66 times: one <img> and one texture per cover.
  L2 the model carried texture coordinates and tangents for materials that have no texture; removed (lossless, checked
     triangle by triangle). 1385 KB -> 971 KB, with the host's gzip 580 -> 385 KB. The coin model (below the fold) is no
     longer preloaded in front of the first screen's files.
PAGE
  D1 the partnership drum read layout five times per scroll frame, between writes.
  D2 decorative loops (hint arrows, the ring on the vault) ran, one of them repainting on the main thread at every frame,
     while off screen or fully transparent.
  D3 on phones the address bar fires "resize" without changing any size: three WebGL canvases were re-allocated and the
     scratch cards repainted (losing the scratches) in the middle of a scroll. Now only a real change of size does that.
  D4 a scratch card read its canvas back from the graphics card at the end of every stroke; the strokes are now also kept
     in a small ordinary canvas and counted there.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import hashlib, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'lp', 'site', 'fspin')
MESHOPT = os.environ.get('MESHOPT_DIR', '/home/claude/work/node_modules/meshoptimizer')

REPACK = r'''// node repack.js <in.glb> <out.glb> <meshoptimizer dir> <drop.json>
const fs=require('fs');const [,,IN,OUT,DIR,DROP]=process.argv;const D=require(DIR+'/meshopt_decoder.cjs');let E;
const drop=JSON.parse(DROP); // material name -> attributes its shader never reads
(async()=>{E=(await import(require('url').pathToFileURL(DIR+'/index.js'))).MeshoptEncoder;await D.ready;await E.ready;const b=fs.readFileSync(IN);const jl=b.readUInt32LE(12);const j=JSON.parse(b.slice(20,20+jl).toString());const bin=b.slice(20+jl+8);
 const raw=i=>{const e=j.bufferViews[i].extensions.EXT_meshopt_compression,src=new Uint8Array(bin.buffer,bin.byteOffset+(e.byteOffset||0),e.byteLength),t=new Uint8Array(e.count*e.byteStride);
  if(e.mode==='TRIANGLES')D.decodeIndexBuffer(t,e.count,e.byteStride,src);else D.decodeVertexBuffer(t,e.count,e.byteStride,src);return {e,t}}; // attributes stay in their stored (filtered) form: re-encoding is lossless
 const out=[],views=[],acc=[];let off=0,fb=0;const put=(buf,e)=>{while(off%4){out.push(Buffer.alloc(1));off++}views.push({buffer:1,byteOffset:fb,byteLength:e.count*e.byteStride,...(e.mode==='ATTRIBUTES'?{byteStride:e.byteStride,target:34962}:{target:34963}),extensions:{EXT_meshopt_compression:{...e,byteOffset:off,byteLength:buf.length}}});out.push(Buffer.from(buf));off+=buf.length;fb+=e.count*e.byteStride;while(fb%4)fb++;return views.length-1};
 const iv=raw(j.accessors[j.meshes[0].primitives[0].indices].bufferView);const I16=new Uint16Array(iv.t.buffer);let v0=0,v1=0;const idx=[],fix=[];
 for(const m of j.meshes)for(const p of m.primitives){const mat=j.materials[p.material].name;for(const a of drop[mat]||[])delete p.attributes[a];
   const names=Object.keys(p.attributes).sort();const src=names.map(n=>{const a=j.accessors[p.attributes[n]];if((a.byteOffset||0)!==0)throw 'offset';return {a,n,...raw(a.bufferView)}});const cnt=src[0].a.count;
   const ia=j.accessors[p.indices];const ix=I16.subarray((ia.byteOffset||0)/2,(ia.byteOffset||0)/2+ia.count);
   const map=new Map,re=new Int32Array(cnt).fill(-1),keep=[];const ni=new Uint16Array(ia.count);
   for(let k=0;k<ix.length;k++){const v=ix[k];if(re[v]<0){let key='';for(const s of src)key+=Buffer.from(s.t.buffer,v*s.e.byteStride,s.e.byteStride).toString('latin1');let q=map.get(key);if(q===undefined){q=keep.length;map.set(key,q);keep.push(v)}re[v]=q}ni[k]=re[v]}
   v0+=cnt;v1+=keep.length;
   for(const s of src){const st=s.e.byteStride,t=new Uint8Array(keep.length*st);keep.forEach((v,k)=>t.set(s.t.subarray(v*st,v*st+st),k*st));const e={buffer:0,byteStride:st,count:keep.length,mode:'ATTRIBUTES',...(s.e.filter?{filter:s.e.filter}:{})};
     const vb=put(E.encodeVertexBufferLevel(t,keep.length,st,2,0),e);acc.push({...s.a,bufferView:vb,count:keep.length});p.attributes[s.n]=acc.length-1}
   idx.push(ni);fix.push([p,ia])}
 let n=0;for(const x of idx)n+=x.length;const all=new Uint16Array(n);n=0;idx.forEach((x,k)=>{all.set(x,n);acc.push({...fix[k][1],byteOffset:n*2,bufferView:-1});fix[k][0].indices=acc.length-1;n+=x.length});
 const vi=put(E.encodeIndexBuffer(new Uint8Array(all.buffer),n,2),{buffer:0,byteStride:2,count:n,mode:'TRIANGLES'});for(const a of acc)if(a.bufferView===-1)a.bufferView=vi;
 j.accessors=acc;j.bufferViews=views;const body=Buffer.concat(out);const pad=Buffer.alloc((4-body.length%4)%4);const BIN=Buffer.concat([body,pad]);
 j.buffers=[{byteLength:body.length},{byteLength:fb,extensions:{EXT_meshopt_compression:{fallback:true}}}];let js=Buffer.from(JSON.stringify(j));js=Buffer.concat([js,Buffer.alloc((4-js.length%4)%4,32)]);
 const h=Buffer.alloc(20);h.write('glTF',0);h.writeUInt32LE(2,4);h.writeUInt32LE(12+8+js.length+8+BIN.length,8);h.writeUInt32LE(js.length,12);h.write('JSON',16);const h2=Buffer.alloc(8);h2.writeUInt32LE(BIN.length,0);h2.write('BIN\0',4);
 fs.writeFileSync(OUT,Buffer.concat([h,js,h2,BIN]));console.log('vertices',v0,'->',v1,'bytes',b.length,'->',fs.statSync(OUT).size)})().catch(e=>{console.error(e);process.exit(1)});'''

PHYS = r'''var tqP=(()=>{
  /* the coin pile: same arithmetic in the same order as the engine's own code, so every position is identical to the last bit; only the waste is gone */
  const W=new Float64Array(816),LO=new Float64Array(272),EA=new Float64Array(48),EB=new Float64Array(48),PA=new Float64Array(2),PB=new Float64Array(2),NA=new Float64Array(48);
  let G=new Float64Array(192),H=new Float64Array(192);
  const flat=a=>{const r=new Float64Array(a.length*3);a.forEach((v,i)=>{r[i*3]=v.x;r[i*3+1]=v.y;r[i*3+2]=v.z});return r};
  const shape=s=>{if(s.tq)return s.tq;const near=s.faces.map((f,x)=>{const c=[];s.faces.forEach((g,a)=>{a!==x&&g.some(v=>f.indexOf(v)!==-1)&&c.push(a)});return c});
    return s.tq={v:flat(s.vertices),a:flat(s.uniqueAxes),e:flat(s.uniqueEdges),n:flat(s.faceNormals),k:s.faces.map((f,x)=>s.getPlaneConstantOfFace(x)),f:s.faces.map(f=>f.slice()),near,R:s.radiusTop,r:s.radiusTop*Math.cos(Math.PI/s.numSegments),h:s.height/2}};
  const rot=(q,s,n,d,at)=>{const o=q.x,a=q.y,l=q.z,c=q.w;for(let k=0;k<n;k+=3){const x=s[k],y=s[k+1],z=s[k+2],h=c*x+a*z-l*y,e=c*y+l*x-o*z,u=c*z+o*y-a*x,f=-o*x-a*y-l*z;
    d[at+k]=h*c+f*-o+e*-l-u*-a;d[at+k+1]=e*c+f*-a+u*-o-h*-l;d[at+k+2]=u*c+f*-l+h*-a-e*-o}};
  const project=(v,x,y,z,p,q,out)=>{let o=q.x,a=q.y,l=q.z,c=-q.w,h=c*x+a*z-l*y,e=c*y+l*x-o*z,u=c*z+o*y-a*x,f=-o*x-a*y-l*z;
    const ax=h*c+f*-o+e*-l-u*-a,ay=e*c+f*-a+u*-o-h*-l,az=u*c+f*-l+h*-a-e*-o;
    x=0-p.x;y=0-p.y;z=0-p.z;o=-q.x;a=-q.y;l=-q.z;c=q.w;h=c*x+a*z-l*y;e=c*y+l*x-o*z;u=c*z+o*y-a*x;f=-o*x-a*y-l*z;
    const t=(h*c+f*-o+e*-l-u*-a)*ax+(e*c+f*-a+u*-o-h*-l)*ay+(u*c+f*-l+h*-a-e*-o)*az;
    let mx=v[0]*ax+v[1]*ay+v[2]*az,mn=mx;for(let k=3;k<v.length;k+=3){const d=v[k]*ax+v[k+1]*ay+v[k+2]*az;if(d>mx)mx=d;if(d<mn)mn=d}
    mn-=t;mx-=t;if(mn>mx){const s=mn;mn=mx;mx=s}out[0]=mx;out[1]=mn};
  /* separating axis between two coins: a closed-form bound of a 14-sided disc tells which of the 272 axes can still win, only those get the full projection */
  const sat=(sh,pa,qa,pb,qb,out)=>{const S=shape(sh),{R,r,h}=S;rot(qa,S.a,24,W,0);rot(qb,S.a,24,W,24);
    const ax=W[21],ay=W[22],az=W[23],bx=W[45],by=W[46],bz=W[47],dx=pa.x-pb.x,dy=pa.y-pb.y,dz=pa.z-pb.z;let U=1e9;
    const est=(i,x,y,z)=>{const a=x*ax+y*ay+z*az,b=x*bx+y*by+z*bz,d=x*dx+y*dy+z*dz,w=Math.sqrt(Math.max(0,1-a*a))+Math.sqrt(Math.max(0,1-b*b)),t=h*(Math.abs(a)+Math.abs(b))-Math.abs(d),up=R*w+t;if(up<U)U=up;LO[i]=r*w+t;return up<-1e-6};
    for(let i=0;i<16;i++)if(est(i,W[i*3],W[i*3+1],W[i*3+2]))return!1;
    rot(qa,S.e,48,EA,0);rot(qb,S.e,48,EB,0);let i=16;
    for(let g=0;g<48;g+=3){const o=EA[g],a=EA[g+1],l=EA[g+2];for(let b=0;b<48;b+=3,i++){const n=EB[b],e=EB[b+1],s=EB[b+2];let x=a*s-l*e,y=l*n-o*s,z=o*e-a*n;
      if(!(Math.abs(x)>1e-6||Math.abs(y)>1e-6||Math.abs(z)>1e-6)){LO[i]=1e9;continue}
      const m=1/Math.sqrt(x*x+y*y+z*z);x*=m;y*=m;z*=m;W[i*3]=x;W[i*3+1]=y;W[i*3+2]=z;if(est(i,x,y,z))return!1}}
    U+=1e-6;let best=Number.MAX_VALUE,at=-1;
    for(i=0;i<272;i++){if(LO[i]>U)continue;const x=W[i*3],y=W[i*3+1],z=W[i*3+2];project(S.v,x,y,z,pa,qa,PA);project(S.v,x,y,z,pb,qb,PB);
      if(PA[0]<PB[1]||PB[0]<PA[1])return!1;const u=PA[0]-PB[1],f=PB[0]-PA[1],s=u<f?u:f;if(s<best){best=s;at=i}}
    out.x=W[at*3];out.y=W[at*3+1];out.z=W[at*3+2];(pb.x-pa.x)*out.x+(pb.y-pa.y)*out.y+(pb.z-pa.z)*out.z>0&&out.negate(out);return!0};
  /* contact points: the touching face of one coin clipped by the sides of the other */
  const clip=(sh,pa,qa,pb,qb,ax,maxD,res)=>{const S=shape(sh);let d=-1,u=-Number.MAX_VALUE,x=-1,y=Number.MAX_VALUE;const F=S.n.length/3,ex=ax.x,ey=ax.y,ez=ax.z;
    rot(qb,S.n,F*3,NA,0);for(let p=0;p<F;p++){const v=NA[p*3]*ex+NA[p*3+1]*ey+NA[p*3+2]*ez;if(v>u){u=v;d=p}}
    if(d<0)return;const fb=S.f[d];let n=fb.length;for(let p=0;p<n;p++){const k=fb[p]*3;G[p*3]=S.v[k];G[p*3+1]=S.v[k+1];G[p*3+2]=S.v[k+2]}
    rot(qb,G,n*3,G,0);for(let p=0;p<n;p++){G[p*3]+=pb.x;G[p*3+1]+=pb.y;G[p*3+2]+=pb.z}
    rot(qa,S.n,F*3,NA,0);for(let p=0;p<F;p++){const v=NA[p*3]*ex+NA[p*3+1]*ey+NA[p*3+2]*ez;if(v<y){y=v;x=p}}
    if(x<0)return;const T=S.f[x].length,tx=pa.x,ty=pa.y,tz=pa.z;
    for(let A=0;A<T;A++){const I=S.near[x][A],px=NA[I*3],py=NA[I*3+1],pz=NA[I*3+2],O=S.k[I]-(px*tx+py*ty+pz*tz);let m=0;
      if(n>=2){let l=(n-1)*3,s=px*G[l]+py*G[l+1]+pz*G[l+2]+O;
        for(let q=0;q<n*3;q+=3){const o=px*G[q]+py*G[q+1]+pz*G[q+2]+O;
          if(s<0&&o<0){H[m]=G[q];H[m+1]=G[q+1];H[m+2]=G[q+2];m+=3}
          else if(s<0||o<0){const w=s/(s-o);H[m]=G[l]+(G[q]-G[l])*w;H[m+1]=G[l+1]+(G[q+1]-G[l+1])*w;H[m+2]=G[l+2]+(G[q+2]-G[l+2])*w;m+=3;if(!(s<0)){H[m]=G[q];H[m+1]=G[q+1];H[m+2]=G[q+2];m+=3}}
          l=q;s=o}}
      n=m/3;const g=G;G=H;H=g}
    const px=NA[x*3],py=NA[x*3+1],pz=NA[x*3+2],E=S.k[x]-(px*tx+py*ty+pz*tz);let N=null;
    for(let A=0;A<n;A++){const L=px*G[A*3]+py*G[A*3+1]+pz*G[A*3+2]+E;if(L<=maxD&&L<=1e-6){N=N||new C(px,py,pz);res.push({point:new C(G[A*3],G[A*3+1],G[A*3+2]),normal:N,depth:L})}}};
  /* the iterative solver on flat numbers instead of a dozen small objects per equation; the inertia product is constant during a solve and is taken once */
  let Q=new Float64Array(0),BI=new Int32Array(0),BV=new Float64Array(0);const ST=26;
  const solve=(eq,bd,lam,Bs,invC,iters,tol)=>{const a=eq.length,c=bd.length;if(Q.length<a*ST){Q=new Float64Array(a*ST*2);BI=new Int32Array(a*4)}if(BV.length<c*6)BV=new Float64Array(c*12);
    for(let M=0;M<c*6;M++)BV[M]=0;for(let M=0;M<c;M++)bd[M].tqi=M*6;
    for(let M=0;M<a;M++){const T=eq[M],k=M*ST,A=T.jacobianElementA,B=T.jacobianElementB,s=A.spatial,r=A.rotational,t=B.spatial,q=B.rotational,I=T.bi.invInertiaWorldSolve.elements,J=T.bj.invInertiaWorldSolve.elements;
      Q[k]=s.x;Q[k+1]=s.y;Q[k+2]=s.z;Q[k+3]=r.x;Q[k+4]=r.y;Q[k+5]=r.z;Q[k+6]=t.x;Q[k+7]=t.y;Q[k+8]=t.z;Q[k+9]=q.x;Q[k+10]=q.y;Q[k+11]=q.z;
      Q[k+12]=I[0]*r.x+I[1]*r.y+I[2]*r.z;Q[k+13]=I[3]*r.x+I[4]*r.y+I[5]*r.z;Q[k+14]=I[6]*r.x+I[7]*r.y+I[8]*r.z;
      Q[k+15]=J[0]*q.x+J[1]*q.y+J[2]*q.z;Q[k+16]=J[3]*q.x+J[4]*q.y+J[5]*q.z;Q[k+17]=J[6]*q.x+J[7]*q.y+J[8]*q.z;
      Q[k+18]=T.bi.invMassSolve;Q[k+19]=T.bj.invMassSolve;Q[k+20]=T.eps;Q[k+21]=T.minForce;Q[k+22]=T.maxForce;Q[k+23]=Bs[M];Q[k+24]=invC[M];Q[k+25]=0;BI[M*2]=T.bi.tqi;BI[M*2+1]=T.bj.tqi}
    let n=0;for(;n!==iters;n++){let p=0;
      for(let M=0,k=0;M<a;M++,k+=ST){const i=BI[M*2],j=BI[M*2+1],m=Q[k+25],lo=Q[k+21],hi=Q[k+22];
        const _=(BV[i]*Q[k]+BV[i+1]*Q[k+1]+BV[i+2]*Q[k+2]+(BV[i+3]*Q[k+3]+BV[i+4]*Q[k+4]+BV[i+5]*Q[k+5]))+(BV[j]*Q[k+6]+BV[j+1]*Q[k+7]+BV[j+2]*Q[k+8]+(BV[j+3]*Q[k+9]+BV[j+4]*Q[k+10]+BV[j+5]*Q[k+11]));
        let f=Q[k+24]*(Q[k+23]-_-Q[k+20]*m);if(m+f<lo)f=lo-m;else if(m+f>hi)f=hi-m;Q[k+25]+=f;p+=f>0?f:-f;
        let e=Q[k+18]*f;BV[i]+=e*Q[k];BV[i+1]+=e*Q[k+1];BV[i+2]+=e*Q[k+2];BV[i+3]+=f*Q[k+12];BV[i+4]+=f*Q[k+13];BV[i+5]+=f*Q[k+14];
        e=Q[k+19]*f;BV[j]+=e*Q[k+6];BV[j+1]+=e*Q[k+7];BV[j+2]+=e*Q[k+8];BV[j+3]+=f*Q[k+15];BV[j+4]+=f*Q[k+16];BV[j+5]+=f*Q[k+17]}
      if(p*p<tol)break}
    for(let M=0;M<c;M++){const T=bd[M],k=M*6;T.vlambda.set(BV[k],BV[k+1],BV[k+2]);T.wlambda.set(BV[k+3],BV[k+4],BV[k+5])}
    for(let M=0;M<a;M++)lam[M]=Q[M*ST+25];return n};
  const coin=s=>s.numSegments===14&&s.radiusTop===s.radiusBottom;
  return{sat,clip,solve,coin}})();'''

LIB = r'''var tqAt=-1e9;addEventListener("scroll",()=>{tqAt=performance.now()},{passive:!0});
var tqTick=()=>new Promise(r=>setTimeout(r,0));
/* one small background job at a time: in the idle part of a frame and not while the page is being scrolled (but never held longer than 2 s) */
var tqIdle=()=>new Promise(r=>{let k=0,f=()=>{performance.now()-tqAt<160&&k++<15?setTimeout(f,150):r()};window.requestIdleCallback?requestIdleCallback(f,{timeout:500}):setTimeout(f,15)});
var tqGo,tqStage=new Promise(r=>{tqGo=r;setTimeout(r,15e3)});
/* each cover is one <img> for the reels and for the slot wall: one request, one decode */
var tqI={},tqImg=(u,low)=>{let i=tqI[u];if(!i){i=tqI[u]=new Image;i.decoding="async";low&&(i.fetchPriority="low");i.src=u}return i};
var tqT={},tqTex=(u,low)=>{let t=tqT[u];if(!t){t=tqT[u]=new Sn;let i=tqImg(u,low),f=()=>{t.image=i;t.needsUpdate=!0};i.complete&&i.naturalWidth?f():i.addEventListener("load",f,{once:!0})}return t};
/* compile in the driver's own threads, then read the uniform tables one program at a time, so that no frame waits for a shader */
var tqWarm=async(r,jobs,step=tqTick)=>{let w=new Set;for(let [s,c,t,root] of jobs){let a=r.getRenderTarget();r.setRenderTarget(t||null);r.compile(s,c,root||null).forEach(m=>w.add(m));r.setRenderTarget(a)}
  for(;[...w].some(m=>{let p=r.properties.get(m).currentProgram;return p&&!p.isReady()});)await new Promise(z=>setTimeout(z,10));
  for(let p of [...r.info.programs]){await step();p.getUniforms();p.getAttributes()}};
var tqQuad=m=>new Ht(new Yi(2,2),m);
/* a mesh with the attributes the real ones have: enough to build the right program before the model arrives */
var tqProbe=(m,full)=>{let g=new In,a=(k,n)=>g.setAttribute(k,new Pn(new Float32Array(3*n),n));a("position",3);a("normal",3);full&&(a("uv",2),a("tangent",4));return new Ht(g,m)};
var tqNames=n=>({traverse:f=>n.forEach(k=>f({isMesh:!0,material:{name:k}}))});
/* one mesh per material and rigid part (glass stays apart: its refraction depends on the mesh's own scale). Same vertices, same triangle order; only the number of draw calls changes */
var tqArr=a=>{let i=a.isInterleavedBufferAttribute,d=i?a.data.array:a.array,k=a.normalized?d instanceof Int8Array?1/127:d instanceof Int16Array?1/32767:d instanceof Uint16Array?1/65535:d instanceof Uint8Array?1/255:1:1;return{d,s:i?a.data.stride:a.itemSize,o:i?a.offset:0,k,sg:d instanceof Int8Array||d instanceof Int16Array}};
var tqMerge=L=>{let nv=0,ni=0,g0=L[0].g,uv=!!g0.attributes.uv,tg=!!g0.attributes.tangent;for(let {g} of L)nv+=g.attributes.position.count,ni+=g.index.count;
  let P=new Float32Array(nv*3),N=new Float32Array(nv*3),U=uv&&new Float32Array(nv*2),T=tg&&new Float32Array(nv*4),X=nv>65535?new Uint32Array(ni):new Uint16Array(ni),v=0,x=0;
  for(let {g,m} of L){let e=m.elements,A=g.attributes,n=A.position.count,p=tqArr(A.position),q=tqArr(A.normal),s=1/Math.hypot(e[0],e[1],e[2]),R=[0,1,2,4,5,6,8,9,10].map(i=>e[i]*s),dir=(a,O,w)=>{for(let i=0;i<n;i++){let j=i*a.s+a.o,c=k=>{let z=a.d[j+k]*a.k;return a.sg&&z<-1?-1:z},X=c(0),Y=c(1),Z=c(2),o=(v+i)*w;O[o]=R[0]*X+R[3]*Y+R[6]*Z;O[o+1]=R[1]*X+R[4]*Y+R[7]*Z;O[o+2]=R[2]*X+R[5]*Y+R[8]*Z;w===4&&(O[o+3]=c(3))}};
    for(let i=0;i<n;i++){let j=i*p.s+p.o,X=p.d[j]*p.k,Y=p.d[j+1]*p.k,Z=p.d[j+2]*p.k,o=(v+i)*3;P[o]=e[0]*X+e[4]*Y+e[8]*Z+e[12];P[o+1]=e[1]*X+e[5]*Y+e[9]*Z+e[13];P[o+2]=e[2]*X+e[6]*Y+e[10]*Z+e[14]}
    dir(q,N,3);tg&&dir(tqArr(A.tangent),T,4);if(uv){let a=tqArr(A.uv);for(let i=0;i<n;i++)U[(v+i)*2]=a.d[i*a.s+a.o]*a.k,U[(v+i)*2+1]=a.d[i*a.s+a.o+1]*a.k}
    let I=g.index.array;for(let i=0;i<I.length;i++)X[x+i]=I[i]+v;x+=I.length;v+=n}
  let G=new In;G.setAttribute("position",new yn(P,3));G.setAttribute("normal",new yn(N,3));uv&&G.setAttribute("uv",new yn(U,2));tg&&G.setAttribute("tangent",new yn(T,4));G.setIndex(new yn(X,1));return G};
var tqJoin=(parts,keep,ray)=>{let done=new Map;for(let part of parts){let by=new Map,w=(o,m)=>{for(let c of o.children){if(parts.includes(c))continue;c.updateMatrix();let q=new st().multiplyMatrices(m,c.matrix);if(c.isMesh&&!keep.includes(c)){let l=by.get(c.material);l||by.set(c.material,l=[]);l.push({g:c.geometry,m:q,o:c})}w(c,q)}};w(part,new st);
  for(let [mat,L] of by){if(L.length<2||mat.transmission>0)continue;let k=L.map(l=>l.g.uuid+l.m.elements.map(z=>z.toFixed(6))).join("|"),g=done.get(k);g||done.set(k,g=tqMerge(L));let M=new Ht(g,mat);for(let {o} of L)ray.includes(o)?o.visible=!1:o.parent.remove(o);part.add(M)}}};
/* decorative loops stop while nobody can see them */
var tqLoop=(el,box=el)=>new IntersectionObserver(e=>el.classList.toggle("tq-off",!e[e.length-1].isIntersecting)).observe(box);
var tqGone=el=>setTimeout(()=>el.classList.add("tq-gone"),500);
var tqRdy=0;tqStage.then(()=>{tqRdy=1});
/* a step function for warming up something further down: patient while it is far away, quick once it is within a screen */
var tqNear=el=>{let n=0,go,p=new Promise(r=>go=r);new IntersectionObserver((e,o)=>{e[e.length-1].isIntersecting&&(n=1,o.disconnect(),go())},{rootMargin:"100% 0px"}).observe(el);let f=()=>n||!tqRdy?tqTick():tqIdle();f.p=p;return f};
/* RGBE to half float through a table made with the loader's own formula (256 mantissas x 256 exponents); in a worker, so that the main thread stays free */
var tqWork=(b,tab)=>{let v=new Uint8Array(b),m=/-Y\s+(\d+)\s+\+X\s+(\d+)\s*\n/.exec(String.fromCharCode.apply(null,v.subarray(0,512))),h=+m[1],w=+m[2],p=m.index+m[0].length,d=new Uint16Array(w*h*4),L=new Uint8Array(w*4),o=0;
  for(let y=0;y<h;y++){if(v[p]!==2||v[p+1]!==2||(v[p+2]<<8|v[p+3])!==w)throw new Error("rgbe");p+=4;
    for(let x=0;x<w*4;){let c=v[p++];if(c>128){c-=128;let q=v[p++];for(let e=x+c;x<e;)L[x++]=q}else for(let e=x+c;x<e;)L[x++]=v[p++]}
    for(let x=0;x<w;x++,o+=4){let e=L[x+3*w]<<8;d[o]=tab[e|L[x]];d[o+1]=tab[e|L[x+w]];d[o+2]=tab[e|L[x+2*w]];d[o+3]=15360}}
  return{w,h,d}};
var tqRgbe=async u=>{let l=new Od;try{let q=await fetch(u);if(!q.ok)throw new Error(u+" "+q.status);let b=await q.arrayBuffer(),tab=new Uint16Array(65536);for(let e=0;e<256;e++){let I=Math.pow(2,e-128)/255;for(let m=0;m<256;m++)tab[e<<8|m]=Gr.toHalfFloat(Math.min(m*I,65504))}
    let r=await new Promise((y,n)=>{let k=URL.createObjectURL(new Blob(["onmessage=e=>{let r=("+tqWork+")(e.data[0],e.data[1]);postMessage(r,[r.d.buffer])}"],{type:"text/javascript"})),w=new Worker(k);w.onmessage=e=>{y(e.data);w.terminate();URL.revokeObjectURL(k)};w.onerror=n;w.postMessage([b,tab])}).catch(()=>tqWork(b,tab)),t=new Wr;
    l._applyTexData(t,{width:r.w,height:r.h,data:r.d,type:en,colorSpace:Dn,minFilter:zt,magFilter:zt,generateMipmaps:!1,flipY:!0});return t}catch(e){return l.loadAsync(u)}};
/* environment: one download and one decode for both scenes; shaders compile while the file travels; the prefilter goes level by level, the two big levels face by face */
var tqEnv;async function Tg(r,e,step=tqTick){let n=new al(r);n._setSize(512);let q=n._allocateTargets();n._equirectMaterial=Sx();
  let w=tqWarm(r,[n._equirectMaterial,n._ggxMaterial].map(z=>[tqQuad(z),Vc,q])).catch(()=>{}),t=await(tqEnv=tqEnv||tqRgbe(e));await w;t.mapping=$a;
  let to=(rt,f)=>{let a=r.autoClear,b=r.getRenderTarget();r.autoClear=!1;r.setRenderTarget(rt);f();r.setRenderTarget(b);r.autoClear=a};
  if(t.image.width!==2048)q=n.fromEquirectangular(t);else{
    let M=n._lodMeshes,k=M.length-1,mx=n._lodMax,pp=n._pingPongRenderTarget,o=n._ggxMaterial,l=o.uniforms,a=r.autoClear;
    n._textureToCubeUV(t,q);r.setRenderTarget(null);
    for(let s=1;s<=k;s++){let c=s/k,h=(s-1)/k,z=n._sizeLods[s],x=3*z*(s>mx-rl?s-mx+rl:0),y=4*(n._cubeSize-z),g=M[s].geometry,parts=s<3?6:1,N=g.attributes.position.count;M[s].material=o;
      for(let i=0;i<parts;i++){await step();l.envMap.value=q.texture;l.roughness.value=Math.sqrt(c*c-h*h)*(c*1.25);l.mipInt.value=mx-(s-1);g.setDrawRange(i*N/parts,N/parts);sl(pp,x,y,3*z,2*z);to(pp,()=>r.render(M[s],Vc))}
      g.setDrawRange(0,1/0);l.envMap.value=pp.texture;l.roughness.value=0;l.mipInt.value=mx-s;sl(q,x,y,3*z,2*z);to(q,()=>r.render(M[s],Vc))}
    q.scissorTest=!1;sl(q,0,0,q.width,q.height);r.autoClear=a}
  t.dispose();n.dispose();return q.texture}'''

REND = r'''let __tc=null;function __cp(K){__tc=null;let t=M.state.transmissionRenderTarget[K.id],s=Y.get(W).__webglMultisampledFramebuffer;w.bindFramebuffer(k.READ_FRAMEBUFFER,s);w.bindFramebuffer(k.DRAW_FRAMEBUFFER,Y.get(t).__webglFramebuffer);k.blitFramebuffer(0,0,t.width,t.height,0,0,t.width,t.height,k.COLOR_BUFFER_BIT,k.NEAREST);w.bindFramebuffer(k.READ_FRAMEBUFFER,null);w.bindFramebuffer(k.DRAW_FRAMEBUFFER,s);ne.updateRenderTargetMipmap(t)}
function __fast(G,K){if(W===null||!(W.samples>0)||W.texture.type!==en||K.viewport||A.transmissionResolutionScale!==1||$e.has("WEBGL_multisampled_render_to_texture")!==!1||G.some(q=>q.material.side===Ki))return!1;let S=M.state.transmissionRenderTarget,t=S[K.id];t===void 0&&(t=S[K.id]=new on(1,1,{generateMipmaps:!0,type:en,minFilter:Zi,depthBuffer:!1,colorSpace:at.workingColorSpace}));t.setSize(Q.z,Q.w);if(Y.get(t).__webglFramebuffer===void 0){let a=W,b=A.getActiveCubeFace(),c=A.getActiveMipmapLevel();A.setRenderTarget(t);A.setRenderTarget(a,b,c)}__tc=K;return!0}'''

# materials whose shader never reads these attributes (no texture on them)
BARE = '{"polished":["TANGENT","TEXCOORD_0"],"ruby":["TANGENT","TEXCOORD_0"],"red_enamel":["TANGENT","TEXCOORD_0"],"knob":["TANGENT","TEXCOORD_0"],"band_inner":["TANGENT","TEXCOORD_0"],"band":["TANGENT"],"coin_polish":["TANGENT","TEXCOORD_0"]}'


class Page:
    def __init__(self):
        self.path = os.path.join(SITE, 'index.html')
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{tag}: anchor found {n} times: {old[:90]}'
        self.s = self.s.replace(old, new)


def repack(url):
    """drop unused vertex attributes, keep everything else bit for bit; new content, new name"""
    src = os.path.join(SITE, url)
    with tempfile.TemporaryDirectory() as d:
        js, out = os.path.join(d, 'r.js'), os.path.join(d, 'o.glb')
        open(js, 'w').write(REPACK)
        subprocess.run(['node', js, src, out, MESHOPT, BARE], check=True)
        data = open(out, 'rb').read()
    new = 'x/' + hashlib.sha1(data).hexdigest()[:12] + '.glb'
    open(os.path.join(SITE, new), 'wb').write(data)
    os.remove(src)
    return new


def main():
    p = Page(); r = p.rep
    glb, coin = repack('x/722cf4f145d9.glb'), repack('x/5925e1dab6f0.glb')

    # ---- load
    r('<link rel="preload" as="fetch" crossorigin href="x/5925e1dab6f0.glb">', '', 'L2 coin model is not first-screen')
    r('<link rel="preload" as="fetch" crossorigin href="x/722cf4f145d9.glb">', f'<link rel="preload" as="fetch" crossorigin href="{glb}">', 'L2 preload')

    # ---- physics
    r('findSeparatingAxis(e,t,n,i,s,o,a,l){let c=new C', 'findSeparatingAxis(e,t,n,i,s,o,a,l){if(e===this&&!a&&!l&&tqP.coin(this))return tqP.sat(e,t,n,i,s,o);let c=new C', 'P1 sat')
    r('clipAgainstHull(e,t,n,i,s,o,a,l,c){let h=new C', 'clipAgainstHull(e,t,n,i,s,o,a,l,c){if(n===this&&a===-100&&tqP.coin(this)){tqP.clip(n,e,t,i,s,o,l,c);return}let h=new C', 'P1 clip')
    r('if(a!==0){for(let M=0;M!==c;M++){let T=l[M],v=T.vlambda,E=T.wlambda;v.set(0,0,0),E.set(0,0,0)}for(n=0;n!==i;n++){p=0;for(let M=0;M!==a;M++){let T=o[M];d=b[M],u=g[M],m=S[M],_=T.computeGWlambda(),f=u*(d-_-T.eps*m),m+f<T.minForce?f=T.minForce-m:m+f>T.maxForce&&(f=T.maxForce-m),S[M]+=f,p+=f>0?f:-f,T.addToWlambda(f)}if(p*p<s)break}',
      'if(a!==0){n=tqP.solve(o,l,S,b,g,i,s);', 'P1 solver')
    r('let u=$C,f=QC;f.set(0,0,1),s.vmult(f,f);let p=0,_=eP;', 'let u=$C,f=QC;f.set(0,0,1),s.vmult(f,f);let p=0,_=eP;i.vsub(n,_);if(f.dot(_)>t.boundingSphereRadius+1e-6)return;', 'P1 plane')
    r('var MP=/[?&]qa/', PHYS + '\nvar MP=/[?&]qa/', 'P1 code')

    # ---- renderer: glass without a second drawing of the scene
    r('function Un(R,G,ee,K){if((ee.isScene===!0?ee.overrideMaterial:null)!==null)return;', REND + 'function Un(R,G,ee,K){if((ee.isScene===!0?ee.overrideMaterial:null)!==null)return;if(__fast(G,K))return;', 'G1 fast path')
    r('J.length>0&&$n(J,G,ee),Ee.length>0&&$n(Ee,G,ee)', 'J.length>0&&$n(J,G,ee),__tc===ee&&__cp(ee),Ee.length>0&&$n(Ee,G,ee)', 'G1 copy after the opaque part')

    # ---- composer: one multisampled buffer, bloom added in the output shader
    r('this.renderToScreen?(e.setRenderTarget(null),this._fsQuad.render(e)):(e.setRenderTarget(n),this._fsQuad.render(e)),e.setClearColor(this._oldClearColor,this._oldClearAlpha)',
      'this.out||(this.renderToScreen?(e.setRenderTarget(null),this._fsQuad.render(e)):(e.setRenderTarget(n),this._fsQuad.render(e))),e.setClearColor(this._oldClearColor,this._oldClearAlpha)', 'G3 bloom stays out of the scene buffer')
    r('uniform sampler2D tDiffuse;\n\n\t\t#include <tonemapping_pars_fragment>', 'uniform sampler2D tDiffuse;\n\t\t#ifdef TQ_BLOOM\n\t\tuniform sampler2D tBloom;\n\t\t#endif\n\n\t\t#include <tonemapping_pars_fragment>', 'G3 uniform')
    r('gl_FragColor = texture2D( tDiffuse, vUv );\n\n\t\t\t// tone mapping', 'gl_FragColor = texture2D( tDiffuse, vUv );\n\t\t\t#ifdef TQ_BLOOM\n\t\t\tgl_FragColor += texture2D( tBloom, vUv );\n\t\t\t#endif\n\n\t\t\t// tone mapping', 'G3 add')

    # ---- environment
    r('async function Tg(r,e){let t=await new Od().loadAsync(e);t.mapping=$a;let n=new al(r),i=n.fromEquirectangular(t).texture;return t.dispose(),n.dispose(),i}', LIB + '\n', 'S2 environment and helpers')
    r('function wg(){let r=new ar,e={};return(t,n=!1,i=[1,1])=>{let s=t+i.join(",");if(e[s])return e[s];let o=r.load(t);return o.wrapS=o.wrapT=cs,o.repeat.set(i[0],i[1]),o.anisotropy=8,n&&(o.colorSpace=Dt),e[s]=o}}',
      'function wg(){let r=new ar,e={},w=[],f=(t,n=!1,i=[1,1])=>{let s=t+i.join(",");if(e[s])return e[s];let o;w.push(new Promise(z=>{o=r.load(t,z,void 0,z)}));return o.wrapS=o.wrapT=cs,o.repeat.set(i[0],i[1]),o.anisotropy=8,n&&(o.colorSpace=Dt),e[s]=o};f.all=()=>Object.values(e);f.up=async(g,step)=>{await Promise.race([Promise.all(w),new Promise(z=>setTimeout(z,2500))]);for(let t of f.all())t.version>0&&(await step(),g.initTexture(t))};return f}', 'S3 maps')
    r('function Eg(r,e,t={}){', 'function Eg(r,e,t={},s={}){', 'S1 materials exist before the model')
    r('coin_polish:()=>n({color:16762218,metalness:1,roughness:.08,envMapIntensity:1.8}),...t},s={};', 'coin_polish:()=>n({color:16762218,metalness:1,roughness:.08,envMapIntensity:1.8}),...t};', 'S1 materials 2')

    # ---- first scene
    r('if(!d||!d.complete)return;', 'if(!d||!d.complete){o.w.add(l);return}o.w.delete(l);', 'S4 remember empty cells')
    r('r.forEach((l,c)=>o(c,l));let a=new gc(i)', 'o.w=new Set;r.forEach((l,c)=>o(c,l));let a=new gc(i)', 'S4 set')
    r('Te===L.indexOf($)&&(se.draw(Qe,Te),se.tex.needsUpdate=!0)', 'Te===L.indexOf($)&&se.draw.w.has(Qe)&&(se.draw(Qe,Te),se.tex.needsUpdate=!0)', 'S4 only empty cells')
    r('n.setPixelRatio(s);let o=new tr,a=new Kt(32,1,.1,60)', 'n.setPixelRatio(s),n.debug.checkShaderErrors=!1;let o=new tr,a=new Kt(32,1,.1,60)', 'S1 no status query')
    r('h.renderOrder=-10,o.add(h);let d=await Tg(n,"x/3a75e36f4278.bin");',
      'h.renderOrder=-10,o.add(h);let p=new hl;p.setMeshoptDecoder(Dd);let GP=p.loadAsync("%s"),MS=Eg(tqNames(["steel","black_anod","polished","gold","ruby","red_enamel","knob","band_inner","red_anod"]),l),qt=i?null:new dl(new He(256,256),.07,.3,3),OP=new Vd;GP.catch(()=>{});let d=await Tg(n,"x/3a75e36f4278.bin");' % glb, 'S1 start everything that does not need the model')
    band0 = 'x.forEach(($,se)=>{let Te=new On({map:O[se].tex,roughness:.36,metalness:0,clearcoat:1,clearcoatRoughness:.08,envMapIntensity:.9});'
    a = p.s.index(band0); b = p.s.index('$.material=Te});let D=S.map(', a)
    band = p.s[a + len(band0):b]
    assert band.startswith('Te.userData.blur={value:0},Te.onBeforeCompile=') and p.s.count(band0) == 1
    r(p.s[a:b] + '$.material=Te});let D=S.map(',
      'x.forEach(($,se)=>{$.material=BM(O[se].tex)});tqJoin([m,...S,y,M,T],[v,...x],[E]);await WP;await l.up(n,tqTick);for(let z of O)await tqTick(),n.initTexture(z.tex);let D=S.map(', 'G2 merge, S3 upload before the first frame')
    band = band.rstrip(',')
    r('f.position.set(3,1.5,-5),o.add(f);let p=new hl;p.setMeshoptDecoder(Dd);let m=(await p.loadAsync("x/722cf4f145d9.glb")).scene;Eg(m,l);',
      'f.position.set(3,1.5,-5),o.add(f);let BM=map=>{let Te=new On({map,roughness:.36,metalness:0,clearcoat:1,clearcoatRoughness:.08,envMapIntensity:.9});' + band + ';return Te},PR=new ci,RT=new on(1,1,{type:en});'
      'for(let z in MS)PR.add(tqProbe(MS[z],!!MS[z].normalMap));PR.add(tqProbe(BM(new Sn),!0));'
      'OP.needsSwap=!1,OP._outputColorSpace=n.outputColorSpace,OP._toneMapping=n.toneMapping,OP.material.defines={SRGB_TRANSFER:"",ACES_FILMIC_TONE_MAPPING:""};qt&&(qt.out=!0,OP.uniforms.tBloom={value:qt.renderTargetsHorizontal[0].texture},OP.material.defines.TQ_BLOOM="");'
      'let WP=tqWarm(n,[[PR,a,RT,o],[o,a,RT],...(qt?[qt.materialHighPassFilter,...qt.separableBlurMaterials,qt.compositeMaterial]:[]).map(z=>[tqQuad(z),a,RT]),[tqQuad(OP.material),a]]).catch(()=>{});'
      'let m=(await GP).scene;Eg(m,l,{},MS);', 'S1 compile while the model travels')
    r('L=dr.map($=>{let se=new Image;return se.src=$.img,se});', 'L=dr.map(($,se)=>tqImg($.img,se>23));', 'L1 shared covers')
    r('let lt=new on(1,1,{type:en,samples:4}),vt=new kd(n,lt);vt.addPass(new zd(o,a));let qt=new dl(new He(256,256),.07,.3,3);i||vt.addPass(qt),vt.addPass(new Vd),j(),addEventListener("resize",j);',
      'let lt=new on(1,1,{type:en,samples:4,resolveDepthBuffer:!1}),vt=new kd(n,lt);vt.addPass(new zd(o,a));i||vt.addPass(qt),vt.addPass(OP),j(),addEventListener("resize",()=>{(e.clientWidth!==H||e.clientHeight!==ie)&&j()});', 'G3 one buffer, D3 resize')
    r('let ce=0;function ze($){', 'let ce=0,hs=!1,hn=!1,hu=0;function ze($){', 'G4 hint state')
    r('!Je&&Ke<.2&&Te>3.2&&Rt.classList.add("on"),Ke>=.2&&(Rt.classList.remove("on"),$e.classList.remove("on")),fe(v,Rt,i?-40:46,30),vt.render()}',
      'hn=!Je&&Ke<.2&&Te>3.2,hn!==hs&&((hs=hn)?(Rt.classList.remove("tq-gone"),Rt.classList.add("on")):(hu=$+600,Rt.classList.remove("on"))),hs||$<hu?fe(v,Rt,i?-40:46,30):hu&&(hu=0,Rt.classList.add("tq-gone")),vt.render()}', 'G4 hint only while visible')
    r('requestAnimationFrame(ze),t||setTimeout(()=>F(0),600);', 'requestAnimationFrame(ze),requestAnimationFrame(()=>tqGo()),t||setTimeout(()=>F(0),600);', 'S3 lower scenes follow the first frame')

    # ---- slot wall
    r('i.outputColorSpace=Dt,i.setClearColor(0,1);let s=new tr,o=new Kt(52', 'i.outputColorSpace=Dt,i.setClearColor(0,1),i.debug.checkShaderErrors=!1;let s=new tr,o=new Kt(52', 'S1 slots')
    r('let Ie=f.load(dr[he].img);', 'let Ie=tqTex(dr[he].img,he>23);', 'L1 one texture per cover')
    r('F(),addEventListener("resize",F);let Q=new Do,re=new He,ge=H=>', 'F(),addEventListener("resize",()=>{(r.clientWidth!==y||r.clientHeight!==M)&&F()}),tqLoop(n,r);let Q=new Do,re=new He,ge=H=>', 'D3 slots, D2 arrow')
    r('r.setPointerCapture(H.pointerId),n.style.opacity=0}', 'r.setPointerCapture(H.pointerId),n.style.opacity=0,tqGone(n)}', 'D2 arrow gone')
    r('function Z(H){if(requestAnimationFrame(Z),nR&&H-(Z.lr||0)<700)return;if(Z.lr=H,!U||document.hidden){Ae=H;return}',
      'function Z(H){if(Z.w||requestAnimationFrame(Z),nR&&H-(Z.lr||0)<700)return;if(Z.lr=H,!U&&!Z.w||document.hidden){Ae=H;return}', 'S3 slots can draw one frame ahead')
    r('return requestAnimationFrame(Z),{setProgress(H){T=H*Math.PI*1.6}}',
      'let nr0=tqNear(r);tqStage.then(async()=>{await nr0();await tqWarm(i,[[s,o]],nr0);for(let H in tqT){let q=tqI[H];q.complete||await new Promise(z=>{q.addEventListener("load",z),q.addEventListener("error",z)});await nr0();tqT[H].version>0&&i.initTexture(tqT[H])}await nr0();U||(Z.w=1,Z(Ae),Z.w=0)}).catch(()=>{});return requestAnimationFrame(Z),{setProgress(H){T=H*Math.PI*1.6}}', 'S3 slots warm-up')

    # ---- coins
    r('n.shadowMap.type=Oo;let s=new tr;s.environment=await Tg(n,"x/3a75e36f4278.bin"),', 'n.shadowMap.type=Oo,n.debug.checkShaderErrors=!1,tqLoop(t,r);let NR=tqNear(r),WG=wg(),s=new tr;s.environment=await Tg(n,"x/3a75e36f4278.bin",NR),', 'S2 coins')
    r('let d=await h.loadAsync("x/5925e1dab6f0.glb");Eg(d.scene,wg()),', 'await Promise.race([tqStage,NR.p]);let d=await h.loadAsync("%s");Eg(d.scene,WG),' % coin, 'L2 coin model after the first screen')
    r('let u=i?90:150,f=[];d.scene.traverse(H=>{if(!H.isMesh)return;let ie=H.geometry.clone();ie.applyMatrix4(H.matrixWorld),ie.rotateZ(Math.PI/2);let pe=new Po(ie,H.material,u);pe.castShadow=!0,pe.receiveShadow=!0,pe.count=0,pe.frustumCulled=!1,s.add(pe),f.push(pe)});',
      'let u=i?90:150,f=[],GM=new Map,dirty=!0;d.scene.traverse(H=>{if(!H.isMesh)return;let ie=H.geometry.clone();ie.applyMatrix4(H.matrixWorld),ie.rotateZ(Math.PI/2);GM.has(H.material)||GM.set(H.material,[]);GM.get(H.material).push({g:ie,m:new st})});GM.forEach((ie,H)=>{let pe=new Po(tqMerge(ie),H,u);f.length&&(pe.instanceMatrix=f[0].instanceMatrix),pe.castShadow=!0,pe.receiveShadow=!0,pe.count=0,pe.frustumCulled=!1,s.add(pe),f.push(pe)});', 'P2 one mesh per material')
    r('function A(){let H=e.clientWidth,ie=e.clientHeight;n.setSize(H,ie,!1),', 'let sw=0,sh=0;function A(){let H=e.clientWidth,ie=e.clientHeight;if(H===sw&&ie===sh)return;sw=H,sh=ie,dirty=!0;n.setSize(H,ie,!1),', 'D3 coins')
    r('(I=!0,P=W(H),D=!0,t.style.opacity=0,', '(I=!0,P=W(H),D=!0,t.style.opacity=0,tqGone(t),', 'D2 ring gone')
    r('if(Ue=H,I||Q>0){O+=ie', 'let nc=T.length,nl=L,sn=p.stepnumber;if(Ue=H,I||Q>0){O+=ie', 'P2 what changed')
    r('p.step(1/60,ie,3);for(let pe=0;pe<T.length;pe++){', 'p.step(1/60,ie,3);let aw=T.some(q=>q.sleepState!==2),ad=dirty||T.length!==nc||L!==nl;if(!ad&&(p.stepnumber===sn||!aw&&!Z.a))return;Z.a=aw,dirty=!1;for(let pe=0;pe<T.length;pe++){', 'P2 draw only what moved')
    r('re.compose(Fe,ge,Ae);for(let Ie of f)Ie.setMatrixAt(pe,re)}for(let pe of f)pe.instanceMatrix.needsUpdate=!0;n.render(s,o)}requestAnimationFrame(Z)}',
      're.compose(Fe,ge,Ae),f[0].setMatrixAt(pe,re)}f[0].instanceMatrix.needsUpdate=!0;n.render(s,o)}'
      'await tqWarm(n,[[s,o]],NR).catch(()=>{});await WG.up(n,NR);await NR();if(!T.length){f[0].setMatrixAt(0,new st().makeTranslation(0,1e4,0)),f[0].instanceMatrix.needsUpdate=!0,f.forEach(pe=>pe.count=1),n.render(s,o),f.forEach(pe=>pe.count=0)}'
      'requestAnimationFrame(Z)}', 'P2 one upload, S3 coins warm-up')

    # ---- scratch cards
    r('c=l.getContext("2d"),h,d,u,f=Math.min(devicePixelRatio,2)', 'c=l.getContext("2d"),k0=document.createElement("canvas"),kc=k0.getContext("2d",{willReadFrequently:!0}),h,d,u,f=Math.min(devicePixelRatio,2)', 'D4 plain copy')
    r('l.width=d*f,l.height=u*f,', 'l.width=d*f,l.height=u*f,k0.width=l.width,k0.height=l.height,', 'D4 size')
    r('function x(L,N){c.save(),c.scale(f,f),c.lineCap="round",c.lineJoin="round",c.strokeStyle="#000",c.fillStyle="#000";let I=Math.max(22,d*.075);g&&(c.lineWidth=I*2,c.beginPath(),c.moveTo(g[0],g[1]),c.lineTo(L,N),c.stroke()),c.beginPath(),c.arc(L,N,I,0,Math.PI*2),c.fill(),c.restore(),g=[L,N]}',
      'function x(L,N){for(let c0 of m?[c]:[c,kc]){c0.save(),c0.scale(f,f),c0.lineCap="round",c0.lineJoin="round",c0.strokeStyle="#000",c0.fillStyle="#000";let I=Math.max(22,d*.075);g&&(c0.lineWidth=I*2,c0.beginPath(),c0.moveTo(g[0],g[1]),c0.lineTo(L,N),c0.stroke()),c0.beginPath(),c0.arc(L,N,I,0,Math.PI*2),c0.fill(),c0.restore()}g=[L,N]}', 'D4 strokes')
    r('let L=c.getImageData(0,0,l.width,l.height).data', 'let L=kc.getImageData(0,0,l.width,l.height).data', 'D4 count')
    r('addEventListener("resize",()=>{m||b()})', 'addEventListener("resize",()=>{m||i.clientWidth===d&&i.clientHeight===u||b()})', 'D3 cards')

    # ---- page
    r('__dtg=T&&R?R.getBoundingClientRect().top-T.getBoundingClientRect().bottom:1e4}', '__dtg=T&&R?R.getBoundingClientRect().top-T.getBoundingClientRect().bottom:1e4;document.querySelectorAll(".di").forEach(function(d){d.__sh=d.scrollHeight})}', 'D1 heights read together')
    r('hh=Math.max(60,(h.scrollHeight||120)/2)', 'hh=Math.max(60,(h.__sh||120)/2)', 'D1 use them')
    r('.tip.on{opacity:1}', '.tip.on{opacity:1}\n/* invisible things neither blur what is behind them nor keep their loops running */\n.tip{visibility:hidden;transition:opacity .2s,visibility 0s .2s}.tip.on{visibility:visible;transition:opacity .2s}\n.hint-drag{display:none}.tq-gone{visibility:hidden}.tq-gone *,.tq-off,.tq-off *{animation-play-state:paused!important}', 'D2 css')
    r('<div class="hint-lever" id="hintLever"', '<div class="hint-lever tq-gone" id="hintLever"', 'D2 lever hint starts hidden')

    open(p.path, 'w', encoding='utf-8').write(p.s)
    print('index.html', os.path.getsize(p.path) // 1024, 'KB', glb, coin)


if __name__ == '__main__':
    main()
