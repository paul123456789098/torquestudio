// one surface shader for everything: baked soft light seen from the front, side and top, one live sun with real shadows, reflections of the same room
import * as THREE from 'three'; import LN from './lnight.json'; import LP from './lpage.json'; import { U,uEnc,ENC } from './gl.js';
const v4=a=>new THREE.Vector4(...(a||[0,0,1,1])),val=v=>({value:v});
export const G={uSun:val(new THREE.Vector3(0,1,0)),uSunC:val(new THREE.Color()),uGob:val(0),uGo:val(new THREE.Vector4()),uSh:val(null),uSh2:val(null),uShM:val(new THREE.Matrix4()),uShK:val(new THREE.Vector4()),uEnvA:val(null),uEnvB:val(null),uEnvM:val(0),uEnvI:val(1),uEnvMx:val(new THREE.Vector2(5,7)),
 tN:val(null),tO:val(null),tH:val(null),tP:val(null),uMax:val(new THREE.Vector3(...LN.max)),uPMax:val(LP.max),uCN:val(new THREE.Color(1,1,1)),uCW:val(new THREE.Color(1,1,1)),uCA:val(new THREE.Color(1,1,1)),uCD:val(new THREE.Color(1,1,1)),uOut:val(0),uDay:val(0),uRise:val(0),uLed:val(null),uLedZ:val(154.3),uLedA:val(new THREE.Color(1,1,1)),uLedB:val(new THREE.Color(1,1,1)),tMa:val(null),tMb:val(null),tMc:val(null),uMir:val(new THREE.Matrix4()),uMk:val(0),uTime:val(0),uBr:val(0),uLift:val(0),uCR:val(new THREE.Color(0,0,0)),uTk:val(0),uTx:val([0,1,2,3,4,5,6,7].map(()=>new THREE.Vector4(9,9,9,9))),uPg:val(v4(LP.rect)),uLampP:val(new THREE.Vector3()),
 tCr:val(null),dP:val(null),dM:val(null),dL:val(null),dS:val(null),dO:val(null),dW:val(null)};
