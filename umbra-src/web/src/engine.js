import * as T from 'three';
import {MeshoptDecoder} from 'meshoptimizer';
import {VERT,FRAG,DEPTHV,DEPTHF} from './mats.js';
import {COMMON,SHADOW,LIGHT} from './glsl.js';
export {T};
const V3=(a)=>new T.Vector3(...a), U=v=>({value:v});
export const S=globalThis.UMBRA_SHARED={ // uniforms every material reads
  uEnv:U(null),uEnvB:U(null),uEnvMix:U(0),uEnvI:U(1),uEnvR:U(new T.Matrix3()),uKeyDir:U(V3([-.45,-.62,.64]).normalize()),uKeyCol:U(V3([5,4.9,4.7])),uKeySize:U(.10),uRimDir:U(V3([.75,.55,.1]).normalize()),uRimCol:U(V3([0,0,0])),uLampPos:U(V3([0,0,0])),uLampCol:U(V3([0,0,0])),uLampK:U(V3([0,0,0])),
  uSD:U(null),uSM:U(new T.Matrix4()),uSP:U(new T.Vector4()),uTD:U(null),uTM:U(new T.Matrix4()),uTP:U(new T.Vector4()),uJit:U(new T.Vector4()),
  uStep:U(new T.Vector4(0,150,70,0)),uSole:U(new T.Vector4()),uApart:U(0),uHot:U(0),uGlassZ:U(0),uClip:U(new T.Vector4(0,0,0,1)),uQ:U(new T.Vector4()),uSheet:U(0)};
