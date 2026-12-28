import * as THREE from 'three';
export { THREE };
export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x, lerp=(a,b,t)=>a+(b-a)*t, ss=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t)}, inv=(a,b,x)=>clamp((x-a)/(b-a));
export const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2, easeO=t=>1-Math.pow(1-t,3);
export function rnd(seed){let a=seed>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}

/* ── assets: in the shipped file they sit in the page as base64 text, in development they are fetched ── */
const DEV=!document.getElementById('a:index');
export async function bytes(name){
  const e=document.getElementById('a:'+name);
  if(e){ const s=e.textContent; e.textContent=''; if(Uint8Array.fromBase64) return Uint8Array.fromBase64(s); const b=atob(s),u=new Uint8Array(b.length); for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i); return u; }
  if(!DEV) throw new Error('no asset '+name);
  return new Uint8Array(await (await fetch('assets/'+name)).arrayBuffer());
}
export async function tex(name,o={}){
  const b=await bytes(name), im=await createImageBitmap(new Blob([b],{type:name.endsWith('avif')?'image/avif':'image/webp'}),{premultiplyAlpha:'none',colorSpaceConversion:'none'});
  const t=new THREE.Texture(im); t.flipY=false; t.colorSpace=o.srgb?THREE.SRGBColorSpace:THREE.NoColorSpace; t.wrapS=o.ws||THREE.RepeatWrapping; t.wrapT=o.wt||THREE.RepeatWrapping;
  t.generateMipmaps=true; t.minFilter=THREE.LinearMipmapLinearFilter; t.anisotropy=o.an||8; t.needsUpdate=true; t.onUpdate=()=>{ im.close&&im.close(); t.onUpdate=null }; return t;
}

