#!/usr/bin/env python3
"""Speed patches for Opply, lp/site/opply/ (run once on a clean main, from the repo root).
Needs node and meshoptimizer 1.x for the model step: MESHOPT_DIR=/path/to/node_modules/meshoptimizer

Nothing here changes what is drawn. What was wrong, by size of the waste, and what each patch does:

EVERY FRAME
  S1 the 2048x2048 shadow map with its 24-sample blur was made three times a frame: the ambient-occlusion pass draws the scene
     twice more to look for see-through things, and every such drawing renews the shadow map. Now once.
  S2 the blur ran over the whole map although only a small part of it can change: light, floor and plinth stand still. Now only the
     rectangle that moving things can reach (now and in the last frame) is drawn again; the rest keeps its pixels.
     25.2 -> 1.8 megapixels of 24-sample blur a frame (0.7 in the last section).
  A1 the two see-through pictures for the ambient occlusion copied the depth of the whole screen twice; now only under the contact
     shadow and the strip of open floor. The ring scene has nothing see-through and skips them.
  C1 the composer copied depth to a third buffer after every scene (needed only because a pass wrote back into the scene's buffer),
     and the ambient-occlusion pass copied its own result once more. Both copies are gone.
  M1 two lemons, three slices and five sugar lumps were ten objects, each drawn one by one in three passes. Now one instanced mesh per
     geometry and material; the originals stay for the pointer and the movement. 103 -> 74 draw calls a frame.
  R1 the pointer over the bottle was tested against every triangle (about 100 000) in every frame; now against the few that lie near the ray.
THREE SCENES, ONE RENDERER
  O1 hero, ring and final scene are thousands of pixels apart and never on screen together, yet each had its own WebGL context, its own
     copy of 19 textures, surroundings, programs and some 40 full-size buffers. Now one renderer, one set of everything; the canvas moves
     to the section that needs it (1200 px ahead), the section it leaves keeps a still.
  O2 the last section's box grows by 96 px while it scrolls in: every scroll frame re-allocated all buffers and blanked the canvas. The
     canvas now has its final width from the start and the box shows its middle; vignette and fringe are computed for the visible part.
START
  L1 19 textures were requested one after another, each after the previous one was decoded; two of them are used nowhere. Now in parallel,
     decoded off the main thread, sent to the graphics card one per task. The two condensation maps have no effect before a quarter of the
     hero's scroll: they come right after the first picture.
  L2 the model carried two JPEG textures of materials the page throws away (285 KB), texture coordinates of untextured parts, and the ring
     of the third section. Vertex data is the same bit for bit.
  L3 the files of the first picture are asked for while the big script is still on its way, not after it; the 64 KB of noise the ambient
     occlusion uses are one of these files instead of base64 inside the page.
  L4 the page carried a weight of Poppins (800) that no text on it uses.
  P1 41 programs were compiled, and everything was uploaded, in one task before the first picture, and again for each lower scene. Now
     programs are created a few at a time in the exact state they are used in, linked in the driver's threads, their uniform tables read
     one per task, and used for the first time three per frame on a picture nobody sees.
  P2 the surroundings (.exr) are parsed in a worker by the loader's own code.
PAGE
  D1 a scene kept drawing off screen if it finished loading after its section had been scrolled away, or if two visibility reports
     arrived together (the older one was used).
  D2 decorative loops stop while their section is off screen; big pictures far below the fold do not compete with the first screen.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import base64, hashlib, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'lp', 'site', 'opply')
MESHOPT = os.environ.get('MESHOPT_DIR', '/home/claude/work/node_modules/meshoptimizer')
GLB = '0bde0ba6fdc2.glb'
UNUSED = ['70b60b38c567.webp', '950f89b89d28.webp']  # stone_col, stone_nrm: loaded, never used

REPACK = r'''// node repack.js <in.glb> <out dir> <meshoptimizer dir> : lossless split of the model. Vertex streams stay in their stored form, bit for bit
const fs=require('fs'),path=require('path'),crypto=require('crypto');const [,,IN,OUT,DIR]=process.argv;const D=require(DIR+'/meshopt_decoder.cjs');
const FILES=[['cap','glass','lemon','liquid','plinth','slice','stem','sugar'],['ring']],BARE=new Set(['liquid','stem']); // nodes per file; meshes whose materials have no texture need no texture coordinates
(async()=>{const E=(await import(require('url').pathToFileURL(path.join(DIR,'index.js')))).MeshoptEncoder;await D.ready;await E.ready;
 const b=fs.readFileSync(IN),jl=b.readUInt32LE(12),j=JSON.parse(b.slice(20,20+jl).toString()),bin=b.slice(20+jl+8);
 const V=j.bufferViews.map(v=>{const e=v.extensions&&v.extensions.EXT_meshopt_compression;if(!e)return null;const src=new Uint8Array(bin.buffer,bin.byteOffset+(e.byteOffset||0),e.byteLength),t=new Uint8Array(e.count*e.byteStride);e.mode==='TRIANGLES'?D.decodeIndexBuffer(t,e.count,e.byteStride,src):D.decodeVertexBuffer(t,e.count,e.byteStride,src);return{e,t}});
 const names=[];for(const set of FILES){const out=[],views=[],acc=[],meshes=[];let off=0,fb=0;
  const put=(buf,e)=>{while(off%4){out.push(Buffer.alloc(1));off++}views.push({buffer:1,byteOffset:fb,byteLength:e.count*e.byteStride,...(e.mode==='ATTRIBUTES'?{byteStride:e.byteStride,target:34962}:{target:34963}),extensions:{EXT_meshopt_compression:{buffer:0,byteOffset:off,byteLength:buf.length,...e}}});out.push(Buffer.from(buf));off+=buf.length;fb+=e.count*e.byteStride;while(fb%4)fb++;return views.length-1};
  // one stream per kind of attribute for the whole file, as in the source: smaller than a stream per mesh
  const prims=[];const nodes=set.map(n=>{const nd={...j.nodes.find(x=>x.name===n)};const m=j.meshes[nd.mesh];nd.mesh=meshes.length;meshes.push({name:m.name,primitives:m.primitives.map(p=>{const a={...p.attributes};if(BARE.has(n))delete a.TEXCOORD_0;const q={attributes:a,indices:p.indices};prims.push(q);return q})});return nd});
  const kinds=[...new Set(prims.flatMap(p=>Object.keys(p.attributes)))];
  for(const k of kinds){const part=prims.filter(p=>k in p.attributes);const st=V[j.accessors[part[0].attributes[k]].bufferView].e;let n=0;for(const p of part)n+=j.accessors[p.attributes[k]].count;const t=new Uint8Array(n*st.byteStride);let at=0;const vi=views.length;
   for(const p of part){const a=j.accessors[p.attributes[k]],v=V[a.bufferView];if(v.e.byteStride!==st.byteStride||v.e.filter!==st.filter)throw 'stride';const o=a.byteOffset||0,L=a.count*st.byteStride;t.set(v.t.subarray(o,o+L),at);acc.push({...a,bufferView:vi,byteOffset:at});p.attributes[k]=acc.length-1;at+=L}
   put(E.encodeVertexBufferLevel(t,n,st.byteStride,2,0),{byteStride:st.byteStride,count:n,mode:'ATTRIBUTES',...(st.filter?{filter:st.filter}:{})})}
  let n=0;for(const p of prims)n+=j.accessors[p.indices].count;const I=new Uint16Array(n);let at=0;const vi=views.length;for(const p of prims){const a=j.accessors[p.indices],v=V[a.bufferView];const x=new Uint16Array(v.t.buffer,v.t.byteOffset+(a.byteOffset||0),a.count);I.set(x,at);acc.push({...a,bufferView:vi,byteOffset:at*2});p.indices=acc.length-1;at+=a.count}
  put(E.encodeIndexBuffer(new Uint8Array(I.buffer),n,2),{byteStride:2,count:n,mode:'TRIANGLES'});
  for(const m of meshes)for(const p of m.primitives)delete p.material;
  const body=Buffer.concat(out),BIN=Buffer.concat([body,Buffer.alloc((4-body.length%4)%4)]);
  const g={asset:{version:'2.0'},extensionsUsed:['KHR_mesh_quantization','EXT_meshopt_compression'],extensionsRequired:['KHR_mesh_quantization','EXT_meshopt_compression'],scene:0,scenes:[{nodes:nodes.map((_,i)=>i)}],nodes,meshes,accessors:acc,bufferViews:views,buffers:[{byteLength:body.length},{byteLength:fb,extensions:{EXT_meshopt_compression:{fallback:true}}}]};
  let js=Buffer.from(JSON.stringify(g));js=Buffer.concat([js,Buffer.alloc((4-js.length%4)%4,32)]);const h=Buffer.alloc(20);h.write('glTF',0);h.writeUInt32LE(2,4);h.writeUInt32LE(28+js.length+BIN.length,8);h.writeUInt32LE(js.length,12);h.write('JSON',16);const h2=Buffer.alloc(8);h2.writeUInt32LE(BIN.length,0);h2.write('BIN\0',4);
  const all=Buffer.concat([h,js,h2,BIN]),nm=crypto.createHash('sha1').update(all).digest('hex').slice(0,12)+'.glb';fs.writeFileSync(path.join(OUT,nm),all);names.push(nm)}
 console.log(names.join(' '))})().catch(e=>{console.error(e);process.exit(1)});'''

# ---------------------------------------------------------------- shadow map: only the part that can change
SHADOW = r'''function tqS(Y,j,b,I){/* the map outside the reach of moving things cannot change: light, floor and plinth stand still. Depth is drawn to a target of its own, so that the finished map keeps its other pixels */
let q=Y.tq,G=i.tqm||(i.tqm={}),O=i.state,P=i.properties,W=Y.mapSize.x,k=Y.radius+2,dry=!!i.tqDry;
G.D||(G.D=new dt(W,W),G.P=new dt(W,W,{depthBuffer:!1}),G.M=new dt(W,W,{depthBuffer:!1}));
Y.map===null&&(Y.map=q.own?new dt(W,W,{depthBuffer:!1}):G.M,Y.map.texture.name=j.name+".shadowMap",Y.camera.updateProjectionMatrix());
a.set(0,0,W,W);Y.updateMatrices(j,0);n=Y.getFrustum();
let V=Y.camera.matrixWorldInverse,p=Y.camera.projectionMatrix.elements,B=[1e9,1e9,-1e9,-1e9],ok=!0,add=z=>{if(z.visible===!1)return;if(z.isMesh&&(z.castShadow||z.receiveShadow)&&!z.userData.tqs){let g=z.geometry;g.boundingSphere===null&&g.computeBoundingSphere();tqSp.copy(g.boundingSphere).applyMatrix4(z.matrixWorld);let C=tqSp.center.applyMatrix4(V),R=tqSp.radius,A=-C.z-R,Z=-C.z+R;A<.5?ok=!1:(B[0]=Math.min(B[0],p[0]*Math.min((C.x-R)/A,(C.x-R)/Z)),B[1]=Math.min(B[1],p[5]*Math.min((C.y-R)/A,(C.y-R)/Z)),B[2]=Math.max(B[2],p[0]*Math.max((C.x+R)/A,(C.x+R)/Z)),B[3]=Math.max(B[3],p[5]*Math.max((C.y+R)/A,(C.y+R)/Z)))}for(let c of z.children)add(c)};
add(b);B=B.map(z=>(z*.5+.5)*W);
let U=q.r,full=/*tq-full*/!U||!ok||!q.own&&G.o!==Y||P.get(Y.map).__webglFramebuffer!==q.fb,X=full?[0,0,W,W]:[Math.floor(Math.min(B[0],U[0]))-k,Math.floor(Math.min(B[1],U[1]))-k,Math.ceil(Math.max(B[2],U[2]))+k,Math.ceil(Math.max(B[3],U[3]))+k],
cut=(x0,y0,x1,y1)=>{x0=Math.max(0,x0),y0=Math.max(0,y0),x1=Math.min(W,x1),y1=Math.min(W,y1),O.setScissorTest(!full),full||O.scissor(tqV4.set(x0,y0,Math.max(0,x1-x0),Math.max(0,y1-y0)))};
if(dry)i.tqDry.take&&(G.o=null);else{q.r=ok?B:null;q.own||(G.o=Y);Y.needsUpdate=!1}
if(X[2]<=X[0]||X[3]<=X[1])return;
i.setRenderTarget(G.D);i.clear();cut(X[0]-k-2,X[1]-k-4,X[2]+k+2,X[3]+k+4);O.viewport(a);y(b,I,Y.camera,j,ur);
let A=e.update(x);f.defines.VSM_SAMPLES!==Y.blurSamples&&(f.defines.VSM_SAMPLES=Y.blurSamples,d.defines.VSM_SAMPLES=Y.blurSamples,f.needsUpdate=!0,d.needsUpdate=!0);
f.uniforms.shadow_pass.value=G.D.texture;f.uniforms.resolution.value=Y.mapSize;f.uniforms.radius.value=Y.radius;i.setRenderTarget(G.P);i.clear();cut(X[0]-k,X[1]-2,X[2]+k,X[3]+2);i.renderBufferDirect(I,null,A,f,x,null);
d.uniforms.shadow_pass.value=G.P.texture;d.uniforms.resolution.value=Y.mapSize;d.uniforms.radius.value=Y.radius;i.setRenderTarget(Y.map);full&&i.clear();cut(X[0],X[1],X[2],X[3]);i.renderBufferDirect(I,null,A,d,x,null);
dry||(q.fb=P.get(Y.map).__webglFramebuffer)}'''

# ---------------------------------------------------------------- see-through things for the ambient occlusion
SEE = r'''renderTransparency(e){let A=this.tqA,w=this.width,h=this.height,a=e.getClearAlpha(),u=this.depthCopyPass.material.uniforms;e.getClearColor(tqC0);u.depthTexture.value=this.depthTexture;u.reverseDepthBuffer.value=this.configuration.depthBufferType===oi.Reverse;e.setClearColor(tqC1,0);for(let[T,S,R]of[[this.transparencyRenderTargetDWFalse,A.blob,A.blobRect(this.camera,w,h)],[this.transparencyRenderTargetDWTrue,A.floor,A.floorRect(this.camera,w,h)]]){T.scissorTest=!1;e.setRenderTarget(T);e.clear(!0,!0,!0);if(R[2]<=0||R[3]<=0)continue;T.scissor.set(R[0],R[1],R[2],R[3]);T.scissorTest=!0;e.setRenderTarget(T);this.depthCopyPass.render(e);e.render(S,this.camera)}e.setClearColor(tqC0,a)}'''

# ---------------------------------------------------------------- helpers, renderer, hand-over
LIB = r'''var tqSp=new Si,tqV4=new Pt,tqC0=new Pe,tqC1=new Pe(0,0,0),tqV=new z;
/* let the browser breathe between two pieces of work; a message, because chained timers are clamped to 4 ms */
var tqMc=new MessageChannel,tqMq=[];tqMc.port1.onmessage=()=>tqMq.shift()();var tqTick=()=>new Promise(r=>{tqMq.push(r);tqMc.port2.postMessage(0)});
var tqFrame=()=>new Promise(r=>requestAnimationFrame(()=>r()));
/* nothing heavy before the first paint of the text */
var tqPaint=new Promise(r=>{requestAnimationFrame(()=>setTimeout(r,0));setTimeout(r,400)});
/* work for scenes further down: in the idle part of a frame, held back a little while the page is being scrolled. Bound to frames, so it stops with them (hidden tab, a frame outside the screen) */
var tqAt=-1e9;addEventListener("scroll",()=>{tqAt=performance.now()},{passive:!0});
var tqIdle=()=>new Promise(r=>{let k=0,f=d=>{k++<6&&(performance.now()-tqAt<160||d&&!d.didTimeout&&d.timeRemaining()<4)?ask():r()},ask=()=>requestAnimationFrame(()=>window.requestIdleCallback?requestIdleCallback(f,{timeout:300}):setTimeout(f,8));ask()});
var tqGo,tqLate=new Promise(r=>{tqGo=r}),tqSoon=[];
/* files; those of the first picture have been asked for in the head of this script (tqEarly), so that they travel together with it */
var tqGet=(u,o)=>{let m=window.tqEarly,p=m&&m[u];p&&delete m[u];return(p?p.catch(()=>fetch(u,o)):fetch(u,o)).then(r=>{if(!r.ok)throw new Error(u+" "+r.status);return r.arrayBuffer()})};
/* a picture is decoded off the main thread where that is known to give the same pixels, otherwise by an <img> as before */
var tqBm=!!window.tqBm;
var tqPic=async(u,o)=>{if(tqBm)try{return await createImageBitmap(new Blob([await tqGet(u,o)],{type:"image/webp"}),{imageOrientation:"flipY",premultiplyAlpha:"none",colorSpaceConversion:"none"})}catch(e){}let m=window.tqEarly,n=m&&m[u];n&&n.decode?delete m[u]:(n=new Image,n.src=u);await n.decode();return n};
var tqSet=(r,n)=>{r.flipY=!n.close;r.image=n;r.needsUpdate=!0;return r};
var tqUp=(L,step)=>Promise.all(L.map(async t=>{await t.tqp;await step();tqG.r.initTexture(t);t.image.close&&t.image.close()}));
var tqDot=(c,t)=>{let r=new ts(new Uint8Array(c),1,1);r.wrapS=r.wrapT=$i;r.repeat.set(t[0],t[1]);r.needsUpdate=!0;return r};
/* the surroundings: parsed by the loader's own code, in a worker */
var tqSkyFile=async()=>{let b=await tqGet(iA),r;try{r=await new Promise((y,n)=>{let u=URL.createObjectURL(new Blob([`var qn=${qn},qr=(${JS})(),Sp={toHalfFloat:${KS}},C=(${tqExr})(class{},${Jn},Sp,"${ln}",${Un},${Tn},${Aa},"${Gn}",${ft});onmessage=e=>{let r=new C().parse(e.data);postMessage({data:r.data,width:r.width,height:r.height,format:r.format,type:r.type},[r.data.buffer])}`],{type:"text/javascript"})),w=new Worker(u);w.onmessage=e=>{y(e.data);w.terminate();URL.revokeObjectURL(u)};w.onerror=e=>{w.terminate();n(e)};w.postMessage(b)})}catch(e){r=new(tqExr(Hu,Jn,Sp,ln,Un,Tn,Aa,Gn,ft))().parse(b)}
  let t=new ts(r.data,r.width,r.height,r.format,r.type);t.mapping=wl,t.colorSpace=ln,t.minFilter=ft,t.magFilter=ft,t.generateMipmaps=!1,t.flipY=!0,t.needsUpdate=!0;return t};
/* one renderer for the three scenes: they are thousands of pixels apart and never on screen together.  r renderer, c the canvas, fx the passes, on the scene that has the canvas, want the one waiting for it */
var tqG={r:null,c:null,fx:null,on:null,want:null,w:0,h:0,ok:!0};
var tqGL=()=>{let g=tqG,c=g.c=document.createElement("canvas");c.id="tqGL";c.setAttribute("aria-hidden","true");c.style.pointerEvents="none";g.r=vm(c);
  c.addEventListener("webglcontextlost",()=>{g.ok=!1});c.addEventListener("webglcontextrestored",()=>{tqBack().catch(e=>console.error(e))})};
var tqBack=async()=>{let g=tqG,t=await ih;await Promise.all(t.all.map(x=>tqPic(x.tqu).then(n=>tqSet(x,n))));t.dots.forEach(x=>{x.needsUpdate=!0});g.r.tqs=null;tqSky(t,await tqSkyFile());tqFl&&(tqFl.key.shadow.needsUpdate=!0,tqFl.key.shadow.tq.r=null);g.ok=!0;g.on&&(g.on.draw(),g.on.go())};
var tqSky=(t,e)=>{let p=t.pm||new Ps(tqG.r);t.pm||(p._setSize(e.image.width/4),p._allocateTargets());p.fromEquirectangular(e,t.rt);p.dispose();e.dispose();t.pm=null};
var tqFx=(e,t)=>tqG.fx||(tqG.fx=xm(tqG.r,e,t));
/* point the passes at a scene */
var tqUse=S=>{let F=tqG.fx,a=S.a,m=F.dof.cocMaterial;if(F.s===S&&F.c===S.c)return;F.s!==S&&S.f&&(m.worldFocusDistance=S.f[0],m.worldFocusRange=S.f[1]);F.s=S;F.c=S.c;F.rp.scene=F.ao.scene=S.s;F.rp.camera=F.ao.camera=F.dof.camera=a;F.ao.tqA=S.ao;m.copyCameraSettings(a);for(let p of F.ep){let u=p.fullscreenMaterial.uniforms;u.cameraNear.value=a.near;u.cameraFar.value=a.far}F.dof.bokehScale=S.k;F.vg.uniforms.get("tqK").value=F.ca.uniforms.get("tqK").value=S.c;F.ca.uniforms.get("offset").value.set(7e-4/S.c,5e-4/S.c)};
var tqFit=S=>{let g=tqG;if(g.w===S.w&&g.h===S.h)return;g.w=S.w;g.h=S.h;g.r.setSize(S.w,S.h,!1);g.fx.composer.setSize(S.w,S.h,!1)};
var tqCss=S=>{for(let l of[S.el.style,tqG.c.style])l.left=S.crop?"50%":"",l.right=S.crop?"auto":"",l.width=S.crop?S.w+"px":"",l.marginLeft=S.crop?-S.w/2+"px":""};
/* el the section's own canvas (events, still), s scene, a camera, k bokeh scale, ao see-through things, c how much wider the picture is than its window */
var tqScene=(el,s,a,k,ao)=>{let H=[];return{el,s,a,k,ao,c:1,w:1,h:1,q:0,vis:!1,in:0,
  draw(){let g=tqG,m=g.fx.dof.cocMaterial;tqUse(this);tqFit(this);this.f=[m.worldFocusDistance,m.worldFocusRange];g.fx.composer.render()},
  all(on){if(on)s.traverse(o=>{o.visible||(o.visible=!0,H.push(()=>{o.visible=!1}));o.frustumCulled&&(o.frustumCulled=!1,H.push(()=>{o.frustumCulled=!0}));o.isInstancedMesh&&o.count===0&&(o.count=1,H.push(()=>{o.count=0}))});else H.splice(0).forEach(f=>f())}}};
/* go through a picture without drawing: every program is created in the very state it will be used in, two per step, and linked by the driver in the background */
var tqDry=async(S,step)=>{let g=tqG,r=g.r;for(let more=1;more;){let o=g.fx.s;tqUse(S);S.all(!0);let d=r.tqDry={n:2,more:0};try{g.fx.composer.render()}finally{r.tqDry=null;S.all(!1);o&&o!==S&&tqUse(o)}more=d.more;await step()}
  for(;r.info.programs.some(p=>!p.isReady());)await new Promise(z=>setTimeout(z,12));for(let p of[...r.info.programs])p.tqr||(p.tqr=1,await step(),r.info.programs.includes(p)&&(p.getUniforms(),p.getAttributes()))};
/* the first use of a program makes the driver build a pipeline: three per frame, on a picture nobody sees */
var tqWet=async S=>{let r=tqG.r,seen=r.tqs||(r.tqs=new Set);for(let more=1;more;){let n=3;more=0;S.all(!0);r.tqDry={take(p,t){let k=p.id+(t?"/"+t.samples+t.texture.type+t.texture.colorSpace:"");if(seen.has(k))return!1;if(n<1)return more=1,!1;n--;seen.add(k);return!0}};try{S.draw()}finally{r.tqDry=null;S.all(!1)}if(more){await tqFrame();if(tqG.on!==S)return}}S.hot=1};
/* the scene that loses the canvas keeps a still of its last picture, as a stopped canvas does */
var tqLeave=o=>{if(o&&o.in){o.in=0;o.draw();let k=o.el,c=tqG.c,w=c.width,h=c.height;window.createImageBitmap&&createImageBitmap(c).then(b=>{k.width=w;k.height=h;let x=k.getContext("bitmaprenderer");x&&x.transferFromImageBitmap(b)}).catch(()=>{})}};
var tqNear=async S=>{let g=tqG;g.want=S;S.hurry=1;if(S.busy)return;S.busy=1;try{await S.ready;if(g.want!==S)return;if(g.on===S&&S.in){g.want=null;return}if(g.on&&g.on!==S&&g.on.vis)return;
  g.want=null;g.on!==S&&(tqLeave(g.on),g.on=S);tqUse(S);tqFit(S);S.place();S.hot||await tqWet(S);await S.data;if(g.on!==S)return;S.draw();tqCss(S);S.el.after(g.c);S.in=1;S.vis&&S.go();tqGo()}catch(e){console.error(e)}finally{S.busy=0;g.want&&g.want!==S&&tqNear(g.want)}};
var tqSee=(S,v)=>{S.vis=v;v?S.in?S.go():tqNear(S):tqG.want&&tqNear(tqG.want)};
/* a section and its scene: built in idle moments or when the section comes within 1200 px, drawn while it is on screen (m: a margin around it) */
var tqSec=(el,make,m)=>{let p=null,v=!1,n=!1,o=null,go=()=>p||(p=make().then(c=>{o=c;c.setVisible(v);n&&c.near();return c}).catch(e=>{console.error(e)})),w=(g,f)=>new IntersectionObserver(c=>f(c[c.length-1].isIntersecting),{rootMargin:g}).observe(el);w(m,x=>{v=x;o&&o.setVisible(x)});w("1200px 0px",x=>{n=x;x?(go(),o&&o.near()):o&&tqG.want===o.S&&(tqG.want=null)});return go};
/* what the ambient occlusion has to know about: the contact shadow under the bottle, and the floor that only catches shadows (alone with the light: a shadow map that never changes) */
var tqFl=null,tqAo=(o,bl)=>{let A=new es,P=bl.geometry.parameters;A.matrixWorldAutoUpdate=!1;A.children.push(bl);bl.updateMatrixWorld();let Q=[[-1,-1],[1,-1],[1,1],[-1,1]].map(k=>new z(k[0]*P.width/2,k[1]*P.height/2,0).applyMatrix4(bl.matrixWorld));
  if(!tqFl){let T=new es,k=o.key.clone(),m=new Ct(o.catcher.geometry,o.catcher.material.clone());T.matrixWorldAutoUpdate=!1;o.catcher.updateMatrixWorld();m.matrixWorld.copy(o.catcher.matrixWorld);m.receiveShadow=!0;k.updateMatrixWorld();k.target.updateMatrixWorld();for(let l of[o.fill,o.pool,o.pool2])l.updateMatrixWorld(),l.target.updateMatrixWorld();k.shadow.blurSamples=o.key.shadow.blurSamples;k.shadow.autoUpdate=!1;k.shadow.needsUpdate=!0;k.shadow.tq={own:1};T.children.push(k,o.fill,o.pool,o.pool2,m);tqFl={s:T,key:k}}
  let R=(x0,y0,x1,y1,w,h)=>{x0=Math.max(0,Math.floor((x0*.5+.5)*w)-2);y0=Math.max(0,Math.floor((y0*.5+.5)*h)-2);x1=Math.min(w,Math.ceil((x1*.5+.5)*w)+2);y1=Math.min(h,Math.ceil((y1*.5+.5)*h)+2);return[x0,y0,x1-x0,y1-y0]};
  return{blob:A,floor:tqFl.s,blobRect(c,w,h){let a=[1e9,1e9,-1e9,-1e9];for(let q of Q){tqV.copy(q).applyMatrix4(c.matrixWorldInverse);if(tqV.z>-c.near)return[0,0,w,h];tqV.applyMatrix4(c.projectionMatrix);a=[Math.min(a[0],tqV.x),Math.min(a[1],tqV.y),Math.max(a[2],tqV.x),Math.max(a[3],tqV.y)]}return R(...a,w,h)},
  /* beyond z=-0.3 the backdrop rises above the floor and hides it: only the strip below the line z=-0.6 can show it */
  floorRect(c,w,h){let f=x=>(tqV.set(x,.002,-.6).applyMatrix4(c.matrixWorldInverse),tqV.z>-c.near?null:tqV.applyMatrix4(c.projectionMatrix).clone()),a=f(-30),b=f(30);if(!a||!b)return[0,0,w,h];let k=(b.y-a.y)/(b.x-a.x);return R(-1,-1,1,Math.max(a.y+k*(-1-a.x),a.y+k*(1-a.x)),w,h)}}};
/* equal things in one call. The originals stay in the scene for the pointer, their movement and the reach of their shadows, on a layer that is not drawn; just before the scene is drawn their places are copied into one instanced mesh per geometry and material */
var tqDm=null,tqMany=(s,L)=>{let G={},I=[];tqDm=tqDm||new Dl({depthPacking:Ap});L.forEach(l=>l.traverse(o=>{if(o.isMesh){let k=o.geometry.id+"/"+o.material.id;o.layers.set(1);(G[k]=G[k]||[]).push(o)}}));
  for(let a of Object.values(G)){let o=a[0],m=new Ao(o.geometry,o.material,a.length);m.castShadow=o.castShadow;m.receiveShadow=o.receiveShadow;m.customDepthMaterial=tqDm;m.frustumCulled=!1;m.userData.tqs=1;m.instanceMatrix.usage=35048;s.add(m);I.push([m,a])}
  s.onBeforeRender=()=>{for(let[m,a]of I){let n=0,A=m.instanceMatrix.array,d=!1;for(let o of a){let q=o;for(;q&&q.visible;)q=q.parent;if(q)continue;let e=o.matrixWorld.elements;for(let k=0;k<16;k++){let f=Math.fround(e[k]);A[n*16+k]!==f&&(A[n*16+k]=f,d=!0)}n++}m.count=n;d&&(m.instanceMatrix.needsUpdate=!0)}}};
/* which runs of 32 triangles can the ray touch at all? Their boxes are made once; only those runs are tested, in the same order, so the hits are the same */
var tqHit=(g,ray,v,x)=>{if(x-v<1500)return[[v,x]];let b=g.tqb;if(!b){let p=g.attributes.position,ix=g.index,n=Math.ceil((x-v)/96);b=g.tqb=new Float64Array(n*6);for(let c=0;c<n;c++){let a=[1/0,1/0,1/0,-1/0,-1/0,-1/0];for(let k=v+c*96,e=Math.min(x,k+96);k<e;k++){let q=ix.getX(k);for(let d=0;d<3;d++){let s=p.getComponent(q,d);s<a[d]&&(a[d]=s);s>a[d+3]&&(a[d+3]=s)}}for(let d=0;d<3;d++)b[c*6+d]=a[d]-1e-6,b[c*6+d+3]=a[d+3]+1e-6}}
  let o=ray.origin,d=ray.direction,ox=o.x,oy=o.y,oz=o.z,ix=1/d.x,iy=1/d.y,iz=1/d.z,out=[];for(let k=0,s=v;k<b.length;k+=6,s+=96){let a0=(b[k]-ox)*ix,a1=(b[k+3]-ox)*ix,b0=(b[k+1]-oy)*iy,b1=(b[k+4]-oy)*iy,c0=(b[k+2]-oz)*iz,c1=(b[k+5]-oz)*iz,hi=Math.min(Math.max(a0,a1),Math.max(b0,b1),Math.max(c0,c1));if(Math.max(Math.min(a0,a1),Math.min(b0,b1),Math.min(c0,c1))>hi||hi<0)continue;out.push([s,Math.min(x,s+96)])}return out};
'''

# ---------------------------------------------------------------- the assets
ON = r'''function On(i,e=!1,t=null,q=0){let r=new $t(null);return r.tqu=i,r.colorSpace=e?st:Gn,r.wrapS=r.wrapT=$i,r.anisotropy=8,t&&r.repeat.set(t[0],t[1]),r.tqp=tqPic(i,q?{priority:"low"}:void 0).then(n=>tqSet(r,n)),r.tqp.catch(()=>{}),r}'''
GM = r'''var tqGlb=(b,o,L)=>new Promise((l,c)=>new Ku().setMeshoptDecoder(window.MeshoptDecoder).parse(b,"",l,c)).then(e=>{L.forEach(l=>{o[l]=e.scene.getObjectByName(l)});L.forEach(l=>{l==="slice"||o[l].isMesh||o[l].traverse(c=>{c.isMesh&&!o[l].isMesh&&(o[l]=c)})});return o});
function gm(){return ih=ih||(async()=>{let i=window.__OPPLY_ASSETS,s=i.tex,g=tqGet(i.glb),d=tqSkyFile(),nz=tqGet(i.noise).then(b=>{TR.set(new Uint8Array(b));tqG.fx&&(tqG.fx.ao.bluenoise.needsUpdate=!0)}),o={},a={label:On(i.label,!0),peelCol:On(s.peel_col,!0,[2,1]),peelNrm:On(s.peel_nrm,!1,[2,1]),peelRgh:On(s.peel_rgh,!1,[2,1]),sliceCol:On(s.slice_col,!0),sliceNrm:On(s.slice_nrm),sugarCol:On(s.sugar_col,!0),sugarNrm:On(s.sugar_nrm),sugarRgh:On(s.sugar_rgh),paperNrm:On(s.paper_nrm,!1,[3,1]),plinthCol:On(s.plinth_col,!0,[3,1]),plinthNrm:On(s.plinth_nrm,!1,[3,1]),capCol:On(s.cap_col,!0,[2,2]),capNrm:On(s.cap_nrm,!1,[2,2]),plate:On(s.plate,!0)},L=Object.values(a),t={meshes:o,t:a,all:L.slice(),gl:[],nz};g.catch(()=>{});d.catch(()=>{});nz.catch(()=>{});await tqPaint;tqGL();await tqTick();
  /* condensation has no effect on the glass before a quarter of the hero's scroll: a flat dot stands in, the two maps come after the first picture */
  t.dots=[a.dropNrm=tqDot([128,128,255,255],[4,11]),a.dropRgh=tqDot([255,255,255,255],[4,11])];
  t.late=()=>t.lp=t.lp||(async()=>{let n=On(s.drops_nrm,!1,[4,11],1),r=On(s.drops_rgh,!1,[4,11],1);await tqUp([n,r],tqTick);t.all.push(n,r);a.dropNrm=n;a.dropRgh=r;for(let m of t.gl)m.normalMap=n,m.roughnessMap=r})();
  t.ring=()=>t.rp=t.rp||tqGet(i.ring,{priority:"low"}).then(b=>tqGlb(b,o,["ring"]));
  /* the map of the surroundings has its size but no picture yet: that is all the programs need to know */
  let r=tqG.r,p=t.pm=new Ps(r);r.tqDry={n:9,more:0};try{t.rt=p.fromEquirectangular({mapping:wl,image:{width:512,height:256}})}finally{r.tqDry=null}t.env=t.rt.texture;let pr=[...r.info.programs];
  t.sky=d.then(async e=>{for(;pr.some(p=>!p.isReady());)await new Promise(z=>setTimeout(z,8));await tqTick();tqSky(t,e)});t.sky.catch(()=>{});t.up=tqUp(L,tqTick);t.up.catch(()=>{});
  await tqGlb(await g,o,["glass","liquid","cap","lemon","slice","sugar","stem","plinth"]);await tqTick();return t})()}'''


# ---------------------------------------------------------------- first requests, in front of the big script
EARLY = r'''(()=>{let a=window.__OPPLY_ASSETS,e=window.tqEarly={},c=window.tqBm=!!window.createImageBitmap&&/Chrome\//.test(navigator.userAgent),f=u=>{(e[u]=fetch(u)).catch(()=>{})};f(a.noise);for(let u of[a.label,...Object.keys(a.tex).filter(k=>!/^drops/.test(k)).map(k=>a.tex[k])])c?f(u):(e[u]=new Image).src=u})();'''


def bare(x):
    """the comments stay in this script, the page gets the code only"""
    return re.sub(r'/\*(?!tq-full).*?\*/\n?', '', x, flags=re.S)


class Page:
    def __init__(self):
        self.path = os.path.join(SITE, 'index.html')
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{tag}: anchor found {n} times: {old[:90]}'
        self.s = self.s.replace(old, new)

    def cut(self, a, b, new, tag):
        """replace everything from anchor a up to (not including) anchor b"""
        assert self.s.count(a) == 1, f'{tag}: start found {self.s.count(a)} times: {a[:80]}'
        i = self.s.index(a); j = self.s.index(b, i + len(a))
        self.s = self.s[:i] + new + self.s[j:]


def repack():
    import tempfile
    src = os.path.join(SITE, 'x', GLB)
    with tempfile.TemporaryDirectory() as d:
        js = os.path.join(d, 'r.js'); open(js, 'w').write(REPACK)
        out = subprocess.run(['node', js, src, os.path.join(SITE, 'x'), MESHOPT], check=True, capture_output=True, text=True).stdout.split()
    os.remove(src)
    for f in UNUSED:
        os.remove(os.path.join(SITE, 'x', f))
    return out


def main():
    p = Page(); r = p.rep
    glb, ring = repack()

    # ---- files
    r(f'<link rel="preload" as="fetch" crossorigin href="x/{GLB}">', f'<link rel="preload" as="fetch" crossorigin href="x/{glb}">', 'L2 preload')
    m = re.search(r'SR="([A-Za-z0-9+/=]{80000,})"', p.s); raw = base64.b64decode(m[1]); assert len(raw) == 65536
    noise = hashlib.sha1(raw).hexdigest()[:12] + '.bin'; open(os.path.join(SITE, 'x', noise), 'wb').write(raw)
    r(m[0] + ',wR=Uint8Array.from(atob(SR),i=>i.charCodeAt(0)),TR=wR,', 'TR=new Uint8Array(65536),', 'L3 noise')
    r(f'"glb": "x/{GLB}"', f'"glb": "x/{glb}", "ring": "x/{ring}", "noise": "x/{noise}"', 'L2 names')
    r('"paper_nrm": "x/7dfb01e69bbb.webp"}};</script>', '"paper_nrm": "x/7dfb01e69bbb.webp"}};\n' + EARLY + '</script>', 'L3 early requests')
    r('"stone_col": "x/70b60b38c567.webp", "stone_nrm": "x/950f89b89d28.webp", ', '', 'L1 unused textures')

    # ---- parser of the surroundings: same code, now a function that a worker can be given
    r('var rr=Uint8Array,Eo=Uint16Array,', 'function tqExr(Hu,Jn,Sp,ln,Un,Tn,Aa,Gn,ft){var rr=Uint8Array,Eo=Uint16Array,', 'P2 open')
    r('a.generateMipmaps=!1,a.flipY=!1,t&&t(a,o)}return super.load(e,s,n,r)}};var T2=', 'a.generateMipmaps=!1,a.flipY=!1,t&&t(a,o)}return super.load(e,s,n,r)}};return ju}var T2=', 'P2 close')

    # ---- renderer
    r('J=ci(p,A,M,D,_);Oe.setMaterial(D,G);', 'J=ci(p,A,M,D,_);if(J===null||y.tqDry&&!y.tqDry.take(J,I))return;Oe.setMaterial(D,G);', 'P1 first use, a few at a time')
    r('let rn=pe.currentProgram;Ke===!0&&(rn=Wt(D,A,_));', 'let rn=pe.currentProgram;if(y.tqDry&&!y.tqDry.take){if(Ke===!0){if(y.tqDry.n>0){let z=Ce.programs.length;Wt(D,A,_),Ce.programs.length>z&&y.tqDry.n--}else y.tqDry.more=1}return null}Ke===!0&&(rn=Wt(D,A,_));', 'P1 programs without drawing')
    r('this.clear=function(p=!0,A=!0,M=!0){let D=0;', 'this.clear=function(p=!0,A=!0,M=!0){if(y.tqDry&&!y.tqDry.take)return;let D=0;', 'P1 clear')
    r('Jt(p,M,D),B.updateMultisampleRenderTarget(N),B.updateRenderTargetMipmap(N),je.has', 'Jt(p,M,D),y.tqDry&&!y.tqDry.take||(B.updateMultisampleRenderTarget(N),B.updateRenderTargetMipmap(N)),je.has', 'P1 resolve')
    r('m.state.transmissionRenderTarget[D.id]===void 0&&(m.state.transmissionRenderTarget[D.id]=new dt(', 'm.state.transmissionRenderTarget[D.id]===void 0&&(m.state.transmissionRenderTarget[D.id]=y.tqT=y.tqT||new dt(', 'O1 one picture behind the glass')
    r('B.depthBuffer&&Re(B)}function Je(B)', 'B.depthBuffer&&(B.samples>0&&B.resolveDepthBuffer===!1&&B.depthTexture===null&&W(B)===!1?n.get(B).__boundDepthTexture=null:Re(B))}function Je(B)', 'O1 a depth buffer nobody used')

    # ---- shadow map
    r('if(Y.autoUpdate===!1&&Y.needsUpdate===!1)continue;', 'if(Y.autoUpdate===!1&&Y.needsUpdate===!1&&!(/*tq-full*/!1))continue;if(Y.tq&&this.type===ur){tqS(Y,j,b,I);continue}', 'S2 branch')
    r('m=this.type,g.needsUpdate=!1,i.setRenderTarget(E,S,U)};function T(R,b){let I=e.update(x);', 'm=this.type,g.needsUpdate=!1,i.setRenderTarget(E,S,U)};' + bare(SHADOW) + 'function T(R,b){let I=e.update(x);', 'S2 code')

    # ---- pointer
    r('else{let v=Math.max(0,d.start),x=Math.min(o.count,d.start+d.count);for(let g=v,m=x;g<m;g+=3){', 'else{let v0=Math.max(0,d.start),x0=Math.min(o.count,d.start+d.count);for(let[v,x]of tqHit(s,n,v0,x0))for(let g=v,m=x;g<m;g+=3){', 'R1')

    # ---- ambient occlusion
    p.cut('renderTransparency(e){let t=this.scene.background', 'configureSampleDependentPasses(){', SEE, 'S1 A1')
    r('detectTransparency(){if(this.autoDetectTransparency){', 'detectTransparency(){if(!1){', 'S1 no search')
    r('this.configuration.transparencyAware&&this.renderTransparency(e)', 'this.tqA&&this.renderTransparency(e)', 'A1 ring has none')
    r('this.effectCompositerQuad.material.uniforms.transparencyAware.value=!0)', 'this.effectCompositerQuad.material.uniforms.transparencyAware.value=!!this.tqA),this.tqA||["transparencyDWFalse","transparencyDWTrue","transparencyDWTrueDepth"].forEach(z=>{this.effectCompositerQuad.material.uniforms[z].value=null})', 'A1 flag; pictures nobody drew are not bound: binding would bring the depth one back in its old size')
    r('e.setRenderTarget(this.outputTargetInternal),this.effectCompositerQuad.render(e),e.setRenderTarget(this.renderToScreen?null:n),this.copyQuad.material.uniforms.tDiffuse.value=this.outputTargetInternal.texture,this.copyQuad.render(e),',
      'e.setRenderTarget(this.renderToScreen?null:n),this.effectCompositerQuad.render(e),', 'C1 no second copy')

    # ---- composer
    p.cut('createDepthTexture(){let i=new _r;', 'blitDepthBuffer(i){', 'createDepthTexture(){let i=new _r;i.name="EffectComposer.InputDepth",i.type=Un,this.inputBuffer.depthTexture=i,this.inputBuffer.dispose(),this.outputBuffer.depthBuffer=!1,this.outputBuffer.dispose(),this.tqB=this.outputBuffer.clone(),this.depthRenderTarget={depthTexture:i,setSize(){},dispose(){}}}', 'C1 the scene keeps its buffer')
    r('o.needsDepthBlit&&this.depthRenderTarget!==null&&this.blitDepthBuffer(n),', '', 'C1 no depth copy')
    r('s=n,n=r,r=s}o instanceof b2', 's=n,n=r,r=s===this.inputBuffer&&this.tqB||s}o instanceof b2', 'C1 third buffer')
    r('this.outputBuffer.setSize(s.width,s.height),', 'this.outputBuffer.setSize(s.width,s.height),this.tqB&&this.tqB.setSize(s.width,s.height),', 'C1 size')

    # ---- vignette and fringe of a picture that is wider than its window
    r('float d=distance(uv,center);color*=', 'vec2 tqv=uv-center;tqv.x*=tqK;float d=length(tqv);color*=', 'O2 vignette')
    r('qC=`uniform float offset;uniform float darkness;', 'qC=`uniform float offset;uniform float darkness;uniform float tqK;', 'O2 vignette uniform')
    r('uniforms:new Map([["offset",new ge(n)],["darkness",new ge(r)]])', 'uniforms:new Map([["offset",new ge(n)],["darkness",new ge(r)],["tqK",new ge(1)]])', 'O2 vignette value')
    r('float d=distance(uv,center)*2.0;d=max(', 'vec2 tqv=uv-center;tqv.x*=tqK;float d=length(tqv)*2.0;d=max(', 'O2 fringe')
    r('uniform float modulationOffset;\n#endif\nvarying float vActive;', 'uniform float modulationOffset;\n#endif\nuniform float tqK;varying float vActive;', 'O2 fringe uniform')
    r('["modulationOffset",new ge(', '["tqK",new ge(1)],["modulationOffset",new ge(', 'O2 fringe value')

    # ---- app: assets, renderer, passes
    r('var CR=i=>{', bare(LIB) + 'var CR=i=>{', 'O1 library')
    p.cut('async function On(i,e=!1,t=null){', 'async function gm(){', ON, 'L1 textures')
    p.cut('async function gm(){', 'var Co=fm.inner;', bare(GM), 'L1 assets')
    r('powerPreference:"high-performance",stencil:!1,depth:!0});return e.setPixelRatio(', 'powerPreference:"high-performance",stencil:!1,depth:!1});return e.debug.checkShaderErrors=!1,e.setPixelRatio(', 'P1 no status query; the screen buffer needs no depth')
    r('r.addPass(new Gx(e,t));let s=new th(e,t,1,1);', 'let rp=new Gx(e,t);r.addPass(rp);let s=new th(e,t,1,1);', 'O1 passes 1')
    r('return h.blendMode.opacity.value=.09,r.addPass(new Xl(t,a)),r.addPass(new Xl(t,c)),r.addPass(new Xl(t,new Qx,o,l,h)),r.addPass(new Xl(t,u)),{composer:r,ao:s,dof:a}}',
      'let ep=[new Xl(t,a),new Xl(t,c),new Xl(t,new Qx,o,l,h),new Xl(t,u)];h.blendMode.opacity.value=.09;for(let z of ep)r.addPass(z);return{composer:r,ao:s,dof:a,rp,ep,vg:l,ca:u}}', 'O1 passes 2')

    # ---- app: what stands still for the shadow map; one material per kind of thing
    r('T.receiveShadow=!0,e.add(T);let w=new as(16774894', 'T.receiveShadow=!0,T.userData.tqs=1,e.add(T);let w=new as(16774894', 'S2 floor')
    r('w.shadow.camera.far=16,e.add(w,w.target);', 'w.shadow.camera.far=16,w.shadow.tq={},e.add(w,w.target);', 'S2 light')
    r('return{cove:m,key:w,pool:P,', 'return{cove:m,key:w,fill:y,pool:P,', 'S1 lights')
    r('t=new Ct(i.meshes.plinth.geometry,e);t.receiveShadow=!0,t.castShadow=!0;', 't=new Ct(i.meshes.plinth.geometry,e);t.receiveShadow=!0,t.castShadow=!0,t.userData.tqs=1;', 'S2 plinth')
    r('function cA(i){let e=new ns({', 'function cA(i){let e=i.mP=i.mP||new ns({', 'O1 material plinth')
    r('function uA(i){let e=new on({', 'function uA(i){let e=i.mL=i.mL||new on({', 'O1 material lemon')
    r('new Ct(i.meshes.stem.geometry,new ns({color:"#5b5a24",roughness:.8}))', 'new Ct(i.meshes.stem.geometry,i.mT=i.mT||new ns({color:"#5b5a24",roughness:.8}))', 'O1 material stem')
    r('function sh(i){let e=i.meshes.slice,t=new on({', 'function sh(i){let e=i.meshes.slice,t=i.mS=i.mS||new on({', 'O1 material slice')
    r('n=new on({map:i.t.peelCol,normalMap:i.t.peelNrm,roughness:.45,clearcoat:.3})', 'n=i.mR=i.mR||new on({map:i.t.peelCol,normalMap:i.t.peelNrm,roughness:.45,clearcoat:.3})', 'O1 material rind')
    r('function pm(i){let e=new on({', 'function pm(i){let e=i.mG=i.mG||new on({', 'O1 material sugar')
    r('n=new Ct(i.meshes.glass.geometry,t);n.renderOrder=2', 'n=new Ct(i.meshes.glass.geometry,t);i.gl.push(t);n.renderOrder=2', 'L1 glass gets its condensation later')
    p.cut('function Am(i,e,t,n){', 'async function hA(i,e){', 'function Am(S,n){let r=n.getBoundingClientRect(),s=Math.max(1,S.crop?S.crop():r.width),a=Math.max(1,r.height);return S.w=s,S.h=a,S.c=s/Math.max(1,r.width),S.a.aspect=s/a,S.a.updateProjectionMatrix(),S.crop&&tqG.c&&S.in&&tqCss(S),[s,a]}', 'O1 O2 size')

    # ---- hero
    r('async function hA(i,e){let t=await gm(),n=vm(i),r=new es,s=new Ps(n);r.environment=s.fromEquirectangular(t.env).texture,', 'async function hA(i,e){let t=await gm(),r=new es;r.environment=t.env,', 'O1 hero')
    r('o=aA(t,r),{composer:l,dof:c}=xm(n,r,a),u=new Dn;r.add(u);let h=oA(t);h.state.cold=0;', 'o=aA(t,r),{dof:c}=tqFx(r,a),u=new Dn;r.add(u);let h=oA(t);h.state.cold=0;', 'O1 hero passes')
    r('r.add(cA(t)),r.add(lA());let v=[{k:"lemon"', 'r.add(cA(t));let bl=lA();r.add(bl);let tqZ=tqScene(i,r,a,1.3,tqAo(o,bl)),v=[{k:"lemon"', 'O1 hero scene')
    r('k=()=>{[S,U]=Am(n,l,a,i.parentElement),O=S<820};k(),new ResizeObserver(k).observe(i.parentElement);', 'k=()=>{[S,U]=Am(tqZ,i.parentElement),O=S<820};k(),new ResizeObserver(k).observe(i.parentElement);', 'O1 hero size')
    r('function he(){if(requestAnimationFrame(he),!V||mm(j))return;let se=performance.now()', 'function he(t0){if(t0!==!0){if(tqZ.q=0,!V||!tqZ.in||!tqG.ok)return;if(tqZ.go(),mm(j))return}let se=performance.now()', 'D1 hero loop')
    r('i.style.cursor=w?"grabbing":oe?"pointer":"grab",l.render()}return he(),{setProgress(se){Y.progress=se},setVisible(se){V=se}}}async function fA(i){let e=await gm(),t=vm(i);t.shadowMap.enabled=!1;let n=new es,r=new Ps(t);n.environment=r.fromEquirectangular(e.env).texture,',
      'i.style.cursor=w?"grabbing":oe?"pointer":"grab",t0===!0||tqZ.draw()}return tqZ.go=()=>{tqZ.q||(tqZ.q=1,requestAnimationFrame(he))},tqZ.place=()=>{tqZ.p0||(tqZ.p0=1,he(!0))},tqZ.data=Promise.all([t.up,t.sky,t.nz]),tqZ.data.catch(()=>{}),tqZ.place(),tqZ.ready=tqDry(tqZ,tqTick),tqLate.then(()=>t.late()).catch(se=>console.error(se)),{S:tqZ,setProgress(se){Y.progress=se},setVisible(se){V=se,tqSee(tqZ,se)},near(){tqNear(tqZ)}}}'
      'async function fA(i){let e=await gm();await e.ring();let n=new es;n.environment=e.env,', 'O1 hero hand-over, ring start')

    r('h.glass.userData.tag="glass",', 'tqMany(r,v.map(z=>z.mesh)),h.glass.userData.tag="glass",', 'M1 hero, equal things in one call')
    r('let m=new Qu,T=new Me(-9,-9),w=null,', 'let m=new Qu,T=(m.layers.enable(1),new Me(-9,-9)),w=null,', 'M1 the pointer still finds the originals')

    # ---- ring
    r('{composer:a,dof:o}=xm(t,n,s,{bokeh:2}),', '{dof:o}=tqFx(n,s),tqZ=tqScene(i,n,s,2,null),', 'O1 ring passes')
    r('g=()=>{[v,x]=Am(t,a,s,i.parentElement)};', 'g=()=>{[v,x]=Am(tqZ,i.parentElement)};', 'O1 ring size')
    r('function E(){if(requestAnimationFrame(E),!y||mm(P))return;let S=(performance.now()-I)/1e3', 'function E(t0){if(t0!==!0){if(tqZ.q=0,!y||!tqZ.in||!tqG.ok)return;if(tqZ.go(),mm(P))return}let S=(performance.now()-I)/1e3', 'D1 ring loop')
    r('i.style.cursor=m?"grabbing":"grab",a.render()}return E(),{setProgress(S){R.p=S},setVisible(S){y=S}}}async function dA(i,e={}){let t=await gm(),n=vm(i),r=new es,s=new Ps(n);r.environment=s.fromEquirectangular(t.env).texture,',
      'i.style.cursor=m?"grabbing":"grab",t0===!0||tqZ.draw()}return tqZ.go=()=>{tqZ.q||(tqZ.q=1,requestAnimationFrame(E))},tqZ.place=()=>{E(!0)},tqZ.data=Promise.all([e.up,e.sky,e.nz]),tqZ.data.catch(()=>{}),tqZ.place(),tqZ.ready=tqDry(tqZ,()=>tqZ.hurry?tqTick():tqIdle()),{S:tqZ,setProgress(S){R.p=S},setVisible(S){y=S,tqSee(tqZ,S)},near(){tqZ.p0||(tqZ.p0=1,I=performance.now()),tqNear(tqZ)}}}'
      'async function dA(i,e={}){let t=await gm(),r=new es;r.environment=t.env,', 'O1 ring hand-over, final start')

    # ---- final scene
    r('o=aA(t,r),{composer:l,dof:c}=xm(n,r,a),u=oA(t);', 'o=aA(t,r),{dof:c}=tqFx(r,a),u=oA(t);', 'O1 final passes')
    r('r.add(cA(t)),r.add(lA());let f=[],d=(S,U,O,k,V,K,q)=>{let j=new Dn;return j.add(S),', 'r.add(cA(t));let bl=lA();r.add(bl);let tqZ=tqScene(i,r,a,1.3,tqAo(o,bl)),f=[],d=(S,U,O,k,V,K,q)=>{let j=new Dn;return S.traverse(z=>{z.userData.tqs=1}),j.add(S),', 'O1 final scene; its fruit lies still')
    r('d(sh(t),.28,.45,.42,.55,.2,2);let v=1,', 'd(sh(t),.28,.45,.42,.55,.2,2);tqMany(r,f);let v=1,', 'M1 final scene, equal things in one call')
    r('g=()=>{[v,x]=Am(n,l,a,i.parentElement)};', 'g=()=>{[v,x]=Am(tqZ,i.parentElement)};tqZ.crop=()=>i.parentElement.parentElement.getBoundingClientRect().width-24;', 'O2 final width')
    r('function E(){if(requestAnimationFrame(E),!y||mm(P))return;let S=performance.now(),U=Math.min(3,(S-I)/16.7);I=S,', 'function E(t0){if(t0!==!0){if(tqZ.q=0,!y||!tqZ.in||!tqG.ok)return;if(tqZ.go(),mm(P))return}let S=performance.now(),U=t0===!0?0:Math.min(3,(S-I)/16.7);t0===!0||(I=S),', 'D1 final loop')
    r('i.style.cursor=m?"grabbing":"grab",l.render()}return E(),{setProgress(S){R.p=S},setVisible(S){y=S}}}Ye.registerPlugin(rt);',
      'i.style.cursor=m?"grabbing":"grab",t0===!0||tqZ.draw()}return tqZ.go=()=>{tqZ.q||(tqZ.q=1,requestAnimationFrame(E))},tqZ.place=()=>{E(!0)},tqZ.data=Promise.all([t.up,t.sky,t.nz,t.late()]),tqZ.data.catch(()=>{}),tqZ.place(),tqZ.ready=tqDry(tqZ,()=>tqZ.hurry?tqTick():tqIdle()),{S:tqZ,setProgress(S){R.p=S},setVisible(S){y=S,tqSee(tqZ,S)},near(){tqZ.p0||(tqZ.p0=1,I=performance.now()),tqNear(tqZ)}}}Ye.registerPlugin(rt);', 'O1 final hand-over')

    # ---- page: sections and their scenes
    r('var zR=new IntersectionObserver(i=>$l&&$l.setVisible(i[0].isIntersecting));zR.observe(ut("#hero"));hA(ut("#heroCanvas"),BR).then(i=>{$l=i,AA(Sm)}).catch(i=>console.error(i));',
      'tqSec(ut("#hero"),()=>hA(ut("#heroCanvas"),BR).then(i=>($l=i,AA(Sm),i)),"0px")();', 'D1 hero')
    r('new IntersectionObserver(c=>i&&i.setVisible(c[0].isIntersecting),{rootMargin:"200px"}).observe(ut("#why")),((c,u)=>{let h=new IntersectionObserver(f=>{f[0].isIntersecting&&(h.disconnect(),u())},{rootMargin:"1200px 0px"});h.observe(c)})(ut("#why"),()=>fA(ut("#ringCanvas")).then(c=>{i=c,a(e);let u=ut("#why").getBoundingClientRect();c.setVisible(u.top<innerHeight+200&&u.bottom>-200)}))',
      'tqSoon.push(tqSec(ut("#why"),()=>fA(ut("#ringCanvas")).then(c=>(i=c,a(e),c)),"200px"))', 'D1 ring')
    r('new IntersectionObserver(r=>i&&i.setVisible(r[0].isIntersecting),{rootMargin:"200px"}).observe(ut("#ctaBox")),((r,s)=>{let a=new IntersectionObserver(o=>{o[0].isIntersecting&&(a.disconnect(),s())},{rootMargin:"1200px 0px"});a.observe(r)})(ut("#ctaBox"),()=>dA(ut("#finalCanvas")).then(r=>{i=r;let s=ut("#ctaBox").getBoundingClientRect();r.setVisible(s.top<innerHeight+200&&s.bottom>-200)})),',
      'tqSoon.push(tqSec(ut("#ctaBox"),()=>dA(ut("#finalCanvas")).then(r=>(i=r,r)),"200px")),', 'D1 final')
    r('addEventListener("load",()=>rt.refresh());', 'tqLate.then(async()=>{for(let g of tqSoon){await tqIdle();let c=await g();c&&await c.S.ready}});for(let q of["#hero","#different"]){let l=ut(q);new IntersectionObserver(c=>l.classList.toggle("tq-off",!c[c.length-1].isIntersecting)).observe(l)}addEventListener("load",()=>rt.refresh());', 'P1 lower scenes in idle moments, D2 loops')
    assert len(re.findall(r'font-weight:\s*(?:800|900)', p.s)) == 1, 'L4: the heaviest weight is asked for somewhere'
    p.cut('@font-face{font-family:Poppins;font-style:normal;font-weight:800;', '@font-face{', '', 'L4 a font weight nothing uses')
    r('@media (prefers-reduced-motion:reduce){\n  *{animation:none', '/* decorative loops stop while their section is off screen */\n.tq-off *,.tq-off :before,.tq-off :after{animation-play-state:paused!important}\n@media (prefers-reduced-motion:reduce){\n  *{animation:none', 'D2 css')
    # on phones the three card pictures give their box its height: the size is written down, so that the page is as tall before they arrive as after
    for a, size in [('x/7d9e4f3d7c96.webp" alt="Counter', ' width="1024" height="683"'), ('x/3d479d93348f.webp" alt="Jukes', ' width="1000" height="667"'), ('x/157026ec14e7.webp" alt="Unrooted', ' width="1080" height="1080"'),
                    ('x/6f4f54392f3b.webp" alt="Agua', ''), ('x/ab3e0db83c0d.webp" alt="Leon', '')]:
        r('<img src="' + a, f'<img loading="lazy"{size} src="' + a, 'D2 pictures far below the fold')

    open(p.path, 'w', encoding='utf-8').write(p.s)
    print('index.html', os.path.getsize(p.path) // 1024, 'KB', glb, ring)


if __name__ == '__main__':
    main()
