import * as THREE from 'three';
import Lenis from 'lenis';
export {THREE};
export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x, lerp=(a,b,t)=>a+(b-a)*t, inv=(a,b,x)=>clamp((x-a)/(b-a)), ss=t=>t*t*(3-2*t), s5=t=>t*t*t*(t*(t*6-15)+10), eo=(t,p=3)=>1-Math.pow(1-t,p), ei=(t,p=3)=>Math.pow(t,p), TAU=Math.PI*2;
export const damp=(a,b,l,dt)=>lerp(a,b,1-Math.exp(-l*dt));
export const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
export const mobile=matchMedia('(max-width:820px), (pointer:coarse) and (max-width:1100px)').matches;
if(mobile)document.documentElement.classList.add('mob');
export const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* ---------- embedded files: base64 blocks in the page, plain files while developing */
const U={};
export async function bytes(n){
  const e=document.getElementById('a:'+n); if(!e){ const r=await fetch('assets/'+n); if(!r.ok)throw Error('no '+n); return new Uint8Array(await r.arrayBuffer()); }
  const s=e.textContent; e.textContent=''; if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s); const b=atob(s),u=new Uint8Array(b.length); for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i); return u;
}
export const mime=n=>({webp:'image/webp',avif:'image/avif',png:'image/png',jpg:'image/jpeg',exr:'image/x-exr',glb:'model/gltf-binary'})[n.split('.').pop()]||'application/octet-stream';
export const blob=async n=>U[n]||(U[n]=new Blob([await bytes(n)],{type:mime(n)}));
export async function bitmap(n,o={}){ return createImageBitmap(await blob(n),{imageOrientation:o.flip===false?'none':'flipY',premultiplyAlpha:o.pre?'premultiply':'none',colorSpaceConversion:'none'}); }
export async function tex(n,{srgb=false,rep=false,aniso=8,mips=true,flip=true,pre=false}={}){
  const b=await bitmap(n,{flip,pre}); const t=new THREE.Texture(b); t.flipY=false; t.premultiplyAlpha=false; t.colorSpace=srgb?THREE.SRGBColorSpace:THREE.NoColorSpace; if(rep)t.wrapS=t.wrapT=THREE.RepeatWrapping; t.anisotropy=aniso; t.generateMipmaps=mips; t.minFilter=mips?THREE.LinearMipmapLinearFilter:THREE.LinearFilter; t.needsUpdate=true; t.onUpdate=()=>{b.close&&b.close();t.onUpdate=null}; return t; }
{ const c=THREE.ShaderChunk,k='envmap_physical_pars_fragment'; let a=c[k]; const n=a.length; a=a.replace('vec3 getIBLIrradiance(',`#ifdef ENVMAP_TYPE_PMREM
#ifdef OP_ENV2
uniform samplerCube envMapB;uniform float envK;
vec4 opEnv(vec3 d,float l){ if(envK<=0.)return textureLod(envMap,d,l); vec4 b=textureLod(envMapB,d,l); return envK>=1.?b:mix(textureLod(envMap,d,l),b,envK); }
#else
#ifdef OP_NEAR
varying vec3 vNear;
vec4 opEnv(vec3 d,float l){ return textureLod(envMap,normalize(d+vNear*OP_NEAR),l); }
#else
vec4 opEnv(vec3 d,float l){ return textureLod(envMap,d,l); }
#endif
#endif
#endif
vec3 getIBLIrradiance(`).replace('textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD )','opEnv( envMapRotation * worldNormal, ENVMAP_MAX_LOD )').replace('textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) )','opEnv( envMapRotation * reflectVec, roughnessToMip( roughness ) )'); if(a.length<n+300)throw Error('env chunk'); c[k]=a;  }
/* gives a material the near field: k is how fast the reflection travels over the page */
export const near=(m,k)=>{ m.defines.OP_NEAR=k.toFixed(3); const o=m.onBeforeCompile; m.onBeforeCompile=(s,r)=>{ o&&o.call(m,s,r); s.uniforms.uVH=near.h; s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vNear;uniform float uVH;').replace('#include <project_vertex>','#include <project_vertex>\n{ vec4 q=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nq=instanceMatrix*q;\n#endif\nvNear=vec3((modelMatrix*q).xy/uVH,0.); }'); }; const c=m.customProgramCacheKey; m.customProgramCacheKey=()=>'near'+k+(c?c.call(m):''); return m; }; near.h={value:827};
/* ---------- renderer */
export const V={q:1,w:innerWidth,h:innerHeight,dpr:1,t:0,dt:.016,y:0,vy:0,mx:0,my:0,px:-1e4,py:-1e4,frame:0};
export let R=null;
export function initRenderer(cv){
  R=new THREE.WebGLRenderer({canvas:cv,antialias:false,depth:false,stencil:false,alpha:false,powerPreference:'high-performance',preserveDrawingBuffer:false});
  R.toneMapping=THREE.NeutralToneMapping; R.toneMappingExposure=1; R.outputColorSpace=THREE.SRGBColorSpace; R.autoClear=false; R.shadowMap.enabled=true; R.shadowMap.type=THREE.PCFShadowMap; R.shadowMap.autoUpdate=false; R.info.autoReset=false; R.setClearColor(0,0); { const f=R.render.bind(R); R.render=(a,b)=>{ if(!V.quiet)f(a,b); }; } size(); return R;
}
export function size(){ V.w=document.documentElement.clientWidth; V.h=innerHeight; near.h.value=V.h; V.dpr=Math.min(devicePixelRatio||1,mobile?1.75:2); if(!R)return; R.setPixelRatio(V.dpr); R.setSize(V.w,V.h,false); }
/* render target whose content is already tone mapped sRGB, so MSAA resolves the way the eye sees it */
export function screenRT(samples=4,o={}){ const t=new THREE.WebGLRenderTarget(4,4,{samples,type:THREE.UnsignedByteType,colorSpace:THREE.SRGBColorSpace,internalFormat:'RGBA8',minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:o.depth!==false,generateMipmaps:!!o.mips}); if(o.mips)t.texture.minFilter=THREE.LinearMipmapLinearFilter; t.isXRRenderTarget=true; return t; }
/* full screen pass */
const fsCam=new THREE.OrthographicCamera(-1,1,1,-1,0,1), fsGeo=new THREE.BufferGeometry(); fsGeo.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3)); fsGeo.setAttribute('uv',new THREE.BufferAttribute(new Float32Array([0,0,2,0,0,2]),2));
const fsMesh=new THREE.Mesh(fsGeo); fsMesh.frustumCulled=false; const fsScene=new THREE.Scene(); fsScene.add(fsMesh);
export const FSV='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,1.,1.);}';
export function pass(mat,target=null,rect=null){ // rect in css px from the top left, null = everything
  if(rect&&target){ target.viewport.set(...rect); target.scissor.set(...rect); target.scissorTest=true; } R.setRenderTarget(target); if(!target){ if(rect)R.setViewport(rect[0],V.h-rect[1]-rect[3],rect[2],rect[3]); else R.setViewport(0,0,V.w,V.h); }
  fsMesh.material=mat; R.render(fsScene,fsCam); if(!target)R.setViewport(0,0,V.w,V.h); }
