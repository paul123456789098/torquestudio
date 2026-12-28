import * as THREE from 'three';
import {COMMON,TONE} from './glsl.js';
export const Q=Object.fromEntries(new URLSearchParams(location.search));
export const V2=(x=0,y=0)=>new THREE.Vector2(x,y),V3=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),V4=(x=0,y=0,z=0,w=0)=>new THREE.Vector4(x,y,z,w);
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},damp=(a,b,k,dt)=>b+(a-b)*Math.exp(-k*dt);
export const G={D:190,S:8.6,W:0,H:0,vw:176,vh:96,dpr:2,camY:0,ex:0,ey:0,t:0,dt:.008,mob:false,dirty:3,hot:0};
export const v=x=>({value:x});
// ---- shared light of the whole wall
export const U={uCam:v(V3(0,0,190)),tEnvA:v(null),tEnvB:v(null),uEnvA:v(V3(1,1,1)),uEnvB:v(V3()),uSH:v([...Array(9)].map(()=>V3())),uSunDir:v(V3(-.82,.25,.51).normalize()),uSunCol:v(V3(10,7.4,4.6)),tGobo:v(null),tLeaves:v(null),uLeaf:v(.45),uFloorY:v(-150),uGob:v(V2()),uTime:v(0),uWallRad:v(V3(.12,.11,.09)),
  tShadow:v(null),tShD:v(null),uShM:v(new THREE.Matrix4()),uShP:v(V3(1/2048,.0012,1.6)),uShK:v(1),tGlaze:v(null),tTeak:v(null),tSmudge:v(null),tBrush:v(null),uSunWall:v(1),uExpo:v(1.1),uLook:v(V3(1,1.15,1.25)),
  uNL:v(0),uPL:v([...Array(20)].map(()=>V4())),uPC:v([...Array(20)].map(()=>V3()))};