/* ── renderer: everything goes to a half-float multisampled target, then one pass to the page ── */
export const canvas=document.getElementById('gl');
export const R=new THREE.WebGLRenderer({canvas,antialias:false,alpha:true,depth:false,stencil:false,premultipliedAlpha:true,powerPreference:'high-performance'});
R.outputColorSpace=THREE.LinearSRGBColorSpace; R.toneMapping=THREE.NoToneMapping; R.autoClear=false; R.setClearColor(0,0); R.shadowMap.enabled=true; R.shadowMap.type=THREE.PCFShadowMap; R.shadowMap.autoUpdate=false; R.info.autoReset=false;
export const V={w:0,h:0,dpr:1,W:0,H:0};
const mk=(s)=>new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,format:THREE.RGBAFormat,samples:s,depthBuffer:s>=0,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,generateMipmaps:false});
export let rt=mk(4), acc=[mk(0),mk(0)]; acc.forEach(a=>a.depthBuffer=false); let ai=0;
const tri=new THREE.BufferGeometry(); tri.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3));
const qcam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
export class Pass{ constructor(fs,u={},o={}){ this.m=new THREE.RawShaderMaterial({glslVersion:THREE.GLSL3,uniforms:u,depthTest:false,depthWrite:false,vertexShader:'in vec3 position;out vec2 v;void main(){v=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'precision highp float;precision highp int;in vec2 v;out vec4 o;\n'+fs,...o}); this.s=new THREE.Scene(); const q=new THREE.Mesh(tri,this.m); q.frustumCulled=false; this.s.add(q);} 
  run(t){ R.setRenderTarget(t); R.render(this.s,qcam);} get u(){return this.m.uniforms} }
export const AGX=`
vec3 agxC(vec3 x){vec3 x2=x*x,x4=x2*x2;return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232;}
vec3 agx(vec3 c){
 const mat3 A=mat3(vec3(.6274,.0691,.0164),vec3(.3293,.9195,.0880),vec3(.0433,.0113,.8956));const mat3 B=mat3(vec3(1.6605,-.1246,-.0182),vec3(-.5876,1.1329,-.1006),vec3(-.0728,-.0083,1.1187));
 const mat3 I=mat3(vec3(.856627153315983,.137318972929847,.11189821299995),vec3(.0951212405381588,.761241990602591,.0767994186031903),vec3(.0482516061458583,.101439036467562,.811302368396859));
 const mat3 O=mat3(vec3(1.1271005818144368,-.1413297634984383,-.14132976349843826),vec3(-.11060664309660323,1.157823702216272,-.11060664309660294),vec3(-.016493938717834573,-.016493938717834257,1.2519364065950405));
 c=I*(A*c);c=clamp((log2(max(c,1e-10))+12.47393)/(4.026069+12.47393),0.,1.);c=O*agxC(c);c=max(vec3(0.),c);c=pow(c,vec3(1.13));c=max(vec3(0.),mix(vec3(dot(c,vec3(.2126,.7152,.0722))),c,1.17));c=pow(c,vec3(2.2));return clamp(B*c,0.,1.);}
vec3 toS(vec3 c){return mix(c*12.92,1.055*pow(max(c,1e-6),vec3(1./2.4))-.055,step(.0031308,c));}`;
export const S={v:.86}; /* render scale while something moves */
const addP=new Pass('uniform sampler2D a,b;uniform float k;void main(){vec4 c=texture(b,v);c.rgb=min(c.rgb,vec3(24.)*max(c.a,.001));o=mix(texture(a,v),c,k);}',{a:{value:null},b:{value:null},k:{value:1}});
const outP=new Pass(AGX+`uniform sampler2D a;uniform float ex,sc;uniform vec2 px;
vec4 tk(vec2 u){vec4 c=texture(a,clamp(u,px,vec2(sc)-px));c.rgb/=1.+max(c.r,max(c.g,c.b));return c;}
vec4 up(vec2 uv){vec2 z=.5/px,p=uv*z,c=floor(p-.5)+.5,f=p-c,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w=w1+w2,m=(c+w2/w)/z,l=(c-1.)/z,h=(c+2.)/z;
 float a0=w.x*w0.y,a1=w0.x*w.y,a2=w.x*w.y,a3=w3.x*w.y,a4=w.x*w3.y;vec4 r=(tk(vec2(m.x,l.y))*a0+tk(vec2(l.x,m.y))*a1+tk(m)*a2+tk(vec2(h.x,m.y))*a3+tk(vec2(m.x,h.y))*a4)/(a0+a1+a2+a3+a4);r=clamp(r,vec4(0.),vec4(.97,.97,.97,1.));r.rgb/=1.-max(r.r,max(r.g,r.b));return r;}
void main(){vec4 c=sc<.999?up(v*sc):texture(a,min(v*sc,vec2(sc)-px));if(c.a<.0005){o=vec4(0.);return;}vec3 r=c.rgb/c.a;r=toS(agx(r*ex));
 float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));r+=(n-.5)/255.;float A=c.a<.998?clamp(c.a+(n-.5)*1.4/255.,0.,1.):1.;o=vec4(clamp(r,0.,1.)*A,A);}`,{a:{value:null},ex:{value:1},sc:{value:1},px:{value:new THREE.Vector2()}});
export const exposure=outP.u.ex;
export const vp=moving=>{ const k=moving?S.v:1; rt.viewport.set(0,0,Math.round(V.W*k),Math.round(V.H*k)); rt.scissor.copy(rt.viewport); rt.scissorTest=k<1; };
export function resize(w,h,dpr){ V.w=w;V.h=h;V.dpr=dpr;V.W=Math.round(w*dpr);V.H=Math.round(h*dpr); R.setPixelRatio(1); R.setSize(V.W,V.H,false); rt.setSize(V.W,V.H); acc.forEach(a=>a.setSize(V.W,V.H)); }
export function setSamples(n){ if(rt.samples===n)return; rt.dispose(); rt=mk(n); rt.setSize(V.W,V.H); }
let n=0, was=false; export const accN=()=>n; export const resetAcc=()=>{n=0};
/* moving: straight to the page. soft: the camera stands, only water, dew or leaves stir, so frames run into each other and edges stay clean. still: a plain average */
const cpP=new Pass('uniform sampler2D a;void main(){o=texture(a,v);}',{a:{value:null}});
/* over: what moves too fast to be blended with older frames, drawn on top of them. the depth of the scene is still in the buffer */
export function present(moving,soft,dt=.016,over){
  outP.u.px.value.set(.5/V.W,.5/V.H); if(moving){ n=0; was=false; outP.u.sc.value=S.v; outP.u.a.value=rt.texture; outP.run(null); return; } outP.u.sc.value=1;
  addP.u.a.value=acc[ai].texture; addP.u.b.value=rt.texture; if(was&&!soft) n=Math.min(n,5); was=!!soft; addP.u.k.value=soft?Math.max(1/(n+1),clamp(dt*8.4,.13,.6)):1/(n+1); ai^=1; addP.run(acc[ai]); n++; let t=acc[ai].texture; if(over){ cpP.u.a.value=t; cpP.run(rt); over(); t=rt.texture; } outP.u.a.value=t; outP.run(null);
}
const hal=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
export function jitter(cam,i,ap=0,F=100){ /* sub-pixel shift, plus a walk over the lens: the plane at distance F stays put */
  cam.updateProjectionMatrix(); const e=cam.projectionMatrix.elements; cam.userData.lens=[0,0]; cam.userData.sx=cam.userData.sy=0;
  if(i>0){ e[8]+=(hal(i,2)-.5)*2/V.W; e[9]+=(hal(i,3)-.5)*2/V.H; cam.userData.sx=(hal(i,2)-.5)*2/V.W; cam.userData.sy=(hal(i,3)-.5)*2/V.H; if(ap>0){ const r=Math.sqrt(hal(i,5))*ap,a=hal(i,7)*6.2832,dx=r*Math.cos(a),dy=r*Math.sin(a); cam.translateX(dx); cam.translateY(dy); cam.updateMatrixWorld(true); e[8]-=dx*e[0]/F; e[9]-=dy*e[5]/F; cam.userData.lens=[dx,dy]; } }
  cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
}
