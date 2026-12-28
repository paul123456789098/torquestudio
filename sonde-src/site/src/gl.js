// renderer, targets, tone curve, resting accumulation
import * as THREE from 'three';
export const U=0.01;                                        // 1 scene unit = 100 mm
export const V=(x,y,z)=>new THREE.Vector3(x*U,z*U,-y*U);    // rack millimetres (x right, y to the back, z up)
export const canvas=document.getElementById('gl');
export const R=new THREE.WebGLRenderer({canvas,antialias:false,depth:false,stencil:false,alpha:false,powerPreference:'high-performance'});
R.setClearColor(0x000000,1); R.toneMapping=THREE.NoToneMapping; R.outputColorSpace=THREE.LinearSRGBColorSpace;
R.shadowMap.enabled=true; R.shadowMap.type=THREE.PCFShadowMap; R.shadowMap.autoUpdate=false; R.info.autoReset=false;
export const MAXDPR=Math.min(window.devicePixelRatio||1,2);
export const view={w:innerWidth,h:innerHeight,dpr:MAXDPR,k:1}; const uK={value:1};
const quadCam=new THREE.OrthographicCamera(-1,1,1,-1,0,1),quadGeo=new THREE.BufferGeometry();
quadGeo.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3)); quadGeo.setAttribute('uv',new THREE.BufferAttribute(new Float32Array([0,0,2,0,0,2]),2));
const quad=new THREE.Mesh(quadGeo); quad.frustumCulled=false; const quadScene=new THREE.Scene(); quadScene.add(quad);
export function pass(mat,target){ quad.material=mat; R.setRenderTarget(target||null); R.render(quadScene,quadCam) }
/** the picture is kept as a logarithm in ten bits a channel: half the memory traffic of half floats, and bright edges resolve smoothly */
export const uEnc={value:0}; export const ENC='uniform float uEnc;vec3 enc(vec3 c){return uEnc>.5?log2(1.+200.*clamp(c,0.,60.))/13.5509:c;}\n'; const DEC='vec3 dec(vec3 c){return (exp2(c*13.5509)-1.)/200.;}\n';
const VS='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
export const fsq=(fs,un,extra={})=>new THREE.ShaderMaterial({vertexShader:VS,fragmentShader:fs,uniforms:un,depthTest:false,depthWrite:false,toneMapped:false,...extra});
export const TONE=`
vec3 agx(vec3 c){const mat3 A=mat3(.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956);const mat3 B=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187);
const mat3 I=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859);
const mat3 O=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);
c=I*(A*c);c=clamp((log2(max(c,1e-10))+12.47393)/16.5,0.,1.);vec3 x=c,x2=x*x,x4=x2*x2;c=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232;return clamp(B*pow(max(vec3(0.),O*c),vec3(2.2)),0.,1.);}
vec3 neutral(vec3 c){float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p<.76)return c;float d=.24,n=1.-d*d/(p+d-.76);c*=n/p;float g=1.-1./(.15*(p-n)+1.);return mix(c,vec3(n),g);}
vec3 oetf(vec3 c){return mix(c*12.92,1.055*pow(max(c,vec3(1e-5)),vec3(1./2.4))-.055,step(.0031308,c));}
vec3 grade(vec3 c,float ex,float nk,float sat){c*=ex;vec3 a=agx(c),n=clamp(neutral(c),0.,1.);c=mix(a,n,nk);float l=dot(c,vec3(.2126,.7152,.0722));return clamp(mix(vec3(l),c,sat),0.,1.);}`;
const HF=THREE.HalfFloatType;
export let rt,acc=[],bloom=[];
const mkRT=(w,h,o={})=>new THREE.WebGLRenderTarget(w,h,{type:HF,format:THREE.RGBAFormat,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false,...o});
export function resize(){
  view.w=innerWidth; view.h=innerHeight; view.dpr=Math.min(MAXDPR,Math.sqrt(8.6e6/(view.w*view.h))); // a wall-sized window gets softer pixels, not a slower page
  const w=Math.round(view.w*view.dpr),h=Math.round(view.h*view.dpr);
  R.setPixelRatio(1); R.setSize(w,h,false); [rt,...acc,...bloom].forEach(t=>t&&t.dispose());
  rt=mkRT(w,h,{samples:4,depthBuffer:true,resolveDepthBuffer:false,type:'UNSIGNED_INT_2_10_10_10_REV',internalFormat:'RGB10_A2'}); acc=[mkRT(w,h),mkRT(w,h)]; bloom=[]; let a=w>>2,b=h>>2; for(let i=0;i<4;i++){bloom.push(mkRT(a,b),mkRT(a,b));a>>=1;b>>=1}
  view.pw=w; view.ph=h; rest.reset();
}
const mAcc=fsq('uniform sampler2D a,b;uniform float k;varying vec2 vUv;void main(){gl_FragColor=mix(texture2D(a,vUv),texture2D(b,vUv),k);}',{a:{value:null},b:{value:null},k:{value:1}});
const mDown=fsq(DEC+'uniform sampler2D a;uniform vec2 px;uniform float th,k,lg;varying vec2 vUv;vec3 f(vec2 o){vec3 c=texture2D(a,min(vUv*k+o*px,vec2(k)-px)).rgb;if(lg>.5)c=dec(c);c=min(c,vec3(30.));float m=max(c.r,max(c.g,c.b));return c*smoothstep(th,th*2.2+.0001,m)/(1.+.12*m);}void main(){vec3 c=f(vec2(0))*.25;c+=(f(vec2(1,1))+f(vec2(-1,1))+f(vec2(1,-1))+f(vec2(-1,-1)))*.125;c+=(f(vec2(2,0))+f(vec2(-2,0))+f(vec2(0,2))+f(vec2(0,-2)))*.0625;gl_FragColor=vec4(c,1.);}',{a:{value:null},px:{value:new THREE.Vector2},th:{value:1},k:{value:1},lg:{value:1}});
const mBlur=fsq('uniform sampler2D a;uniform vec2 d;varying vec2 vUv;void main(){vec3 c=texture2D(a,vUv).rgb*.227;c+=(texture2D(a,vUv+d*1.385).rgb+texture2D(a,vUv-d*1.385).rgb)*.316;c+=(texture2D(a,vUv+d*3.231).rgb+texture2D(a,vUv-d*3.231).rgb)*.0702;gl_FragColor=vec4(c,1.);}',{a:{value:null},d:{value:new THREE.Vector2}});
export const post={ex:{value:1},dm:{value:1},nk:{value:0},sat:{value:1.06},bl:{value:.05},th:{value:1.1}};
const mOut=fsq(`uniform sampler2D a,b0,b1,b2,b3;uniform float ex,dm,nk,sat,bl,uK;uniform vec2 pk;varying vec2 vUv;${DEC}${TONE}
float h(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
void main(){vec3 c=dec(texture2D(a,min(vUv*uK,vec2(uK)-pk*step(uK,.999))).rgb);if(bl>0.)c+=(texture2D(b0,vUv).rgb*.9+texture2D(b1,vUv).rgb*.8+texture2D(b2,vUv).rgb*.7+texture2D(b3,vUv).rgb*.6)*bl;c=oetf(grade(c,ex*dm,nk,sat));gl_FragColor=vec4(c+(h(gl_FragCoord.xy)-.5)/255.,1.);}`,{a:{value:null},b0:{value:null},b1:{value:null},b2:{value:null},b3:{value:null},uK,pk:{value:new THREE.Vector2()},...post});
export const rest={n:0,N:20,reset(){this.n=0},done(){return this.n>=this.N}};
export function present(src,k=1){ uK.value=k; mOut.uniforms.pk.value.set(.5/view.pw,.5/view.ph);
  if(post.bl.value>0){ let s=src,px=1/view.pw,py=1/view.ph; for(let i=0;i<4;i++){const A=bloom[i*2],B=bloom[i*2+1]; mDown.uniforms.a.value=s.texture; mDown.uniforms.px.value.set(px*(i?1:2),py*(i?1:2)); mDown.uniforms.th.value=i?.0:post.th.value; mDown.uniforms.k.value=i?1:k; mDown.uniforms.lg.value=i?0:1; pass(mDown,A);
      for(const [x,y] of [[1,0],[0,1]]){const f=x?A:B,t=x?B:A; mBlur.uniforms.a.value=f.texture; mBlur.uniforms.d.value.set(x/A.width,y/A.height); pass(mBlur,t)} s=A; px=1/A.width; py=1/A.height; mOut.uniforms['b'+i].value=A.texture } }
  mOut.uniforms.a.value=src.texture; pass(mOut,null);
}
/** draws the scene once; when still, keeps averaging jittered frames */
export function draw(scene,cam,still){
  R.info.reset();
  const n=still?rest.n:0; if(!still)rest.n=0;
  if(n>0){const a=halton(n,2)-.5,b=halton(n,3)-.5; cam.setViewOffset(view.w,view.h,(cam.userData.ox||0)+a/view.dpr,(cam.userData.oy||0)+b/view.dpr,view.w,view.h)} else cam.setViewOffset(view.w,view.h,cam.userData.ox||0,cam.userData.oy||0,view.w,view.h);
  const k=still?1:view.k; if(k<1){ rt.viewport.set(0,0,Math.ceil(view.pw*k),Math.ceil(view.ph*k)); rt.scissor.copy(rt.viewport); rt.scissorTest=true } else { rt.viewport.set(0,0,view.pw,view.ph); rt.scissorTest=false } uEnc.value=1; R.setRenderTarget(rt); R.clear(); R.render(scene,cam); uEnc.value=0;
  if(still){ if(n===0){ mAcc.uniforms.k.value=1 } else mAcc.uniforms.k.value=1/(n+1); mAcc.uniforms.a.value=acc[1].texture; mAcc.uniforms.b.value=rt.texture; pass(mAcc,acc[0]); acc.reverse(); rest.n++; present(acc[1]); } else present(rt,Math.ceil(view.pw*k)/view.pw);
}
/** redraws one rectangle of a resting picture and lays it softly over the kept one: the still part of the window costs nothing */
const mPart=fsq('uniform sampler2D a;uniform vec2 s;uniform float k;varying vec2 vUv;void main(){gl_FragColor=vec4(texture2D(a,vUv*s).rgb,k);}',{a:{value:null},s:{value:new THREE.Vector2()},k:{value:.3}},{transparent:true}); let rl=null,pn=0;
export function drawPart(scene,cam,[x,y,w,h],mix=.3){
  const d=view.dpr,X=Math.round(x*d),Y=Math.round(y*d),W=Math.min(Math.round(w*d),view.pw-X),H=Math.min(Math.round(h*d),view.ph-Y); if(!rl||rl.width<W||rl.height<H){ const a=Math.max(W,rl?rl.width:0),b=Math.max(H,rl?rl.height:0); if(rl)rl.dispose(); rl=mkRT(a,b,{samples:4,depthBuffer:true,resolveDepthBuffer:false,type:'UNSIGNED_INT_2_10_10_10_REV',internalFormat:'RGB10_A2'}) }
  const n=1+pn++%16; cam.setViewOffset(view.pw,view.ph,(cam.userData.ox||0)*d+X+halton(n,2)-.5,(cam.userData.oy||0)*d+Y+halton(n,3)-.5,W,H); rl.viewport.set(0,0,W,H); rl.scissor.copy(rl.viewport); rl.scissorTest=true; uEnc.value=1; R.setRenderTarget(rl); R.clear(); R.render(scene,cam); uEnc.value=0;
  const t=acc[1],ac=R.autoClear; t.viewport.set(X,view.ph-Y-H,W,H); mPart.uniforms.a.value=rl.texture; mPart.uniforms.s.value.set(W/rl.width,H/rl.height); mPart.uniforms.k.value=mix; R.autoClear=false; pass(mPart,t); R.autoClear=ac; t.viewport.set(0,0,view.pw,view.ph); present(t) }