const px1=(r,g,b,a)=>{const t=new THREE.DataTexture(new Uint8Array([r,g,b,a]),1,1);t.needsUpdate=true;return t};
export const T1={white:px1(255,255,255,255),black:px1(0,0,0,255),clear:px1(0,0,0,0)};
U._white=v(T1.white);U._black=v(T1.black);U._clear=v(T1.clear);
export const lights=[]; // {p:V3,c:V3,s:size cm} rebuilt every frame by the scenes
export const scene=new THREE.Scene(); scene.matrixWorldAutoUpdate=true; export const aoScene=new THREE.Scene();
export const roots=[]; // {o,box,on}: objects with their own box, culled against the window
export const casters=1; // layer of the shadow twins
let R,gl,rtObj=null,rtAO,rtSh,rtB=[],rtAcc,quad,qs,qc,fin,mB={},accN=0; export let renderer=null;
export const eye=new THREE.PerspectiveCamera(); eye.matrixAutoUpdate=false; const sunCam=new THREE.OrthographicCamera(); sunCam.layers.set(1); const aoCam=new THREE.OrthographicCamera(-1,1,1,-1,-10,10);
const FS='out vec2 vU;void main(){vU=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}';
const pass=(frag,u,o={})=>new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,uniforms:u,vertexShader:FS,fragmentShader:'precision highp float;in vec2 vU;out vec4 o;'+frag,depthTest:false,depthWrite:false,...o});
export function initCore(canvas,finalFrag,finalU){
  R=renderer=new THREE.WebGLRenderer({canvas,antialias:false,depth:false,stencil:false,alpha:false,powerPreference:'high-performance',preserveDrawingBuffer:!!Q.shot}); R.autoClear=false; R.outputColorSpace=THREE.LinearSRGBColorSpace; R.toneMapping=THREE.NoToneMapping; R.info.autoReset=false; gl=R.getContext(); R.shadowMap.enabled=false; R.debug.checkShaderErrors=!!Q.shot;
  qs=new THREE.Scene(); quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2)); quad.frustumCulled=false; qs.add(quad); qc=new THREE.Camera();
  const SZ=+Q.sh||2048; rtSh=new THREE.WebGLRenderTarget(SZ,SZ,{type:THREE.HalfFloatType,format:THREE.RedFormat,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,generateMipmaps:false,depthBuffer:true}); const dt=new THREE.DepthTexture(SZ,SZ,THREE.UnsignedIntType); dt.compareFunction=THREE.LessEqualCompare; dt.minFilter=dt.magFilter=THREE.LinearFilter; rtSh.depthTexture=dt; U.tShadow.value=dt; U.tShD.value=rtSh.texture; U.uShP.value.x=1/SZ;
  rtAO=new THREE.WebGLRenderTarget(4,4,{format:THREE.RedFormat,type:THREE.UnsignedByteType,depthBuffer:false,generateMipmaps:false});
  for(let i=0;i<5;i++) rtB.push(new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,format:THREE.RGBAFormat,depthBuffer:false,generateMipmaps:false}));
  fin=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,defines:{NLMAX:20},uniforms:{...U,uV:v(V4()),uPx:v(.058),tObj:v(T1.clear),uObjR:v(V4(0,0,0,0)),uObjS:v(V4(0,0,1,1)),tBloom:v(T1.black),uBloomK:v(+(Q.bl||1)),tWAO:v(rtAO.texture),uAccA:v(1),...finalU},vertexShader:'out vec2 vP;out vec2 vS;uniform vec4 uV;void main(){vS=position.xy*.5+.5;vP=uV.xy+position.xy*uV.zw;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:finalFrag,depthTest:false,depthWrite:false,blending:THREE.NoBlending});
  mB.first=pass(`uniform sampler2D t;uniform vec4 uM;uniform vec2 px;uniform vec4 uLim;vec3 g(vec2 d){vec2 u=(vU*uM.zw+uM.xy)+d*px;if(u.x<0.||u.y<0.||u.x>uLim.x||u.y>uLim.y)return vec3(0.);vec4 c=texture(t,u);if(c.a<.003)return vec3(0.);vec3 q=c.rgb/c.a;q=q/max(1.-max(q.r,max(q.g,q.b)),.02);float l=max(q.r,max(q.g,q.b));q*=c.a*smoothstep(.9,2.6,l);return q/(1.+l*.12);}
   void main(){vec3 s=g(vec2(0.))*.25;s+=(g(vec2(-1.5,-1.5))+g(vec2(1.5,-1.5))+g(vec2(-1.5,1.5))+g(vec2(1.5,1.5)))*.125+(g(vec2(-3.,0.))+g(vec2(3.,0.))+g(vec2(0.,3.))+g(vec2(0.,-3.)))*.0625;o=vec4(s,1.);}`,{t:v(null),uM:v(V4()),px:v(V2()),uLim:v(V4())});
  mB.down=pass('uniform sampler2D t;uniform vec2 px;void main(){vec3 s=texture(t,vU).rgb*4.;s+=texture(t,vU+px*vec2(-1.,-1.)).rgb+texture(t,vU+px*vec2(1.,-1.)).rgb+texture(t,vU+px*vec2(-1.,1.)).rgb+texture(t,vU+px*vec2(1.,1.)).rgb;o=vec4(s/8.,1.);}',{t:v(null),px:v(V2())});
  mB.up=pass('uniform sampler2D t;uniform vec2 px;uniform float k;void main(){vec3 s=texture(t,vU+px*vec2(-2.,0.)).rgb+texture(t,vU+px*vec2(2.,0.)).rgb+texture(t,vU+px*vec2(0.,2.)).rgb+texture(t,vU+px*vec2(0.,-2.)).rgb+2.*(texture(t,vU+px*vec2(-1.,1.)).rgb+texture(t,vU+px*vec2(1.,1.)).rgb+texture(t,vU+px*vec2(-1.,-1.)).rgb+texture(t,vU+px*vec2(1.,-1.)).rgb);o=vec4(s/12.*k,1.);}',{t:v(null),px:v(V2()),k:v(1)},{blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,transparent:true});
  mB.copy=pass('uniform sampler2D t;void main(){o=vec4(texture(t,vU).rgb,1.);}',{t:v(null)});
  return {R,fin};
}
export function resize(){ const W=G.W,H=G.H; const pr=Math.min(window.devicePixelRatio||1,+(Q.dpr||2)); G.dpr=pr; R.setPixelRatio(pr); R.setSize(W,H,false); const w=Math.round(W*pr),h=Math.round(H*pr); G.pw=w;G.ph=h; rtAO.setSize(Math.ceil(w/5),Math.ceil(h/5)); for(let i=0;i<5;i++) rtB[i].setSize(Math.max(2,Math.ceil(w/(4<<i))),Math.max(2,Math.ceil(h/(4<<i)))); if(rtObj){rtObj.dispose();rtObj=null} if(rtAcc){rtAcc.dispose();rtAcc=null} accN=0; G.dirty=3; }
const draw=(m,t)=>{quad.material=m;R.setRenderTarget(t||null);R.render(qs,qc)};
const _p=V3(),_m=new THREE.Matrix4(),_s=V3();
function cull(){ const {vw,vh,ex}=G,cy=-G.camY,ey=cy+G.ey,D=G.D; let X0=1e9,X1=-1e9,Y0=1e9,Y1=-1e9,any=false; G.sunRect=[-vw/2,vw/2,cy-vh/2,cy+vh/2];
  for(const r of roots){ if(r.on===false){r.o.visible=false;continue} r.o.updateWorldMatrix(true,false); const b=r.box,m=r.o.matrixWorld; let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9; for(let i=0;i<8;i++){_p.set(i&1?b.max.x:b.min.x,i&2?b.max.y:b.min.y,i&4?b.max.z:b.min.z).applyMatrix4(m); const k=D/Math.max(D-_p.z,8),x=ex+(_p.x-ex)*k,y=ey+(_p.y-ey)*k; x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
    const M=r.pad||30; r.o.visible=x1>-vw/2-M&&x0<vw/2+M&&y1>cy-vh/2-M&&y0<cy+vh/2+M; const vis=x1>-vw/2&&x0<vw/2&&y1>cy-vh/2&&y0<cy+vh/2; r.vis=vis; if(vis&&r.draw!==false){any=true;X0=Math.min(X0,x0);X1=Math.max(X1,x1);Y0=Math.min(Y0,y0);Y1=Math.max(Y1,y1)} }
  if(!any) return null; const c=1/G.S/G.dpr; const q=.8; X0=Math.max(X0-q,-vw/2);X1=Math.min(X1+q,vw/2);Y0=Math.max(Y0-q,cy-vh/2);Y1=Math.min(Y1+q,cy+vh/2);
  const i0=Math.floor((X0+vw/2)/c),i1=Math.min(G.pw,Math.ceil((X1+vw/2)/c)),j0=Math.floor((Y0-(cy-vh/2))/c),j1=Math.min(G.ph,Math.ceil((Y1-(cy-vh/2))/c)); return {i0,j0,w:i1-i0,h:j1-j0,c} }
function proj(cam,x0,x1,y0,y1,jx,jy){ const n=30,f=G.D+120,D=G.D,ex=G.ex,ey=-G.camY+G.ey; const l=(x0-ex)*n/D+jx*n/D,r=(x1-ex)*n/D+jx*n/D,b=(y0-ey)*n/D+jy*n/D,t=(y1-ey)*n/D+jy*n/D; cam.projectionMatrix.makePerspective(l,r,t,b,n,f); cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert(); cam.matrixWorld.makeTranslation(ex,ey,D); cam.matrixWorldInverse.copy(cam.matrixWorld).invert(); }
function sunPass(){ const L=U.uSunDir.value,[x0,x1,y0,y1]=G.sunRect; const f=_p.copy(L), up=Math.abs(L.y)>.95?V3(1,0,0):V3(0,1,0); const X=V3().crossVectors(up,f).normalize(),Y=V3().crossVectors(f,X); let a0=1e9,a1=-1e9,b0=1e9,b1=-1e9; const M=4; for(let i=0;i<8;i++){_s.set(i&1?x1+M:x0-M,(i&2?y1+M:y0-M)+G.camY,i&4?34:-2); const a=_s.dot(X),b=_s.dot(Y); a0=Math.min(a0,a);a1=Math.max(a1,a);b0=Math.min(b0,b);b1=Math.max(b1,b)}
  const w=a1-a0,h=b1-b0,SZ=rtSh.width,tx=w/SZ,ty=h/SZ; const off=V3(0,-G.camY,0),oa=off.dot(X),ob=off.dot(Y),ca=Math.round(((a0+a1)/2+oa)/tx)*tx,cb=Math.round(((b0+b1)/2+ob)/ty)*ty,cz=off.dot(f); const pos=X.clone().multiplyScalar(ca).addScaledVector(Y,cb).addScaledVector(f,cz+260); sunCam.left=-w/2;sunCam.right=w/2;sunCam.top=h/2;sunCam.bottom=-h/2;sunCam.near=10;sunCam.far=520;sunCam.updateProjectionMatrix(); sunCam.matrixAutoUpdate=false; sunCam.matrix.makeBasis(X,Y,f).setPosition(pos); sunCam.matrixWorld.copy(sunCam.matrix); sunCam.matrixWorldInverse.copy(sunCam.matrixWorld).invert(); U.uShM.value.multiplyMatrices(sunCam.projectionMatrix,sunCam.matrixWorldInverse); G.shCm=Math.max(tx,ty);
  U.uShP.value.set(1/SZ,.0010,1.4); R.setRenderTarget(rtSh); R.setClearColor(0x000000,1); R.clear(true,true,false); if(U.uSunCol.value.x>.01) R.render(scene,sunCam); }
const HAL=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
export function renderFrame(still){ const {vw,vh}=G,cy=-G.camY; let jx=0,jy=0; const c=1/G.S/G.dpr; if(still){accN++; jx=(HAL(accN,2)-.5)*c; jy=(HAL(accN,3)-.5)*c} else accN=0;
  U.uCam.value.set(G.ex,cy+G.ey,G.D); U.uFloorY.value=cy-150; const n=Math.min(lights.length,20); U.uNL.value=n; for(let i=0;i<n;i++){const l=lights[i];U.uPL.value[i].set(l.p.x,l.p.y,l.p.z,l.s*l.s);U.uPC.value[i].copy(l.c)}
  scene.updateMatrixWorld(); const r=cull(); if((!still||accN===1)&&!G.noSun) sunPass();
  aoCam.left=-vw/2;aoCam.right=vw/2;aoCam.top=cy+vh/2;aoCam.bottom=cy-vh/2;aoCam.updateProjectionMatrix(); R.setRenderTarget(rtAO); R.setClearColor(0xffffff,1); R.clear(true,false,false); R.render(aoScene,aoCam);
  const fu=fin.uniforms;
  if(r&&!G.noObj){ const q=192,W=Math.min(Math.ceil(r.w/q)*q,Math.max(G.pw,r.w)),H=Math.min(Math.ceil(r.h/q)*q,Math.max(G.ph,r.h)); if(!rtObj||rtObj.width<r.w||rtObj.height<r.h||(G.trim&&(rtObj.width>W||rtObj.height>H))){ const nw=G.trim?W:Math.max(W,rtObj?rtObj.width:0),nh=G.trim?H:Math.max(H,rtObj?rtObj.height:0); if(rtObj) rtObj.setSize(nw,nh); else rtObj=new THREE.WebGLRenderTarget(nw,nh,{type:THREE.HalfFloatType,format:THREE.RGBAFormat,samples:Q.msaa?+Q.msaa:4,depthBuffer:true,stencilBuffer:false,generateMipmaps:false,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter}); G.trim=false }
    const x0=-vw/2+r.i0*c,y0=cy-vh/2+r.j0*c; proj(eye,x0,x0+r.w*c,y0,y0+r.h*c,jx,jy); rtObj.viewport.set(0,0,r.w,r.h); rtObj.scissor.set(0,0,r.w,r.h); rtObj.scissorTest=true; R.setRenderTarget(rtObj); R.setClearColor(0x000000,0); R.clear(true,true,false); R.render(scene,eye); fu.tObj.value=rtObj.texture; fu.uObjR.value.set(r.i0,r.j0,r.i0+r.w,r.j0+r.h); fu.uObjS.value.set(1/rtObj.width,1/rtObj.height,0,0); G.rect=[r.w,r.h];
    if(fu.uBloomK.value>0&&!G.noBl){ const b=mB.first.uniforms; b.t.value=rtObj.texture; const sx=G.pw/rtObj.width,sy=G.ph/rtObj.height; b.uM.value.set(-r.i0/rtObj.width,-r.j0/rtObj.height,sx,sy); b.uLim.value.set(r.w/rtObj.width,r.h/rtObj.height,0,0); b.px.value.set(1/rtObj.width,1/rtObj.height); draw(mB.first,rtB[0]); for(let i=1;i<5;i++){mB.down.uniforms.t.value=rtB[i-1].texture;mB.down.uniforms.px.value.set(1/rtB[i-1].width,1/rtB[i-1].height);draw(mB.down,rtB[i])} for(let i=4;i>0;i--){mB.up.uniforms.t.value=rtB[i].texture;mB.up.uniforms.px.value.set(1/rtB[i].width,1/rtB[i].height);mB.up.uniforms.k.value=i>2?.75:.6;draw(mB.up,rtB[i-1])} fu.tBloom.value=rtB[0].texture; }
  } else { fu.uObjR.value.set(0,0,0,0); fu.tBloom.value=T1.black; G.rect=null }
  if(G.noFin) return accN; fu.uV.value.set(jx,cy+jy,vw/2,vh/2); fu.uPx.value=c;
  if(still){ if(!rtAcc) rtAcc=new THREE.WebGLRenderTarget(G.pw,G.ph,{type:THREE.HalfFloatType,format:THREE.RGBAFormat,depthBuffer:false,generateMipmaps:false}); fu.uAccA.value=1/accN; fin.blending=THREE.CustomBlending;fin.transparent=true;fin.blendSrc=THREE.SrcAlphaFactor;fin.blendDst=THREE.OneMinusSrcAlphaFactor; draw(fin,rtAcc); mB.copy.uniforms.t.value=rtAcc.texture; draw(mB.copy,null) }
  else { fu.uAccA.value=1; fin.blending=THREE.NoBlending;fin.transparent=false; draw(fin,null) }
  return accN }
export const accCount=()=>accN;
// point of the scene under the cursor at a given height over the wall
export function at(e,z=0){ const x=(e.clientX/G.W-.5)*G.vw,y=-G.camY-(e.clientY/G.H-.5)*G.vh,ex=G.ex,ey=-G.camY+G.ey,k=(G.D-z)/G.D; return [ex+(x-ex)*k,ey+(y-ey)*k] }
// everything a section needs goes to the graphics card before the section comes into the window
const tiny=new THREE.WebGLRenderTarget(8,8,{type:THREE.HalfFloatType,depthBuffer:true,generateMipmaps:false});
export async function warm(g,wait=true){ const off=[],vis=g.visible; g.visible=true; const kids=scene.children.map(o=>[o,o.visible]); if(wait){ try{ await R.compileAsync(g,eye,scene) }catch(e){} } for(const o of scene.children) o.visible=o===g; const hid=[]; g.traverse(o=>{ if(!o.visible){hid.push(o);o.visible=true} if(o.isMesh&&o.frustumCulled){off.push(o);o.frustumCulled=false} }); if(!G.shOnce){ G.shOnce=1; R.setRenderTarget(rtSh); R.setClearColor(0,1); R.clear(true,true,false) } R.setRenderTarget(tiny); R.setClearColor(0,0); R.clear(true,true,false); R.render(scene,eye); R.render(scene,sunCam); R.setRenderTarget(null); for(const o of off) o.frustumCulled=true; for(const o of hid) o.visible=false; for(const [o,v] of kids) o.visible=v; g.visible=vis; }
export function compileAll(){ R.compile(scene,eye); }
