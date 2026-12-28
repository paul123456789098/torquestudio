// Renderer, targets, tone curve, progressive picture at rest
import * as THREE from 'three';
import {U,LIGHT} from './jewel.js';
export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,mix=(a,b,t)=>a+(b-a)*t,seg=(p,a,b)=>clamp((p-a)/(b-a)),smooth=t=>t*t*(3-2*t),easeOut=(t,k=3)=>1-Math.pow(1-t,k),easeIn=(t,k=3)=>Math.pow(t,k),easeIO=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
// height of the page window with the browser bar folded: does not change while scrolling
export const viewH=()=>{const p=document.getElementById('vh');return p&&p.offsetHeight||innerHeight;};
export const halton=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b);}return r;};
const VQ='out vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,1.,1.);}';
const HF=THREE.HalfFloatType;
export function createStage(canvas,opt={}){
  const gl=new THREE.WebGLRenderer({canvas,antialias:false,alpha:false,depth:false,stencil:false,powerPreference:'high-performance',preserveDrawingBuffer:!!opt.keep});
  gl.setPixelRatio(1);gl.outputColorSpace=THREE.LinearSRGBColorSpace;gl.autoClear=false;gl.info.autoReset=false;
  const S={gl,W:0,H:0,dprRest:1,dprMove:1,jit:[0,0],n:0,rest:false,k:1,pw:1,ph:1};
  const qs=new THREE.Scene(),qc=new THREE.Camera(),quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2));quad.frustumCulled=false;qs.add(quad);
  S.pass=(m,t,clear=false)=>{quad.material=m;gl.setRenderTarget(t);if(clear)gl.clear();gl.render(qs,qc);};
  S.quadMat=(fs,uniforms={},o={})=>new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,depthTest:false,depthWrite:false,vertexShader:VQ,fragmentShader:'precision highp float;in vec2 v;out vec4 o;'+fs,uniforms,...o});
  S.backdrop=m=>{m.fragmentShader=m.fragmentShader.replace(/o=vec4\(c,1\.\);\}\s*$/,'c*=1.+(hash12(gl_FragCoord.xy+uJit*61.)-.5)*.045;o=vec4(c,1.);}');m.depthTest=true;m.depthFunc=THREE.LessEqualDepth;const q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m);q.frustumCulled=false;q.renderOrder=2;q.matrixAutoUpdate=false;return q;};
  const mk=(w,h,o={})=>new THREE.WebGLRenderTarget(Math.max(1,w|0),Math.max(1,h|0),{type:HF,depthBuffer:false,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,...o});
  let T={};
  // the compact float format is not a render target everywhere
  const FM=(()=>{const f={format:THREE.RGBFormat,type:THREE.UnsignedInt101111Type},t=new THREE.WebGLRenderTarget(4,4,{samples:4,depthBuffer:true,...f}),c=gl.getContext();let ok=false;try{gl.setRenderTarget(t);ok=c.checkFramebufferStatus(c.FRAMEBUFFER)===c.FRAMEBUFFER_COMPLETE;}catch(e){}gl.setRenderTarget(null);t.dispose();return ok?f:{};})();
  S.size=()=>{
    const W=S.W=innerWidth,H=S.H=viewH();const ph=W<700&&W<H,d=Math.min(opt.dpr||devicePixelRatio||1,ph?2.5:2);S.dprRest=d;S.dprMove=opt.move||Math.min(d,ph?1.8:1.4);
    gl.setSize(Math.round(W*d),Math.round(H*d),false);canvas.style.width=W+'px';canvas.style.height=H+'px';alloc();};
  const alloc=()=>{Object.values(T).forEach(t=>t&&t.dispose());const W=S.W,H=S.H,m=S.dprMove,r=S.dprRest;
    T={ms:mk(W*m,H*m,{samples:4,depthBuffer:true,resolveDepthBuffer:false,...FM}),rs:mk(W*r,H*r,{depthBuffer:true}),acc:mk(W*r,H*r),b1:mk(W/4*m,H/4*m),b2:mk(W/4*m,H/4*m),b3:mk(W/8*m,H/8*m),b4:mk(W/8*m,H/8*m),b5:mk(W/16*m,H/16*m),b6:mk(W/16*m,H/16*m),mir:mk(W*m/2,H*m/2,{depthBuffer:true,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter})};S.T=T;};
  // active part of a target; horizontal band of the window in CSS px, everything outside is left alone
  S.region=(rt,y0=0,y1=S.H)=>{const w=S.pw,h=S.ph,k=h/S.H,a=Math.max(0,Math.floor(h-y1*k)),b=Math.min(h,Math.ceil(h-y0*k));rt.viewport.set(0,0,w,h);rt.scissor.set(0,a,w,Math.max(0,b-a));rt.scissorTest=true;};
  const shM2=S.quadMat('uniform float y,k,a;void main(){float d=y-gl_FragCoord.y;if(d<0.)discard;o=vec4(0.,0.,0.,a*exp(-d*k)*(.55+.45*exp(-d*k*3.)));}',{y:{value:0},k:{value:.01},a:{value:.9}},{transparent:true,blending:THREE.NormalBlending});
  S.shade=(rt,y,len=90,a=.92)=>{const q=S.ph/S.H;shM2.uniforms.y.value=S.ph-y*q;shM2.uniforms.k.value=1/(len*q);shM2.uniforms.a.value=a;S.pass(shM2,rt);};
  // ---------- light rigs
  const _u=new THREE.Vector3(),_v=new THREE.Vector3(),_n=new THREE.Vector3();
  S.rig=(lamps,mirror=1)=>{U.uNR.value=lamps.length;lamps.forEach((l,i)=>{_u.set(l.u.x,l.u.y*mirror,l.u.z);_v.set(l.v.x,l.v.y*mirror,l.v.z).multiplyScalar(mirror);const hu=_u.length(),hv=_v.length();_n.crossVectors(_u,_v).normalize();U.uRC.value[i].set(l.c[0],l.c[1]*mirror,l.c[2]);U.uRU.value[i].set(_u.x/(hu*hu),_u.y/(hu*hu),_u.z/(hu*hu),1/hu);U.uRV.value[i].set(_v.x/(hv*hv),_v.y/(hv*hv),_v.z/(hv*hv),1/hv);U.uRN.value[i].set(_n.x,_n.y,_n.z,4*hu*hv);U.uRE.value[i].set(l.e[0]*l.k,l.e[1]*l.k,l.e[2]*l.k);});};
  S.lamp=(c,t,w,h,e)=>{const n=new THREE.Vector3(...t).sub(new THREE.Vector3(...c)).normalize(),up=Math.abs(n.y)>.985?new THREE.Vector3(0,0,1):new THREE.Vector3(0,1,0),u=new THREE.Vector3().crossVectors(up,n).normalize(),v=new THREE.Vector3().crossVectors(n,u);return{c,u:u.multiplyScalar(w/2),v:v.multiplyScalar(h/2),e,k:1};};
  // ---------- room cube
  S.room=(fs)=>{const s=new THREE.Scene(),m=new THREE.Mesh(new THREE.SphereGeometry(20,64,32),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 d;void main(){vec3 n=normalize(d);vec3 c;'+fs+'gl_FragColor=vec4(c,1.);}'}));s.add(m);const p=new THREE.PMREMGenerator(gl),t=p.fromScene(s,0,.1,50).texture;p.dispose();m.geometry.dispose();m.material.dispose();return t;};
  S.setRoom=(t,k=1)=>{U.uEnv.value=t;U.uEnvTex.value.z=t.mipmaps.length-1;U.uEnvI.value=k;};
  S.level=(objs,l)=>{for(const o of objs){const g=o.userData.g;if(g)o.geometry=g[Math.min(l,g.length-1)];}};
  // ---------- soft shadow of the key lamp
  const shT=new THREE.WebGLRenderTarget(2048,2048,{depthTexture:new THREE.DepthTexture(2048,2048,THREE.FloatType),colorSpace:THREE.NoColorSpace}),shC=new THREE.PerspectiveCamera(48,1,1,14),shM=new THREE.MeshBasicMaterial({side:THREE.DoubleSide,colorWrite:false});U.uShT.value=shT.depthTexture;
  S.shadow=(scene,l,at,fov,n,hide)=>{const a=n?halton(n+1,5)*2-1:0,b=n?halton(n+1,7)*2-1:0;shC.fov=fov;shC.updateProjectionMatrix();shC.position.set(...l.c).addScaledVector(l.u,a*.92).addScaledVector(l.v,b*.92);shC.lookAt(...at);shC.updateMatrixWorld();U.uShM.value.multiplyMatrices(shC.projectionMatrix,shC.matrixWorldInverse);
    const vis=[];hide&&hide.forEach(o=>{vis.push(o.visible);o.visible=false;});scene.overrideMaterial=shM;gl.setRenderTarget(shT);gl.clear();gl.render(scene,shC);scene.overrideMaterial=null;hide&&hide.forEach((o,i)=>o.visible=vis[i]);};
  // ---------- final picture
  const down=S.quadMat('uniform sampler2D t;uniform vec2 px;uniform float th;uniform vec4 kk;void main(){vec2 v0=min(v*kk.xy,kk.xy-kk.zw);vec3 c=vec3(0.);float w=0.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 q=vec2(x,y);float k=(2.-abs(q.x))*(2.-abs(q.y));vec3 s=min(texture(t,min(v0+q*px,kk.xy-kk.zw)).rgb,vec3(40.));float l=max(s.r,max(s.g,s.b));k*=1./(1.+l*.25);c+=s*max(l-th,0.)/max(l,1e-4)*k;w+=k;}o=vec4(c/w,1.);}',{t:{value:null},px:{value:new THREE.Vector2()},th:{value:0},kk:{value:new THREE.Vector4(1,1,0,0)}});
  const blur=S.quadMat('uniform sampler2D t;uniform vec2 d;void main(){vec3 c=texture(t,v).rgb*.227027;c+=(texture(t,v+d*1.3846).rgb+texture(t,v-d*1.3846).rgb)*.316216;c+=(texture(t,v+d*3.2308).rgb+texture(t,v-d*3.2308).rgb)*.070270;o=vec4(c,1.);}',{t:{value:null},d:{value:new THREE.Vector2()}});
  const out=S.quadMat(`uniform vec4 kk;uniform sampler2D t,b1,b2,b3;uniform float bloom,flash;uniform vec3 flashC;uniform vec4 rays;uniform float ev;
    vec3 agxC(vec3 x){vec3 x2=x*x,x4=x2*x2;return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232;}
    vec3 agx(vec3 c){const mat3 A=mat3(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104);
      const mat3 I=mat3(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116);
      c=A*c;c=clamp((log2(max(c,1e-10))+12.47393)/(4.026069+12.47393),0.,1.);c=agxC(c);float l=dot(c,vec3(.2126,.7152,.0722));c=pow(max(c,0.),vec3(1.13));c=l+(c-l)*1.42;return clamp(I*c,0.,1.);}
    void main(){vec3 c=texture(t,min(v*kk.xy,kk.xy-kk.zw)).rgb;
      vec3 b=texture(b1,v).rgb*.5+texture(b2,v).rgb*.32+texture(b3,v).rgb*.3;
      if(rays.z>0.){vec2 d=(rays.xy-v);vec3 r=vec3(0.);float h=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));for(int i=0;i<20;i++){float k=(float(i)+h)/20.;r+=texture(b1,v+d*k*.72).rgb*(1.-k)*(1.-k);}c+=r/20.*rays.z*5.;}
      c+=b*bloom;if(flash>.001){vec2 sz=vec2(textureSize(t,0)),q=(v-rays.xy)*vec2(sz.x/sz.y,1.)*(sz.x<sz.y?1.9:1.);float d2=dot(q,q);c+=mix(vec3(1.,.085,.055),flashC,exp(-d2*2.6))*flash*(.55+1.9*exp(-d2*3.4));}c=agx(c*ev);float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));o=vec4(c+(n-.5)/255.,1.);}`,
    {kk:{value:new THREE.Vector4(1,1,0,0)},t:{value:null},b1:{value:null},b2:{value:null},b3:{value:null},bloom:{value:.28},flash:{value:0},flashC:{value:new THREE.Vector3(1,.66,.36)},rays:{value:new THREE.Vector4()},ev:{value:1}});
  S.out=out.uniforms;
  const add=S.quadMat('uniform sampler2D t;uniform float k;void main(){vec3 c=texture(t,v).rgb;if(!(c.r>=0.&&c.r<1e4&&c.g>=0.&&c.g<1e4&&c.b>=0.&&c.b<1e4))c=vec3(0.);o=vec4(c,k);}',{t:{value:null},k:{value:1}},{transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.SrcAlphaFactor,blendDst:THREE.OneMinusSrcAlphaFactor,blendEquation:THREE.AddEquation});
  const present=(tex,kx=1,ky=1)=>{const w=tex.image.width,h=tex.image.height;for(const m of[down,out])m.uniforms.kk.value.set(kx,ky,.5/w,.5/h);down.uniforms.th.value=S.th||1.15;down.uniforms.t.value=tex;down.uniforms.px.value.set(1.4/w,1.4/h);S.pass(down,T.b1);
    const bl=(a,b)=>{blur.uniforms.t.value=a.texture;blur.uniforms.d.value.set(1/a.width,0);S.pass(blur,b);blur.uniforms.t.value=b.texture;blur.uniforms.d.value.set(0,1/a.height);S.pass(blur,a);};
    bl(T.b1,T.b2);down.uniforms.th.value=0;down.uniforms.kk.value.set(1,1,0,0);down.uniforms.t.value=T.b1.texture;down.uniforms.px.value.set(1/T.b1.width,1/T.b1.height);S.pass(down,T.b3);bl(T.b3,T.b4);down.uniforms.t.value=T.b3.texture;down.uniforms.px.value.set(1/T.b3.width,1/T.b3.height);S.pass(down,T.b5);bl(T.b5,T.b6);bl(T.b5,T.b6);
    out.uniforms.t.value=tex;out.uniforms.b1.value=T.b1.texture;out.uniforms.b2.value=T.b3.texture;out.uniforms.b3.value=T.b5.texture;S.pass(out,null);};
  // draw(rt,k) renders all visible scenes into the bound target
  S.frameMove=draw=>{S.n=0;S.rest=false;U.uLo.value=1;S.jit=[0,0];S.pw=Math.round(T.ms.width*S.k);S.ph=Math.round(T.ms.height*S.k);U.uJit.value.set(0,0);gl.info.reset();S.region(T.ms);gl.setRenderTarget(T.ms);gl.clear();draw(T.ms,0);const c=gl.getContext();c.invalidateFramebuffer(c.DRAW_FRAMEBUFFER,[c.DEPTH_ATTACHMENT]);present(T.ms.texture,S.pw/T.ms.width,S.ph/T.ms.height);};
  S.frameRest=(draw,show)=>{const n=S.n++;S.rest=true;U.uLo.value=0;S.pw=T.rs.width;S.ph=T.rs.height;S.jit=[halton(n+1,2)-.5,halton(n+1,3)-.5];U.uJit.value.set(halton(n+1,11),halton(n+1,13));gl.info.reset();S.region(T.rs);gl.setRenderTarget(T.rs);gl.clear();draw(T.rs,n+1);S.region(T.rs);add.uniforms.t.value=T.rs.texture;add.uniforms.k.value=1/(n+1);S.pass(add,T.acc,n===0);if(show)present(T.acc.texture,1,1);};
  return S;
}