const R=k=>{const o=k.split('.');const r=(LN[o[0]]||{})[o[1]]||[0,0,1,1];return `vec4(${r.map(x=>x.toFixed(6)).join(',')})`};
const VS=`
#ifdef HAS_UV1
attribute vec2 uv1;
#endif
varying vec3 vP,vO,vN,vW;varying vec2 vU,vV;
#ifdef TILE
varying vec4 vCl;
#endif
#ifdef FLIP
attribute float aFace;
#endif
#ifdef CABLE
#include <cable_vs>
#endif
#ifdef BREATH
uniform float uBr;
#endif
void main(){vec3 p=position,n=normal;vU=uv;
#ifdef BREATH
p.y+=uBr*.05*smoothstep(.60,1.02,p.y)*exp(-(p.x+.20)*(p.x+.20)*4.6);
#endif
#ifdef HAS_UV1
vV=uv1;
#else
vV=vec2(0.);
#endif
vO=vec3(p.x,-p.z,p.y)*100.;
#ifdef CABLE
cable(p,n);
#endif
vec4 w=vec4(p,1.);
#ifdef USE_INSTANCING
w=instanceMatrix*w;n=mat3(instanceMatrix)*n;
#endif
w=modelMatrix*w;vW=w.xyz;vP=vec3(w.x,-w.z,w.y)*100.;vN=mat3(modelMatrix)*n;gl_Position=projectionMatrix*viewMatrix*w;
#ifdef TILE
vCl=gl_Position;
#endif
}`;
const FS=`
precision highp float;precision highp sampler2DShadow;
varying vec3 vP,vO,vN,vW;varying vec2 vU,vV;
uniform vec3 uCol;uniform float uMet,uRou,uCoat,uDet,uDT,uDr;uniform vec3 uEm;
uniform vec3 uSun,uSunC;uniform float uGob;uniform vec4 uGo;uniform sampler2DShadow uSh,uSh2;uniform mat4 uShM;uniform vec4 uShK;uniform sampler2D uEnvA,uEnvB;uniform float uEnvM,uEnvI;uniform vec2 uEnvMx;
uniform sampler2D tN,tO,tH,tP;uniform vec3 uMax,uCN,uCW,uCA,uCD;uniform float uLift,uPMax,uOut,uDay,uRise,uLedZ,uTime;uniform sampler2D uLed;uniform vec3 uLedA,uLedB,uLampP;uniform vec4 uPg;
uniform sampler2D tDet;uniform float uAm;
#ifdef CLOTH
uniform sampler2D tCr;uniform float uCrs;
#endif
#ifdef ROOM
uniform sampler2D tRa,tRb,tRc;uniform vec3 uRm;uniform vec3 uCR;
#endif
#ifdef FLOOR
uniform sampler2D tMa,tMb,tMc;uniform mat4 uMir;uniform float uMk;
#endif
const float PI=3.14159265;
${ENC}vec3 dc(vec3 c){return c*c*uMax;}
vec2 rc(vec4 r,vec2 u){return r.xy+r.zw*clamp(u,.0015,.9985);}
#define UF vec2((p.x+304.)/608.,(p.z+10.)/925.)
#define US vec2((p.y+470.)/1120.,(p.z+10.)/925.)
#define UT vec2((p.x+304.)/608.,(p.y+470.)/1120.)
/** soft light of the night on the rack: x night, y lamp, z alarm */
vec3 nightE(vec3 p,vec3 n){
  vec3 w=pow(abs(n),vec3(3.));w/=w.x+w.y+w.z;
  vec3 f=dc(texture2D(tN,rc(${R('closed.front')},UF)).rgb);vec3 e;
  bool inner=abs(p.x)<259.&&p.z>61.&&p.z<${(36+18*44.45+58.8-25).toFixed(1)}&&p.y<60.;
  if(inner||p.y<-14.)e=f*(1.+w.z*(n.z>0.?.35:-.55)-w.x*.12);
  else e=f*w.y+dc(texture2D(tN,rc(${R('closed.right')},US)).rgb)*w.x+dc(texture2D(tN,rc(${R('closed.top')},UT)).rgb)*w.z*(n.z>0.?1.:.25);
  if(uOut>0.&&(p.y<-13.||!inner)){
    vec3 t=p.z>uLedZ+280.?dc(texture2D(tO,rc(${R('out.top')},UT)).rgb):dc(texture2D(tO,rc(${R('out.topb')},UT)).rgb);
    vec3 o=dc(texture2D(tO,rc(${R('out.front')},UF)).rgb)*w.y+dc(texture2D(tO,rc(${R('out.right')},US)).rgb)*w.x+t*w.z*(n.z>0.?1.:.3);o.z=e.z;
    e=mix(e,o,uOut);}
  return e;}
vec3 hallE(vec3 p,vec3 n){
  if(n.z>.5){vec2 a=vec2((p.x+750.)/1500.,(p.y+760.)/1700.),b=vec2((p.x+2400.)/5100.,(p.y+3000.)/4750.);vec3 f=dc(texture2D(tH,rc(${R('hall.floorF')},b)).rgb);vec2 q=min(a,1.-a);float k=smoothstep(0.,.12,min(q.x,q.y));return k>0.?mix(f,dc(texture2D(tH,rc(${R('hall.floorN')},a)).rgb),k):f;}
  if(n.y<-.5)return dc(texture2D(tH,rc(${R('hall.wallB')},vec2((p.x+2400.)/5100.,p.z/3400.))).rgb);
  if(n.x>.5)return dc(texture2D(tH,rc(${R('hall.wallL')},vec2((p.y+3000.)/4750.,p.z/3400.))).rgb);
  return dc(texture2D(tH,rc(${R('hall.wallR')},vec2((1750.-p.y)/4750.,p.z/3400.))).rgb);}
/** daylight on the long front of the page */
vec3 pageE(vec3 p,vec3 n){
#ifdef FREE
 return vec3(.98)*(.62+.38*clamp(-n.y,0.,1.)+.26*n.z)*mix(1.,.30,smoothstep(-30.,250.,p.y));
#endif
 vec3 a=texture2D(tP,vec2(uPg.x+uPg.z*p.x,uPg.y+uPg.w*(p.z-uLift))).rgb;float w=clamp(-n.y,0.,1.);return a*a*uPMax*(.62+.38*w+.26*n.z);}
float pane(float x,float w,float s){return clamp((w*.5-abs(x))/s+.5,0.,1.);}
float gobo(vec3 p){
  if(uGob<.5)return 1.;
  vec3 d=vec3(-uSun.x,uSun.z,-uSun.y);float t=(p.y-uGo.y)/d.y;vec3 q=p-d*t;float s=max(.02*t,4.);
  if(uGob<1.5){float a=0.,b=0.;for(int i=0;i<3;i++){a+=pane(q.x-(uGo.x+float(i)*520.),470.,s);b+=pane(q.z-(uGo.z+float(i)*650.),600.,s);}return a*b;}
  float a=0.;for(int i=-3;i<4;i++)a+=pane(q.x-(uGo.x+float(i)*uGo.w),uGo.w*.90,s);float k=mod(q.z-uGo.z,uGo.w*1.28)-uGo.w*.64;return a*pane(k,uGo.w*1.18,s);}
float boxT(vec3 o,vec3 d){vec3 a=(vec3(-284.,-12.,36.)-o)/d,b=(vec3(284.,628.,895.)-o)/d;vec3 lo=min(a,b),hi=max(a,b);float t0=max(lo.x,max(lo.y,lo.z)),t1=min(hi.x,min(hi.y,hi.z));return t1>max(t0,0.)?max(t0,0.):0.;}
float shade(vec3 w,vec3 n,float nl){
  vec4 c=uShM*vec4(w+n*uShK.y*(1.6-nl),1.);vec3 s=c.xyz*.5+.5;if(s.x<0.||s.y<0.||s.x>1.||s.y>1.||s.z>1.)return 1.;
#ifdef HALL
  vec3 d=vec3(uSun.x,-uSun.z,uSun.y);float r=clamp(.020*boxT(vP,d),1.2,44.)*uShK.x;float a=0.;
  if(r>6.*uShK.w){for(int i=0;i<20;i++){float k=float(i)+.5,q=sqrt(k/20.),h=k*2.39996;a+=texture(uSh2,vec3(s.xy+vec2(cos(h),sin(h))*q*r,s.z-.0012));}return a/20.;}
#else
  float r=uShK.z*uShK.x;float a=0.;
#endif
  for(int i=0;i<10;i++){float k=float(i)+.5,q=sqrt(k/10.),h=k*2.39996;a+=texture(uSh,vec3(s.xy+vec2(cos(h),sin(h))*q*r,s.z-.0006));}return a/10.;}
vec3 envAt(sampler2D t,vec3 d,float ro,float mx){
  float th=acos(clamp(d.y,-1.,1.))/PI,ph=atan(d.x,d.z)/(2.*PI)+.5;float l=ro<.22?ro/.22:ro<.36?1.+(ro-.22)/.14:ro<.5?2.+(ro-.36)/.14:ro<.68?3.+(ro-.5)/.18:4.+min((ro-.68)/.24,.999);float i=floor(l),f=l-i;vec2 q=vec2(clamp(ph,.004,.996),clamp(th,.008,.992));
  vec2 a=i<.5?vec2(q.x,q.y*.4):vec2((q.x+mod(i-1.,2.))*.5,.4+(q.y+floor((i-1.)*.5))*.2),b=vec2((q.x+mod(i,2.))*.5,.4+(q.y+floor(i*.5))*.2);a.y=1.-a.y;b.y=1.-b.y;vec3 c=mix(texture2D(t,a).rgb,texture2D(t,b).rgb,f);return c*c*mx;}
vec3 env(vec3 d,float r){vec3 c=vec3(0.);if(uEnvM<1.)c+=envAt(uEnvA,d,r,uEnvMx.x)*(1.-uEnvM);if(uEnvM>0.)c+=envAt(uEnvB,d,r,uEnvMx.y)*uEnvM;return c*uEnvI;}
vec2 dfg(float r,float nv){vec4 c0=vec4(-1.,-.0275,-.572,.022),c1=vec4(1.,.0425,1.04,-.04);vec4 q=r*c0+c1;float a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y;return vec2(-1.04,1.04)*a+q.zw;}
float ggx(float nh,float a){float a2=a*a,d=nh*nh*(a2-1.)+1.;return a2/(PI*d*d);}
float vis(float nl,float nv,float a){float a2=a*a;return .5/max(nl*sqrt(nv*nv*(1.-a2)+a2)+nv*sqrt(nl*nl*(1.-a2)+a2),1e-4);}
/*EXTRA*/
void main(){
  vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 V=normalize(cameraPosition-vW);vec3 gN=N;vec3 col=uCol;float ro=uRou,met=uMet;vec3 em=uEm;float occ=1.;
  vec3 nr=vec3(N.x,-N.z,N.y);
#ifdef DET
#ifdef CLOTH
  vec2 q=vU*vec2(290.,270.);vec3 dt=texture2D(tDet,q*uDT).rgb*2.-1.,cr=texture2D(tCr,q*.0077).rgb*2.-1.;
  {vec3 p0=dFdx(vW),p1=dFdy(vW);vec2 s0=dFdx(q),s1=dFdy(q);vec3 a1=cross(p1,N),a0=cross(N,p0),T=a1*s0.x+a0*s1.x,B=a1*s0.y+a0*s1.y;vec2 g=dt.xy*uDet+cr.xy*uCrs;N=normalize(N-(T*g.x+B*g.y)*inversesqrt(max(max(dot(T,T),dot(B,B)),1e-20)));}
  nr=vec3(N.x,-N.z,N.y);ro=clamp(ro*(1.+dt.z*uDr),.06,1.);
#else
  vec3 aw=abs(nr);vec2 q=aw.y>aw.x&&aw.y>aw.z?vO.xz:(aw.x>aw.z?vO.yz:vO.xy);vec3 dt=texture2D(tDet,q*uDT).rgb*2.-1.;
  vec3 g=aw.y>aw.x&&aw.y>aw.z?vec3(dt.x,0.,dt.y):(aw.x>aw.z?vec3(0.,dt.x,dt.y):vec3(dt.x,dt.y,0.));
  nr=normalize(nr-g*uDet);N=vec3(nr.x,nr.z,-nr.y);ro=clamp(ro*(1.+dt.z*uDr),.06,1.);
#endif
#endif
/*SURF*/
  float nv=max(dot(N,V),.02),a=max(ro*ro,.012);vec3 f0=mix(vec3(.04),col,met),E;
#ifdef ROOM
  vec3 la=texture2D(tRa,vV).rgb,lb=texture2D(tRb,vV).rgb,lc=texture2D(tRc,vV).rgb;la=(exp2(la*6.50779)-1.)/30.;lb*=lb*uRm.y;lc*=lc*uRm.z;{vec3 dn=N-gN;float kl=1.,ks=1.;
#ifdef DET
  kl=clamp(1.+1.0*dot(dn,normalize(uLampP-vW)),.25,1.9);ks=clamp(1.+uAm*dot(dn,vec3(.15,.55,.82)),.3,1.8);
#endif
#ifdef CLOTH
  ks*=1.+.12*cr.z;kl*=1.+.10*cr.z;lb=max(lb,vec3(.075,.068,.058));
#endif
  E=la*uCW*kl+(lb*uCR+lc*uSunC*uRise)*ks;}occ=clamp(dot(lb,vec3(.8))+dot(la,vec3(.12)),0.,1.);
#elif defined(HALL)
  vec3 g3=hallE(vP,vec3(gN.x,-gN.z,gN.y));E=g3.x*uCN+g3.y*uCW+g3.z*uCA;
#else
  if(uDay<.5){vec3 g3=nightE(vP,nr);E=g3.x*uCN+g3.y*uCW+g3.z*uCA;occ=clamp(g3.x*7.5+.18,0.,1.);}
  else{vec3 k=pageE(vP,nr);E=k*uCD;occ=clamp(k.g*1.15,.0,1.);}
#endif
/*LIGHT*/
  float nl=max(dot(N,uSun),0.),gl=dot(gN,uSun);vec3 L=vec3(0.);vec3 dif=col*(1.-met);
  float s=0.;if(gl>0.){s=gobo(vP);if(s>0.)s*=shade(vW,gN,gl);
#ifndef ROOM
  s*=smoothstep(.02,.11,gl);
#endif
  }
#ifdef TILE
  gl_FragColor=vec4(enc(tile(E,uSunC*s)),vW.y);return;
#endif
  if(nl>0.){if(s>0.){vec3 H=normalize(V+uSun);float nh=max(dot(N,H),0.),vh=max(dot(V,H),0.);vec3 F=f0+(1.-f0)*pow(1.-vh,5.);float as=min(a+.01,1.);L+=(dif*(1.-F)+F*ggx(nh,as)*vis(nl,nv,as)*PI)*uSunC*nl*s;}}
  vec2 ab=dfg(ro,nv);vec3 r=reflect(-V,N);vec3 sp=env(r,ro);
#ifdef FLOOR
  if(uMk>0.){vec4 m=uMir*vec4(vW,1.);vec2 mu=m.xy/m.w+nr.xy*vec2(.030,.012);vec4 a0=texture2D(tMa,mu);float hh=texture2D(tMb,mu).a;vec3 b0=texture2D(tMb,mu).rgb,c0=texture2D(tMc,mu).rgb;vec3 rf=mix(mix(a0.rgb,b0,smoothstep(.0,.45,hh)),c0,smoothstep(.5,4.2,hh));sp=mix(sp,rf,uMk);}
#endif
  sp*=f0*ab.x+ab.y;
  L+=dif*E+sp*occ;
#ifdef COAT
  {float cn=max(dot(gN,V),.02),fc=(.04+.96*pow(1.-cn,5.))*uCoat;L*=1.-fc;L+=env(reflect(-V,gN),.10)*fc*occ;if(gl>0.){vec3 H=normalize(V+uSun);float nh=max(dot(gN,H),0.);L+=uSunC*gl*ggx(nh,.02)*.25*fc*PI*s*.6;}}
#endif
  L+=em;
  gl_FragColor=vec4(enc(min(L,vec3(60.))),vW.y);}`;
