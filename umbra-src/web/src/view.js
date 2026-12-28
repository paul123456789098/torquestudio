import {T,S,ENVD,AGX,COMMON,SHADOW,LIGHT,calm} from './engine.js';
/** a part of the page with its own set: objects go into a multisampled buffer the size of what is visible of them, then one pass over the stage */
export const QUADV=`in vec3 position; out vec2 u; void main(){u=position.xy*.5+.5;gl_Position=vec4(position,1.);}`;
export class View{
  constructor(E,el,app){ this.E=E; this.el=el; this.app=app; this.scene=new T.Scene(); this.cam=new T.PerspectiveCamera(20,1.8,.2,80); this.cam.up.set(0,0,1); this.w=this.h=0; this.exp=1; this.mirror=0; this.p=0; this.vis=0; }
  comp(frag,u={},def={}){ const O=def.OVER; this.mat=new T.RawShaderMaterial({glslVersion:T.GLSL3,depthTest:false,depthWrite:false,transparent:!!O,blending:O?T.CustomBlending:T.NoBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,uniforms:{...S,...this.E.tu(),tO:{value:null},tR:{value:null},uInv:{value:new T.Matrix4()},cameraPosition:{value:this.cam.position},uBox:{value:new T.Vector4(0,0,1,1)},uUse:{value:new T.Vector4(1,1,1,1)},uMse:{value:new T.Vector4(1,1,1,1)},uExp:{value:1},uPx:{value:new T.Vector4()},uTime:{value:0},...u},defines:{...ENVD(this.E.envSize),...def},vertexShader:QUADV,fragmentShader:`${COMMON} uniform vec3 cameraPosition; uniform mat4 uInv; uniform sampler2D tO,tR,tFoam,tCell,tRub,tCarb,tMesh,tKnit,tLace; uniform vec4 uBox,uUse,uMse,uPx; uniform float uExp,uTime; in vec2 u; out vec4 o; ${SHADOW} ${LIGHT}
vec4 obj(vec2 v){ vec2 q=(v-uBox.xy)/uBox.zw; return (q.x>0.&&q.y>0.&&q.x<1.&&q.y<1.)?texture(tO,clamp(q*uUse.xy,uUse.zw,uUse.xy-uUse.zw)):vec4(0.); }
vec4 ref(vec2 v){ vec2 q=(v-uBox.xy)/uBox.zw; return (q.x>0.&&q.y>0.&&q.x<1.&&q.y<1.)?texture(tR,clamp(q*uMse.xy,uMse.zw,uMse.xy-uMse.zw)):vec4(0.); }
vec3 ray(vec2 v){ vec4 p=uInv*vec4(v*2.-1.,1.,1.); return normalize(p.xyz/p.w-cameraPosition); }
${frag}`}); return this.mat; }
  /** objects occupy this part of the stage: x0,y0,x1,y1 in 0..1, y down from the top */
  bounds(){ return [0,0,1,1]; }
  /** virtual frame of the camera the stage is cut from: width, height, offset x, offset y in stage pixels */
  frame(W,H){ return [W,H,0,0]; }
  size(w,h){ if(Math.abs(w-this.w)<.01&&Math.abs(h-this.h)<.01&&this.vh===this.E.h) return false; this.w=w;this.h=h;this.vh=this.E.h; const F=this.frame(w*this.E.d,h*this.E.d); this.cam.aspect=F[0]/F[1]; this.fit(w,h); this.cam.updateProjectionMatrix(); this.cam.updateMatrixWorld(); this.resized&&this.resized(); return true; }
  fit(){}
  light(){}
  /** target: linear page buffer; rect: the stage on screen in css px */
  render(target,rect,jx=0,jy=0){ const X_=this.app.flags, E=this.E,r=E.r,c=this.cam,d=E.d,W=Math.round(this.w*d),H=Math.round(this.h*d); const X=Math.round(rect.left*d),Y=Math.round(rect.top*d); const b=this.bounds();
    const x0=Math.max(Math.floor(b[0]*W),-X), x1=Math.min(Math.ceil(b[2]*W),E.W-X), y0=Math.max(Math.floor(b[1]*H),-Y), y1=Math.min(Math.ceil(b[3]*H),E.H-Y); const w=x1-x0,h=y1-y0, F=this.frame(W,H); this.win=[x0/d,y0/d,w/d,h/d]; calm(); this.light(); this.scene.updateMatrixWorld(true);
    E.detail(this.scene,this.app.still); if(this.shadows&&!X_.noShadow) this.shadows();
    const u=this.mat.uniforms,o=E.obj,m=this.mirror?E.mir:null; r.setClearColor(0,0);
    if(w>2&&h>2){ const vw=Math.min(o.width,w),vh=Math.min(o.height,h); c.setViewOffset(F[0],F[1],F[2]+x0+jx,F[3]+y0+jy,w,h); c.updateProjectionMatrix(); o.viewport.set(0,0,vw,vh); o.scissor.set(0,0,vw,vh); o.scissorTest=true; r.setRenderTarget(o); r.clear(true,true,!!this.stencil); if(!X_.noObj) this.draw?this.draw(r,c):r.render(this.scene,c);
      if(m){ const s=this.scene,k=.5,mw=Math.min(m.width,Math.round(w*k)),mh=Math.min(m.height,Math.round(h*k)); m.viewport.set(0,0,mw,mh); m.scissor.set(0,0,mw,mh); m.scissorTest=true; E.swap(s,1,false); s.matrixAutoUpdate=false; s.matrix.makeScale(1,1,-1); s.matrix.elements[14]=2*(this.mz||0); s.updateMatrixWorld(true); r.setRenderTarget(m); r.clear(); if(!X_.noMirror) r.render(s,c); s.matrix.identity(); s.matrixAutoUpdate=true; s.updateMatrixWorld(true); E.swap(s,0,false); u.uMse.value.set(mw/m.width,mh/m.height,.6/m.width,.6/m.height); }
      u.tO.value=o.texture; u.tR.value=m?m.texture:null; u.uBox.value.set(x0/W,(H-y1)/H,w/W,h/H); u.uUse.value.set(vw/o.width,vh/o.height,.5/o.width,.5/o.height); } else u.uBox.value.set(2,2,1,1);
    c.setViewOffset(F[0],F[1],F[2]+jx,F[3]+jy,W,H); c.updateProjectionMatrix(); u.uInv.value.multiplyMatrices(c.matrixWorld,c.projectionMatrixInverse); c.clearViewOffset(); c.updateProjectionMatrix(); u.uExp.value=this.exp; u.uPx.value.set(W,H,1/W,1/H); u.uTime.value=this.app.t; this.pre&&this.pre();
    const top=Math.max(0,Y),bot=Math.min(E.H,Y+H); if(bot<=top) return; target.viewport.set(X,E.H-Y-H,W,H); target.scissor.set(0,E.H-bot,E.W,bot-top); target.scissorTest=true; r.setRenderTarget(target); E.quad.material=this.mat; if(!X_.noComp) r.render(E.quadS,E.fs); target.scissorTest=false; }
}
export {T,S};
