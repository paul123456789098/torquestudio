import * as THREE from 'three';
import {MeshoptDecoder} from 'meshoptimizer/decoder';
import {M,cam,proj,measure,D,EYE} from './view.js';
import {VERT,SOLID,SKY,WATER,FINAL,DEPTH_FRAG,AO,AOB,BLO,PLATE} from './glsl.js';
const V3=THREE.Vector3,V4=THREE.Vector4,V2=THREE.Vector2;
export const col=(h,k=1)=>{const c=new THREE.Color(h);return new V3(c.r*k,c.g*k,c.b*k)}; // linear
const u=v=>({value:v});
export const G={uSun:u(new V3(-.7,.45,.55).normalize()),uSunC:u(new V3(3,2.8,2.4)),uUp:u(new V3(.5,.65,.9)),uHor:u(new V3(.9,.9,.9)),uGnd:u(new V3(.5,.55,.55)),uFog:u(new V3(.9,.9,.9)),uFogP:u(new V4(40,.01,1,.0)),uEye:u(new V3(0,EYE,D)),uShM:u(new THREE.Matrix4()),uShT:u(null),uShI:u(new V4(1/21,75,.022,0)),uNoise:u(new V2()),uPass:u(0),uRes:u(new V4(1,1,1,1)),uAoT:u(null)};
export const P={exp:u(new V4(1,0,.35,1.06))};
export let R,cv; export const root=new THREE.Group(); const solids=new THREE.Scene(); solids.add(root); solids.matrixWorldAutoUpdate=true;
const T={},GEO={},IMG={};
export const tex=n=>T[n];
const raw=id=>{const e=document.getElementById('a-'+id);if(!e)throw Error('no asset '+id);const x=e.textContent.trim();let b;if(Uint8Array.fromBase64)b=Uint8Array.fromBase64(x);else{const s=atob(x);b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i)}const t=e.dataset.t;e.remove();return[b,t]};
export async function image(id,flip=true){const [b,t]=raw(id);return createImageBitmap(new Blob([b],{type:t}),{imageOrientation:flip?'flipY':'none',premultiplyAlpha:'none',colorSpaceConversion:'none'})}
export function mkTex(img,{wrap=true,aniso=8,mip=true,one=false}={}){const t=new THREE.Texture(img);if(one)t.format=THREE.RedFormat;t.flipY=false;t.colorSpace=THREE.NoColorSpace;t.wrapS=t.wrapT=wrap?THREE.RepeatWrapping:THREE.ClampToEdgeWrapping;t.anisotropy=aniso;t.generateMipmaps=mip;t.minFilter=mip?THREE.LinearMipmapLinearFilter:THREE.LinearFilter;t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t}
export async function loadTex(n,id=n,o){T[n]=mkTex(await image(id),o);return T[n]}
export async function loadGeo(){
  const [z]=raw('geo'); await MeshoptDecoder.ready;
  const buf=new Uint8Array(await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  const hl=new DataView(buf.buffer).getUint32(0,true), man=JSON.parse(new TextDecoder().decode(buf.subarray(4,4+hl))), base=4+hl+((4-hl%4)%4);
  for(const k in man){const m=man[k],at=a=>buf.subarray(base+a[0],base+a[0]+a[1]);
    const p=new Uint8Array(m.v*8),n=new Uint8Array(m.v*4),i=new Uint8Array(m.f*4); MeshoptDecoder.decodeVertexBuffer(p,m.v,8,at(m.p)); MeshoptDecoder.decodeVertexBuffer(n,m.v,4,at(m.n)); MeshoptDecoder.decodeIndexBuffer(i,m.f,4,at(m.i));
    const g=new THREE.BufferGeometry(); g.setAttribute('aPos',new THREE.BufferAttribute(new Uint16Array(p.buffer),4,true)); g.setAttribute('aNor',new THREE.BufferAttribute(n,4,true));
    const I=new Uint32Array(i.buffer); g.setIndex(new THREE.BufferAttribute(m.v<65536?new Uint16Array(I):I,1));
    const lo=new V3(...m.lo),sz=new V3(...m.sz),c=lo.clone().addScaledVector(sz,.5).multiplyScalar(.01); g.boundingSphere=new THREE.Sphere(c,sz.length()*.005); g.boundingBox=new THREE.Box3(lo.clone().multiplyScalar(.01),lo.clone().add(sz).multiplyScalar(.01)); g.userData={lo,sz}; GEO[k]=g; }
}
export const geo=k=>GEO[k];
const KIND={lime:0,disc:1,wood:2,gilt:3,marble:4};
let seedN=0; const depthMats=new Map();
export function surf(kind,gname,o={}){
  const g=GEO[gname], def={KIND:KIND[kind]}; if(o.verm)def.VERM=1; if(o.engrave)def.ENGRAVE=1; if(o.photo)def.PHOTO=1; if(o.inst)def.INST=1; if(o.einst)def.EINST=1; if(o.order)def.ORDER=1;
  const s=o.seed||[(seedN*.37)%1,(seedN*.71)%1,(seedN*.53)%1]; seedN++;
  const A={lime:['limeC','limeN','rockC','rockN','verm'],disc:['azulC','azulN','rockC','rockN','verm'],wood:['woodC','woodN','rockC','rockN','verm'],gilt:['giltC','giltN','rockC','rockN','limeC'],marble:['limeC','limeN','rockC','rockN','verm']}[kind];
  const un={...G,uCau:u(T.caus),uCw:W.wav,uMin:u(g.userData.lo),uSize:u(g.userData.sz),uSizeO:u(g.userData.sz),tA:u(T[A[0]]),tAn:u(T[A[1]]),tB:u(T[A[2]]),tBn:u(T[A[3]]),tV:u(T[A[4]]),uSeed:u(new V4(s[0],s[1],s[2],o.free?1:0)),uInk:u(1),uTint:u(o.tint?col(o.tint):new V3(1,1,1)),uTile:u(o.tile||400),uWet:u(new V4(.10,.55,o.dry?0:1,0)),uV0:u(new V4(...(o.verm||[0,0,1,1]))),uGlow:u(0)};
  un.uTint.value=new V4(un.uTint.value.x,un.uTint.value.y,un.uTint.value.z,1);
  if(o.engrave)Object.assign(un,{tE:u(o.engrave.t||null),uER:u(new V4(...o.engrave.r)),uEI:u(new V4(o.engrave.px[0],o.engrave.px[1],o.engrave.k||1.4,o.engrave.ink??.8)),uEC:u(o.engrave.c||col('#2b2926')),uEA:u(new V4(...(o.engrave.a||[0,0,1,1])))});
  if(o.photo)Object.assign(un,{tP:u(o.photo.t),uPR:u(new V4(...o.photo.r)),uPK:u(new V4(...(o.photo.k||[1,1,0,0])))});
  return new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:VERT,fragmentShader:SOLID,uniforms:un,defines:def});
}
const depthOf=(g,inst)=>new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:VERT,fragmentShader:DEPTH_FRAG,uniforms:{uMin:u(g.userData.lo),uSize:u(g.userData.sz),uPass:u(2)},defines:inst?{INST:1}:{},side:THREE.FrontSide,polygonOffset:true,polygonOffsetFactor:1.5,polygonOffsetUnits:2});
export function solid(kind,gname,o={}){
  const g=GEO[gname]; const m=o.count?new THREE.InstancedMesh(g.clone(),surf(kind,gname,{...o,inst:1}),o.count):new THREE.Mesh(g,surf(kind,gname,o));
  if(o.count){m.geometry.userData=g.userData;const a=new Float32Array(o.count*4);for(let i=0;i<o.count;i++){a[i*4]=(i*.618)%1;a[i*4+1]=(i*.414)%1;a[i*4+2]=(i*.732)%1;a[i*4+3]=o.sx?o.sx[i]:0}m.geometry.setAttribute('aIns',new THREE.InstancedBufferAttribute(a,4)); if(o.einst)m.geometry.setAttribute('aEa',new THREE.InstancedBufferAttribute(o.einst,4));m.frustumCulled=false;m.instanceMatrix.setUsage(THREE.DynamicDrawUsage)}
  m.userData.main=m.material; m.userData.depth=depthOf(g,!!o.count); m.userData.cast=o.cast!==false; root.add(m); return m;
}
// fullscreen work
const fsG=new THREE.BufferGeometry(); fsG.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3)); const fsCam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
const FSV=/*glsl*/`precision highp float; in vec3 position; out vec2 vUv; void main(){vUv=position.xy*.5+.5;gl_Position=vec4(position.xy,.9999,1.);}`;
export const fs=(frag,uniforms,o={})=>{const m=new THREE.Mesh(fsG,new THREE.RawShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:FSV,fragmentShader:frag,uniforms,depthTest:false,depthWrite:false,...o}));m.frustumCulled=false;const s=new THREE.Scene();s.add(m);s.u=uniforms;s.mat=m.material;return s};
let sky,water,waterS,fin,acc,ao,aob,blo,sh,shCam,rt={},n=0; export const stats={rs:1}; const RS=u(1); export const W={wav:u(new V4(0,0,1,.5)),deep:u(new V3(.2,.3,.33)),shal:u(new V3(.5,.6,.6)),simR:u(new V4(-14,-16,28,28)),tS:u(null),hz:u(new V2(.36,0)),rb:u(Array.from({length:8},()=>new V4())),rw:u(Array.from({length:8},()=>new V4(0,0,7,.6)))}; export const SK={uSky:u(new V4(0,.8,.25,760)),uCl:u(new V3(1,1,1)),uClS:u(new V3(.8,.8,.85)),uZen:u(new V3(.3,.5,.8)),uSkA:u(new V4(0,720,1,0)),uSkB:u(new V4(0,720,1,0)),uSkM:u(0)};
export const layers=[]; // plates drawn between the sky and the sea: {scene,refl}
export function initEngine(canvas){
  cv=canvas; R=new THREE.WebGLRenderer({canvas,antialias:false,depth:false,stencil:false,alpha:false,powerPreference:'high-performance'}); R.autoClear=false; R.outputColorSpace=THREE.LinearSRGBColorSpace; R.toneMapping=THREE.NoToneMapping; R.info.autoReset=false;
  shCam=new THREE.OrthographicCamera(-10.5,10.5,10.5,-10.5,5,80); const S=2048; sh=new THREE.WebGLRenderTarget(S,S,{minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,depthTexture:new THREE.DepthTexture(S,S,THREE.UnsignedIntType)}); G.uShT.value=sh.depthTexture;
  const z=new THREE.DataTexture(new Float32Array(4),1,1,THREE.RGBAFormat,THREE.FloatType); z.needsUpdate=true; W.tS.value=z;
}
export function buildStage(){
  sky=fs(SKY,{...G,...SK,tC:u(T.cloudA),tCl:u(T.cloudL),uFlip:u(0),uGeo:u(new V4())});
  waterS=new THREE.Scene(); const g=new THREE.PlaneGeometry(1,1); g.rotateX(-Math.PI/2);
  water=new THREE.Mesh(g,new THREE.RawShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:`precision highp float; in vec3 position; uniform mat4 modelMatrix,viewMatrix,projectionMatrix; out vec3 vW; void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,fragmentShader:WATER,depthWrite:false,uniforms:{...G,tR:u(null),tN:u(T.sea),tS:W.tS,uWav:W.wav,uSimR:W.simR,uDeep:W.deep,uShal:W.shal,uHz:W.hz,uRb:W.rb,uRw:W.rw,uRs:RS}}));
  water.scale.set(9000,1,3020); water.position.set(0,0,-1492); water.frustumCulled=false; waterS.add(water);
  fin=fs(FINAL,{tM:u(null),tBl:u(null),uG:P.exp,uRs:u(new V3(1,0,0))}); acc=fs(`precision highp float;in vec2 vUv;out vec4 o;uniform sampler2D tM;uniform float uA,uRs;void main(){o=vec4(texture(tM,vUv*uRs).rgb,uA);}`,{tM:u(null),uA:u(1),uRs:RS},{transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.SrcAlphaFactor,blendDst:THREE.OneMinusSrcAlphaFactor,blendSrcAlpha:THREE.OneFactor,blendDstAlpha:THREE.ZeroFactor});
  ao=fs(AO,{uRs:RS,tD:u(null),tNr:u(null),uPi:u(new THREE.Matrix4()),uP:u(new THREE.Matrix4()),uR:u(new V4()),uNoise:G.uNoise}); aob=fs(AOB,{uRs:RS,tA:u(null),uR:u(new V4())}); blo=fs(BLO,{uRs:u(1),tM:u(null),uB:u(new V4())});
}
export function sizeEngine(dpr){
  M.dpr=dpr; measure(); R.setPixelRatio(1); const w=Math.round(M.W*dpr),h=Math.round(M.H*dpr); R.setSize(w,h,false); cv.style.width=M.W+'px';cv.style.height=M.H+'px'; measure(); M.dpr=dpr; proj(0,0);
  for(const k in rt)rt[k].dispose(); const o={type:THREE.HalfFloatType,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,generateMipmaps:false};
  rt.main=new THREE.WebGLRenderTarget(w,h,{...o,depthBuffer:true}); rt.acc=new THREE.WebGLRenderTarget(w,h,{...o,depthBuffer:false}); rt.refl=new THREE.WebGLRenderTarget(w>>1,h>>1,{...o,depthBuffer:true});
  const hw=w>>1,hh=h>>1,near={minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter}; rt.pre=new THREE.WebGLRenderTarget(hw,hh,{...near,depthTexture:new THREE.DepthTexture(hw,hh,THREE.UnsignedIntType)}); rt.aoA=new THREE.WebGLRenderTarget(hw,hh,{...o,...near,depthBuffer:false}); rt.aoB=new THREE.WebGLRenderTarget(hw,hh,{...o,type:THREE.UnsignedByteType,depthBuffer:false}); G.uAoT.value=rt.aoB.texture; ao.u.tD.value=rt.pre.depthTexture; ao.u.tNr.value=rt.pre.texture; aob.u.tA.value=rt.aoA.texture; ao.u.uR.value.set(hw,hh,1/hw,1/hh); aob.u.uR.value.copy(ao.u.uR.value);
  rt.blA=new THREE.WebGLRenderTarget(w>>2,h>>2,{...o,depthBuffer:false}); rt.blB=new THREE.WebGLRenderTarget(w>>2,h>>2,{...o,depthBuffer:false}); fin.u.tBl.value=rt.blA.texture; water.material.uniforms.tR.value=rt.refl.texture; n=0;
}
const setPass=(k,d)=>{for(const o of root.children){o.visible&&(o.material=d?o.userData.depth:o.userData.main)}};
const vis=[]; let first=true;
export function sunFrom(v){G.uSun.value.copy(v).normalize()}
const halt=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
export function draw(moving,maxN=32){
  G.uShI.value.w=moving?1:0;
  const rs=moving?stats.rs:1; if(rs!==RS.value){RS.value=rs;n=0;for(const k of ['main','acc','refl','pre','aoA','aoB']){const t=rt[k];t.viewport.set(0,0,Math.round(t.width*rs),Math.round(t.height*rs))}}
  R.info.reset(); if(moving)n=0; else if(n>=maxN)return false;
  const s=G.uSun.value,c=new V3(0,3.1,-.5); G.uNoise.value.set(moving?(performance.now()*.37)%97:n*1.0,moving?(performance.now()*.11)%61:n*.7);
  if(moving||first||n===0){ // shadow map of everything that stands near
    shCam.position.copy(c).addScaledVector(s,42); shCam.up.set(0,1,0); shCam.lookAt(c); shCam.updateMatrixWorld(true); G.uShM.value.multiplyMatrices(shCam.projectionMatrix,shCam.matrixWorldInverse);
    vis.length=0; for(const o of root.children){vis.push(o.visible); if(!o.userData.cast)o.visible=false} setPass(2,true); R.setRenderTarget(sh); R.clear(true,true,false); R.render(solids,shCam); setPass(0,false); root.children.forEach((o,i)=>o.visible=vis[i]); first=false; }
  const jx=n?halt(n,2)-.5:0,jy=n?halt(n,3)-.5:0; proj(jx,jy);
  // contact occlusion
  setPass(2,true); R.setRenderTarget(rt.pre); R.clear(true,true,false); R.render(solids,cam); setPass(0,false); ao.u.uP.value.copy(cam.projectionMatrix); ao.u.uPi.value.copy(cam.projectionMatrixInverse); R.setRenderTarget(rt.aoA); R.render(ao,fsCam); R.setRenderTarget(rt.aoB); R.render(aob,fsCam);
  // mirrored world
  G.uPass.value=1; G.uRes.value.set(rt.refl.width,rt.refl.height,1/rt.refl.width,1/rt.refl.height); root.scale.y=-1; root.updateMatrixWorld(true); R.setRenderTarget(rt.refl); R.clear(true,true,false); skyPass(1); for(const l of layers)l.draw&&l.draw(R,1); R.render(solids,cam); root.scale.y=1; root.updateMatrixWorld(true);
  G.uPass.value=0; G.uRes.value.set(rt.main.width,rt.main.height,1/rt.main.width,1/rt.main.height); W.hz.value.x=1-M.hz/M.Hd;
  R.setRenderTarget(rt.main); R.clear(true,true,false); skyPass(0); R.render(solids,cam); R.render(waterS,cam); for(const l of layers)l.draw(R,0);
  const shot=moving?rt.main:rt.acc; if(moving)n=0; else{ acc.u.tM.value=rt.main.texture; acc.u.uA.value=1/(n+1); R.setRenderTarget(rt.acc); R.render(acc,fsCam); n++; }
  const bw=rt.blA.width,bh=rt.blA.height; blo.u.tM.value=shot.texture; blo.u.uRs.value=rs; blo.u.uB.value.set(1/(bw*4),1/(bh*4),1,0); R.setRenderTarget(rt.blA); R.render(blo,fsCam); blo.u.tM.value=rt.blA.texture; blo.u.uRs.value=1; blo.u.uB.value.set(1/bw,0,0,0); R.setRenderTarget(rt.blB); R.render(blo,fsCam); blo.u.tM.value=rt.blB.texture; blo.u.uB.value.set(0,1/bh,0,0); R.setRenderTarget(rt.blA); R.render(blo,fsCam);
  fin.u.uRs.value.set(rs,.5/rt.acc.width,.5/rt.acc.height); fin.u.tM.value=shot.texture; R.setRenderTarget(null); R.render(fin,fsCam); return n<maxN;
}
function skyPass(f){sky.u.uFlip.value=f; sky.u.uGeo.value.set(1-M.hz/M.Hd,M.Hd,M.Wd,0); R.render(sky,fsCam)}

// a coast rendered in Blender: linear light, premultiplied, drawn at the horizon
export function plate(texture,{w,up,down,gain=2,line=[60,0]}){ // line: where its water edge lies below the horizon, px at the middle and slope
  const s=fs(PLATE,{tP:u(texture),uQ:u(new V4()),uK:u(new V4(0,gain,0,1)),uFg:G.uFog,uTn:u(new V3(1,1,1)),uFl:u(0),uSh:u(new V4())},{depthTest:true,transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.SrcAlphaFactor,blendDst:THREE.OneMinusSrcAlphaFactor});
  const L={scene:s,tex:texture,fog:0,on:true,tint:s.u.uTn.value,draw(R,f){ if(!L.on||L.fog>.995)return; const W0=M.Wd,H0=M.Hd,k=Math.max(1,W0/w); s.u.uQ.value.set((.5-w*k/2/W0),1-(M.hz+down*k)/H0,w*k/W0,(up+down)*k/H0); s.u.uK.value.x=1-M.hz/H0; s.u.uK.value.z=L.fog; s.u.uFl.value=f; s.u.uSh.value.set(2*line[0]/H0,2*line[1]*W0/H0,0,0); R.render(s,fsCam)}};
  layers.push(L); return L;
}
// everything the page will need goes to the card before it is reached, one body at a time
export async function compileAll(){ const all=root.children, q=[R.compileAsync(solids,cam),R.compileAsync(waterS,cam)]; all.forEach(o=>o.material=o.userData.depth); q.push(R.compileAsync(solids,cam)); all.forEach(o=>o.material=o.userData.main); for(const s of [sky,fin,acc,ao,aob,blo,...layers.map(l=>l.scene)])q.push(R.compileAsync(s,fsCam)); await Promise.all(q) }
export function* warm(){
  const t=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,generateMipmaps:false}), td=new THREE.WebGLRenderTarget(4,4,{minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,depthTexture:new THREE.DepthTexture(4,4,THREE.UnsignedIntType)}); const all=[...root.children]; // same kinds of targets as in the real passes, so the card prepares the real pipelines
  for(const o of all){ const mats=[o.userData.main,o.userData.depth]; for(const m of mats)for(const k in m.uniforms){const v=m.uniforms[k].value;if(v&&v.isTexture&&!v.__up){v.__up=1;R.initTexture(v);yield}}
    for(const m of mats){ const vis=all.map(q=>q.visible); all.forEach(q=>q.visible=q===o); const fc=o.frustumCulled; o.frustumCulled=false; o.material=m; const old=R.getRenderTarget(); R.setRenderTarget(m===o.userData.depth?td:t); R.render(solids,cam); R.setRenderTarget(old); o.material=o.userData.main; o.frustumCulled=fc; all.forEach((q,i)=>q.visible=vis[i]); yield } }
  for(const l of layers)if(l.tex&&!l.tex.__up){l.tex.__up=1;R.initTexture(l.tex);yield} t.dispose(); td.dispose(); n=0;
}

export function boxGeo(name,w,h,d){ // cm, centred
  const P=[],N=[],I=[]; const F=[[[0,0,1],[1,0,0],[0,1,0]],[[0,0,-1],[-1,0,0],[0,1,0]],[[1,0,0],[0,0,-1],[0,1,0]],[[-1,0,0],[0,0,1],[0,1,0]],[[0,1,0],[1,0,0],[0,0,-1]],[[0,-1,0],[1,0,0],[0,0,1]]]; const H=[w/2,h/2,d/2];
  F.forEach(([n,a,b],f)=>{for(const [s,t] of [[-1,-1],[1,-1],[1,1],[-1,1]]){for(let c=0;c<3;c++)P.push(Math.round(((n[c]+a[c]*s+b[c]*t)*.5+.5)*65535));P.push(0);let x=n[0],y=n[1];const L=Math.abs(n[0])+Math.abs(n[1])+Math.abs(n[2]);x/=L;y/=L;if(n[2]<0){const p=(1-Math.abs(y))*(x>=0?1:-1),q=(1-Math.abs(x))*(y>=0?1:-1);x=p;y=q}N.push(Math.round((x*.5+.5)*255),Math.round((y*.5+.5)*255),255,0)}const o=f*4;I.push(o,o+1,o+2,o,o+2,o+3)});
  const g=new THREE.BufferGeometry(); g.setAttribute('aPos',new THREE.BufferAttribute(new Uint16Array(P),4,true)); g.setAttribute('aNor',new THREE.BufferAttribute(new Uint8Array(N),4,true)); g.setIndex(I); g.boundingSphere=new THREE.Sphere(new V3(),Math.hypot(w,h,d)*.005); g.userData={lo:new V3(-H[0],-H[1],-H[2]),sz:new V3(w,h,d)}; GEO[name]=g; return g;
}
