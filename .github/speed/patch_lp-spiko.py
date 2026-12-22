#!/usr/bin/env python3
"""Speed patches for Spiko, lp/site/spiko/ (run once on a clean main, from the repo root). Plain python, no packages.

Nothing here changes what is drawn. What was wrong, by size of the waste, and what each patch does:

ONE FULL-WINDOW CANVAS, SEVEN SCENES IN IT
  F1 every scene on screen was drawn on every display frame although most of them stand still: the calculator's stack alone
     is 29-41 coins of 65 000 triangles, twice (picture and shadow), 3.8-5.4 million triangles a frame, for ever. With no scene
     on screen the canvas was still cleared and shown again at every frame. Now a frame is drawn when something in it moved
     by more than 1e-5 since the last drawn one (0.003 of a pixel), or its place on screen changed.
  F2 a coin that lies in the stack hides its own underside, and the coin above hides its relief: 65 444 -> 21 854 triangles.
     What can be seen was checked with a depth buffer for all 51 pairs of coins, from every side and from the light. The stack's
     shadow map is drawn when a coin moves, not when the whole stack is turned (light and coins turn together).
  F3 the first screen's shadow map (2048) went on being drawn after its floor had faded out, with nothing to fall on.
  F4 the coins inside the vault, 327 000 triangles, were drawn behind the closed door.
  F6 the eight portraits always face the camera: the back halves of their rims and their back faces are not sent any more.
  F5 a see-through two-sided material makes three.js draw twice and look its program up again each time: 10 look-ups a frame for
     the reflection of the first coin. Now two meshes, back then front, same order. Coins of different scenes shared
     two materials, so every scene looked its programs up again after the previous one: now each scene has its own.
START
  S1 23 shaders were compiled inside the first frame, and more when the vault slides in (its lamp changes the shaders of the
     neighbours). Now they are compiled in the driver's threads ahead of time, their tables are read one by one, textures and first
     draws are done in small pieces while the page is idle.
  S2 the environment was decoded on the main thread; now in a worker, through a table with the same values. The prefilter runs in pieces.
LOAD
  L1 the first coin waited for all six files, 1.7 MB as sent. It needs two of them, 0.65 MB; the other four follow.
  L2 the five models carried 9 copies of 4 textures: one copy each now. The environment is stored as differences from its
     neighbours and packed: 806 -> 388 KB (with the host's gzip 637 -> 388); every byte is restored.
PAGE
  D1 the figures of the dashboard, the odometer, the ring, the logo strip and the hint arrows were rewritten or animated
     while far off screen. The ring moved by 0.006 pixels a second with a 0.9 s transition: a repaint on nearly every frame.
  D2 moving the mouse over the backers tested up to 65 000 triangles per coin and event; a coin is a disc, two formulas answer the same.
  D3 "resize" without a change of size reallocated the full-window canvas twice.
  D4 the frame loop read the position of all eight scenes at every frame; now only of those on screen, and of all after a scroll.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import hashlib, json, math, os, re, struct, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'lp', 'site', 'spiko')

ENV, COIN, VAULT, LOCK, MEDAL, STARS = ('3f7c70373b98', 'b6d9268e279b', 'bbd042ff2275', '76ba733a7346', 'c5a65de48b5e', '76cfca8d3f7c')

LIB = r'''
/* ---- drawing only what changed, and everything prepared ahead: .github/speed/patch_lp-spiko.py ---- */
var tqD=0,tqF=1,tqOn=!1,tqAt=-1e9,tqMv=1,tqMs=0,tqLk=0,tqJobs=[],tqGo=()=>{tqAt=performance.now();tqMv++};addEventListener("scroll",tqGo,{passive:!0});ja&&ja.on("scroll",tqGo);for(let k of["focus","pageshow"])addEventListener(k,()=>{tqF=1});
/* let the browser breathe between two pieces of work; a message, because chained timers are clamped to 4 ms */
var tqMc=new MessageChannel,tqMq=[];tqMc.port1.onmessage=()=>tqMq.shift()();var tqTick=()=>new Promise(r=>{tqMq.push(r);tqMc.port2.postMessage(0)}),tqNap=n=>new Promise(r=>setTimeout(r,n));
var tqPaint=new Promise(r=>{requestAnimationFrame(()=>setTimeout(r,0));setTimeout(r,400)});
/* one small background job at a time, in the idle part of a frame, held back a little while the page is being scrolled */
var tqIdle=()=>new Promise(r=>{let k=0,w=0,ask=()=>window.requestIdleCallback?requestIdleCallback(f,{timeout:400}):setTimeout(f,15),f=d=>{if(performance.now()-tqAt<160&&!w++)setTimeout(ask,120);else if(d&&!d.didTimeout&&d.timeRemaining()<4&&k++<6)ask();else r()};ask()});
/* how far a scene is from the screen: the nearest one is prepared first, and without waiting for idle time */
var tqFar=e=>{let r=e.el.getBoundingClientRect();return Math.max(0,-r.bottom,r.top-innerHeight)},tqStep=e=>()=>tqFar(e)<innerHeight*1.5?tqTick():tqIdle();
/* the numbers a scene is drawn from, against those of its last drawn frame */
var tqV=t=>t?t.id*64+t.version:0,tqNew=(a,b)=>{if(!b||a.length!==b.length)return!0;for(let i=0;i<a.length;i++)if(!(Math.abs(a[i]-b[i])<=1e-5))return!0;return!1};
/* a scene has its own copy of the shared materials: one shared between scenes with different lights is looked up again at every change of scene */
var tqO={},tqOwn=(m,k)=>k===void 0?m:tqO[k+m.uuid]||(tqO[k+m.uuid]=m.clone());
/* made before the scene's own faces: three.js draws in the order of material ids, and where two parts of a coin touch, the later one is seen */
var tqSet=k=>{k===void 0||al.traverse(o=>{o.isMesh&&o.material.name!=="enamel"&&tqOwn(o.material,k)})};
/* the same rim without the triangles nobody can see. In the stack: the underside, up to 0.925 of the radius, which lies on the coin below. Among the backers, whose coins always face the camera: all behind the outer wall */
var tqCut=(g,gone)=>{let p=g.attributes.position,q=p.count,R=new Float64Array(q),Y=new Float64Array(q),i=g.index.array,k=new i.constructor(i.length),c=0;for(let v=0;v<q;v++){let x=p.getX(v),z=p.getZ(v);R[v]=Math.sqrt(x*x+z*z);Y[v]=p.getY(v)}for(let t=0;t<i.length;t+=3){let a=i[t],b=i[t+1],d=i[t+2];gone((R[a]+R[b]+R[d])/3,(Y[a]+Y[b]+Y[d])/3)||(k[c++]=a,k[c++]=b,k[c++]=d)}let n=new Mn;for(let a in g.attributes)n.setAttribute(a,g.attributes[a]);n.setIndex(new fn(k.slice(0,c),1));return n};
/* lying coins whose neighbour above is set off so far that a sliver of the relief shows (measured for every pair) */
var tqPeep=new Set([15,16,18,19,22,25,28,31,34,37,40,43,44,46,47,49,50]);
/* depth material of a scene's shadow, compiled ahead like the others */
var tqDepth=(e,g,inst)=>{let m=new Kl({side:ji}),o=inst?new Gr(g,m,1):new en(g,m);e.depth=(map=Jh.eur)=>{let a=Xe.getRenderTarget();Xe.setRenderTarget(tqRt=tqRt||new ui(1,1));for(let z of[map,null])m.map=z,Xe.compile(o,e.camera,e.scene);Xe.setRenderTarget(a)};return m},tqRt;
/* shaders compile in the driver's threads, then their tables are read one program at a time, textures go up one at a time */
var tqProg=async step=>{let q=Xe.info.programs;for(let n=0;n++<1500&&!Xe.getContext().isContextLost()&&q.some(p=>!p.isReady());)await tqNap(10);for(let p of[...q])p.tq||(p.tq=1,await step(),p.getUniforms(),p.getAttributes())};
var tqTex=async(t,step)=>{for(let n=0;!t.image&&n++<80;)await tqNap(25);let i=t.image;if(!i)return;i.decode&&await i.decode().catch(()=>{});await step();t.version>0&&Xe.initTexture(t)};
async function tqReady(e,step,now){let jobs=[],had=new Set,seen=new Set,tex=new Set;
  for(let mode of e.modes||[null]){let L=new Set,back=mode&&mode();e.scene.traverseVisible(o=>{o.isMesh&&L.add(o)});back&&back();
    let done=new Map;for(let o of L){let m=o.material,k=m.uuid+!!o.isInstancedMesh;if(!done.has(k)){await step();back=mode&&mode();Xe.compile(o,e.camera,e.scene);back&&back();done.set(k,Xe.properties.get(m).currentProgram);for(let n of["map","normalMap","roughnessMap","metalnessMap"])m[n]&&tex.add(m[n])}
      let p=done.get(k),g=o.geometry,q=p.id+"/"+g.id;if(had.has(q))continue;had.add(q);if(seen.has(g.id)&&jobs.some(j=>j.p===p&&j.mode===mode))continue;seen.add(g.id);let j=jobs.find(j=>j.p===p&&j.mode===mode);j||jobs.push(j={e,p,mode,now,set:new Set});j.set.add(o)}}
  e.depth&&(await step(),e.depth());await tqProg(step);for(let t of tex)await tqTex(t,step);
  now?tqJobs.unshift(...jobs,{now,end:()=>{e.hold=0;tqF=1}}):(e.hold=0,tqF=1,tqJobs.push(...jobs))}
/* the first draw of a shader and of a geometry costs the driver much more than the next ones: done for one pixel, one shader at a time, before the scene comes on screen. The whole canvas is redrawn in the same frame */
function tqFirst(j){if(j.end)return j.end();let {e,set,mode}=j;if(e.active)return;let back=mode&&mode(),S=[];e.scene.traverse(o=>{if(o.isMesh){S.push([o,o.visible,o.frustumCulled,o.count]);o.visible=set.has(o);o.frustumCulled=!1;o.isInstancedMesh&&(o.count=1)}});
  Xe.setViewport(0,0,Yh,Ra);Xe.setScissor(0,0,1,1);Xe.render(e.scene,e.camera);for(let[o,v,f,c]of S)o.visible=v,o.frustumCulled=f,o.isInstancedMesh&&(o.count=c);back&&back();e.re=1}
/* environment: stored as differences from a guess made of the neighbours to the left and above; one table gives the same half floats as the loader's own formula */
var tqWork=async(b,tab)=>{let w=1024,h=512,n=w*h,v;
  /* packed in the file itself, so that the size on the wire does not depend on the host; browsers older than 2023 have no unpacker of their own */
  try{v=new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("deflate"))).arrayBuffer())}catch{v=new Uint8Array(4*n);
   let s=new Uint8Array(b),p=2,q=0,z=0,k=0,bits=c=>{for(;k<c;k+=8)z|=s[p++]<<k;let x=z&(1<<c)-1;z>>>=c;k-=c;return x},
    /* a table for every possible 15 bits: symbol and length in one look */
    tree=L=>{let c=new Uint16Array(16),o=new Uint16Array(17),T=new Uint16Array(32768);for(let x of L)c[x]++;c[0]=0;for(let i=1;i<16;i++)o[i+1]=o[i]+c[i]<<1;L.forEach((x,i)=>{if(!x)return;let g=o[x]++,r=0;for(let j=0;j<x;j++)r|=(g>>j&1)<<x-1-j;for(let e=i<<4|x;r<32768;r+=1<<x)T[r]=e});return T},
    sym=T=>{for(;k<15;k+=8)z|=s[p++]<<k;let e=T[z&32767];if(!e)throw new Error("env");z>>>=e&15;k-=e&15;return e>>4},
    LB=[],LE=[],DB=[],DE=[];for(let i=0,x=3;i<29;i++)LE[i]=i<8||i===28?0:(i>>2)-1,LB[i]=i===28?258:x,x+=1<<LE[i];for(let i=0,x=1;i<30;i++)DE[i]=i<4?0:(i>>1)-1,DB[i]=x,x+=1<<DE[i];
    for(let end=0;!end;){end=bits(1);let t=bits(2),lt,dt;if(t===0){p-=k>>3;z=k=0;let m=s[p]|s[p+1]<<8;p+=4;v.set(s.subarray(p,p+m),q);p+=m;q+=m;continue}
      if(t===1)lt=tree([...Array(288).keys()].map(i=>i<144?8:i<256?9:i<280?7:8)),dt=tree(Array(30).fill(5));else{let a=bits(5)+257,d=bits(5)+1,c=bits(4)+4,L=Array(19).fill(0);for(let i=0;i<c;i++)L[[16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15][i]]=bits(3);let T=tree(L),A=[];for(;A.length<a+d;){let x=sym(T);if(x<16)A.push(x);else{let y=x===16?A[A.length-1]:0,m=x===16?3+bits(2):x===17?3+bits(3):11+bits(7);for(;m--;)A.push(y)}}lt=tree(A.slice(0,a));dt=tree(A.slice(a))}
      for(let x;(x=sym(lt))!==256;){if(x<256)v[q++]=x;else{let m=LB[x-=257]+bits(LE[x]),y=sym(dt),d=DB[y]+bits(DE[y]);for(;m--;q++)v[q]=v[q-d]}}}
    if(q!==4*n)throw new Error("env")}
  if(v.length!==4*n)throw new Error("env");
  let E=new Uint8Array(n),R=new Uint8Array(n),G=new Uint8Array(n),B=new Uint8Array(n),d=new Uint16Array(n*4),S=new Float64Array(64);for(let i=0;i<64;i++)S[i]=i<32?1/2**(32-i):2**(i-32);
  for(let i=0,l=0;i<n;i++)E[i]=l=l+v[i]&255;
  for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i++){let e=E[i],a=x?i-1:y?i-w:-1,u=y?i-w:a,c=y&&x<w-1?i-w+1:u,r=0,g=0,l=0;
    if(a>=0){let ea=E[a],eu=E[u],ec=E[c];if(ea===e&&eu===e&&ec===e){r=(2*R[a]+R[u]+R[c])/4;g=(2*G[a]+G[u]+G[c])/4;l=(2*B[a]+B[u]+B[c])/4}else{let sa=S[ea-e+32]*2,su=S[eu-e+32],sc=S[ec-e+32];r=(R[a]*sa+R[u]*su+R[c]*sc)/4;g=(G[a]*sa+G[u]*su+G[c]*sc)/4;l=(B[a]*sa+B[u]*su+B[c]*sc)/4}}
    let q=Math.floor(g+.5),t=e<<8,o=i*4;q=(q>255?255:q)+v[n*2+i]&255;G[i]=q;d[o+1]=tab[t|q];let f=q+1,m=g+1;q=Math.floor(r*f/m+.5);q=(q>255?255:q)+v[n+i]&255;R[i]=q;d[o]=tab[t|q];q=Math.floor(l*f/m+.5);q=(q>255?255:q)+v[n*3+i]&255;B[i]=q;d[o+2]=tab[t|q];d[o+3]=15360}
  return d};
var tqHdr=async(u,got)=>{let q=await fetch(u);if(!q.ok)throw new Error(u+" "+q.status);let b=await q.arrayBuffer();got();let tab=new Uint16Array(65536);for(let e=112;e<144;e++){let I=Math.pow(2,e-128)/255;for(let m=0;m<256;m++)tab[e<<8|m]=or.toHalfFloat(Math.min(m*I,65504))}
  let d=await new Promise((y,n)=>{let k=URL.createObjectURL(new Blob(["onmessage=e=>{("+tqWork+")(e.data[0],e.data[1]).then(d=>postMessage(d,[d.buffer]),()=>postMessage(0))}"],{type:"text/javascript"})),w=new Worker(k);w.onmessage=e=>{w.terminate();URL.revokeObjectURL(k);e.data?y(e.data):n()};w.onerror=n;w.postMessage([b,tab])}).catch(()=>tqWork(b,tab));
  let t=new ur;new ah()._applyTexData(t,{width:1024,height:512,data:d,type:Yn,colorSpace:qn,minFilter:Ae,magFilter:Ae,generateMipmaps:!1,flipY:!0});return t};
/* the prefilter of PMREMGenerator, same passes in the same order, in pieces: the big levels face by face */
async function tqPm(data){let n=new ha(Xe);n._setSize(256);let q=n._allocateTargets(),r=Xe;qd=q.texture;n._equirectMaterial=iy();
  let to=(rt,f)=>{let a=r.autoClear,b=r.getRenderTarget();r.autoClear=!1;r.setRenderTarget(rt);f();r.setRenderTarget(b);r.autoClear=a};
  for(let m of[n._equirectMaterial,n._ggxMaterial]){let b=r.getRenderTarget();r.setRenderTarget(q);r.compile(new en(n._lodMeshes[0].geometry,m),bu);r.setRenderTarget(b);await tqTick()}
  await tqSoon();await tqProg(tqTick);let t=await data;t.mapping=ia;r.initTexture(t);await tqTick();
  let M=n._lodMeshes,k=M.length-1,mx=n._lodMax,pp=n._pingPongRenderTarget,o=n._ggxMaterial,l=o.uniforms;n._textureToCubeUV(t,q);r.setRenderTarget(null);
  for(let s=1;s<=k;s++){let c=s/k,h=(s-1)/k,z=n._sizeLods[s],x=3*z*(s>mx-la?s-mx+la:0),y=4*(n._cubeSize-z),g=M[s].geometry,parts=s<3?6:1,N=g.attributes.position.count;M[s].material=o;
    for(let i=0;i<parts;i++){await tqTick();l.envMap.value=q.texture;l.roughness.value=Math.sqrt(c*c-h*h)*(c*1.25);l.mipInt.value=mx-(s-1);g.setDrawRange(i*N/parts,N/parts);ua(pp,x,y,3*z,2*z);to(pp,()=>r.render(M[s],bu))}
    g.setDrawRange(0,1/0);l.envMap.value=pp.texture;l.roughness.value=0;l.mipInt.value=mx-s;ua(q,x,y,3*z,2*z);to(q,()=>r.render(M[s],bu))}
  q.scissorTest=!1;ua(q,0,0,q.width,q.height);t.dispose();n.dispose();return q.texture}
/* the first coin's shaders compile while its files are still travelling: materials with the same features have the same program */
async function tqSoon(){let s=new Za,c=new ln,l=new pr(16777215,1),f=new Ie,g=new Mn,z=new xn,A=(k,n)=>g.setAttribute(k,new fn(new Float32Array(3*n),n)),u=()=>({value:0});A("position",3);A("normal",3);A("uv",2);l.castShadow=!0;s.add(l);s.environment=qd;
  for(let d of[ji,Zn,ls])for(let mk of[()=>new ci({clearcoat:1,map:z,normalMap:z}),()=>new ci({clearcoat:1}),()=>new Cs({metalnessMap:z,roughnessMap:z,normalMap:z})]){let m=mk();m.side=d;d!==ji&&(m.transparent=!0,m.onBeforeCompile=tqRefl(u(),u(),u()));f.add(new en(g,m))}
  f.add(new en(g,new Zo({opacity:.1})),new en(g,new zi({map:z,transparent:!0,depthWrite:!1})));for(let o of f.children)await tqTick(),Xe.compile(o,c,s);
  let e={camera:c,scene:s};tqDepth(e,g);await tqTick();e.depth(z)}
/* textures that several models use travel once, in one of them */
var tqSh={},tqShare=k=>{let s=tqSh[k];if(!s){let go;s=tqSh[k]=new Promise(r=>go=r);s.go=go}return s};
/* is the ray through this coin? Outside a slightly larger disc: no. Through a slightly smaller one, well inside the closed surface: yes. In between (its very edge): ask the triangles, as before */
var tqRo=new F,tqRd=new F,tqRm=new Yt,tqDisc=(R,H)=>{let a=tqRd.x*tqRd.x+tqRd.z*tqRd.z,b=tqRo.x*tqRd.x+tqRo.z*tqRd.z,c=tqRo.x*tqRo.x+tqRo.z*tqRo.z-R*R,q=b*b-a*c;if(q<0||a<1e-12&&c>0)return-1;q=Math.sqrt(q);let t0=a<1e-12?-1/0:(-b-q)/a,t1=a<1e-12?1/0:(-b+q)/a,y0=(-H-tqRo.y)/tqRd.y,y1=(H-tqRo.y)/tqRd.y;y0>y1&&([y0,y1]=[y1,y0]);let s=Math.max(t0,y0);return s<=Math.min(t1,y1)&&s>0?s:-1};
var tqPick=(caster,coins)=>{let best=-1,at=1/0;coins.forEach((q,i)=>{let rim=q.tqRim||(q.traverse(o=>{o.name==="rim"&&(q.tqRim=o)}),q.tqRim);tqRm.copy(rim.matrixWorld).invert();tqRo.copy(caster.ray.origin).applyMatrix4(tqRm);tqRd.copy(caster.ray.origin).add(caster.ray.direction).applyMatrix4(tqRm).sub(tqRo);
  let t=tqDisc(1.001,.091);if(t<0||t>=at)return;if(tqDisc(.98,.049)<0&&!caster.intersectObject(q,!0).length)return;at=t;best=i});return best};
/* the page is also shown in a frame on another page: when that frame is scrolled away, nothing here is on screen */
var tqEye=!0,tqBack=[];uv.isConnected&&new IntersectionObserver(e=>{let v=e[e.length-1].isIntersecting;if(v===tqEye)return;tqEye=v;tqF=1;v&&tqBack.forEach(f=>f())}).observe(uv);
/* is this element on screen, or within 200 px of it? f: bring it up to date */
var tqNear=(el,f=()=>{})=>{let v=!0,o={get on(){return v&&tqEye}},c=e=>{let w=e[e.length-1].isIntersecting,b=v;v=w;w&&!b&&f()},k={rootMargin:"200px 0px"};try{new IntersectionObserver(c,{root:document,...k}).observe(el)}catch{new IntersectionObserver(c,k).observe(el)}tqBack.push(()=>{v&&f()});return o};
oi(".spin-hint").forEach(h=>new IntersectionObserver(e=>h.classList.toggle("tq-off",!e[e.length-1].isIntersecting)).observe(h));
'''

FRAME = r'''function vP(){if(!Xe)return;let s=performance.now(),t=Math.min(lv?.25:.05,(s-Sd)/1e3);if(Sd=s,!wv||!tqEye)return;let hit=tqF,L=[];
  if(tqJobs.length&&(tqJobs[0].now||s-tqAt>160)){for(let k=tqJobs[0].now?4:1;k--&&tqJobs.length;)tqFirst(tqJobs.shift());hit=1}
  let all=tqF||tqMv!==tqMs||s-tqLk>250;all&&(tqMs=tqMv,tqLk=s);
  for(let e of ep){if(!e.update||!all&&!e.active)continue;let n=e.el.getBoundingClientRect(),i=e.bleed;if(e.hold||n.bottom+i<0||n.top-i>Ra||n.width<2){e.active&&(hit=1);e.active=!1;continue}
    let r=n.left-i,o=Ra-n.bottom-i,a=n.width+2*i,u=n.height+2*i;e.camera.aspect=a/u;e.camera.updateProjectionMatrix();e.update(t,{left:r,top:n.top-i,width:a,height:u});e.camera.updateProjectionMatrix();
    e.active||(hit=1);e.active=!0;L.push(e);e.box=[r,o,a,u];e.now=[r,o,a,u,...e.key()];hit||tqNew(e.now,e.was)&&(hit=1)}
  if(!hit)return;tqF=0;Xe.setScissor(0,0,Yh,Ra);Xe.setViewport(0,0,Yh,Ra);Xe.clear();
  if(tqOn!==!!L.length){tqOn=!!L.length;uv.style.visibility=tqOn?"":"hidden"}
  for(let e of L){Xe.setViewport(...e.box);Xe.setScissor(...e.box);e.was=e.now;Xe.render(e.scene,e.camera)}}'''

START = r'''async function gP(){if(!Xe)return;let got,here=new Promise(r=>got=r),dl=tqHdr("x/%(env)s.bin",got),cl0=lP(Gm),env=tqPaint.then(()=>tqPm(dl));env.catch(()=>{});
  /* the first coin needs two files; the vault, the lock, the medal and the stars travel behind them */
  let more=here.then(()=>Promise.all([Hm,Bm,Im,Fm].map(lP)));more.catch(()=>{});
  let e=(await Promise.all([cl0,env]))[0];al=e.scene;al.traverse(c=>{c.isMesh&&c.material&&(c.material.envMapIntensity=1,c.material.name==="rimMetal"&&(c.material.roughness=1))});
  fP();Xt.ticker.add(vP);await tqReady(ep[0],tqTick,1).catch(()=>{ep[0].hold=0});await tqTick();xP();await tqTick();let a=dP();window.__tower=a;await tqTick();
  mP([Km,tv,ev,nv,iv,sv,rv,ov].map(c=>{let p=dv.load(c);return p.flipY=!1,p.colorSpace=He,p.anisotropy=8,p}));
  let rest=ep.slice(1);
  let vault=more.then(([n,i,r,o])=>{let u=yP([o,n,r,i]);window.__safe=u;u.go(wP.idx);rest.push(u)}).catch(c=>console.error(c));
  for(let n=rest.length+1;n--;){rest.length||await vault;if(!rest.length)break;rest.sort((c,p)=>tqFar(c)-tqFar(p));let c=rest.shift();await tqReady(c,tqStep(c)).catch(()=>{c.hold=0;tqF=1})}
  for(let c in Jh)await tqTex(Jh[c],tqIdle)}'''


def glb(path):
    b = open(path, 'rb').read()
    n = struct.unpack('<I', b[12:16])[0]
    return json.loads(b[20:20 + n]), b[20 + n + 8:]


def write(data):
    name = hashlib.sha1(data).hexdigest()[:12]
    open(os.path.join(SITE, 'x', name + '.bin'), 'wb').write(data)
    return name


def share(f, keep, drop_map=False):
    """leave only the images named in keep, the others come from another model; geometry bytes are not touched"""
    path = os.path.join(SITE, 'x', f + '.bin')
    j, B = glb(path)
    if drop_map:  # the face of the coin is always replaced by the page's own picture
        for m in j['materials']:
            m['pbrMetallicRoughness'].pop('baseColorTexture', None)
    used = set()

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k.endswith('Texture') and isinstance(v, dict) and 'index' in v:
                    used.add(v['index'])
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(j['materials'])
    images, gone = [], set()
    for i, t in enumerate(j['textures']):
        src = t['extensions']['EXT_texture_webp']['source']
        im = j['images'][src]
        name = im['name']
        t.clear()
        t['sampler'] = 0
        if name in keep and i in used:
            images.append(im)
            t['extensions'] = {'EXT_texture_webp': {'source': len(images) - 1}}
            t['extras'] = {'give': name}
        else:
            gone.add(im['bufferView'])
            if i in used:
                t['extras'] = {'take': name}
    j['images'] = images
    if not images:
        del j['images']
        for k in ('extensionsUsed', 'extensionsRequired'):
            j[k].remove('EXT_texture_webp')
    out, views, new = b'', [], {}
    for i, v in enumerate(j['bufferViews']):
        if i in gone:
            continue
        e = v.get('extensions', {}).get('EXT_meshopt_compression')
        s = e or v
        assert s['buffer'] == 0
        data = B[s.get('byteOffset', 0):s.get('byteOffset', 0) + s['byteLength']]
        out += b'\0' * (-len(out) % 4)
        s['byteOffset'] = len(out)
        out += data
        new[i] = len(views)
        views.append(v)
    j['bufferViews'] = views
    for a in j['accessors'] + images:
        a['bufferView'] = new[a['bufferView']]
    out += b'\0' * (-len(out) % 4)
    j['buffers'][0]['byteLength'] = len(out)
    js = json.dumps(j, separators=(',', ':')).encode()
    js += b' ' * (-len(js) % 4)
    data = struct.pack('<4sII', b'glTF', 2, 28 + len(js) + len(out)) + struct.pack('<I4s', len(js), b'JSON') + js + struct.pack('<I4s', len(out), b'BIN\0') + out
    os.remove(path)
    return write(data)


def pack_env(f):
    """RGBE scan lines -> exponent and colour planes as differences from a guess; tqWork() undoes it byte for byte"""
    path = os.path.join(SITE, 'x', f + '.bin')
    v = open(path, 'rb').read()
    m = re.search(rb'-Y (\d+) \+X (\d+)\n', v)
    h, w, p = int(m[1]), int(m[2]), m.end()
    assert (w, h) == (1024, 512)
    n = w * h
    C = [bytearray(), bytearray(), bytearray(), bytearray()]
    for _ in range(h):
        assert v[p] == 2 and v[p + 1] == 2 and v[p + 2] << 8 | v[p + 3] == w
        p += 4
        line = bytearray()
        while len(line) < 4 * w:
            c = v[p]
            p += 1
            if c > 128:
                line += bytes([v[p]]) * (c - 128)
                p += 1
            else:
                line += v[p:p + c]
                p += c
        for k in range(4):
            C[k] += line[k * w:k * w + w]
    R, G, B, E = C
    assert min(E) >= 112 and max(E) < 144
    S = [2.0 ** (i - 32) for i in range(64)]
    e_out = bytes((E[i] - (E[i - 1] if i else 0)) & 255 for i in range(n))
    r_out, g_out, b_out = bytearray(n), bytearray(n), bytearray(n)
    fl = math.floor
    i = 0
    for y in range(h):
        for x in range(w):
            e = E[i]
            a = i - 1 if x else i - w if y else -1
            u = i - w if y else a
            r = i - w + 1 if y and x < w - 1 else u
            if a < 0:
                pr = pg = pb = 0.0
            else:
                sa, su, sr = S[E[a] - e + 32] * 2, S[E[u] - e + 32], S[E[r] - e + 32]
                pr = (R[a] * sa + R[u] * su + R[r] * sr) / 4
                pg = (G[a] * sa + G[u] * su + G[r] * sr) / 4
                pb = (B[a] * sa + B[u] * su + B[r] * sr) / 4
            q = fl(pg + .5)
            g_out[i] = G[i] - (255 if q > 255 else q) & 255
            q = fl(pr * (G[i] + 1) / (pg + 1) + .5)
            r_out[i] = R[i] - (255 if q > 255 else q) & 255
            q = fl(pb * (G[i] + 1) / (pg + 1) + .5)
            b_out[i] = B[i] - (255 if q > 255 else q) & 255
            i += 1
    os.remove(path)
    c = zlib.compressobj(9, zlib.DEFLATED, 15, 9)
    return write(c.compress(e_out + bytes(r_out) + bytes(g_out) + bytes(b_out)) + c.flush())


class Page:
    def __init__(self):
        self.path = os.path.join(SITE, 'index.html')
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{tag}: anchor found {n} times: {old[:90]}'
        self.s = self.s.replace(old, new)

    def cut(self, a, b, new, tag):
        """replace everything from anchor a up to anchor b (b stays)"""
        assert self.s.count(a) == 1, f'{tag}: {a[:60]}'
        i = self.s.index(a)
        k = self.s.index(b, i)
        self.s = self.s[:i] + new + self.s[k:]


def main():
    p = Page()
    r = p.rep

    # ---- files
    env = pack_env(ENV)
    coin = share(COIN, ('enamel_n', 'rim_n', 'rim_mr'), True)
    vault, lock, medal, stars = share(VAULT, ()), share(LOCK, ()), share(MEDAL, ()), share(STARS, ('soft_n',))
    for f in (VAULT, LOCK, MEDAL, STARS):
        r(f'<link rel="preload" as="fetch" crossorigin href="x/{f}.bin">', '', 'L1 not for the first screen')
    r(f'<link rel="preload" as="fetch" crossorigin href="x/{ENV}.bin">', f'<link rel="preload" as="fetch" crossorigin href="x/{env}.bin">', 'L2 preload')
    r(f'<link rel="preload" as="fetch" crossorigin href="x/{COIN}.bin">', f'<link rel="preload" as="fetch" crossorigin href="x/{coin}.bin">', 'L2 preload')
    r(f'Wm="x/{ENV}.bin"', 'Wm=""', 'L2 environment')
    for old, new in ((COIN, coin), (VAULT, vault), (LOCK, lock), (MEDAL, medal), (STARS, stars)):
        r(f'"x/{old}.bin"', f'"x/{new}.bin"', 'L2 names')
    r('xv.setMeshoptDecoder(Ry);', 'xv.setMeshoptDecoder(Ry);xv.register(a=>({name:"TQ_SHARE",loadTexture:i=>{let x=a.json.textures[i].extras||{};return x.take?tqShare(x.take):null},afterRoot:()=>{(a.json.textures||[]).forEach((t,i)=>{t.extras&&t.extras.give&&a.getDependency("texture",i).then(tqShare(t.extras.give).go)});return null}}));', 'L2 shared textures')

    # ---- renderer
    r('function pv(){Yh=document.documentElement.clientWidth,Ra=innerHeight,Xe&&(Xe.setPixelRatio(lv?.5:Math.min(devicePixelRatio,innerWidth<760?1.5:2)),Xe.setSize(Yh,Ra,!1))}',
      LIB + 'function pv(){let a=document.documentElement.clientWidth,b=innerHeight,d=lv?.5:Math.min(devicePixelRatio,innerWidth<760?1.5:2);if(a===Yh&&b===Ra&&d===tqD)return;Yh=a;Ra=b;tqF=1;Xe&&(d!==tqD&&Xe.setPixelRatio(d),Xe.setSize(Yh,Ra,!1));tqD=d}', 'D3 resize, helpers')
    r('Xe.setScissorTest(!0),Xe.setClearColor(0,0))', 'Xe.setScissorTest(!0),Xe.setClearColor(0,0),Xe.debug.checkShaderErrors=!1,uv.addEventListener("webglcontextrestored",()=>{tqF=1,ep.forEach(s=>{s.re=1})}))', 'S1 no status query')
    r('function ul(s="eur",t={}){let e=al.clone(!0);', 'function ul(s="eur",t={}){tqSet(t.k);let e=al.clone(!0);', 'F5 order of materials')
    r('r.material=n[0]))});let i=new Ie;', 'r.material=n[0]),r.material.name!=="enamel"&&(r.material=tqOwn(r.material,t.k)))});let i=new Ie;', 'F5 materials of a scene')
    r('camera:new ln(30,1,.1,100),bleed:0,active:!1,t:0}', 'camera:new ln(30,1,.1,100),bleed:0,active:!1,t:0,hold:1,key:()=>[]}', 'F1 scene record')

    # ---- first coin
    r('u.shadow.radius=6,', 'u.shadow.radius=6,r.traverse(W=>{W.isMesh&&W.geometry.index&&(W.customDepthMaterial=DM=DM||tqDepth(e,W.geometry))}),', 'S1 depth material')
    r('let u=new pr(16777215,1.4);u.position.set(-2.2,7,3.2)', 'let DM,u=new pr(16777215,1.4);u.position.set(-2.2,7,3.2)', 'S1 depth material')
    r('return ft.traverse(W=>{if(!W.isMesh)return;W.castShadow=!1;let Z=W.material.clone();Z.transparent=!0,',
      'let RM=[];ft.traverse(W=>{W.isMesh&&RM.push(W)});RM.forEach(W=>{W.castShadow=!1;W.customDepthMaterial=void 0;let P=W.parent;P.remove(W);for(let sd of[Zn,ls]){let W2=W.clone();P.add(W2);RS(W2,sd)}});function RS(W,sd){let Z=W.material.clone();Z.side=sd,Z.transparent=!0,', 'F5 two passes as two meshes')
    a, b = p.s.index('Z.onBeforeCompile=rt=>{'), p.s.index(',W.material=Z}),e.update=')
    refl = p.s[a + len('Z.onBeforeCompile='):b]
    assert refl.startswith('rt=>{rt.uniforms.uRefl=mt,rt.uniforms.uFloor=Ht,rt.uniforms.uSc=Bt,') and refl.endswith('/ uSc));`)}')
    r(p.s[a:b], 'Z.onBeforeCompile=tqRefl(mt,Ht,Bt)', 'S1 reflection')
    r('/* textures that several models use travel once', 'var tqRefl=(mt,Ht,Bt)=>' + refl + ';\n/* textures that several models use travel once', 'S1 reflection')
    r('W.material=Z}),e.update=(W,Z)=>{e.t+=W,n.aspect', 'W.material=Z}return e.key=()=>{let c=r.position,s=r.quaternion;return[i.position.x,i.position.y,i.scale.x,c.x,c.y,s.x,s.y,s.z,s.w,r.scale.x,a.position.x,a.scale.x,a.material.opacity,o.material.opacity,+a.visible,mt.value,tqV(r.userData.enamel.map)]},e.update=(W,Z)=>{e.t+=W,n.aspect', 'F1 first coin')
    r('K.visible=mt.value>.005,', 'K.visible=mt.value>.005,u.shadow.autoUpdate=o.visible||!u.shadow.map,', 'F3 shadow without a floor')
    r('.to("#heroCcy",{y:160,ease:"power1.in",duration:.2},0)', '.fromTo("#heroCcy",{y:0},{y:160,ease:"power1.in",duration:.2,immediateRender:!1},0)', 'S1 the scene may now arrive before the intro has ended')

    # ---- four coins
    r('let n=ul(s.dataset.ccy),i=new Ie;', 'let n=ul(s.dataset.ccy,{k:"y"+t}),i=new Ie;', 'F5 four coins')
    r('ease:"bounce.out"})}),e.update=l=>{e.t+=l,u.step(', 'ease:"bounce.out"})}),e.key=()=>[i.rotation.x,i.rotation.y,i.position.y,r.scale.x,r.material.opacity,tqV(n.userData.enamel.map)],e.update=l=>{e.t+=l,u.step(', 'F1 four coins')

    # ---- the stack
    r('let v=b.material;v.name==="enamel"&&(v=v.clone(),v.map=Jh.usd,o.enamel=v);let g=new Gr(b.geometry,v,60);g.castShadow=!0,g.receiveShadow=!0,g.count=0,g.frustumCulled=!1,g.userData.local=b.matrixWorld.clone(),n.add(g),o.push(g)});',
      'let v=b.material;v.name==="enamel"?(v=v.clone(),v.map=Jh.usd,o.enamel=v):v=tqOwn(v,"stack");let mk=(G,to)=>{let g=new Gr(G,v,60);g.castShadow=!0,g.receiveShadow=!0,g.count=0,g.frustumCulled=!1,g.customDepthMaterial=DM=DM||tqDepth(t,G,1),g.userData.local=b.matrixWorld.clone(),n.add(g),to.push(g)};mk(b.geometry,o);b.name==="rim"?mk(tqCut(b.geometry,(R,Y)=>Y<0&&R<.925),lie):b.name==="faceFront"?mk(b.geometry,lie):b.name==="markFront"&&mk(b.geometry,top)});r.shadow.autoUpdate=!1;r.shadow.needsUpdate=!0;', 'F2 lying coins')
    r('n.add(r);let o=[];al.updateMatrixWorld(!0)', 'n.add(r);let o=[],lie=[],top=[],DM,last=[],rev=0;tqSet("stack");al.updateMatrixWorld(!0)', 'F2 lists')
    r('return t.setCcy=b=>{o.enamel.map=Jh[b],o.enamel.needsUpdate=!0},t.update=', 'return t.key=()=>[n.rotation.y,e.position.z,rev,tqV(o.enamel.map)],t.setCcy=b=>{o.enamel.map=Jh[b],o.enamel.needsUpdate=!0},t.update=', 'F1 stack')
    r('let E=0;for(let m of u)if(w.set(m.tilt,m.s.rot,m.tilt*.5),f.setFromEuler(w),d.set(m.s.x,m.y,m.s.z),p.compose(d,f,y),o.forEach(S=>{h.multiplyMatrices(p,S.userData.local),S.setMatrixAt(E,h)}),++E>=60)break;o.forEach(m=>{m.count=E,m.instanceMatrix.needsUpdate=!0}),_.step(b),n.rotation.y=_.yaw,',
      '_.step(b),n.rotation.y=_.yaw;let E=Math.min(u.length,60),mv=t.re||E!==last.length;for(let j=0;!mv&&j<E;j++){let m=u[j],q0=last[j];mv=q0[0]!==m||Math.abs(q0[1]-m.y)>1e-6||Math.abs(q0[2]-m.tilt)>1e-5}'
      'if(mv){t.re=0;rev++;last=[];let at={},put=(L,k)=>L.forEach(S=>{h.multiplyMatrices(p,S.userData.local),S.setMatrixAt(k,h)}),A=0,B=0,C=0;for(let j=0;j<E;j++){let m=u[j];last.push([m,m.y,m.tilt]);!m.out&&m.y===m.s.y&&m.vy===0&&Math.abs(m.tilt)<1e-3&&(at[m.i]=m)}'
      'for(let j=0;j<E;j++){let m=u[j];w.set(m.tilt,m.s.rot,m.tilt*.5),f.setFromEuler(w),d.set(m.s.x,m.y,m.s.z),p.compose(d,f,y);if(at[m.i]!==m)put(o,A++);else{put(lie,B++);at[m.i+3]&&!tqPeep.has(m.i)||put(top,C++)}}'
      '[[o,A],[lie,B],[top,C]].forEach(([L,k])=>L.forEach(m=>{m.count=k;m.visible=k>0;m.instanceMatrix.needsUpdate=!0}));r.shadow.needsUpdate=!0}else r.shadow.needsUpdate||(n.updateMatrixWorld(),r.shadow.updateMatrices(r));', 'F2 stack')

    # ---- vault and friends
    r('let M=ul(["eur","usd","gbp","chf","eur"][A]);', 'let M=ul(["eur","usd","gbp","chf","eur"][A],{k:"vault"});', 'F5 vault')
    r('return e.go=k,e.update=A=>{', 'let faces=["eur","usd","gbp","chf"].map(A=>Jh[A]),show=(...A)=>()=>{let M=o.map(U=>U.g.visible),U=x.visible;o.forEach((C,j)=>{C.g.visible=A.includes(j)});x.visible=!0;return()=>{o.forEach((C,j)=>{C.g.visible=M[j]});x.visible=U}};'
      'e.modes=[show(0),show(1),show(2),show(3),show(0,1,2,3)],e.key=()=>[i.rotation.x,i.rotation.y,v.door,v.wheel,v.glow,v.lock,v.medal,...o.map(A=>A.g.visible?A.g.position.y:99),...b.map(A=>A.rotation.y),...faces.map(tqV)];return e.go=k,e.update=A=>{x.visible=v.door!==0,', 'F1 F4 vault')

    # ---- backers
    r('let i=ul("navy");i.rotation.x', 'let i=ul("navy",{k:"orbit"});i.rotation.x', 'F5 backers')
    r('let g=ul("navy",{noMark:!0});', 'let g=ul("navy",{noMark:!0,k:"orbit"});', 'F5 backers')
    r('let q=new Ie;return q.add(g),r.add(q),g.rotation.x=Math.PI/2,q}),u=-1', 'let q=new Ie;g.traverse(z=>{z.name==="rim"?z.geometry=RF=RF||tqCut(z.geometry,(R,Y)=>Y<-.03):z.name==="faceBack"&&(z.visible=!1)});return q.add(g),r.add(q),g.rotation.x=Math.PI/2,q}),u=-1', 'F6 backs of the coins')
    r('let o=Zh.length,a=Zh.map((b,v)=>{', 'let RF,o=Zh.length,a=Zh.map((b,v)=>{', 'F6 backs of the coins')
    r('d.setFromCamera(y,n);let g=d.intersectObjects(a,!0);if(!g.length)return-1;let q=g[0].object;for(;q&&q.parent!==r;)q=q.parent;return a.indexOf(q)}', 'd.setFromCamera(y,n);return tqPick(d,a)}', 'D2 pointer')
    r('let _=0;e.update=(b,v)=>{e.t+=b,c=Math.max(0,c-b);', 'let _=0;e.key=()=>[e.t,x.yaw],e.update=(b,v)=>{e.t+=b,c=Math.max(0,c-b);', 'F1 backers')

    # ---- frame and start
    p.cut('function vP(){if(!Xe)return;', 'document.addEventListener("visibilitychange"', FRAME, 'F1 frame')
    r('{wv=!document.hidden,Sd=performance.now()}', '{wv=!document.hidden,Sd=performance.now(),tqF=1}', 'F1 back to the tab')
    p.cut('async function gP(){if(!Xe)return;', 'gP().catch(', START % {'env': env}, 'S1 L1 start')

    # ---- page
    r('t.dataset.gone=1,Xt.to(t,{scale:0,opacity:0,duration:.35,ease:"back.in(2)"})', 't.dataset.gone=1,Xt.to(t,{scale:0,opacity:0,duration:.35,ease:"back.in(2)",onComplete:()=>t.classList.add("tq-gone")})', 'D1 hint gone')
    r('/* reveal helpers */', '/* loops nobody can see stand still */\n.tq-off,.tq-off *,.tq-gone,.tq-gone *{animation-play-state:paused!important}\n/* reveal helpers */', 'D1 css')
    r('a=2*3600+1560+57;setInterval(()=>{s+=e*.25,t+=e*.25,i.textContent=n(s)+" EUR",r.textContent="+ \\u20AC"+n(t)},250),setInterval(()=>{a=a>0?a-1:86399;let u=',
      'a=2*3600+1560+57,V=tqNear(qe("#heroSticky")),on=()=>V.on&&(zs||Qh.p>.05),W=()=>{i.textContent=n(s)+" EUR",r.textContent="+ \\u20AC"+n(t)};tqDash=()=>{on()&&!tqDash.on&&(W(),Z());tqDash.on=on()};setInterval(()=>{s+=e*.25,t+=e*.25,on()&&W()},250),setInterval(()=>{a=a>0?a-1:86399;on()&&Z()},1e3);function Z(){let u=', 'D1 dashboard')
    r('o.textContent=`${u} : ${l} : ${c}`},1e3)}', 'o.textContent=`${u} : ${l} : ${c}`}}', 'D1 dashboard 2')
    r('scrub:!0,onUpdate:Z=>Qh.p=Z.progress}', 'scrub:!0,onUpdate:Z=>{Qh.p=Z.progress,tqDash()}}', 'D1 dashboard 3')
    r('var Qh={p:0,ccy:"eur"};', 'var Qh={p:0,ccy:"eur"},tqDash=()=>{},tqCur;', 'D1 dashboard 4')
    r('requestAnimationFrame(()=>tp(s,s.dataset.cur||t))', 'requestAnimationFrame(()=>tp(s,s.id==="statInterest"&&tqCur||t))', 'D1 odometer')
    r('{let s=qe("#statInterest"),t=4591113585e-2;setInterval(()=>{t+=.37*.5;let e="$"+t.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2});if(s.dataset.cur=e,s.setAttribute("aria-label",e),s.dataset.ready){',
      '{let s=qe("#statInterest"),t=4591113585e-2,V=tqNear(s);setInterval(()=>{t+=.37*.5;let e=tqCur="$"+t.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2});if(V.on&&(s.setAttribute("aria-label",e),s.dataset.ready)){', 'D1 odometer 2')
    r('r&&(e=(e%r-r)%r),t.style.transform=`translate3d(${e}px,0,0)`})', 'r&&(e=(e%r-r)%r),V.on&&(t.style.transform=`translate3d(${e}px,0,0)`)})', 'D1 logo strip')
    r('let e=0,n=-40,i=null,r=0,o=()=>r=t.scrollWidth/2;', 'let V=tqNear(s),e=0,n=-40,i=null,r=0,o=()=>r=t.scrollWidth/2;', 'D1 logo strip 2')
    r('t.textContent=`${u}:${l}:${c}`,s.style.strokeDashoffset=e*(a/86400)};n(),setInterval(n,1e3);',
      't.textContent=`${u}:${l}:${c}`,s.style.transition=Math.abs(a-la0)<60?"none":"",la0=a,s.style.strokeDashoffset=e*(a/86400)},la0=-1e9,V=tqNear(t,n);n(),setInterval(()=>V.on&&n(),1e3);', 'D1 ring')

    open(p.path, 'w', encoding='utf-8').write(p.s)
    print('index.html', os.path.getsize(p.path) // 1024, 'KB', dict(env=env, coin=coin, vault=vault, lock=lock, medal=medal, stars=stars))


if __name__ == '__main__':
    main()