/* full pass into a rectangle that may hang over the window edge */
export function fsPass(mat,r){ R.setRenderTarget(null); R.setViewport(r[0],V.h-r[1]-r[3],r[2],r[3]); fsMesh.material=mat; R.render(fsScene,fsCam); R.setViewport(0,0,V.w,V.h); }
export const rawMat=(fs,uniforms,o={})=>new THREE.ShaderMaterial({vertexShader:FSV,fragmentShader:fs,uniforms,depthTest:false,depthWrite:false,toneMapped:false,...o});
/* off-axis camera described by the slopes of its frustum; can draw any rectangle of the window */
export class Cam extends THREE.PerspectiveCamera{
  constructor(){ super(30,1,.05,200); this.f=[-.35,.35,.19,-.19]; }
  frustum(l,r,t,b,n=.05,f=200){ this.f=[l,r,t,b]; this.near=n; this.far=f; return this.full(); }
  full(){ const [l,r,t,b]=this.f,n=this.near; this.projectionMatrix.makePerspective(l*n,r*n,t*n,b*n,n,this.far,this.coordinateSystem); this.projectionMatrixInverse.copy(this.projectionMatrix).invert(); return this; }
  sub(x,y,w,h){ const [l,r,t,b]=this.f,n=this.near,L=lerp(l,r,x/V.w),Q=lerp(l,r,(x+w)/V.w),T=lerp(t,b,y/V.h),B=lerp(t,b,(y+h)/V.h); this.projectionMatrix.makePerspective(L*n,Q*n,T*n,B*n,n,this.far,this.coordinateSystem); this.projectionMatrixInverse.copy(this.projectionMatrix).invert(); return this; }
  updateProjectionMatrix(){ }
}
const BLIT=rawMat('varying vec2 vUv;uniform sampler2D t;uniform vec2 s;void main(){gl_FragColor=vec4(texture2D(t,min(vUv*s,s-.5/vec2(textureSize(t,0)))).rgb,1.);}',{t:{value:null},s:{value:new THREE.Vector2(1,1)}});
const BLITA=rawMat('varying vec2 vUv;uniform sampler2D t;uniform vec2 s;void main(){gl_FragColor=texture2D(t,min(vUv*s,s-.5/vec2(textureSize(t,0))));}',{t:{value:null},s:{value:new THREE.Vector2(1,1)}},{transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor});
/* draw a scene into an MSAA buffer the size of its rectangle, then copy it to `out` */
export function region(rt,scene,cam,rect,out=null,alpha=false){
  let [x,y,w,h]=rect; const p=V.dpr; x=Math.max(0,Math.floor(x)); y=Math.max(0,Math.floor(y)); w=Math.min(V.w-x,Math.ceil(rect[0]+rect[2])-x); h=Math.min(V.h-y,Math.ceil(rect[1]+rect[3])-y); if(w<2||h<2)return;
  const W=Math.round(w*p),H=Math.round(h*p); if(rt.width<W||rt.height<H)rt.setSize(Math.max(rt.width,W),Math.max(rt.height,H));
  V.rx=Math.round(x*p); V.ry=Math.round((V.h-y-h)*p); rt.viewport.set(0,0,W,H); rt.scissor.set(0,0,W,H); rt.scissorTest=true; cam.sub(x,y,w,h); R.setRenderTarget(rt); R.clear(true,true,false); R.render(scene,cam); cam.full();
  const m=alpha?BLITA:BLIT; m.uniforms.t.value=rt.texture; m.uniforms.s.value.set(W/rt.width,H/rt.height);
  if(out){ pass(m,out,[x*p,out.height-(y+h)*p,W,H]); out.viewport.set(0,0,out.width,out.height); out.scissor.set(0,0,out.width,out.height); out.scissorTest=false; } else pass(m,null,[x,y,w,h]); }