/** makes a surface. o: col, met, rou, det (texture name), ds (detail strength), dt (tiles per mm), coat, em, defs, surf, extra */
export function hw(o){
  const d={...(o.defs||{})}; if(o.det)d.DET=1; if(o.coat)d.COAT=1;
  const u={...G,uEnc,uCol:val(new THREE.Color(...o.col)),uMet:val(o.met||0),uRou:val(o.rou??.5),uCoat:val(o.coat||0),uDet:val(o.ds??.1),uDT:val(o.dt??.025),uDr:val(o.dr??.14),uEm:val(new THREE.Color(...(o.em||[0,0,0]))),tDet:o.det?G[o.det]:val(null),uCrs:val(o.cr||0),uAm:val(o.am??1.1),...(o.un||{})};
  let fs=FS.replace('/*SURF*/',o.surf||'').replace('/*EXTRA*/',o.extra||'').replace('/*LIGHT*/',o.light||''); let vs=VS.replace('#include <cable_vs>',o.cableVS||'');
  const m=new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:fs,uniforms:u,defines:d,side:o.side||THREE.FrontSide}); m.name=o.name||''; m.toneMapped=false; return m;
}
// ---- the live shadow of the sun: one crisp map, one small map for the far walls
export const sun={cam:new THREE.OrthographicCamera(-1,1,1,-1,.1,60),a:null,b:null,size:8};
const dm=(vs)=>new THREE.ShaderMaterial({vertexShader:'varying vec3 vC;'+(vs?`\n#define CABLE 1\n${vs}`:'')+`
void main(){vec3 p=position,n=normal;
#ifdef CABLE
cable(p,n);
#endif
vec4 w=vec4(p,1.);
#ifdef USE_INSTANCING
w=instanceMatrix*w;
#endif
w=modelMatrix*w;vC=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,fragmentShader:`varying vec3 vC;void main(){if(vC.x>2.185&&vC.z<-.35&&abs(vC.y-7.8625)<.62)discard;gl_FragColor=vec4(1.);}`,side:THREE.DoubleSide,colorWrite:false});
const depthMat=dm(); export const cableDepth={mat:null,make(vs,un){this.mat=dm(vs);Object.assign(this.mat.uniforms,un)}};
export function initShadow(big){
  for(const [k,n] of [['a',big],['b',512]]){ const t=new THREE.WebGLRenderTarget(n,n,{depthBuffer:true,type:THREE.UnsignedByteType}); t.depthTexture=new THREE.DepthTexture(n,n,THREE.UnsignedIntType); t.depthTexture.compareFunction=THREE.LessEqualCompare; t.depthTexture.minFilter=t.depthTexture.magFilter=THREE.LinearFilter; sun[k]=t }
  G.uSh.value=sun.a.depthTexture; G.uSh2.value=sun.b.depthTexture;
}
const P=new THREE.Matrix4(),tgt=new THREE.Vector3();
export function castShadow(R,scene,target,half,dir,pen=1.1,far=false){
  const c=sun.cam; tgt.copy(target); c.left=-half;c.right=half;c.top=half;c.bottom=-half;c.near=1;c.far=60; c.position.copy(tgt).addScaledVector(dir,30); c.up.set(0,1,0); c.lookAt(tgt); c.updateMatrixWorld(); c.updateProjectionMatrix(); c.matrixWorldInverse.copy(c.matrixWorld).invert(); P.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse); G.uShM.value.copy(P); G.uSun.value.copy(dir);
  const mm=half*2/U, texel=mm/sun.a.width; G.uShK.value.set(1/mm,texel*1.5*U,Math.max(pen,texel*1.2),1/sun.b.width);
  const bg=scene.background; scene.background=null;
  for(const t of far?[sun.a,sun.b]:[sun.a]){ R.setRenderTarget(t); R.clear(); c.layers.set(1); scene.overrideMaterial=depthMat; R.render(scene,c); if(cableDepth.mat){ c.layers.set(2); scene.overrideMaterial=cableDepth.mat; const ac=R.autoClear; R.autoClear=false; R.render(scene,c); R.autoClear=ac } }
  scene.overrideMaterial=null; scene.background=bg; R.setRenderTarget(null);
}
