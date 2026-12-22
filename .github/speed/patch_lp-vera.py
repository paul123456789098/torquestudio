#!/usr/bin/env python3
"""Speed patches for Vera Health, lp/site/vera/ (run once on a clean main, from the repo root; needs only python).

Nothing here changes what is drawn. What was wrong, by size of the waste, and what each patch does:

THE BOOKS (one scene: the first screen and the story under it)
  B1 every book was 9 meshes, drawn three times a frame (picture and two shadow maps): 136 draw calls. All parts of a book wear one
     material, so it is now two meshes, the body and the front cover. Same vertices, same triangle order.
  B2 both shadow maps were drawn again in every frame. A map is now kept while neither its light nor anything that throws a shadow has
     moved; that is decided by comparing the numbers themselves, not by guessing.
  B3 the 58 piles of falling books (34 on phones) were drawn whole in all three passes, mostly out of sight, and their triangles had lost
     the index (3.6 vertices worked out where one is enough). Each pass now draws only the copies it can see.
  B4 one material served a single book and the falling copies, so three.js worked out which shader to use about 16 times a frame.
  B5 the shadow pass read the leather picture and wrote a colour that nobody looks at.
  B6 the loop, the captions over the scene and two layout reads ran in every frame, whether anything had changed or not. A caption is
     written when its text or place differs; a frame is drawn when something in it differs; at rest the loop sleeps and nothing is booked.
  B7 every mouse move tried up to 43 000 triangles to find the book under the pointer. Same test, asked of the few that can be hit.
START
  S1 all shaders of the environment and the shadow maps were built on the spot, and the first frame decoded and sent 17 pictures (up to
     2048x1280) in one piece. Shaders are now built in the driver's threads while files travel, pictures are decoded off the main thread
     and sent one at a time, everything is used once on a single pixel before the scene is shown.
  S2 the pictures were asked for only after the whole program had started; now as soon as it has arrived, so that they travel while it is
     being read and started. Not earlier: the text and the program must not have to share the line with them.
  S3 a second after the start the page painted five printed sheets of 1400x2050 (and a sixth in the middle of the scroll) that no part of
     the model shows: its materials have lost their names. Skipped while that is so. ?pages in the address shows the books as they were
     meant, with the sheets painted in small steps; this is off and is for the owner to decide.
PAGE
  P1 the places of 40 scroll-driven parts were measured five times over at the start.
  P2 the first answer opened with an animation far below the first screen while those places were being measured: they came out different
     depending on how fast the page had loaded. Now it is open from the start.
  P3 the navigation read the layout after other handlers had written to it, in every scroll event.
  P4 the soft sky and the ring went on moving under opaque sections and in a frame scrolled out of view.
  P5 three clocks ran for ever (scene loop, smooth scrolling, an empty loop of the scroll library). They stop a second or two after the last
     movement and start with it. Safari and Firefox keep the empty loop, it works around a repaint bug there.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'lp', 'site', 'vera')

LIB = r'''/* ---------- speed: nothing below changes what is drawn ---------- */
/* let the browser breathe between two pieces of work; a message, because chained timers are clamped to 4 ms */
var tqMc=new MessageChannel,tqMq=[];tqMc.port1.onmessage=()=>tqMq.shift()();var tqTick=()=>new Promise(r=>{tqMq.push(r);tqMc.port2.postMessage(0)});
/* a texture that exists at once (so that shaders can be built while its file travels); the file is decoded off the main thread, by the same decoder and without any colour conversion, as before */
var tqUA=navigator.userAgent,tqBmp=!!window.createImageBitmap&&!(/^((?!chrome|android).)*safari/i.test(tqUA)&&+(/Version\/(\d+)/.exec(tqUA)||[0,0])[1]<17)&&!(+(/Firefox\/(\d+)/.exec(tqUA)||[0,99])[1]<98);
var tqPic=(u,n,srgb,rep)=>{let t=new Yt;t.flipY=!1;t.anisotropy=n;srgb&&(t.colorSpace=zt);rep&&(t.wrapS=t.wrapT=_s,t.repeat.set(rep[0],rep[1]));t.tqU=u;return t};
var tqImg=async u=>{let i=new Image;i.src=u;try{await i.decode()}catch(e){i.complete||await new Promise(r=>{i.onload=r})}return i};
/* each picture goes to the graphics card by itself, between frames, not all of them inside the first one; what stays in memory is the small file, for the case that the card loses its memory */
var tqUp=async(r,t)=>{if(t.tqG)return t.tqG;return t.tqG=(async()=>{let i=null,f=null,k=t.tqU;try{let q=await fetch(k);if(!q.ok)throw 0;f=new Blob([await q.arrayBuffer()],{type:"image/webp"});k=URL.createObjectURL(f)}catch(e){}
  if(f&&tqBmp)try{i=await createImageBitmap(f,{premultiplyAlpha:"none",colorSpaceConversion:"none"})}catch(e){}let b=i;i||(i=await tqImg(k));await tqTick();t.image=i;t.needsUpdate=!0;r.initTexture(t);if(b){let m=new Image;m.src=k;t.image=m;b.close()}})()};
/* the materials, in the order they were always made in */
var tqMats=(r,e)=>{let n=Math.min(8,e.capabilities.getMaxAnisotropy()),i=(u,s,p)=>tqPic(u,n,s,p),f=new cn({map:i(r.pageedge_albedo,!0),normalMap:i(r.pageedge_normal),normalScale:new ae(.6,.6),roughness:.9,sheen:.2,sheenRoughness:.8,sheenColor:new ve(16777215)}),d=new li({map:i(r.endpaper,!0,[1.6,1.6]),roughness:.8}),p=new li({color:15986662,roughness:.92}),b={};
  for(let x of Un){let S=i(r[x+"_orm"]);b[x]={T:new cn({map:i(r[x+"_albedo"],!0),normalMap:i(r[x+"_normal"]),normalScale:new ae(1,-1),aoMap:S,aoMapIntensity:1,roughnessMap:S,metalnessMap:S,roughness:1,metalness:1,clearcoat:x==="b4"?0:.35,clearcoatRoughness:.42,sheen:x==="b4"?.6:.25,sheenRoughness:.55,sheenColor:new ve(x==="b4"?10135224:16777215),envMapIntensity:1}),v:new cn({map:i(r[x+"_headband"],!0),roughness:.45,sheen:.8,sheenRoughness:.4,sheenColor:new ve(16777215)}),E:new li({color:16447730,roughness:.9})}}
  return{f,d,p,b}};
var tqMaps=m=>[m.map,m.normalMap,m.aoMap].filter(t=>t&&t.tqU);
/* shaders are built in the driver's own threads; their tables are read afterwards one by one, so that no frame waits for a shader */
var tqWarm=async(r,jobs)=>{let w=new Set,P=r.properties;for(let [s,c,t,root] of jobs){await tqTick();let a=r.getRenderTarget();r.setRenderTarget(t||null);try{r.compile(s,c,root||null).forEach(m=>w.add(m))}finally{r.setRenderTarget(a)}}
  let q=()=>[...w].map(m=>P.get(m).currentProgram).filter(Boolean);for(;q().some(p=>!p.isReady());)await new Promise(z=>setTimeout(z,10));
  for(let p of new Set(q())){if(p.tq)continue;p.tq=1;await tqTick();p.getUniforms();p.getAttributes()}};
/* the light of the room, prefiltered level by level instead of in one block with five shaders built on the spot */
var tqRoom=async(r,g,q)=>{let s=new Um,c=new Kt(90,1,.1,100),L=g._lodMeshes,b=g._backgroundBox=new wt(new er,new Wn({name:"PMREM.Background",side:On,depthWrite:!1,depthTest:!1}));L[0].material=g._blurMaterial;L[1].material=g._ggxMaterial;
  await tqWarm(r,[[b,c,q],[s,c,q],[L[0],bf,q],[L[1],bf,q]]);let go=async f=>{await tqTick();let a=r.autoClear,o=r.getRenderTarget();f();r.setRenderTarget(o);r.autoClear=a};
  await go(()=>g._sceneToCubeUV(s,.1,100,q,fP));await go(()=>g._blur(q,0,0,.035));for(let i=1;i<L.length;i++)await go(()=>{r.autoClear=!1;g._applyGGXFilter(q,i-1,i)});q.scissorTest=!1;_c(q,0,0,q.width,q.height);g.dispose();s.dispose()};
/* the scene's shaders, on stand-in triangles, while models and pictures are still on their way */
var tqDepth=new Kl({colorWrite:!1}),tqEarly=async(o,q)=>{let r=o.renderer,A=(g,k,n)=>g.setAttribute(k,new yt(new Float32Array(3*n),n)),g=new st,h=new st;A(g,"position",3);A(g,"normal",3);A(g,"uv",2);A(h,"position",3);
  let ri=new cn({roughness:.3,sheen:1,sheenRoughness:.25,side:Ci}),c=new Kt(24,1,.1,200),t=new Vn(1,1),K=[new wt(g,q.b.b1.T),new wt(g,q.b.b4.T),new bs(g,q.b.b1.T.clone(),1),new bs(g,q.b.b4.T.clone(),1),new bs(g,q.f,1),new wt(g,ri),o.floor],D=[new wt(g,new Kl({side:On})),new bs(h,new Kl({side:On}),1)];
  o.tqKeep=[K,D];await tqWarm(r,[...K.map(m=>[m,c,null,o.scene]),...D.map(m=>[m,c,t,o.scene])]);t.dispose()};
/* parts of a book that are rigid to each other and share a material become one mesh: the same vertices and triangles in the same order. Only for right-angled placements, where that is exact */
var tqArr=a=>a.isInterleavedBufferAttribute?{d:a.data.array,s:a.data.stride,o:a.offset}:{d:a.array,s:a.itemSize,o:0};
var tqJoin=(part,skip)=>{let by=new Map,out=[],w=(o,m)=>{for(let c of o.children){if(c===skip)continue;c.updateMatrix();let q=new et().multiplyMatrices(m,c.matrix);if(c.isMesh){let l=by.get(c.material);l||by.set(c.material,l=[]);l.push({g:c.geometry,m:q,o:c})}w(c,q)}};w(part,new et);
  let ok=({g,m})=>{let a=g.attributes,z=[0,1,2,4,5,6,8,9,10].every(i=>Math.abs(m.elements[i]-Math.round(m.elements[i]))<1e-5);return z&&g.index&&Object.keys(a).length===3&&a.position&&a.normal&&a.uv&&tqArr(a.position).d instanceof Float32Array&&tqArr(a.uv).d instanceof Float32Array&&tqArr(a.normal).d instanceof Int8Array&&a.normal.normalized};
  for(let [mat,L] of by){if(L.length<2||Array.isArray(mat)||!L.every(ok)){L.forEach(l=>out.push(l.o));continue}
    let nv=0,ni=0;for(let {g} of L)nv+=g.attributes.position.count,ni+=g.index.count;let P=new Float32Array(nv*3),N=new Int8Array(nv*4),U=new Float32Array(nv*2),X=nv>65535?new Uint32Array(ni):new Uint16Array(ni),B=new mn,v=0,x=0;
    for(let {g,m} of L){let n=g.attributes.position.count,e=m.elements,R=e.map(Math.round),id=e.every((z,i)=>z===(i%5?0:1)),{d,s,o}=tqArr(g.attributes.position),b=tqArr(g.attributes.normal),u=tqArr(g.attributes.uv),I=g.index.array,cl=z=>z>127?127:z<-127?-127:z;
      for(let i=0;i<n;i++){let j=o+i*s,k=b.o+i*b.s,X0=d[j],Y0=d[j+1],Z0=d[j+2],a=b.d[k],f=b.d[k+1],h=b.d[k+2],p=(v+i)*3,q=(v+i)*4;
        if(id){P[p]=X0;P[p+1]=Y0;P[p+2]=Z0;N[q]=a;N[q+1]=f;N[q+2]=h}else{P[p]=e[0]*X0+e[4]*Y0+e[8]*Z0+e[12];P[p+1]=e[1]*X0+e[5]*Y0+e[9]*Z0+e[13];P[p+2]=e[2]*X0+e[6]*Y0+e[10]*Z0+e[14];N[q]=cl(R[0]*a+R[4]*f+R[8]*h);N[q+1]=cl(R[1]*a+R[5]*f+R[9]*h);N[q+2]=cl(R[2]*a+R[6]*f+R[10]*h)}
        U[(v+i)*2]=u.d[u.o+i*u.s];U[(v+i)*2+1]=u.d[u.o+i*u.s+1]}
      for(let i=0;i<I.length;i++)X[x+i]=I[i]+v;x+=I.length;v+=n;g.boundingBox||g.computeBoundingBox();B.union(g.boundingBox.clone().applyMatrix4(m))}
    let G=new st;G.setAttribute("position",new yt(P,3));G.setAttribute("normal",new Ls(new $s(N,4),3,0,!0));G.setAttribute("uv",new yt(U,2));G.setIndex(new yt(X,1));G.boundingBox=B;G.boundingSphere=B.getBoundingSphere(new ln);
    let M=new wt(G,mat);M.name=part.name+"_all";M.castShadow=M.receiveShadow=!0;for(let {o} of L){let p=o.parent;p.remove(o);p!==part&&!p.children.length&&p.parent&&p.parent.remove(p)}part.add(M);out.push(M)}
  return out};
/* which book is under the pointer: the same ray and triangle test, asked only of the triangles whose box the ray crosses. Before, every triangle of every book near the ray was tried on every mouse move */
var tqTree=g=>{let {d:A,s:W,o:O}=tqArr(g.attributes.position),I=g.index.array,n=I.length/3|0,c=new Float32Array(n*6),o=new Uint32Array(n),B=new Float32Array(n*12+6),N=new Int32Array(n*4+2),q=0;
  for(let t=0,k=0,j=0;t<n;t++,k+=6,j+=3){o[t]=t;let a=O+I[j]*W,b=O+I[j+1]*W,e=O+I[j+2]*W;for(let m=0;m<3;m++){let x=A[a+m],y=A[b+m],z=A[e+m],l=x<y?x:y,h=x>y?x:y;c[k+m]=z<l?z:l;c[k+3+m]=z>h?z:h}}
  let mk=(a,b)=>{let k=q++,f=1/0,x0=f,y0=f,z0=f,x1=-f,y1=-f,z1=-f,u0=f,v0=f,w0=f,u1=-f,v1=-f,w1=-f;for(let i=a;i<b;i++){let t=o[i]*6,X=c[t],Y=c[t+1],Z=c[t+2],U=c[t+3],V=c[t+4],R=c[t+5];X<x0&&(x0=X);Y<y0&&(y0=Y);Z<z0&&(z0=Z);U>x1&&(x1=U);V>y1&&(y1=V);R>z1&&(z1=R);X+=U;Y+=V;Z+=R;X<u0&&(u0=X);X>u1&&(u1=X);Y<v0&&(v0=Y);Y>v1&&(v1=Y);Z<w0&&(w0=Z);Z>w1&&(w1=Z)}
    let p=k*6;B[p]=x0;B[p+1]=y0;B[p+2]=z0;B[p+3]=x1;B[p+4]=y1;B[p+5]=z1;if(b-a<=8){N[k*2]=-1-a;N[k*2+1]=b;return k}let r=u1-u0,s=v1-v0,h=w1-w0,m=r>=s&&r>=h?0:s>=h?1:2,z=m?m>1?(w0+w1)/2:(v0+v1)/2:(u0+u1)/2,d=a;for(let i=a;i<b;i++){let l=o[i],t=l*6+m;if(c[t]+c[t+3]<z){o[i]=o[d];o[d++]=l}}(d===a||d===b)&&(d=a+b>>1);N[k*2]=mk(a,d);N[k*2+1]=mk(d,b);return k};mk(0,n);return{B:B.slice(0,q*6),N:N.slice(0,q*2),o}};
/* made ready in idle moments, and only where there is a pointer that can hover */
var tqTrees=async o=>{if(matchMedia("(any-hover: hover)").matches)for(let k of Un)for(let m of o.books[k].mesh){await tqIdle();m.geometry.tqT||(m.geometry.tqT=tqTree(m.geometry))}};
var tqA=new C,tqB=new C,tqC=new C,tqQ=new C,tqX=new et,tqHit=s=>{let best=1/0,id=null;for(let k of Un){let b=s.books[k];if(b.root.parent!==s.pivots[k])continue;for(let m of b.mesh){let g=m.geometry,T=g.tqT||(g.tqT=tqTree(g)),r=s.ray.ray.clone().applyMatrix4(tqX.copy(m.matrixWorld).invert()),O=r.origin,D=r.direction,o=[O.x,O.y,O.z],d=[1/D.x,1/D.y,1/D.z],P=g.attributes.position,I=g.index.array,S=[0];
  for(;S.length;){let n=S.pop(),q=n*6,a=0,z=best;for(let j=0;j<3;j++){let l=(T.B[q+j]-1e-5-o[j])*d[j],h=(T.B[q+3+j]+1e-5-o[j])*d[j];l>h&&([l,h]=[h,l]);l>a&&(a=l);h<z&&(z=h)}if(a>z)continue;let l=T.N[n*2],h=T.N[n*2+1];if(l>=0){S.push(l,h);continue}
    for(let i=-1-l;i<h;i++){let t=T.o[i]*3;if(r.intersectTriangle(tqA.fromBufferAttribute(P,I[t]),tqB.fromBufferAttribute(P,I[t+1]),tqC.fromBufferAttribute(P,I[t+2]),m.material.side===Os,tqQ)){let e=O.distanceTo(tqQ);e<best&&(best=e,id=k)}}}}}return id};
/* the falling books. One list of places per kind; every pass draws only the ones it can see: the camera, and each of the two lights with a plain copy that exists for its shadow map alone */
var tqCrowd=(o,S,M,mat,box)=>{let s=box.getBoundingSphere(new ln),a=S.attributes.position.array,b=M.attributes.position.array,i=S.index.array,j=M.index.array,P=new Float32Array(a.length+b.length),X=new Uint16Array(i.length+j.length),n=a.length/3,g=new st;P.set(a);P.set(b,a.length);X.set(i);for(let k=0;k<j.length;k++)X[i.length+k]=j[k]+n;g.setAttribute("position",new yt(P,3));g.setIndex(new yt(X,1));
  return{all:new Float32Array(1024),c:s.center,r:s.radius,sh:[o.key,o.top].map(l=>{let A=new bs(g,mat,64);A.customDepthMaterial=tqDepth;A.castShadow=!0;A.frustumCulled=!1;A.tqL=l;A.visible=!1;o.scene.add(A);return A})}};
var tqPut=(o,a,k,e)=>{for(let i=0;i<16;i++){let v=Math.fround(e[i]);a[k+i]!==v&&(a[k+i]=v,o.tqV++)}};
var tqS=new ln,tqSift=(G,at,fr)=>{let A=G.all,B=at.array,w=0,ch=!1,{x,y,z}=G.c;for(let i=0,k=0;i<G.n;i++,k+=16){tqS.center.set(A[k]*x+A[k+4]*y+A[k+8]*z+A[k+12],A[k+1]*x+A[k+5]*y+A[k+9]*z+A[k+13],A[k+2]*x+A[k+6]*y+A[k+10]*z+A[k+14]);tqS.radius=G.r*Math.hypot(A[k],A[k+1],A[k+2])*1.001+.001;if(!fr.intersectsSphere(tqS))continue;for(let j=0;j<16;j++,w++){let v=A[k+j];B[w]!==v&&(B[w]=v,ch=!0)}}ch&&(at.needsUpdate=!0);return w/16};
/* what throws a shadow, as numbers. If neither they nor the light have changed since a shadow map was drawn, that map is still right to the last bit and is kept */
var tqFr=new Qs,tqFrame=(o,c)=>{let n=o.tqM.length*16+o.ribbons.length*17+2,a=o.tqN||(o.tqN=new Float64Array(n)),k=0,put=e=>{for(let i=0;i<16;i++)a[k++]=e[i]};for(let m of o.tqM)put(m.matrixWorld.elements);for(let r of o.ribbons){a[k++]=+r.visible;r.visible?put(r.matrixWorld.elements):k+=16}a[k++]=+!!o.tqOn;a[k]=o.tqV;
  if(o.tqOn){tqFr.setFromProjectionMatrix(tqX.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse));for(let m of Un){let G=o.groups[m],q=tqSift(G,G.iL.instanceMatrix,tqFr);G.iL.count=G.iP.count=q;G.iL.visible=G.iP.visible=q>0}}};
var tqGate=(o,V,ix)=>{let a=o.tqN,L=a.length,m=V.tqS,p=V.matrixWorld.elements,q=V.target.matrixWorld.elements,ch=!1,t=(i,v)=>{m[i]!==v&&(m[i]=v,ch=!0)};m||(m=V.tqS=new Float64Array(L+6).fill(NaN));for(let i=0;i<L;i++)t(i,a[i]);for(let j=0;j<3;j++)t(L+j,p[12+j]),t(L+3+j,q[12+j]);
  if(ch&&o.tqOn){let f=V.shadow.getFrustum();for(let k of Un){let G=o.groups[k],A=G.sh[ix];A.count=tqSift(G,A.instanceMatrix,f);A.visible=A.count>0}}return ch};
/* the same for the picture itself: a frame in which nothing at all has changed is not drawn again */
var tqMoved=o=>{let a=o.tqZ||(o.tqZ=new Float64Array(110).fill(NaN)),k=0,ch=!1,t=v=>{a[k]!==v&&(a[k]=v,ch=!0);k++},p=v=>{t(v.x);t(v.y);t(v.z)},q=v=>{p(v);t(v.w)};p(o.camera.position);q(o.camera.quaternion);o.camera.projectionMatrix.elements.forEach(t);p(o.key.position);p(o.key.target.position);p(o.row.position);for(let i of Un){let b=o.books[i],v=o.pivots[i];p(v.position);q(v.quaternion);p(b.root.position);q(b.root.quaternion);t(b.parts.front?b.parts.front.rotation.y:0)}return ch};
/* everything is used once on a single pixel, in small steps, before the scene is shown: buffers, pipeline states and the shadow shaders do not wait for the first frame, nor for the moment the books start to fall */
var tqOnce=async o=>{let r=o.renderer,s=o.scene,c=o.camera,K=new Map,J=[[s,c]];if(o.books.b1.paged){let m=o.books.b1.firstMat.clone();m.map=new Yt;o.tqKeep.push(m);J.push([new wt(o.books.b1.mesh[0].geometry,m),c,null,s])}await tqWarm(r,J);
  s.traverse(m=>{m.isMesh&&m!==o.floor&&(K.set(m,[m.visible,m.frustumCulled]),m.visible=!1,m.frustumCulled=!1)});let G=Un.map(k=>o.groups[k]),B=k=>o.books[k].mesh,steps=[B("b1"),B("b4"),[...B("b2"),...B("b3"),...B("b5")],G.flatMap(g=>[g.iL,g.iP]),G.flatMap(g=>g.sh),o.ribbons];
  for(let L of steps){await tqTick();L.forEach(m=>{m.visible=!0;m.isInstancedMesh&&(m.count=1)});o.key.tqS=o.top.tqS=null;r.setScissor(0,0,1,1);r.setScissorTest(!0);r.render(s,c);r.clear();r.setScissorTest(!1);L.forEach(m=>m.visible=!1)}
  for(let [m,[v,f]] of K)m.visible=v,m.frustumCulled=f;for(let m of o.ribbons)m.visible=!1;for(let g of G)for(let m of [g.iL,g.iP,...g.sh])m.visible=!1;o.key.tqS=o.top.tqS=null;await tqTick()};
var tqHold=()=>{};
/* the smooth scroller needs a clock only while it is moving. A second after it has settled its listener leaves the ticker, and a ticker without work falls asleep by itself; the next movement starts with one ordinary frame, as before */
var tqLenis=(q,T)=>{let on=1,idle=0,fresh=0,fd=1e3/60,A=q.animate,go=A.fromTo,tk=(r,d,f,m)=>{if(m===2)return;let t=r*1e3;fresh?(q.time=t-fd,fresh=0):q.time&&(fd=Math.min(50,Math.max(4,t-q.time)));q.raf(t);A.isRunning?idle=0:++idle>60&&(T.remove(tk),on=0)};A.fromTo=function(...a){go.apply(A,a);idle=0;on||(on=fresh=1,T.add(tk))};T.add(tk)};
/* ?pages in the address: the printed sheets, end papers and page edges the books were made with. The model on the site has lost the names of its materials, so every part wears the cover. Not shown without the word */
var tqPages=/[?&]pages\b/.test(location.search),tqPart=O=>{let p=O.parent,n=p.name+"|"+O.name,i=p.children.indexOf(O);return/_hb/.test(n)?"headband":/_pages/.test(n)?["pageedge","firstpage","lastpage"][i]:i?"endpaper":"leather"};
var tqIdle=()=>new Promise(r=>window.requestIdleCallback?requestIdleCallback(r,{timeout:400}):setTimeout(r,20)),tqSheet=null,tqAnswer=o=>{let K=new bo(tw());K.flipY=!1;K.colorSpace=zt;K.anisotropy=8;o.answerTex=K};
/* the grain of the paper is worked out once, in thin bands between frames, and shared by the six sheets; each sheet goes to the graphics card ahead of time */
var tqPrint=async o=>{let r=o.renderer,w=1400,h=2050,c=document.createElement("canvas");c.width=w;c.height=h;let x=c.getContext("2d",{willReadFrequently:!0});QM(x,w,h,1);for(let y=0;y<h;y+=50){await tqIdle();let s=x.getImageData(0,y,w,Math.min(50,h-y)),a=s.data;for(let i=0;i<a.length;i+=4){let l=(Math.random()-.5)*7;a[i]+=l;a[i+1]+=l;a[i+2]+=l}x.putImageData(s,0,y)}tqSheet=c;
  for(let k of Un)if(o.books[k].paged){await tqIdle();o.paintPage(k);await tqIdle();r.initTexture(o.books[k].pageTex)}if(o.books.b4.paged&&!o.answerTex){await tqIdle();tqAnswer(o);await tqIdle();r.initTexture(o.answerTex)}};
/* a style is written only when it differs from the last one written there */
var tqSet=(()=>{let W=new WeakMap;return(e,v)=>{let o=W.get(e),d=!o;if(o)for(let k in v)if(o[k]!==v[k]){d=!0;break}d&&(W.set(e,{...o,...v}),Ge.set(e,v))}})();
'''

DECO = r'''{let k=document.querySelector(".sky"),v=document.querySelector(".blog"),a=!1,b=!1,f=()=>k.classList.toggle("tq-off",a||b),w=(e,g,o)=>new IntersectionObserver(l=>g(l[l.length-1]),o).observe(e);
/* the soft sky: covered by the dark lower sections, or the whole page sits in a frame that is scrolled away */
w(k,e=>{a=!e.isIntersecting;f()});v&&w(v,e=>{b=!e.isIntersecting&&e.boundingClientRect.bottom<0;f()},{rootMargin:"60px 0px 0px 0px"})}'''


class Page:
    def __init__(self):
        self.path = os.path.join(SITE, 'index.html')
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{tag}: anchor found {n} times: {old[:90]}'
        self.s = self.s.replace(old, new)

    def cut(self, a, b, new, tag):
        """replace from the unique anchor a up to (not including) the first b after it"""
        assert self.s.count(a) == 1, f'{tag}: anchor found {self.s.count(a)} times: {a[:90]}'
        i = self.s.index(a); j = self.s.index(b, i)
        old = self.s[i:j]
        self.s = self.s[:i] + new + self.s[j:]
        return old


def main():
    p = Page(); r = p.rep

    r('window.__THREE=Mf;window.__gsap=Ge;', LIB.replace('</', '<\\/') + 'window.__THREE=Mf;window.__gsap=Ge;', 'library')

    # ---- three.js: the shadow pass
    r('n=new Qs,i=new ae,s=new ae,a=new Lt,o=new Kl,l=new Jl,', 'n=new Qs,i=new ae,s=new ae,a=new Lt,o=new Kl({colorWrite:!1}),l=new Jl,', 'depth only')
    r('A.alphaTest=T.alphaToCoverage===!0?.5:T.alphaTest,A.map=T.map,', 'A.alphaTest=T.alphaToCoverage===!0?.5:T.alphaTest,A.map=A.alphaTest>0?T.map:null,', 'no picture in the depth pass')
    r('V.isPointLight!==!0&&G.updateMatrices(V,v);for(let Q=0;Q<I;Q++){', 'V.isPointLight!==!0&&G.updateMatrices(V,v);if(G.tq&&!G.tq(V))continue;for(let Q=0;Q<I;Q++){', 'shadow map only when something moved')
    r('G.isPointLightShadow!==!0&&this.type===Eo&&x(G,v),G.needsUpdate=!1}', 'G.isPointLightShadow!==!0&&this.type===Eo&&x(G,v),G.needsUpdate=!1;if(G.tq){let q=r.getContext();q.invalidateFramebuffer(q.FRAMEBUFFER,[q.COLOR_ATTACHMENT0])}}', 'colour of the shadow map is never read')
    r('Q===0&&(r.setRenderTarget(G.map),r.clear());', 'Q===0&&(r.setRenderTarget(G.map),G.tq&&D.buffers.color.setMask(!0),r.clear());', 'a full clear is free, a masked one is not')
    r('(M.castShadow||M.receiveShadow&&A===Eo)&&(!M.frustumCulled||M.intersectsFrustum(n))', '(M.castShadow||M.receiveShadow&&A===Eo)&&(!M.tqL||M.tqL===E)&&(!M.frustumCulled||M.intersectsFrustum(n))', 'shadow copies: own light only')
    r('else if((R.isMesh||R.isLine||R.isPoints)&&(!R.frustumCulled||R.intersectsFrustum($)))', 'else if((R.isMesh||R.isLine||R.isPoints)&&!R.tqL&&(!R.frustumCulled||R.intersectsFrustum($)))', 'shadow copies: not in the picture')

    r('if(!(j.isMesh||j.isPoints||j.isLine||j.isSprite))return;let Te=j.material;', 'if(!(j.isMesh||j.isPoints||j.isLine||j.isSprite)||j.tqL)return;let Te=j.material;', 'shadow copies: no shader of their own')

    # ---- loading: materials first, files in parallel, books merged
    p.cut('async function $M(r,e){let t=new Ma,', 'var Ft="#141b2b",', r'''async function $M(r,e,q){let M=u=>new Promise((x,y)=>ZM().load(u,x,void 0,y)),[o,w]=await Promise.all([M(r.glb),r.glb_lod?M(r.glb_lod):null]),{f,d,p}=q,m={},U=[];for(let x of Un){let{T,v,E}=q.b[x],L=o.scene.getObjectByName(x).clone(!0),D={},F=new Set;L.traverse(O=>{if(!O.isMesh)return;O.castShadow=!0,O.receiveShadow=!0;let N=O.name,V=(Array.isArray(O.material)?O.material:[O.material]).map(G=>{let Z=tqPages?tqPart(O):(G.name||"").toLowerCase();return Z.startsWith("leather")?T:Z.startsWith("endpaper")?d:Z.startsWith("pageedge")?f:Z.startsWith("firstpage")?E:Z.startsWith("lastpage")?p:Z.startsWith("headband")?v:G});V.forEach(G=>F.add(G)),O.material=V.length===1?V[0]:V,N.endsWith("_front")?D.front=O:N.endsWith("_cover")?D.cover=O:N.endsWith("_pages")&&(D.pages=O)}),L.traverse(O=>{O.name.endsWith("_front")&&!D.front&&(D.front=O)});for(let G of F)U.push(...tqMaps(G));await tqTick();let K=[...tqJoin(L,D.front),...D.front?D.front.isMesh?[D.front]:tqJoin(D.front):[]];m[x]={root:L,parts:D,leather:T,firstMat:E,mesh:K,paged:F.has(E)}}await Promise.all(U.map(t=>tqUp(e,t)));return{books:m,ribbonSrc:o.scene.getObjectByName("ribbon"),pageMat:f,lod:w?w.scene:o.scene}}''', 'loading')

    # ---- start: renderer, environment, shaders and pictures side by side, in small steps
    r('powerPreference:"high-performance"});e.setPixelRatio(', 'powerPreference:"high-performance"});e.debug.checkShaderErrors=!1,e.setPixelRatio(', 'no blocking shader checks')
    r('n=new No(e);t.environment=n.fromScene(new Um,.035).texture,', 'n=new No(e);n._setSize(256);let ev=n._allocateTargets();ev.depthBuffer=!0,t.environment=ev.texture,', 'environment')
    # the canvas gets its size at once, while the graphics card has nothing queued that a change of size would have to wait for
    r('let{books:l,ribbonSrc:c,pageMat:h,lod:u}=await $M(this.assets,e);', 'this.resize();let q=tqMats(this.assets,e),[{books:l,ribbonSrc:c,pageMat:h,lod:u}]=await Promise.all([$M(this.assets,e,q),tqRoom(e,n,ev),tqEarly(this,q),...[...Un.flatMap(x=>tqMaps(q.b[x].T)),...tqMaps(q.f)].map(x=>tqUp(e,x))]);await tqTick();this.tqV=0;this.tqM=Un.flatMap(x=>l[x].mesh);', 'start')
    r('this.resize(),this.buildStory(),this.ribbons.forEach(p=>p.visible=!0);try{await e.compileAsync(t,this.camera)}catch{}this.ribbons.forEach(p=>p.visible=!1);for(let p of Un)this.groups[p].iL.visible=this.groups[p].iP.visible=!1;this.bind(),this.loop()}',
      'this.resize(),this.buildStory(),t.onBeforeRender=(R,S,V)=>tqFrame(this,V),i.shadow.tq=V=>tqGate(this,V,0),s.shadow.tq=V=>tqGate(this,V,1);await tqOnce(this);this.canvas.addEventListener("webglcontextrestored",()=>{i.tqS=s.tqS=null,this.needs=!0}),this.bind(),this.loop(),tqTrees(this)}', 'first use ahead of time')

    # ---- printed pages: drawn only if a book has a page to show them on
    r('paintPage(e){let t=this.books[e];if(t.pageTex)return;', 'paintPage(e){let t=this.books[e];if(t.pageTex||!t.paged)return;', 'pages')
    r('if(e>.55&&!this.answerTex){let K=new bo(tw());K.flipY=!1,K.colorSpace=zt,K.anisotropy=8,this.answerTex=K}', 'e>.55&&!this.answerTex&&this.books.b4.paged&&tqAnswer(this);', 'answer page')
    r('setTimeout(()=>{let p=()=>{let m=this._pagesTodo.shift();m&&(this.paintPage(m),(window.requestIdleCallback||setTimeout)(p))};p()},1200);', 'setTimeout(()=>{Un.some(p=>l[p].paged)&&tqPrint(this)},1200);', 'pages: in small steps')
    r('function QM(r,e,t){r.fillStyle=y2,', 'function QM(r,e,t,k){if(!k&&tqSheet){r.drawImage(tqSheet,0,0);return}r.fillStyle=y2,', 'paper once')
    r('r.fillStyle=i,r.fillRect(0,0,e*.12,t);let s=r.getImageData(0,0,e,t),a=s.data;', 'r.fillStyle=i,r.fillRect(0,0,e*.12,t);if(k)return;let s=r.getImageData(0,0,e,t),a=s.data;', 'paper once 2')
    r('p.map!==m&&(p.map=m,p.needsUpdate=!0);', 'this.books.b4.paged&&p.map!==m&&(p.map=m,p.needsUpdate=!0);', 'answer page 2')

    # ---- pointer
    r('let n=this.ray.intersectObject(this.row,!0);this.setHover(n.length?n[0].object.userData.bookId:null)}', 'this.setHover(tqHit(this))}', 'pointer')

    # ---- the falling books
    r('let S=cb(_.map(A=>A.index?A.toNonIndexed():A)),M=cb(x.map(A=>A.index?A.toNonIndexed():A));', 'let S=cb(_),M=cb(x);', 'indexed')
    r('let v=new bs(S,g.leather,64),E=new bs(M,this.pageMat,64);for(let A of[v,E])A.castShadow=!0,A.receiveShadow=!0,A.frustumCulled=!1,A.count=0,this.scene.add(A);n[m]={iL:v,iP:E,n:0}}',
      'let v=new bs(S,g.leather.clone(),64),E=new bs(M,this.pageMat,64);E.instanceMatrix=v.instanceMatrix;for(let A of[v,E])A.receiveShadow=!0,A.frustumCulled=!1,A.count=0,A.boundingSphere=new ln,this.scene.add(A);n[m]={iL:v,iP:E,n:0,...tqCrowd(this,S,M,g.leather,T)}}', 'crowd meshes')
    r('for(let K of this.crowd){let de=n((e-K.t0)/.07),Re=Math.pow(1-de,3),De=u(K);', 'let b=e>.185;if(b)for(let K of this.crowd){let de=n((e-K.t0)/.07),We=K.w===void 0?K.w=this.rowOrder.find(X=>X.c===K)||null:K.w;if(!We&&K.d0===de&&K.c0===c)continue;K.d0=de,K.c0=c;let Re=Math.pow(1-de,3),De=u(K);', 'crowd: only what moves')
    r('Re*.3,"YXZ"));let We=this.rowOrder.find(X=>X.c===K);We&&f(We,_,x),', 'Re*.3,"YXZ"));We&&f(We,_,x),', 'crowd: only what moves 2')
    r('K.g.iL.setMatrixAt(K.k,g),K.g.iP.setMatrixAt(K.k,g)}let b=e>.185;for(let K of Un){let de=this.groups[K];de.iL.instanceMatrix.needsUpdate=!0,de.iP.instanceMatrix.needsUpdate=!0,de.iL.visible=de.iP.visible=b}',
      'tqPut(this,K.g.all,K.k*16,g.elements)}this.tqOn=b;for(let K of Un){let de=this.groups[K];de.iL.visible=de.iP.visible=b;for(let A of de.sh)A.visible=b}', 'crowd: places')

    # ---- the frame
    r('project(e){let t=this.canvas.clientWidth,n=this.canvas.clientHeight,', 'project(e){let t=this.cw,n=this.ch,', 'no layout reads')
    r('this.renderer.setSize(e,t,!1),this.camera.aspect=e/t,', '(e!==this.cw||t!==this.ch)&&this.renderer.setSize(e,t,!1),this.cw=e,this.ch=t,this.tqE=!0,this.camera.aspect=e/t,', 'resize only on a new size')
    r('let m=this.canvas.clientWidth,g=this.canvas.clientHeight;this.camera.setViewOffset(m,g,-m*this._offX,-g*this._off,m,g)}this.lastStory&&this.emit("story",this.lastStory);',
      'let m=this.cw,g=this.ch;this.camera.setViewOffset(m,g,-m*this._offX,-g*this._off,m,g),this.tqE=!0,mv=1}this.lastStory&&(this.tqE||this.lastStory!==this.tqP)&&(this.tqE=!1,this.tqP=this.lastStory,this.emit("story",this.lastStory));', 'overlay only when it can differ')
    r('(p||this.needs||this.frames>0)&&(this.renderer.render(this.scene,this.camera),window.__renders=(window.__renders||0)+1,this.needs=!1,this.frames=p?6:this.frames-1)};e()}',
      'if(p||this.needs||this.frames>0){(tqMoved(this)||this.needs)&&(this.renderer.render(this.scene,this.camera),window.__renders=(window.__renders||0)+1,this.tqE=!0),this.needs=!1,this.frames=p?6:this.frames-1}else mv||this.tqE||(x=0,q++,z=t,Ge.ticker.remove(tqHold))};'
      # asleep: nothing moves and nothing is booked. The easing that would have gone on unseen meanwhile is made up in one go
      'this.tqNap=()=>{if(!z)return;let k=Math.floor((performance.now()-z)/dt+.01),o=Tf?1:this.progress>.03?.12:.06,g=(P,T,q)=>P.set(T.x+(P.x-T.x)*q,T.y+(P.y-T.y)*q,T.z+(P.z-T.z)*q),h=Math.min(1,this.progress/.12);z=0;if(k<1)return;g(this.camera.position,this._tv,Math.pow(1-o,k)),g(this._lk,this.lookTarget||this.lookBase,Math.pow(1-o,k)),this.camera.lookAt(this._lk),g(this.key.position,{x:(-4+this.mouse.x*5)*(1-h)+-2.5*h,y:7.5*(1-h)+13*h,z:(4.5+this.mouse.y*1.5)*(1-h)+4*h},Math.pow(.92,k))},'
      'this.tqGo=k=>{(!x||k)&&(this.tqNap(),this.visible&&this.onScreen&&(Ge.ticker.add(tqHold),w=0,bk()))},Ge.ticker.add(tqHold),e()}', 'draw only what changed, sleep when nothing does')
    r('loop(){let e=()=>{if(requestAnimationFrame(e),!this.visible||!this.onScreen)return;let t=performance.now()/1e3,',
      # q: only the frame booked last counts. A page that shows this one in a frame swaps requestAnimationFrame for its own and holds frames back while the frame is out of sight
      'loop(){let x=0,q=0,z=0,w=0,dt=1e3/60,bk=()=>{let k=++q;x=1,requestAnimationFrame(()=>{k===q&&e()})},e=()=>{if(x=0,!this.visible||!this.onScreen){Ge.ticker.remove(tqHold);return}bk();let mv=0,t=performance.now();w&&(dt=Math.min(50,Math.max(4,t-w))),w=t;let ', 'a loop that can sleep')
    r('window.addEventListener("pointermove",t=>{this.mouse.set(', 'window.addEventListener("pointermove",t=>{this.tqGo&&this.tqGo(),this.mouse.set(', 'wake: pointer')
    r('new IntersectionObserver(t=>{this.onScreen=t[0].isIntersecting,this.onScreen&&(this.frames=10)})', 'new IntersectionObserver(t=>{this.tqNap&&this.tqNap(),this.onScreen=t[0].isIntersecting,this.onScreen&&(this.frames=10,this.tqGo&&this.tqGo(1))})', 'wake: on screen')
    r('document.addEventListener("visibilitychange",()=>{this.visible=!document.hidden})', 'document.addEventListener("visibilitychange",()=>{this.tqNap&&this.tqNap(),this.visible=!document.hidden,this.tqGo&&this.tqGo(1)})', 'wake: tab')
    r('addEventListener("resize",()=>this.resize()),this.onScreen=!0,', 'addEventListener("resize",()=>{this.tqGo&&this.tqGo(),this.resize()}),this.onScreen=!0,', 'wake: size')
    r('setHover(e){if(e===this.hover)return;', 'setHover(e){if(e===this.hover||!this.tqGo)return;this.tqGo();', 'wake: hover')
    r('openBook(e){if(this.busy||this.open)return;', 'openBook(e){if(this.busy||this.open||!this.tqGo)return;this.tqGo();', 'wake: open')
    r('closeBook(){if(!this.open||this.busy)return;', 'closeBook(){if(!this.open||this.busy)return;this.tqGo();', 'wake: close')
    r('wave(){this.open||this.progress>.02||Un.forEach(', 'wave(){this.tqGo(),this.open||this.progress>.02||Un.forEach(', 'wake: wave')
    r('setProgress(e){this.progress=e,', 'setProgress(e){this.tqGo&&this.tqGo(),this.progress=e,', 'wake: scroll')
    r('i.tqS=s.tqS=null,this.needs=!0})', 'i.tqS=s.tqS=null,this.needs=!0,this.tqGo()})', 'wake: context')

    # ---- the clocks behind the scenes stop as well: smooth scrolling only while it is moving, the scroll library's empty loop only where it is needed (an old Firefox repaint bug; Safari keeps it too)
    r('Ge.ticker.add(r=>Gr.raf(r*1e3)),', 'tqLenis(Gr,Ge.ticker),', 'scroller clock')
    r('sleep:function(){(h?cancelAnimationFrame:clearTimeout)(l),Dc=0,c=Lc}', 'sleep:function(){(h?cancelAnimationFrame:clearTimeout)(l),l=0,Dc=0,c=Lc}', 'a frame is cancelled once')
    r('iE=function r(){return Wc&&requestAnimationFrame(r)}', 'iE=function r(){return Wc&&!/Chrom(e|ium)\\//.test(navigator.userAgent)&&requestAnimationFrame(r)}', 'empty loop')

    # ---- the overlay: a style, a class or a text is written only when it differs from what is there; hidden labels are not moved
    a = p.s.index('function Y2(r){'); b = p.s.index('rw({split:Xb,reduce:Af,lenis:Gr});', a)
    y = p.s[a:b]
    def yr(old, new, n=1):
        nonlocal y
        assert y.count(old) == n, f'overlay: {old[:60]} found {y.count(old)} times'
        y = y.replace(old, new)
    yr('Ge.set(', 'tqSet(', 12)
    yr('"#heroCopy"', 'tqHC')
    yr('tqSet("#halo",{y:-a*innerHeight*.4,scale:1+a*.6,autoAlpha:a<1?1:0});', 'tqSet(tqHL,{y:-a*innerHeight*.4,scale:1+a*.6,autoAlpha:a<1?1:0}),tqHL.classList.toggle("tq-off",a>=1);')
    yr('u.className=d<2?"dark":"",', 'u.className!==(d<2?"dark":"")&&(u.className=d<2?"dark":""),')
    yr('if(r.spread){', 'if(X2.tq&&!(s>0&&i<1))X2.forEach(({e:g})=>tqSet(g,{autoAlpha:0})),tqSet(q2,{autoAlpha:0});else if(r.spread){X2.tq=1;')
    yr('V2.textContent=ow.slice(0,Math.round(ow.length*kn(e,.23,.3))),', 'tqText(V2,ow.slice(0,Math.round(ow.length*kn(e,.23,.3)))),')
    p.s = p.s[:a] + 'var tqHC=Vi("#heroCopy"),tqHL=Vi("#halo"),tqText=(e,t)=>{e.tqT!==t&&(e.tqT=e.textContent=t)};' + y + p.s[b:]

    # ---- navigation: its position is worked out before anything else in the frame has touched the page, so reading the scroll position costs no extra layout
    r('Gb=0,Wb=()=>{let r=scrollY;Hm.style.top=Math.max(0,U2.offsetHeight-r)+"px",', 'Gb=0,tqBh=U2.offsetHeight,Wb=()=>{let r=scrollY;Hm.style.top=Math.max(0,tqBh-r)+"px",', 'banner height')
    r('addEventListener("scroll",Wb,{passive:!0});addEventListener("resize",Wb);Wb();',
      'addEventListener("scroll",e=>{(e.target===document||e.target===window)&&Wb()},{passive:!0,capture:!0});addEventListener("resize",()=>{tqBh=U2.offsetHeight,Wb()});window.ResizeObserver&&new ResizeObserver(()=>{tqBh=U2.offsetHeight}).observe(U2);Wb();', 'navigation first')

    # ---- the first answer is open from the start, far below the first screen. It opened with a half-second animation nobody could see, while the places where the lower
    #      sections come to life were being measured: how far they had moved depended on how fast the page had loaded
    r('e(r[0],!0),addEventListener("resize",', '(t=>{t.style.transition="none",e(r[0],!0),t.offsetHeight,t.style.transition=""})(ss(".a",r[0])),addEventListener("resize",', 'first answer')

    # ---- the places of the forty scroll-driven parts were measured five times over at the start, each time with a layout per part: on creation, when the page was parsed,
    #      when the fonts were there and twice when everything had loaded. Gone: the second of the two at the end, and the one for the fonts if they were there already
    r('addEventListener("load",()=>rt.refresh());document.fonts&&document.fonts.ready.then(()=>rt.refresh());', 'document.fonts&&![...document.fonts].every(r=>r.status==="loaded")&&document.fonts.ready.then(()=>rt.refresh());', 'measured once per change')

    # ---- endless decorations stand still while nobody can see them
    r('rw({split:Xb,reduce:Af,lenis:Gr});', 'rw({split:Xb,reduce:Af,lenis:Gr});' + DECO, 'decorations')
    r('.lite .sky i{animation:none!important}', '.tq-off i{animation-play-state:paused!important}.lite .sky i{animation:none!important}', 'decorations css')

    # ---- the book pictures are asked for by the last lines of the page: the program has arrived by then and has not started yet
    m = re.search(r'<script>window\.__ASSETS=(\{.*?\})</script>', p.s); assert m
    import json
    A = json.loads(m.group(1)); L = [A[f'b{i}_{k}'] for k in ('albedo', 'orm', 'normal') for i in range(1, 6)] + [A['pageedge_albedo'], A['pageedge_normal']]
    assert len(set(L)) == 17 and all(os.path.exists(os.path.join(SITE, u)) for u in L)
    r('</script>\n</body>', '</script>\n' + ''.join(f'<link rel="preload" as="fetch" crossorigin fetchpriority="low" href="{u}">' for u in L) + '\n</body>', 'pictures early')

    open(p.path, 'w', encoding='utf-8').write(p.s)
    print('patched', os.path.getsize(p.path))


if __name__ == '__main__':
    main()
