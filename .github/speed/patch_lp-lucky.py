#!/usr/bin/env python3
"""Speed patches for LuckyStreak, lp/site/lucky/ (run once on a clean main, from anywhere).
Needs node and meshoptimizer 1.3 for the model step: MESHOPT_DIR=/path/to/node_modules/meshoptimizer

Nothing here changes what is drawn. What was wrong, by size of the waste, and what each patch does:

CHIPS (#figures and #contact)
  C1 the stacks were drawn on every frame for as long as they were on screen although they land after three seconds:
     143 and 101 draw calls, 1.1 and 0.8 million triangles and a 2048 shadow map each time, for a picture that does not
     move. Now a frame is drawn only while a chip moves or the layout changed; at rest nothing runs at all.
  C2 every chip was a mesh of its own. One instanced mesh per colour: 9 calls instead of 143 and 101.
  C3 two WebGL contexts for two scenes that share every material: two multisampled full-size buffers, two environments,
     two sets of 2048x1024 textures (12 each, 6 different), two sets of shaders. Now one renderer draws both. Its canvas
     stands in the section where something moves; when the other section needs it, the finished picture is copied once to
     the section's own canvas.
WHEEL
  W1 shaders were compiled inside the first frames (13 of them), textures decoded and uploaded inside later ones. Now
     shaders compile in the driver's threads while the files travel, textures are decoded off the main thread and
     uploaded one at a time; the wheel starts when everything is there.
  W2 the environment was parsed on the main thread and prefiltered in one block per scene. Now it is unpacked in a
     worker, once, and prefiltered level by level.
  W3 the model carried texture coordinates no shader reads and two pairs of parts that move together: 19 calls -> 15.
  W4 the page layout was read on every frame to place the grab ring; the ring's pulse repainted on the main thread.
  W5 the bowl was drawn first and then covered by the rotor: 7-10% of the shaded pixels were thrown away.
FIRST SCREEN BACKGROUND
  B1 three blobs with blur(90px) moved all the time: three full-screen blurs on every frame. The blur of a round gradient
     is again round, so its exact profile is computed once and moved as a small picture.
LOAD
  L1 environment 620 KB (331 KB with the host's gzip) -> 211 KB, model 999 KB (255) -> 753 KB (214), both lossless.
  L2 the wheel's textures were requested only after the model had arrived; the chips' files competed with the wheel's.
PAGE
  D1 at rest the main thread woke on every frame (four empty loops). Loops now stop when what they move is off screen,
     the scroller's clock leaves the ticker once it has settled.
  D2 decorative CSS animations stop off screen.
  D3 reads and writes of layout alternated eight times per scroll frame in the card fan.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import hashlib, os, re, subprocess, tempfile, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'lp', 'site', 'lucky')
MESHOPT = os.environ.get('MESHOPT_DIR', '/home/claude/work/node_modules/meshoptimizer')
HDR, GLB = 'x/1a720cf9704d.hdr', 'x/c76fd6fc8337.glb'

REPACK = r'''// node repack.js <in.glb> <out.glb> <meshoptimizer dir>     the wheel: attributes no shader reads are dropped, parts that share a material and move together become one, equal vertices are stored once
const fs=require('fs');const [,,IN,OUT,DIR,VER='1']=process.argv;const D=require(DIR+'/meshopt_decoder.cjs');
const NEED={woodLight:['TEXCOORD_0'],woodDark:['TEXCOORD_0'],chrome:[],ball:[],numbers:['TEXCOORD_0','TEXCOORD_1'],pockets:['TEXCOORD_0','TEXCOORD_1']};
(async()=>{const E=(await import(require('url').pathToFileURL(DIR+'/index.js'))).MeshoptEncoder;await D.ready;await E.ready;
 const b=fs.readFileSync(IN),jl=b.readUInt32LE(12),j=JSON.parse(b.slice(20,20+jl)),bin=b.slice(20+jl+8),cache={};
 const raw=i=>{if(cache[i])return cache[i];const e=j.bufferViews[i].extensions.EXT_meshopt_compression,src=new Uint8Array(bin.buffer,bin.byteOffset+(e.byteOffset||0),e.byteLength),t=new Uint8Array(e.count*e.byteStride);
  if(e.mode==='TRIANGLES')D.decodeIndexBuffer(t,e.count,e.byteStride,src);else D.decodeVertexBuffer(t,e.count,e.byteStride,src);return cache[i]={e,t}}; // attributes stay in their stored (filtered) form, so nothing is rounded again
 const node=n=>j.nodes.find(q=>q.name===n),prims=n=>j.meshes[node(n).mesh].primitives.map(p=>({p,mat:j.materials[p.material].name}));
 for(const n of j.nodes)if(n.translation||n.rotation||n.scale||n.matrix||n.children)throw 'moved node '+n.name;
 const all={ball:prims('ball'),bowl:prims('bowl'),deflectors:prims('deflectors'),rotor:prims('rotor').concat(prims('rotorChrome'))};
 const PLAN=[['ball',[['ball']]],['bowl',[['woodLight','woodDark']]],['deflectors',[['chrome']]],['rotor',[['woodLight'],['chrome'],['numbers'],['pockets']]]];
 let v0=0,v1=0;const S={POSITION:[],NORMAL:[],TEXCOORD_0:[],TEXCOORD_1:[]},I=[],cnt={POSITION:0,NORMAL:0,TEXCOORD_0:0,TEXCOORD_1:0};let ni=0;const meshes=[],nodes=[],mats=[],acc=[],used=new Set;
 for(const [nm,groups] of PLAN){const primitives=[];for(const g of groups){const L=all[nm].filter(q=>g.includes(q.mat));L.forEach(q=>used.add(q.p));if(!L.length)throw 'empty '+nm;
   const names=['POSITION','NORMAL',...NEED[g[0]]],map=new Map,idx=[],keep=[];
   for(const {p} of L){const src=names.map(n=>{const a=j.accessors[p.attributes[n]],r=raw(a.bufferView);return {t:r.t,s:r.e.byteStride,o:a.byteOffset||0}}),ia=j.accessors[p.indices],ir=raw(ia.bufferView),ix=new Uint16Array(ir.t.buffer,ia.byteOffset||0,ia.count);v0+=j.accessors[p.attributes.POSITION].count;
     const re=new Map;for(const v of ix){let q=re.get(v);if(q===undefined){const parts=src.map(s=>Buffer.from(s.t.buffer,s.o+v*s.s,s.s)),key=Buffer.concat(parts).toString('latin1');q=map.get(key);if(q===undefined){q=keep.length;map.set(key,q);keep.push(parts)}re.set(v,q)}idx.push(q)}}
   v1+=keep.length;if(keep.length>65535)throw 'index size';const at={};names.forEach((n,k)=>{const a0=j.accessors[L[0].p.attributes[n]];const mm=n==='POSITION'?L.map(q=>j.accessors[q.p.attributes[n]]):null;
     acc.push({bufferView:n,byteOffset:cnt[n]*raw(a0.bufferView).e.byteStride,componentType:a0.componentType,count:keep.length,type:a0.type,...(mm?{min:[0,1,2].map(i=>Math.min(...mm.map(q=>q.min[i]))),max:[0,1,2].map(i=>Math.max(...mm.map(q=>q.max[i])))}:{})});at[n]=acc.length-1;S[n].push(...keep.map(q=>q[k]));cnt[n]+=keep.length});
   acc.push({bufferView:'I',byteOffset:ni*2,componentType:5123,count:idx.length,type:'SCALAR'});I.push(...idx);ni+=idx.length;
   let m=mats.findIndex(x=>x.name===g[0]);if(m<0)m=mats.push({name:g[0]})-1;primitives.push({attributes:at,indices:acc.length-1,material:m,mode:4})}
  meshes.push({name:nm,primitives});nodes.push({name:nm,mesh:meshes.length-1})}
 let tot=0;for(const m of j.meshes)tot+=m.primitives.length;if(used.size!==tot)throw 'a part was left out';
 const out=[],views=[],vi={};let off=0,fb=0;const put=(buf,e)=>{while(off%4){out.push(Buffer.alloc(1));off++}views.push({buffer:1,byteOffset:fb,byteLength:e.count*e.byteStride,...(e.mode==='ATTRIBUTES'?{byteStride:e.byteStride,target:34962}:{target:34963}),extensions:{EXT_meshopt_compression:{...e,byteOffset:off,byteLength:buf.length}}});out.push(Buffer.from(buf));off+=buf.length;fb+=e.count*e.byteStride;while(fb%4)fb++;return views.length-1};
 for(const n in S){const st=n[0]==='T'?8:12,t=new Uint8Array(Buffer.concat(S[n]));vi[n]=put(E.encodeVertexBufferLevel(t,cnt[n],st,2,+VER),{buffer:0,byteStride:st,count:cnt[n],mode:'ATTRIBUTES',filter:'EXPONENTIAL'})}
 vi.I=put(E.encodeIndexBuffer(new Uint8Array(new Uint16Array(I).buffer),ni,2),{buffer:0,byteStride:2,count:ni,mode:'TRIANGLES'});for(const a of acc)a.bufferView=vi[a.bufferView];
 const body=Buffer.concat(out),BIN=Buffer.concat([body,Buffer.alloc((4-body.length%4)%4)]);
 const J={asset:{version:'2.0',generator:'gltfpack 1.3, repacked'},extensionsUsed:j.extensionsUsed,extensionsRequired:j.extensionsRequired,scene:0,scenes:[{name:'Scene',nodes:nodes.map((_,i)=>i)}],nodes,meshes,materials:mats,accessors:acc,bufferViews:views,buffers:[{byteLength:body.length},{byteLength:fb,extensions:{EXT_meshopt_compression:{fallback:true}}}]};
 let js=Buffer.from(JSON.stringify(J));js=Buffer.concat([js,Buffer.alloc((4-js.length%4)%4,32)]);const h=Buffer.alloc(20);h.write('glTF',0);h.writeUInt32LE(2,4);h.writeUInt32LE(12+8+js.length+8+BIN.length,8);h.writeUInt32LE(js.length,12);h.write('JSON',16);const h2=Buffer.alloc(8);h2.writeUInt32LE(BIN.length,0);h2.write('BIN\0',4);
 fs.writeFileSync(OUT,Buffer.concat([h,js,h2,BIN]));console.log('vertices',v0,'->',v1,'triangles',ni/3,'bytes',b.length,'->',fs.statSync(OUT).size)})().catch(e=>{console.error(e);process.exit(1)});'''

LIB = r'''/* an empty frame loop while the page scrolls, as it ran all the time before */
var tqAt=-1e9,tqRun=0,tqFx=/firefox/i.test(navigator.userAgent),tqSpin=()=>{tqRun=!tqFx&&performance.now()-tqAt<600?requestAnimationFrame(tqSpin):0};
addEventListener("scroll",()=>{tqAt=performance.now();tqRun||tqSpin()},{passive:!0});
/* let the browser breathe between two pieces of work; a message, because chained timers are clamped to 4 ms */
var tqMc=new MessageChannel,tqMq=[];tqMc.port1.onmessage=()=>tqMq.shift()();var tqTick=()=>new Promise(r=>{tqMq.push(r);tqMc.port2.postMessage(0)});
/* nothing heavy before the first paint of the text */
var tqPaint=new Promise(r=>{requestAnimationFrame(()=>setTimeout(r,0));setTimeout(r,400)});
/* one small background job at a time: in the idle part of a frame if enough of it is left, and held back a little while the page is being scrolled */
var tqIdle=()=>new Promise(r=>{let k=0,w=0,ask=()=>window.requestIdleCallback?requestIdleCallback(f,{timeout:400}):setTimeout(f,15),f=d=>{if(performance.now()-tqAt<160&&!w++)setTimeout(ask,120);else if(d&&!d.didTimeout&&d.timeRemaining()<4&&k++<6)ask();else r()};ask()});
/* the wheel has drawn its first frame (or cannot) */
var tqGo,tqStage=new Promise(r=>{tqGo=r;setTimeout(r,15e3)});
/* textures: downloaded and decoded off the main thread, sent to the graphics card one at a time, the decoded copy released right after; after a lost context they are loaded again */
var tqImg=u=>new Promise((y,n)=>{let i=new Image;i.onload=()=>y(i);i.onerror=n;i.src=u});
var tqBmp=(u,lo)=>!window.createImageBitmap||/^data:/.test(u)?tqImg(u):fetch(u,lo?{priority:"low"}:{}).then(r=>{if(!r.ok)throw new Error(u);return r.arrayBuffer()}).then(b=>createImageBitmap(new Blob([b],{type:/png$/.test(u)?"image/png":"image/webp"}),{premultiplyAlpha:"none",colorSpaceConversion:"none"})).catch(()=>tqImg(u));
var tqLoad=(n,u,lo)=>{n.tqU=u;return n.tq=tqBmp(u,lo).then(b=>{n.image=b;n.needsUpdate=!0;n.onUpdate=()=>{n.onUpdate=null;b.close&&b.close()}},()=>{})};
var tqUp=async(r,L,step)=>{await Promise.race([Promise.all(L.map(n=>n.tq)),new Promise(z=>setTimeout(z,2500))]);for(let n of L)if(n.version>0){await step();r.initTexture(n)}else n.tq.then(()=>{n.version>0&&r.initTexture(n)})};
var tqBack=(cv,L)=>{cv.addEventListener("webglcontextlost",()=>L.forEach(n=>{n.image=null}));cv.addEventListener("webglcontextrestored",()=>L.forEach(n=>tqLoad(n,n.tqU)))};
/* compile in the driver's own threads (the source of one program at a time: putting it together takes the main thread), then read the uniform tables one by one, so that no frame waits for a shader */
var tqWarm=async(r,jobs,step=tqTick)=>{let w=new Set;for(let [s,c,t,root] of jobs){await tqTick();let a=r.getRenderTarget();r.setRenderTarget(t||null);r.compile(s,c,root||null).forEach(m=>w.add(m));r.setRenderTarget(a)}
  for(;[...w].some(m=>{let p=r.properties.get(m).currentProgram;return p&&!p.isReady()});)await new Promise(z=>setTimeout(z,10));
  for(let p of [...r.info.programs]){await step();p.getUniforms();p.getAttributes()}};
/* stand-ins with the attributes and settings the real meshes have: enough to build the right program before a model arrives */
var tqGeo=new ac(1,3,2),tqDepth=m=>new Bu({depthPacking:J0,side:zn,map:m});
/* decorative loops stop while nobody can see them */
var tqLoop=(el,box=el)=>{el&&new IntersectionObserver(e=>el.classList.toggle("tq-off",!e[e.length-1].isIntersecting)).observe(box)};
/* the smooth scroller needs a clock only while it is moving. Once it has settled its listener leaves the ticker, and a ticker without work falls asleep by itself; the next movement starts with one ordinary frame, as before */
var tqLenis=(q,T)=>{let on=1,idle=0,fresh=0,fd=1e3/60,A=q.animate,go=A.fromTo,tk=(r,d,f,m)=>{if(m===2)return;let t=r*1e3;fresh?(q.time=t-fd,fresh=0):q.time&&(fd=Math.min(50,Math.max(4,t-q.time)));q.raf(t);A.isRunning?idle=0:++idle>60&&(T.remove(tk),on=0)};
  A.fromTo=function(...a){go.apply(A,a);idle=0;on||(on=fresh=1,T.add(tk))};T.add(tk)};
'''

GLOW = r'''/* the blurred blobs behind the wheel. A blurred round gradient is round again: its profile (the gradient convolved with a gaussian; browsers cut it at three sigmas, which makes 90px act like 88.8) is computed once and drawn into a small picture, which is stretched smoothly; the blobs then move without a blur filter running on every frame */
var tqGlow=()=>{let L=$i(".stage__bg i"),S=88.8,C=6,was=0,B=[[244,47,118,.42,.68],[84,62,190,.5,.68],[204,51,102,.28,.7]],
  i0=x=>{if(x<3.75){let t=x*x/14.0625;return Math.exp(-x)*(1+t*(3.5156229+t*(3.0899424+t*(1.2067492+t*(.2659732+t*(.0360768+t*.0045813))))))}let u=3.75/x;return(.39894228+u*(.01328592+u*(.00225319+u*(-.00157565+u*(.00916281+u*(-.02057706+u*(.02635537+u*(-.01647633+u*.00392377))))))))/Math.sqrt(x)},
  make=async()=>{let W=was=innerWidth;for(let k=0;k<L.length;k++){await tqTick();if(W!==was)return;let el=L[k],[r,g,b,A,q]=B[k],w=parseFloat(getComputedStyle(el).width)||0,R=q*w*Math.SQRT1_2,N=2*Math.ceil((R+3*S)/C),far=N*C*.75,P=new Float32Array(130),h=R/64;if(!w)continue;
    for(let i=0;i<130;i++){let x=i*far/128,z=0;for(let j=0;j<64;j++){let p=(j+.5)*h;z+=(1-p/R)*p*Math.exp(-(x-p)*(x-p)/(2*S*S))*i0(x*p/(S*S))}P[i]=255*A*z*h/(S*S)}
    let D=new ImageData(N,N),c0=new Uint32Array(D.data.buffer),rgb=b<<16|g<<8|r,H=N/2,m=C*128/far;for(let y=0;y<H;y++)for(let x=y;x<H;x++){let t=Math.sqrt((x+.5)*(x+.5)+(y+.5)*(y+.5))*m,i=t|0,v=(Math.round(P[i]+(P[i+1]-P[i])*(t-i))<<24|rgb)>>>0;let p=(H+y)*N+H,z=(H-1-y)*N+H;c0[p+x]=c0[p-1-x]=c0[z+x]=c0[z-1-x]=v;p=(H+x)*N+H;z=(H-1-x)*N+H;c0[p+y]=c0[p-1-y]=c0[z+y]=c0[z-1-y]=v}
    let old=el.firstChild,c=document.createElement("canvas"),put=()=>{c.style.cssText=`position:absolute;display:block;width:${N*C}px;height:${N*C}px;left:${(w-N*C)/2}px;top:${(w-N*C)/2}px`;old?old.replaceWith(c):el.appendChild(c);el.classList.add("tq-b")};c.width=c.height=N;
    (window.createImageBitmap?createImageBitmap(D):Promise.reject()).then(z=>{c.getContext("bitmaprenderer").transferFromImageBitmap(z);put()}).catch(()=>{c=document.createElement("canvas");c.width=c.height=N;c.getContext("2d").putImageData(D,0,0);put()})}};
  make();addEventListener("resize",()=>{innerWidth!==was&&make()})};
'''

ENV = r'''/* the environment: unpacked in a worker (four planes of differences, then RGBE to half float through a table made with the loader's own formula), once for both renderers */
var tqUnpack=async(q,tab)=>{let v=new Uint8Array(await new Response(new Blob([q]).stream().pipeThrough(new DecompressionStream("deflate"))).arrayBuffer()),n=524288,d=new Uint16Array(n*4);if(v.length!==n*4)throw new Error("env");
  for(let y=0,o=0,p=0;y<512;y++){let a=0,b=0,c=0,e=0;for(let x=0;x<1024;x++,o+=4,p++){a=a+v[p]&255;b=b+v[p+n]&255;c=c+v[p+2*n]&255;e=e+v[p+3*n]&255;let k=e<<8;d[o]=tab[k|a];d[o+1]=tab[k|b];d[o+2]=tab[k|c];d[o+3]=15360}}return d};
var tqH,tqHdr=()=>tqH||(tqH=(async()=>{try{let b=await __get("env"),tab=new Uint16Array(65536);for(let e=80;e<140;e++){let k=Math.pow(2,e-128)/255;for(let m=0;m<256;m++)tab[e<<8|m]=Pa.toHalfFloat(Math.min(m*k,65504))}
  return{data:await new Promise((y,n)=>{let u=URL.createObjectURL(new Blob(["onmessage=async e=>{try{let d=await("+tqUnpack+")(e.data[0],e.data[1]);postMessage(d,[d.buffer])}catch(x){postMessage(0)}}"],{type:"text/javascript"})),w=new Worker(u);w.onmessage=e=>{e.data?y(e.data):n();w.terminate();URL.revokeObjectURL(u)};w.onerror=n;w.postMessage([b,tab])}).catch(()=>tqUnpack(b,tab)),width:1024,height:512,type:zi}}catch(e){return new Mc().parse(await __get("hdr"))}})());
/* the prefiltered environment exists from the start, so that shaders can be compiled for it; it is filled level by level when the picture is there */
function g0(s){let n=new Mo(s);n._setSize(256);let q=n._allocateTargets();n._equirectMaterial=Zp();return{tex:q.texture,jobs:[n._equirectMaterial,n._blurMaterial].map(z=>[new Yt(n._lodPlanes[0],z),Dh,q]),
  async fill(step=tqTick){let e=await tqHdr(),t=new xr(e.data,e.width,e.height,kn,e.type);t.mapping=fa,t.colorSpace=Jt,t.minFilter=Nt,t.magFilter=Nt,t.generateMipmaps=!1,t.flipY=!0,t.needsUpdate=!0;
    await step();n._textureToCubeUV(t,q);s.setRenderTarget(null);t.dispose();
    for(let k=n._lodPlanes.length,r=1;r<k;r++){await step();let a=s.autoClear;s.autoClear=!1;n._blur(q,r-1,r,Math.sqrt(n._sigmas[r]*n._sigmas[r]-n._sigmas[r-1]*n._sigmas[r-1]),Yp[(k-r-1)%Yp.length]);s.autoClear=a;s.setRenderTarget(null)}
    q.scissorTest=!1;Cl(q,0,0,q.width,q.height);n.dispose()}}}
'''

CHIPS = r'''/* one renderer for both chip scenes. Its canvas is large enough for the larger section and stands in the section where something moves (in a box that shows the right part of it). When the other section needs it, the finished picture is copied, once, to the section's own canvas and stays there */
var hh=null,up={},tqC;function tqChips(){return tqC||(tqC=(async()=>{await tqPaint;await tqTick();let cv=document.createElement("canvas"),n;try{n=_0(cv)}catch{return null}let R=n.getPixelRatio(),EV=g0(n),X=[],soon,fast=0,seen=new Promise(r=>{soon=r}),step=()=>fast?tqTick():Promise.race([tqIdle(),seen]),ld,box=document.createElement("div");n.setPixelRatio(1),n.toneMapping=rf,box.setAttribute("aria-hidden","true"),box.style.overflow="hidden",cv.style.cssText="position:absolute;left:0;bottom:0;display:block;max-width:none",box.appendChild(cv);
  let tx=(k,c)=>{let z=qi(k,c,0,1);X.push(z);return z},rg=tx("chip_rough",!1),bm=tx("chip_bump",!1);for(let e of["pink","slate","purple","ivory"])up[e]=new qt({map:tx("chip_"+e),roughnessMap:rg,roughness:1,bumpMap:bm,bumpScale:1.2,clearcoat:.25,clearcoatRoughness:.35,envMapIntensity:.55});tqBack(cv,X);
  let warm=(i,a,h)=>tqWarm(n,[[new ec(tqGeo,up.pink,1),a,null,i],[h,a,null,i],[new ec(tqGeo,tqDepth(up.pink.map),1),a,new hs(1,1),i]]).catch(()=>{});
  return{cv,box,at:null,n,R,env:EV.tex,step,map:null,
    watch(t){new IntersectionObserver((e,o)=>{e[e.length-1].isIntersecting&&(fast=1,soon(),o.disconnect())},{rootMargin:"50% 0px"}).observe(t)},
    async load(i,a,h){let w=warm(i,a,h);await(ld||(ld=(async()=>{let f=tqWarm(n,EV.jobs).catch(()=>{}),g=await m0("chipGlb",1);g.scene.traverse(t=>{t.isMesh&&!hh&&(hh=t.geometry)});await Promise.race([tqStage,seen]);await f;await EV.fill(step);tqH=null;await tqUp(n,X,step)})()));await w},
    fit(w,h){(cv.width<w||cv.height<h)&&n.setSize(Math.max(cv.width,w),Math.max(cv.height,h),!1)}}})())}
async function x0(s,e){let t=St(s);if(!t)return;let T=await tqChips();if(!T)return;let n=T.n,R=T.R,q,i=new va;i.environment=T.env,i.environmentIntensity=e.env||.3;let r=new uc(16774894,2760768,.35);i.add(r);let o=new Hs(13220095,.35);o.position.set(1400,300,400),i.add(o);let a=new $t(22,1,10,2e4),l=1e3,c=new Hs(16774376,e.sun||2.6);c.castShadow=!0,c.shadow.mapSize.set(2048,2048),c.shadow.radius=6,c.shadow.bias=-5e-4,c.shadow.normalBias=.02,i.add(c),i.add(c.target);let h=new Yt(new vo(2e4,2e4),new Ta({opacity:e.shadow||.22}));h.rotation.x=-Math.PI/2,h.receiveShadow=!0,i.add(h);T.watch(t);await T.load(i,a,h);
  let u=1,f=.085*2*u,d=[],g=new Aa,_=new hi(new H(0,1,0),0),m=new H,p=new tt,x=0,S=0,B={},Z=new jn;function v(){e.slots().forEach((D,V)=>{let O={el:D.el,chips:[],base:new H,scale:1,slot:D};for(let X=0;X<D.n;X++){let U=D.colors[X%D.colors.length];B[U]=(B[U]||0)+1;let Q=location.hash.includes("land");O.chips.push({c:U,on:!1,le:0,i:X,y:Q?X*(f+.002):X*f+3.2+X*.25,vy:0,land:Q?1:0,delay:Q?0:V*.1+X*.06,rx:0,rz:0,ox:(Math.random()-.5)*.05,oz:(Math.random()-.5)*.05,ry:Math.random()*Ts,flip:0,pop:0})}d.push(O)});for(let U in B){let z=new ec(hh,up[U],B[U]);z.castShadow=!0,z.receiveShadow=!0,z.frustumCulled=!1,i.add(z),B[U]={m:z,n:0}}}
  function C(){let D=t.getBoundingClientRect();for(let V of d){let O=V.slot.el.getBoundingClientRect(),X=O.left+O.width/2-D.left,U=O.top+O.height*(V.slot.anchor||.92)-D.top;p.set(X/D.width*2-1,-(U/D.height)*2+1),g.setFromCamera(p,a),g.ray.intersectPlane(_,m),V.base.copy(m),V.scale=Math.min(O.width*(V.slot.size||.36),Bn()?V.slot.maxM||70:V.slot.max||92)/2*a.position.distanceTo(m)/l}}
  /* need: something changed since the last drawing; old: the layout changed */
  let need=1,old=0,on=0,w=!1,A=0,M=!1,P=performance.now(),go=()=>{!on&&need&&M&&w&&!document.hidden&&(on=1,P=performance.now(),requestAnimationFrame(F))},again=()=>{need=1,go()};
  function E(){let X=t.clientWidth,U=t.clientHeight;if(X!==x||U!==S){x=X,S=U,t.width=Math.floor(x*R),t.height=Math.floor(S*R),a.aspect=x/S,l=S/2/Math.tan(Ca.degToRad(a.fov/2));let D=.46;a.position.set(0,l*Math.sin(D),l*Math.cos(D)),a.up.set(0,1,0),a.lookAt(0,0,0),a.near=l*.2,a.far=l*4,a.updateProjectionMatrix(),a.updateMatrixWorld(),c.position.set(-1100,1800,950),c.target.position.set(0,0,0);let V=c.shadow.camera,O=Math.max(x,S)*.9;V.left=-O,V.right=O,V.top=O,V.bottom=-O,V.near=10,V.far=5e3,V.updateProjectionMatrix(),c.shadow.radius=5}C(),T.at===me&&w&&!M&&paint(),again()}
  function y(D){let V=D.chips.length;D.chips.forEach((O,X)=>{X>=V-4&&O.land&&(O.vy=9+(X-(V-4))*4.5,O.land=0,O.flip=1,O.spin=(Math.random()<.5?-1:1)*(Ts/(.5+Math.random()*.2)))}),again()}
  /* same physics as before; the answer says whether anything still moves. The wobble of a landed chip ends when it is under a ten-thousandth of itself */
  function k(D,V){let O=(V-A)/1e3,mv=0;for(let X of d)for(let U of X.chips){let Q=U.i*(f+.002);if(O<U.delay){U.on=!1,mv=1;continue}U.on=!0,U.land?U.y+=(Q-U.y)*Math.min(1,D*20):(U.vy-=70*D,U.y+=U.vy*D,U.spin&&(U.flip+=U.spin*D),U.y<=Q&&(U.y=Q,U.vy<-6?U.vy=-U.vy*.22:(U.vy=0,U.land=1,U.spin=0,U.flip=0,U.wob=1))),U.wob=(U.wob||0)*Math.exp(-D*6),U.land&&U.wob<1e-4&&(U.wob=0),(!U.land||U.wob)&&(mv=1),U.le=Math.sin(O*22+U.i)*.05*U.wob}return mv}
  function paint(all){for(let U in B)B[U].n=0;for(let X of d)for(let j=X.chips.length-1;j>=0;j--){let U=X.chips[j],I=X.scale;if(!U.on&&!all)continue;Z.scale.setScalar(I),Z.position.set(X.base.x+U.ox*I,X.base.y+(U.y+f/2)*I,X.base.z+U.oz*I),Z.rotation.set(U.rx+U.le+(U.spin?U.flip:0),U.ry,U.rz+U.le),Z.updateMatrix();let b=B[U.c];b.m.setMatrixAt(b.n++,Z.matrix)}
    for(let U in B){let b=B[U];b.m.count=b.n,b.m.visible=b.n>0,b.m.instanceMatrix.needsUpdate=!0}
    let W=t.width,L=t.height,z=T.cv;T.fit(W,L),T.at===me&&(z.style.width=z.width/W*100+"%",z.style.height=z.height/L*100+"%"),c.shadow.map||(c.shadow.map=T.map),n.toneMappingExposure=e.exposure||1,n.setViewport(0,0,Math.round(x*R),Math.round(S*R)),n.render(i,a),T.map=c.shadow.map}
  /* park: the shared canvas leaves, the picture stays. All of this happens inside one task, so nothing flickers */
  let parked=0,me={near:!1,paint,park(){if(!w)return;old&&(old=0,C()),paint();let W=t.width,L=t.height;q=q||t.getContext("2d"),q.globalCompositeOperation="copy",q.drawImage(T.cv,0,T.cv.height-L,W,L,0,0,W,L),parked=1}};
  function draw(){T.at!==me&&(T.at&&T.at.park(),T.at=me,T.box.className=t.className,t.after(T.box)),paint(),parked&&(parked=0,t.width=t.width)}
  function F(D){on=0;if(!M||document.hidden)return;let V=Math.min(.12,Math.max(0,(D-P)/1e3));P=D,old&&(old=0,C());for(let O=0;O<4;O++)need=k(V/4,D);draw(),need&&(on=1,requestAnimationFrame(F))}
  v(),E(),window.addEventListener("resize",E),await T.step(),paint(!0),T.at&&T.at.paint();
  new IntersectionObserver(D=>{M=D[D.length-1].isIntersecting,M&&!w&&(w=!0,A=performance.now(),E()),go()},{threshold:.15}).observe(t);
  new IntersectionObserver(D=>{me.near=D[D.length-1].isIntersecting,me.near&&!w&&T.at!==me&&!(T.at&&T.at.near)&&draw()},{rootMargin:"50% 0px"}).observe(t);
  let ro=new ResizeObserver(()=>{t.clientWidth!==x||t.clientHeight!==S?E():(old=1,again())});ro.observe(t);for(let D of d)ro.observe(D.el);
  document.addEventListener("visibilitychange",again),T.cv.addEventListener("webglcontextrestored",again),t.addEventListener("contextrestored",again);
  (e.hitEls?e.hitEls():[]).forEach((D,V)=>{D.addEventListener("pointerenter",O=>{O.pointerType==="mouse"&&y(d[V])}),D.addEventListener("click",()=>y(d[V]))}),e.clickAnywhere&&t.parentElement.addEventListener("click",D=>{if(D.target.closest("a"))return;let V=null,O=1e9,X=t.getBoundingClientRect();for(let U of d){let Q=U.slot.el.getBoundingClientRect(),I=Math.hypot(Q.left+Q.width/2-D.clientX,Q.top+Q.height/2-D.clientY);I<O&&(O=I,V=U)}V&&y(V)});
  document.fonts&&document.fonts.ready.then(()=>E())}'''

CSS = r'''
/* the pulse of the grab ring as a transform: a growing shadow is repainted on the main thread at every frame */
.grab::after{z-index:2;box-shadow:none;animation:none}
.grab::before{content:"";position:absolute;inset:28px;z-index:1;border-radius:50%;background:var(--pink);animation:tqping 1.8s ease-out infinite}
@keyframes tqping{from{opacity:.6}to{opacity:0;transform:scale(2.5714286)}}
.grab.is-off{visibility:hidden;transition:opacity .3s,visibility 0s .3s}
/* the blobs are pictures of themselves once tqGlow has run */
.stage__bg i.tq-b{filter:none;background:none}
.tq-off,.tq-off *,.tq-off::before,.tq-off::after{animation-play-state:paused!important}
'''


def save(data, ext):
    """new content, new name"""
    name = 'x/' + hashlib.sha1(data).hexdigest()[:12] + ext
    open(os.path.join(SITE, name), 'wb').write(data)
    return name


def pack_env():
    """the RGBE picture as four planes, each byte minus its left neighbour, deflated; nothing is rounded"""
    b = open(os.path.join(SITE, HDR), 'rb').read()
    m = re.search(rb'-Y (\d+) \+X (\d+)\n', b)
    h, w, p = int(m[1]), int(m[2]), m.end()
    planes = [bytearray() for _ in range(4)]
    for _ in range(h):
        assert b[p] == 2 and b[p + 1] == 2 and b[p + 2] << 8 | b[p + 3] == w
        p += 4
        for c in range(4):
            row = bytearray()
            while len(row) < w:
                n = b[p]; p += 1
                if n > 128:
                    row += bytes([b[p]]) * (n - 128); p += 1
                else:
                    row += b[p:p + n]; p += n
            assert len(row) == w
            planes[c] += bytes([row[0]]) + bytes((row[x] - row[x - 1]) & 255 for x in range(1, w))
    assert (w, h) == (1024, 512) and max(planes[3][0:1]) < 140
    return save(zlib.compress(b''.join(planes), 9), '.bin')


def pack_model():
    with tempfile.TemporaryDirectory() as d:
        js, out = os.path.join(d, 'r.js'), os.path.join(d, 'o.glb')
        open(js, 'w').write(REPACK)
        subprocess.run(['node', js, os.path.join(SITE, GLB), out, MESHOPT], check=True)
        data = open(out, 'rb').read()
    os.remove(os.path.join(SITE, GLB))
    return save(data, '.glb')


class Page:
    def __init__(self):
        self.path = os.path.join(SITE, 'index.html')
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag):
        n = self.s.count(old)
        assert n == 1, f'{tag}: anchor found {n} times: {old[:90]}'
        self.s = self.s.replace(old, new)

    def cut(self, start, end, tag):
        """the text from one unique anchor up to the next occurrence of the second one"""
        assert self.s.count(start) == 1, f'{tag}: {start[:80]}'
        i = self.s.index(start)
        return self.s[i:self.s.index(end, i)]


def main():
    p = Page(); r = p.rep
    env, glb = pack_env(), pack_model()

    # ---- load
    r('<link rel="preload" as="fetch" crossorigin href="%s">' % GLB, '<link rel="preload" as="fetch" crossorigin href="%s">' % glb, 'L1 model')
    r('<link rel="preload" as="fetch" crossorigin href="%s">' % HDR, '<link rel="preload" as="fetch" crossorigin href="%s">' % env, 'L1 environment')
    r('"wheelGlb": "%s"' % GLB, '"wheelGlb": "%s"' % glb, 'L1 model address')
    r('"hdr": "%s"' % HDR, '"hdr": "%s", "env": "%s"' % (HDR, env), 'L1 environment address (the .hdr stays as the fallback for old browsers)')
    r('</style>\n<link rel="preload"', CSS + '</style>\n<link rel="preload"', 'B1 W4 D2 css')

    # ---- helpers
    r('Bn=()=>window.matchMedia("(max-width: 820px)").matches,', 'tqMed=window.matchMedia("(max-width: 820px)"),Bn=()=>tqMed.matches,', 'W4 one media query object instead of a new one several times per frame')
    r('hl.on("scroll",qe.update),Vt.ticker.add(s=>hl.raf(s*1e3)),', 'hl.on("scroll",qe.update),tqLenis(hl,Vt.ticker),', 'D1 scroller sleeps')
    r('FT=function s(){return Ja&&requestAnimationFrame(s)}', 'FT=function s(){return Ja&&tqFx&&requestAnimationFrame(s)}', 'D1 the empty loop is a workaround for Firefox: there always, elsewhere only while the page scrolls (tqSpin)')
    r('var sr=window.__A,', LIB + '\nvar sr=window.__A,', 'helpers')
    r('var p0=s=>{let e=atob(s.split(",")[1]),t=new Uint8Array(e.length);for(let n=0;n<e.length;n++)t[n]=e.charCodeAt(n);return t.buffer},lE=new To;function qi(s,e=!0,t=0){let n=lE.load(sr.tex[s]);return n.flipY=!1,',
      GLOW + 'function qi(s,e=!0,t=0,lo){let n=new fn;tqLoad(n,sr.tex[s],lo);return n.flipY=!1,', 'W1 textures decoded off the main thread')
    r('__get=s=>__ab[s]||(__ab[s]=fetch(sr[s]).then(', '__get=(s,lo)=>__ab[s]||(__ab[s]=fetch(sr[s],lo?{priority:"low"}:{}).then(', 'L2 priority')
    r(',__hdr=null,__hdrP=__get("hdr").then(b=>{__hdr=b}),m0=s=>__get(s).then(', ',m0=(s,lo)=>__get(s,lo).then(', 'W2 no parsing on the main thread')
    old = p.cut('function hE(){return cp||', 'function _0(s,e=!0){', 'W2')
    r(',cp=null;' + old, ';' + ENV, 'W2 environment')
    r('t.shadowMap.type=nf,t}', 't.shadowMap.type=nf,t.debug.checkShaderErrors=!1,t}', 'W1 no status query after every link')

    # ---- wheel
    r('async function dE(){let s=St("#wheel"),e;try{e=_0(s)}catch{s.style.display="none";return}e.toneMappingExposure=.95;let t=new va;await __hdrP;t.environment=g0(e),t.environmentIntensity=.85;let n=new $t(28,1,.05,50),r=(await m0("wheelGlb")).scene,o={',
      'async function dE(){let s=St("#wheel"),e,GP=m0("wheelGlb");GP.catch(()=>{});tqHdr();let o={', 'W1 requests go out first')
    ground = p.cut('let d=new Yt(new oc(4,64),new Ta({opacity:.55}));', 'let _=[[.962', 'W1 ground and light')
    assert ground.endswith('t.add(g);')
    r(ground, '', 'W1 ground and light are built before the model')
    r('ball:new qt({color:16184042,roughness:.14,clearcoat:1,clearcoatRoughness:.05})},l=new jn,c=new jn,h=null,u=[];r.traverse(',
      'ball:new qt({color:16184042,roughness:.14,clearcoat:1,clearcoatRoughness:.05})};await tqPaint;try{e=_0(s)}catch{s.style.display="none";return}e.toneMappingExposure=.95;tqBack(s,Object.values(o));'
      'let t=new va,EV=g0(e);t.environment=EV.tex,t.environmentIntensity=.85;let n=new $t(28,1,.05,50);' + ground +
      'await tqTick();let WP=tqWarm(e,[...EV.jobs,...Object.values(a).map(z=>[new Yt(tqGeo,z),n,null,t]),[d,n,null,t],[new Yt(tqGeo,tqDepth(o.bowlC)),n,new hs(1,1),t]]).catch(()=>{});await tqTick();await tqChips().catch(()=>{});'
      'let r=(await GP).scene;await EV.fill();await WP;await tqUp(e,Object.values(o),tqTick);let l=new jn,c=new jn,h=null,u=[];r.traverse(', 'W1 everything that does not need the model happens while it travels')
    r('function pt(){k=s.clientWidth,D=s.clientHeight,e.setSize(k,D,!1),', 'let BL=0;function pt(){BL=s.getBoundingClientRect().left;if(s.clientWidth===k&&s.clientHeight===D)return;k=s.clientWidth,D=s.clientHeight,e.setSize(k,D,!1),', 'W4 a resize event without a new size does not re-allocate the canvas')
    r('let Fe=!0,W=performance.now();new IntersectionObserver(L=>{Fe=L[0].isIntersecting},{threshold:0}).observe(s);let Se=new H;function st(L){requestAnimationFrame(st);let Y=Math.min(.033,(L-W)/1e3);if(W=L,!Fe||document.hidden)return;',
      'let Fe=!0,on=1,W=performance.now(),go=()=>{!on&&Fe&&!document.hidden&&(on=1,W=performance.now(),requestAnimationFrame(st))};new IntersectionObserver(L=>{Fe=L[L.length-1].isIntersecting,go()},{threshold:0}).observe(s);document.addEventListener("visibilitychange",go);let Se=new H;function st(L){on=0;if(!Fe||document.hidden)return;on=1,requestAnimationFrame(st);let Y=Math.min(.033,Math.max(0,(L-W)/1e3));W=L;', 'D1 the loop stops when the wheel is off screen')
    r('let $=s.getBoundingClientRect();te.style.transform=`translate(${(Se.x*.5+.5)*$.width+$.left}px,${(-Se.y*.5+.5)*$.height}px)`,te.classList.toggle("is-off",F>.15)}',
      'te.style.transform=`translate(${(Se.x*.5+.5)*k+BL}px,${(-Se.y*.5+.5)*D}px)`,te.classList.contains("is-off")!==F>.15&&te.classList.toggle("is-off",F>.15)}', 'W4 no layout reads per frame')
    r('e.render(t,n)}requestAnimationFrame(st);let Ae=St("#hero")', 'e.render(t,n)}I(0),e.render(t,n),Q=!0,await tqTick(),W=performance.now(),B=W+900,requestAnimationFrame(st),requestAnimationFrame(()=>tqGo());let Ae=St("#hero")', 'W1 buffers go up before the first frame, not in it')

    r('L.material=a.chrome,L.castShadow=!0,L.receiveShadow=!0}', 'L.material=a.chrome,L.renderOrder=L.material===a.bowl?0:L.material===a.chrome?-2:-1,L.castShadow=!0,L.receiveShadow=!0}', 'W5 what lies on top is drawn first: the wood under the rotor is not shaded for nothing')
    r('dE().catch(s=>console.error(s));', 'dE().catch(s=>console.error(s)).finally(tqGo);', 'W1 the chips do not wait for a wheel that failed')

    # ---- chips
    old = p.cut('var hh=null,up={};async function pE(s){', 'function mE(){', 'C')
    r(old, CHIPS, 'C1 C2 C3')

    # ---- page
    r('i=0,r=0,o=0,a=()=>{r=s.clientWidth,o=s.clientHeight,n.forEach(f=>{f.w=f.s.offsetWidth,f.h=f.s.offsetHeight})};',
      'i=0,r=0,o=0,a=()=>{r=s.clientWidth,o=s.clientHeight,n.forEach(f=>{f.w=f.s.offsetWidth,f.h=f.s.offsetHeight}),n.forEach(f=>{f.s.style.zIndex=Math.round(f.z*10)})};', 'D1 the order never changes: set once')
    r('h=!1;new IntersectionObserver(f=>h=f[0].isIntersecting).observe(s);function u(f){if(requestAnimationFrame(u),!h)return;let d=f/1e3;', 'h=!1,on=0;new IntersectionObserver(f=>{h=f[f.length-1].isIntersecting,h&&!on&&(on=1,requestAnimationFrame(u))}).observe(s);function u(f){if(on=0,!h)return;on=1,requestAnimationFrame(u);let d=f/1e3;', 'D1 the cloud loop stops off screen')
    r('scale(${w.toFixed(3)})`,g.s.style.zIndex=Math.round(g.z*10)}', 'scale(${w.toFixed(3)})`}', 'D1 order')
    r('if(requestAnimationFrame(u),Bn()||rr){', 'if(Bn()||rr){', 'D1 the observer starts the loop')
    r('let r=e.getBoundingClientRect();s.forEach((o,a)=>{let l=Ki(Zi((n-a*.07)/.5,0,1)),c=(r.width/2-(o.offsetLeft+o.offsetWidth/2))*(1-l)', 'let r=e.getBoundingClientRect(),mid=s.map(o=>o.offsetLeft+o.offsetWidth/2);s.forEach((o,a)=>{let l=Ki(Zi((n-a*.07)/.5,0,1)),c=(r.width/2-mid[a])*(1-l)', 'D3 fan: read first, then write')
    r('St("#trackBall").src=sr.sprite.ball;', 'tqPaint.then(tqGlow);for(let q of $i(".stage__bg,.figures__hint,.games__live,.spin,.agg__cloud"))tqLoop(q);tqLoop(St("#grab"),St("#stage"));St("#trackBall").src=sr.sprite.ball;', 'B1 D2 start')

    open(p.path, 'w', encoding='utf-8').write(p.s)
    print('index.html', os.path.getsize(p.path) // 1024, 'KB', env, os.path.getsize(os.path.join(SITE, env)), glb, os.path.getsize(os.path.join(SITE, glb)))


if __name__ == '__main__':
    main()