export function halton(i,b){let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r}

/** watches how long frames take while something moves and trades pixels for time; the resting picture is always full size.
 *  A step down has to pay off: when the machine is busy with something else, fewer pixels do not help, and the full picture comes back */
const pace={base:1/60,n:0,ema:0,slow:0,fast:0,trial:0,hold:0,ref:0,from:1,wait:150},LV=[1,.86,.7,.58];
export function pacing(dt,moving){
  if(dt<=0||dt>.2)return; if(!moving){ pace.n=0; pace.base=pace.seen?Math.min(pace.base*1.0005,Math.max(1/240,dt)):dt; pace.seen=1; return } if(++pace.n<4)return;
  pace.ema=pace.ema?pace.ema*.88+dt*.12:dt; const b=Math.max(pace.base,1/121),i=LV.indexOf(view.k); if(pace.hold>0)pace.hold--;
  if(pace.trial){ if(++pace.trial>26){ pace.trial=0; if(pace.ema>pace.ref*.9){ view.k=pace.from; pace.hold=700 } } return }
  if(pace.ema>b*1.45){ pace.fast=0; if(++pace.slow>9&&!pace.hold&&i<LV.length-1){ pace.slow=0; pace.ref=pace.ema; pace.from=view.k; pace.trial=1; if(i>0)pace.wait=Math.min(1200,pace.wait*2); view.k=LV[i?i+1:2] } }
  else { pace.slow=Math.max(0,pace.slow-1); if(pace.ema<b*1.12&&i>0){ if(++pace.fast>pace.wait){ view.k=LV[i-1]; pace.fast=0 } } else pace.fast=0 } }