const ENVD=n=>({ELOD:(Math.log2(n)-3).toFixed(1),'R2MIP(r)':`(ELOD*(r)*(2.-(r)))`});
export class Engine{
  constructor(canvas,o={}){
    this.envSize=o.envSize||512; const r=this.r=new T.WebGLRenderer({canvas,antialias:false,depth:false,stencil:false,alpha:false,powerPreference:'high-performance',preserveDrawingBuffer:!!o.keep}); r.autoClear=false; r.toneMapping=T.NoToneMapping; r.outputColorSpace=T.LinearSRGBColorSpace; r.info.autoReset=false; this.tex={}; this.max=r.capabilities.getMaxAnisotropy();
    const fs=this.fs=new T.OrthographicCamera(-1,1,1,-1,0,1); this.quadG=new T.BufferGeometry(); this.quadG.setAttribute('position',new T.BufferAttribute(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3)); this.quadS=new T.Scene(); this.quad=new T.Mesh(this.quadG); this.quad.frustumCulled=false; this.quadS.add(this.quad);
  }
  size(w,h,d){ this.w=w;this.h=h;this.d=d; this.r.setPixelRatio(1); this.r.setSize(Math.round(w*d),Math.round(h*d),false); this.W=Math.round(w*d); this.H=Math.round(h*d); }
  pass(mat,target,vp){ const r=this.r; r.setRenderTarget(target||null); if(vp){ if(target){target.viewport.set(...vp);target.scissor.set(...vp)} else {r.setViewport(...vp)} } this.quad.material=mat; r.render(this.quadS,this.fs); }
  async image(name,url,o={}){ const b=typeof url==='string'?await (await fetch(url)).blob():url; const im=await createImageBitmap(b,{imageOrientation:o.noflip?'none':'flipY',colorSpaceConversion:'none',premultiplyAlpha:'none'}); const t=new T.Texture(im); t.flipY=false; t.colorSpace=T.NoColorSpace; t.wrapS=t.wrapT=o.clamp?T.ClampToEdgeWrapping:T.RepeatWrapping; t.minFilter=o.nomip?T.LinearFilter:T.LinearMipmapLinearFilter; t.magFilter=T.LinearFilter; t.generateMipmaps=!o.nomip; t.anisotropy=o.nomip?1:Math.min(8,this.max); t.needsUpdate=true; this.tex[name]=t; return t; }
  // ---- studio: panels of light in a dark room -> filtered cube
  env(def){
    const sc=new T.Scene(); const dome=new T.Mesh(new T.SphereGeometry(40,48,32),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{a:U(V3(def.top||[.02,.022,.03])),b:U(V3(def.mid||[.01,.011,.015])),c:U(V3(def.low||[.004,.004,.005])),g:U((def.glow||[]).slice(0,4).concat([...Array(4)].map(()=>[0,0,1,1,0,0,0])).slice(0,4).map(g=>new T.Vector4(...V3(g.slice(0,3)).normalize().toArray(),g[3]))),gc:U((def.glow||[]).slice(0,4).concat([...Array(4)].map(()=>[0,0,1,1,0,0,0])).slice(0,4).map(g=>V3(g.slice(4,7))))},vertexShader:`varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec3 d;uniform vec3 a,b,c,gc[4];uniform vec4 g[4];void main(){vec3 n=normalize(d);vec3 o=n.z>0.?mix(b,a,pow(n.z,.7)):mix(b,c,pow(-n.z,.5));for(int i=0;i<4;i++)o+=gc[i]*exp(-(1.-dot(n,g[i].xyz))*g[i].w);gl_FragColor=vec4(o,1.);}`})); sc.add(dome);
    for(const p of def.panels||[]){ const m=new T.Mesh(new T.PlaneGeometry(p.w,p.h),new T.ShaderMaterial({side:T.DoubleSide,transparent:true,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,uniforms:{c:U(V3(p.c)),e:U(new T.Vector4(p.w,p.h,p.soft??.25,p.hot??.35)),k:U(V3(p.c2||p.c))},vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec2 u;uniform vec3 c,k;uniform vec4 e;void main(){vec2 q=(.5-abs(u-.5))*e.xy;float s=min(e.x,e.y)*e.z+1e-3;float a=smoothstep(0.,s,q.x)*smoothstep(0.,s,q.y);vec2 z=(u-.5)*2.;float h=1.-e.w*dot(z,z)*.5;gl_FragColor=vec4(mix(c,k,u.x)*h*a,a);}`})); m.position.set(...p.p); m.up.set(0,0,1); m.lookAt(...(p.at||[0,0,0])); sc.add(m); }
    if(!this.pm) this.pm=new T.PMREMGenerator(this.r); const t=this.pm.fromScene(sc,0,.1,100,{size:this.envSize}).texture; sc.traverse(o=>{o.geometry&&o.geometry.dispose();o.material&&o.material.dispose()}); return t;
  }
  mat(def,extra={}){ const u={...S,...this.tu(),...extra}; return new T.RawShaderMaterial({glslVersion:T.GLSL3,vertexShader:VERT,fragmentShader:FRAG,uniforms:u,defines:{[def.kind]:1,...ENVD(this.envSize),...(def.uv1?{UV1:1}:{}),...(def.uv2?{UV2:1}:{})},side:T.DoubleSide}); }
  tu(){ const n={tFoam:'foam',tCell:'cell',tRub:'rubber',tCarb:'carbon',tMesh:'mesh',tKnit:'knit',tLace:'lace',tZone:'zone',tPrint:'print'}; if(!this._tu){ this._tu={}; for(const k in n) this._tu[k]={value:null}; } for(const k in n) if(this.tex[n[k]]) this._tu[k].value=this.tex[n[k]]; return this._tu; }
  // ---- geometry
  async shoe(buf){
    await MeshoptDecoder.ready; const dv=new DataView(buf.buffer,buf.byteOffset); const hl=dv.getUint32(0,true); const h=JSON.parse(new TextDecoder().decode(buf.subarray(4,4+hl))); const base=4+hl; S.uQ.value.set(...h.lo,1/h.sc); const geo={};
    const get=(s,n,st,A)=>{ const o=new Uint8Array(n*st); MeshoptDecoder.decodeVertexBuffer(o,n,st,buf.subarray(base+s[0],base+s[0]+s[1])); return new A(o.buffer); };
    for(const k in h.parts){ const p=h.parts[k],g=new T.BufferGeometry(); g.setAttribute('aP',new T.BufferAttribute(get(p.v,p.nv,8,Uint16Array),4,false)); g.setAttribute('aN',new T.BufferAttribute(get(p.n,p.nv,4,Int16Array),2,true)); g.setAttribute('aA',new T.BufferAttribute(get(p.a,p.nv,4,Uint8Array),4,true)); if(p.uv) g.setAttribute('aUV',new T.BufferAttribute(get(p.uv,p.nv,4,Int16Array),2,false)); if(p.uv2) g.setAttribute('aW',new T.BufferAttribute(get(p.uv2,p.nv,4,Uint16Array),2,false)); const ix=new Uint8Array(p.ni*4); MeshoptDecoder.decodeIndexBuffer(ix,p.ni,4,buf.subarray(base+p.f[0],base+p.f[0]+p.f[1])); let I=new Uint32Array(ix.buffer); if(p.nv<65536) I=new Uint16Array(I); g.setIndex(new T.BufferAttribute(I,1)); g.boundingSphere=new T.Sphere(new T.Vector3(1.5,0,.7),2.2); geo[k]=g; }
    return geo;
  }
  depthMat(){ return this._dm||(this._dm=new T.RawShaderMaterial({glslVersion:T.GLSL3,vertexShader:DEPTHV,fragmentShader:DEPTHF,uniforms:S,side:T.DoubleSide,colorWrite:false})); }
  shadowTarget(n){ const d=new T.DepthTexture(n,n,T.UnsignedIntType); d.minFilter=d.magFilter=T.NearestFilter; const t=new T.WebGLRenderTarget(n,n,{depthTexture:d,format:T.RedFormat,type:T.UnsignedByteType,minFilter:T.NearestFilter,magFilter:T.NearestFilter,generateMipmaps:false}); t.n=n; return t; }
  shadow(scene,t,dir,ctr,rad,ang,slot='S',strength=1){ const c=this._lc||(this._lc=new T.OrthographicCamera()); c.left=c.bottom=-rad;c.right=c.top=rad;c.near=.1;c.far=rad*5; c.up.set(0,0,1); if(Math.abs(dir.z)>.98) c.up.set(0,1,0); c.position.copy(ctr).addScaledVector(dir,rad*2.6); c.lookAt(ctr); c.updateProjectionMatrix(); c.updateMatrixWorld(); const r=this.r; const om=scene.overrideMaterial; scene.overrideMaterial=this.depthMat(); r.setRenderTarget(t); r.clear(true,true,false); r.render(scene,c); scene.overrideMaterial=om; const M=slot==='S'?S.uSM:S.uTM,P=slot==='S'?S.uSP:S.uTP,D=slot==='S'?S.uSD:S.uTD; M.value.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse); P.value.set(1/t.n,(c.far-c.near)*Math.tan(ang)/(2*rad),.012,strength); D.value=t.depthTexture; }
  rt(w,h,o={}){ return new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,format:T.RGBAFormat,samples:o.samples||0,depthBuffer:o.depth??true,stencilBuffer:!!o.stencil,minFilter:T.LinearFilter,magFilter:T.LinearFilter,generateMipmaps:!!o.mips,resolveDepthBuffer:false}); }
}
export const AGX=/*glsl*/`
vec3 agx(vec3 c){ const mat3 A=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859); const mat3 B=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);
 const mat3 R=mat3(.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956), Q=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187);
 c=R*c; c=A*c; c=max(c,1e-10); c=clamp((log2(c)+12.47393)/(4.026069+12.47393),0.,1.); vec3 x2=c*c,x4=x2*x2; c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232; 
 float l=dot(c,vec3(.2126,.7152,.0722)); c=pow(max(c,0.),vec3(LOOKP)); c=l*0.+mix(vec3(dot(c,vec3(.2126,.7152,.0722))),c,LOOKS);
 c=B*c; c=pow(max(vec3(0.),c),vec3(2.2)); c=Q*c; return clamp(c,0.,1.); }
vec3 srgb(vec3 c){ return mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c)); }
`;
export {ENVD,COMMON,SHADOW,LIGHT};
