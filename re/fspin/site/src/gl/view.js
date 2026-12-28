import * as THREE from 'three'; import {rt,Pass} from './prep.js'; import {U} from './mat.js'; import {lod} from './pit.js';
/* Two layers: scenery without samples, objects with four samples inside their own box; one pass puts them on the page.
   A moving page draws one frame per tick, a still page gathers 20 shifted frames and stops. */
const hal=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
export class View{
  constructor(R){this.R=R;this.stages=[];this.still=0;this.N=20;this.samples=4;this.pr=1;this.ms=.86;this.bs=1;this.fs=1;this.box=new THREE.Vector4();
    const gl=R.getContext(),b=gl.blitFramebuffer.bind(gl);this.clip=null;gl.blitFramebuffer=(...a)=>{const c=this.clip;if(!c||a[2]!==this.w||a[3]!==this.h)return b(...a);if(c[2]>c[0]&&c[3]>c[1])b(c[0],c[1],c[2],c[3],c[0],c[1],c[2],c[3],a[8],a[9])};
    const mixS='vec3 mixed(){vec3 c=texture(a,vU*sc.xy).rgb;vec2 e=gl_FragCoord.xy*sc.zw;if(e.x>=r.x&&e.y>=r.y&&e.x<r.z&&e.y<r.w){vec4 d=sc.z>.999?texelFetch(b,ivec2(gl_FragCoord.xy),0):texture(b,clamp(e,r.xy+.5,r.zw-.5)/vec2(textureSize(b,0)));c=c*(1.-d.a)+d.rgb;}for(int i=0;i<8;i++){vec4 g=gl[i];if(g.w<=0.)continue;vec2 q=(gl_FragCoord.xy-g.xy)/g.z;float d=dot(q,q);if(d<166.)c+=(1.-c)*g.w*gc[i]*(.34*exp(-d*.55)+.10/(1.+d*.42)*max(0.,1.-d*.006));}return c;}';
    const u={a:{value:null},b:{value:null},r:{value:this.box},sc:{value:new THREE.Vector4(1,1,1,1)},gl:{value:Array.from({length:8},()=>new THREE.Vector4())},gc:{value:Array.from({length:8},()=>new THREE.Vector3(1,.12,.06))}};this.u=u;const head='uniform sampler2D a,b;uniform vec4 r,sc;uniform vec4 gl[8];uniform vec3 gc[8];'+mixS;
    this.live=new Pass(head+'float n(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}void main(){o=vec4(mixed()+(n(gl_FragCoord.xy)-.5)/255.,1.);}',u);
    this.add=new Pass(head+'uniform float k;void main(){o=vec4(mixed(),k);}',{...u,k:{value:1}},{transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.SrcAlphaFactor,blendDst:THREE.OneMinusSrcAlphaFactor,blendSrcAlpha:THREE.OneFactor,blendDstAlpha:THREE.ZeroFactor});
    this.show=new Pass('uniform sampler2D a;float n(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}void main(){o=vec4(texture(a,vU).rgb+(n(gl_FragCoord.xy)-.5)/255.,1.);}',{a:{value:null}});
    this.cx={R,view:this,jit:[0,0],glow:[]}}
  size(W,H,pr){this.W=W;this.H=H;this.pr=pr;const w=Math.round(W*pr),h=Math.round(H*pr);if(w===this.w&&h===this.h&&this.bg&&this.bg.fgS===this.samples)return;this.w=w;this.h=h;this.R.setPixelRatio(1);this.R.setSize(w,h,false);
    for(const k of['bg','fg','rf','ac'])this[k]?.dispose();this.bg=rt(w,h,{depth:true});this.bg.fgS=this.samples;this.fg=rt(w,h,{depth:true,samples:this.samples});this.rf=rt(w>>2,h>>2,{type:THREE.HalfFloatType,mip:true,depth:true});this.ac=rt(w,h,{type:THREE.HalfFloatType});this.u.a.value=this.bg.texture;this.u.b.value=this.fg.texture;this.show.u.a.value=this.ac.texture;this.dirtyAll=true}
  // point a target at a stage: x,y,w,h in css pixels from the top left of the window
  aimAt(t,q){const k=t===this.fg?this.fs:t===this.rf?this.bs*.25:this.bs,p=this.pr*k,H=t.height,V=Math.round(this.h*k),x=Math.round(q.x*p),y=Math.round(V-(q.y+q.h)*p),w=Math.round(q.w*p),h=Math.round(q.h*p);t.viewport.set(x,y,w,h);const c=q.clip||q,y0=Math.max(0,Math.round(V-(c.y+c.h)*p)),y1=Math.min(V,Math.round(V-c.y*p));t.scissor.set(0,y0,t.width,Math.max(0,y1-y0));t.scissorTest=true}
  fgBox(b){if(!b)return;const B=this.box,p=this.pr*this.fs,fw=Math.round(this.w*this.fs),fh=Math.round(this.h*this.fs);const x0=Math.max(0,Math.floor(b[0]*p)-3),x1=Math.min(fw,Math.ceil(b[2]*p)+3),y0=Math.max(0,fh-Math.ceil(b[3]*p)-3),y1=Math.min(fh,fh-Math.floor(b[1]*p)+3);if(x1<=x0||y1<=y0)return;if(B.z<=B.x)B.set(x0,y0,x1,y1);else B.set(Math.min(B.x,x0),Math.min(B.y,y0),Math.max(B.z,x1),Math.max(B.w,y1))}
  frame(jit,keep,ms=1){const{R,cx}=this;ms=Math.round(this.h*ms)/this.h;this.fs=ms;if(!keep)this.bs=ms;this.u.sc.value.set(this.bs,this.bs,ms,ms);cx.jit=jit;cx.glow.length=0;cx.keep=keep;this.box.set(0,0,0,0);const v=this.stages.filter(s=>s.vis&&s.ready);
    for(const s of v)s.box&&this.fgBox(s.box(cx));const B=this.box;this.clip=[B.x,B.y,B.z,B.w];
    if(!keep){R.setClearColor(0,1);this.bg.scissorTest=false;this.bg.viewport.set(0,0,this.w,this.h);R.setRenderTarget(this.bg);R.clear()}
    R.setClearColor(0,0);if(B.z>B.x){this.fg.viewport.set(0,0,this.w,this.h);this.fg.scissor.set(B.x,B.y,B.z-B.x,B.w-B.y);this.fg.scissorTest=true;R.setRenderTarget(this.fg);R.clear()}
    for(const s of v)s.draw(cx);this.clip=null;const g=this.u.gl.value,c=this.u.gc.value;for(let i=0;i<8;i++){const q=cx.glow[i];q?(g[i].set(q[0]*this.pr,this.h-q[1]*this.pr,q[2]*this.pr,q[3]),q[4]&&c[i].set(...q[4])):g[i].set(0,0,1,0)}}
  render(moving,keep,fast=true){lod(moving&&fast?1:0);if(moving){this.frame([0,0],keep&&!this.dirtyAll,fast?this.ms:Math.max(this.ms,.85));this.live.run(this.R,null);this.still=0;this.dirtyAll=false;return true}
    if(this.still>=this.N)return false;const k=this.still++;this.frame(k?[hal(k,2)-.5,hal(k,3)-.5]:[0,0],false);this.add.u.k.value=1/(k+1);this.add.run(this.R,this.ac);this.show.run(this.R,null);return true}
}
// screen box of a set of world boxes, css pixels
const v=new THREE.Vector4();
export function boxOf(cam,list,q,pad=0){let a=1e9,b=1e9,c=-1e9,d=-1e9;const m=new THREE.Matrix4().multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);for(const s of list)for(let i=0;i<8;i++){v.set(i&1?s[3]:s[0],i&2?s[4]:s[1],i&4?s[5]:s[2],1).applyMatrix4(m);const w=Math.max(v.w,.02),x=q.x+(v.x/w*.5+.5)*q.w,y=q.y+(.5-v.y/w*.5)*q.h;a=Math.min(a,x);c=Math.max(c,x);b=Math.min(b,y);d=Math.max(d,y)}
  const cl=q.clip||q;return[Math.max(a-pad,q.x),Math.max(b-pad,cl.y),Math.min(c+pad,q.x+q.w),Math.min(d+pad,cl.y+cl.h)]}
export function project(cam,p,q){v.set(p.x,p.y,p.z,1).applyMatrix4(cam.matrixWorldInverse).applyMatrix4(cam.projectionMatrix);return[q.x+(v.x/v.w*.5+.5)*q.w,q.y+(.5-v.y/v.w*.5)*q.h,v.w]}