/* same as region, but the finished picture is put down dy css px lower (a pinned stage on its way in or out) */
export function regionAt(rt,scene,cam,rect,dy){ let x=Math.max(0,Math.floor(rect[0])),y=Math.max(0,Math.floor(Math.max(rect[1],-dy))); const w=Math.min(V.w-x,Math.ceil(rect[0]+rect[2])-x),h=Math.min(V.h-y,Math.ceil(rect[1]+rect[3])-y),p=V.dpr; if(w<2||h<2||y+h+dy<=0||y+dy>=V.h)return; const W=Math.round(w*p),H=Math.round(h*p); if(rt.width<W||rt.height<H)rt.setSize(Math.max(rt.width,W),Math.max(rt.height,H)); rt.viewport.set(0,0,W,H); rt.scissor.set(0,0,W,H); rt.scissorTest=true; cam.sub(x,y,w,h); R.setRenderTarget(rt); R.clear(true,true,false); R.render(scene,cam); cam.full(); BLITA.uniforms.t.value=rt.texture; BLITA.uniforms.s.value.set(W/rt.width,H/rt.height); fsPass(BLITA,[x,y+dy,w,h]); }
/* css rectangle covering a set of world points */
const _p=new THREE.Vector3(); export function rectOf(points,cam,pad=8){ let a=1e9,b=1e9,c=-1e9,d=-1e9; for(const q of points){ _p.copy(q).project(cam); const X=(_p.x*.5+.5)*V.w,Y=(.5-_p.y*.5)*V.h; a=Math.min(a,X);c=Math.max(c,X);b=Math.min(b,Y);d=Math.max(d,Y);} return [a-pad,b-pad,c-a+2*pad,d-b+2*pad]; }
/* smooth defocus from the mip chain, cubic filtered so no blocks show */
export const DEFOCUS=`
vec4 cub(sampler2D t,vec2 uv,int l){ vec2 s=vec2(textureSize(t,l)); vec2 p=uv*s-.5,f=fract(p); p-=f; vec2 w0=(1.-f)*(1.-f)*(1.-f)/6.,w1=(4.-6.*f*f+3.*f*f*f)/6.,w3=f*f*f/6.,w2=1.-w0-w1-w3; vec2 g0=w0+w1,g1=w2+w3,h0=(p-.5+w1/g0)/s,h1=(p+1.5+w3/g1)/s; float L=float(l); return (textureLod(t,vec2(h0.x,h0.y),L)*g0.x+textureLod(t,vec2(h1.x,h0.y),L)*g1.x)*g0.y+(textureLod(t,vec2(h0.x,h1.y),L)*g0.x+textureLod(t,vec2(h1.x,h1.y),L)*g1.x)*g1.y; }
vec4 defocus(sampler2D t,vec2 uv,float l){ if(l<.02)return textureLod(t,uv,0.); if(l<1.)return mix(textureLod(t,uv,0.),cub(t,uv,1),l); int a=int(floor(l)); return mix(cub(t,uv,a),cub(t,uv,a+1),fract(l)); }`;
export const NEUTRAL=`
vec3 s2l(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}
vec3 l2s(vec3 c){return mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));}
/* exact inverse of the Khronos neutral curve: rendered plate -> scene light */
vec3 unNeutral(vec3 c){ float p=max(c.r,max(c.g,c.b)); const float S=.76,d=.24; if(p>S){ float np=min(p,.9985); float pk=d*d/(1.-np)-d+S; float g=1.-1./(.15*(pk-np)+1.); c=(c-np*g)/(1.-g)*(pk/np); }
 float x=min(c.r,min(c.g,c.b)); float o=x<.04?sqrt(max(x,0.)/6.25)-x:.04; return max(c+o,vec3(0.)); }`;
/* ---------- scroll */
export let lenis=null;
export function initScroll(){ history.scrollRestoration='manual'; lenis=new Lenis({lerp:.13,wheelMultiplier:1,smoothWheel:!calm,syncTouch:false,autoRaf:false}); return lenis; }
