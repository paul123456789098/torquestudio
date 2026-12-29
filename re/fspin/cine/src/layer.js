import {gl,Prog,rt,into,quad,free,tex} from './gl.js'; import {bitmap} from './assets.js';
/* One thing or one place, filmed once for every lamp: grey pictures, the colour they share, and where it ends. Light adds up. */
const MIX=`in vec2 vU;out vec4 o;uniform sampler2D a,t,m;uniform vec3 c;uniform float s,tn,al;void main(){vec2 u=vec2(vU.x,1.-vU.y);vec3 v=pow(tn>1.5?texture(a,u).rgb:texture(a,u).rrr,vec3(2.2))*s;o=vec4(v*c*(tn>.5&&tn<1.5?texture(t,u).rgb:vec3(1.)),al*texture(m,u).r);}`;
let P=null,one=null;const white=()=>one||=tex(new Uint8Array([255,255,255,255]),{w:1,h:1});
/* up to four grey pictures of one size become the channels of one: a graphics chip may only offer sixteen textures to a shader */
const JN=`in vec2 vU;out vec4 o;uniform sampler2D a;void main(){o=vec4(texture(a,vU).r);}`;let J4=null;
export const join=L=>{const a=L.find(Boolean),o=rt(a.w,a.h,'rgba8');J4||=new Prog(JN);into(o);gl.disable(gl.BLEND);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);L.forEach((t,i)=>{if(!t)return;gl.colorMask(i===0,i===1,i===2,i===3);J4.use({a:t});quad()});gl.colorMask(true,true,true,true);gl.bindFramebuffer(gl.FRAMEBUFFER,null);return o};
/* where one set ends and the next begins the light falls away: from black at height a to full light at height b */
const DM=`in vec2 vU;out vec4 o;uniform vec4 q;uniform vec2 e;void main(){float y=(q.w-gl_FragCoord.y)*q.z,k=clamp((y-e.x)/(e.y-e.x),0.,1.);o=vec4(vec3(k*k*(3.-2.*k)),1.);}`;let D4=null;
export const dim=(cx,a,b)=>{D4||=new Prog(DM);gl.enable(gl.BLEND);gl.blendFunc(gl.ZERO,gl.SRC_COLOR);D4.use({q:[0,0,1/cx.sc,cx.qh],e:[a,b]});quad();gl.disable(gl.BLEND)};
/* a flag in front of the lamps: the side where the words stand is kept in shade, k of the light is left at x0, all of it at x1 */
const FL=`in vec2 vU;out vec4 o;uniform vec4 e;void main(){float t=clamp((gl_FragCoord.x*e.w-e.x)/(e.y-e.x),0.,1.);o=vec4(vec3(mix(e.z,1.,t*t*(3.-2.*t))),1.);}`;let F4=null;
export const flag=(cx,x0,x1,k)=>{F4||=new Prog(FL);gl.enable(gl.BLEND);gl.blendFunc(gl.ZERO,gl.SRC_COLOR);F4.use({e:[x0,x1,k,1/cx.sc]});quad();gl.disable(gl.BLEND)};
/* the same from top to bottom, for words that stand on a picture: at y0 all of the light, from y1 on k of it */
const SH=`in vec2 vU;out vec4 o;uniform vec4 q;uniform vec3 e;void main(){float y=(q.w-gl_FragCoord.y)*q.z,t=clamp((y-e.x)/(e.y-e.x),0.,1.);o=vec4(vec3(mix(1.,e.z,t*t*(3.-2.*t))),1.);}`;let S4=null;
export const shade=(cx,y0,y1,k)=>{S4||=new Prog(SH);gl.enable(gl.BLEND);gl.blendFunc(gl.ZERO,gl.SRC_COLOR);S4.use({q:[0,0,1/cx.sc,cx.qh],e:[y0,y1,k]});quad();gl.disable(gl.BLEND)};
/* a small screen does not need every pixel that was filmed */
const LS=`in vec2 vU;out vec4 o;uniform sampler2D a;void main(){o=texture(a,vU);}`;let L4=null;
export const less=(t,k,f='rgba8')=>{const o=rt(Math.round(t.w*k),Math.round(t.h*k),f);L4||=new Prog(LS);into(o);gl.disable(gl.BLEND);gl.disable(gl.SCISSOR_TEST);L4.use({a:t});quad();free(t);gl.bindFramebuffer(gl.FRAMEBUFFER,null);return o};
export const pic=async(n,o)=>{const b=await bitmap(n),t=tex(b,o);b.close?.();return t};
export class Layer{
  constructor(tag,n,J,o={}){this.tag=tag;this.n=n;this.J=J;this.o=o;this.T={};this.key='';P||=new Prog(MIX)}
  async load(){const f=this.tag+'_'+this.n;await Promise.all([...Object.keys(this.J.g).map(async g=>{const c2=this.J.g[g].t===2,t=await pic(f+g+'.avif',c2?{}:{f:'r8'});this.T[g]=this.o.k?less(t,this.o.k,c2?'rgba8':'r8'):t}),(async()=>{this.t=this.J.nt?white():await pic(f+'t.avif')})(),this.J.a&&(async()=>{this.m=await pic(f+'a.avif',{f:'r8'})})()])}
  // what was mixed can be mixed again
  drop(){free(this.out);this.out=null;this.key='';this.mp=0}
  // w: weights by lamp; cl: colours that differ from the filmed ones
  mix(w,cl){const T=this.T,k=Object.keys(T).map(g=>(w[g]||0).toFixed(3)).join()+(cl?JSON.stringify(cl):'');if(this.key===k)return this.out;this.key=k;this.fresh=(this.fresh||0)+1;const o=this.out||=rt(this.J.w*(this.o.k||1),this.J.h*(this.o.k||1));into(o);gl.disable(gl.BLEND);P.use({a:white(),t:this.t,m:this.m||white(),c:[0,0,0],s:0,tn:0,al:1});quad();gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);
    for(const g in T){const x=w[g]||0;if(x<.0006)continue;const q=this.J.g[g];P.use({a:T[g],c:cl?.[g]||q.c,s:q.s*x,tn:q.t,al:0});quad()}gl.disable(gl.BLEND);
    if(this.o.mip){gl.activeTexture(gl.TEXTURE15);gl.bindTexture(gl.TEXTURE_2D,o.t);gl.generateMipmap(gl.TEXTURE_2D);if(!this.mp){this.mp=1;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)}}return o}
}
// window to plate, with the near things moving more than the far ones
export const WIN=`uniform vec4 pl,vw,par,q;uniform vec2 win;uniform float im;uniform sampler2D d;
vec2 plate(){vec2 w=vec2(gl_FragCoord.x,q.w-gl_FragCoord.y)*q.z+vec2(0.,q.y);vec2 p=(w-win*.5)/vw.z+vw.xy,s=pl.zw-pl.xy,u=(p-pl.xy)/s;float i=texture(d,u).r*im;vec2 e=par.xy*(i-par.z)/s;i=texture(d,u-e).r*im;e=par.xy*(i-par.z)/s;return u-e;}`;
// a piece of picture on the window
export const CARD=`uniform vec4 bx,vw;uniform vec2 win,of;out vec2 q;void main(){vec2 c=vec2(gl_VertexID&1,gl_VertexID>>1);q=c;vec2 w=win*.5+(mix(bx.xy,bx.zw,c)+of-vw.xy)*vw.z;gl_Position=vec4(w.x/win.x*2.-1.,1.-w.y/win.y*2.,0.,1.);}`;
let va=null;export const card=()=>{va||=gl.createVertexArray();gl.bindVertexArray(va);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
/* lamps far out of focus: discs as large as the lens makes them, cut by the barrel towards the edge of the frame */
const BV=`layout(location=0) in vec4 a;layout(location=1) in vec4 b;uniform mat4 pv;uniform vec4 pl,vw,par;uniform vec2 win;uniform float K,zf,gain;out vec2 p,ce;out vec3 c;out float aa;
void main(){vec4 v=pv*vec4(a.xyz,1.);vec2 d=pl.xy+vec2(v.x/v.w*.5+.5,.5-v.y/v.w*.5)*(pl.zw-pl.xy)+par.xy*(1./v.w-par.z);vec2 w=win*.5+(d-vw.xy)*vw.z;float r=max(1.15,abs(1./v.w-1./zf)*K*.5*vw.z);vec2 e=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;p=e*(1.+1.5/r);aa=1.4/r;ce=(w/win-.5)*vec2(.62,.42);c=b.rgb*a.w*gain*vw.z*vw.z/(3.1416*r*r);w+=p*r;gl_Position=vec4(w.x/win.x*2.-1.,1.-w.y/win.y*2.,0.,1.);}`;
const BF=`in vec2 p,ce;in vec3 c;in float aa;out vec4 o;void main(){float d=length(p),e=length(p+ce)*.955;float m=smoothstep(1.+aa*.5,1.-aa,d)*smoothstep(1.+aa,1.-aa*1.5,e);if(m<=0.)discard;float r=.74+.30*smoothstep(.55,.97,d);o=vec4(c*m*r,0.);}`;
export class Bokeh{
  constructor(L){this.n=L.length;const A=new Float32Array(L.length*4),B=new Float32Array(L.length*4);this.B=B;this.L=L;L.forEach((l,i)=>{A.set([l[0],l[1],l[2],l[6]],i*4);B.set([l[3],l[4],l[5],1],i*4)});this.v=gl.createVertexArray();gl.bindVertexArray(this.v);this.b=[A,B].map((d,k)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(k);gl.vertexAttribPointer(k,4,gl.FLOAT,false,0,0);gl.vertexAttribDivisor(k,1);return b});gl.bindVertexArray(null);this.p=new Prog(BF,BV);this.A=A}
  // k(i): how bright lamp i burns now
  draw(u,k){this.L.forEach((l,i)=>{this.A[i*4]=l[0];this.A[i*4+3]=l[6]*k(i)});gl.bindBuffer(gl.ARRAY_BUFFER,this.b[0]);gl.bufferSubData(gl.ARRAY_BUFFER,0,this.A);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);this.p.use(u);gl.bindVertexArray(this.v);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,this.n);gl.disable(gl.BLEND)}
}
