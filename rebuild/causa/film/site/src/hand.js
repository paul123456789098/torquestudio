// what the hand does to the beach: the water answers with rings, the sand keeps the line. And what the sea does to the lens
import {clamp,ss} from './mat.js';
const N=1280,SZ=16; // the piece of beach under the hand: 16 metres, a bit over a centimetre per point
const NOISE=`float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);} float vn(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y)*2.-1.;}`;
const SV=`#version 300 es
uniform vec4 seg,wd,tro; out vec2 q; void main(){ vec2 k=vec2(gl_VertexID&1,gl_VertexID>>1),lo=min(seg.xy,seg.zw)-wd.x*2.6,hi=max(seg.xy,seg.zw)+wd.x*2.6; q=mix(lo,hi,k); gl_Position=vec4((q-tro.xy)*tro.z*2.-1.,0.,1.); }`;
const SF=`#version 300 es
precision highp float; in vec2 q; uniform vec4 seg,wd; out vec4 o; ${NOISE}
void main(){ vec2 a=q-seg.xy,b=seg.zw-seg.xy; float d=length(a-b*clamp(dot(a,b)/max(dot(b,b),1e-6),0.,1.)); vec2 g=mod(q,64.); d+=(vn(g*1.5/wd.x)*.6+vn(g*3.7/wd.x)*.28)*wd.x*.26; float u=d/wd.x; float c=wd.y*pow(1.-smoothstep(.10,1.12,u),.8), r=wd.y*.46*exp(-pow((u-1.34)/.36,2.))*(1.+.55*vn(g*2.1/wd.x)); o=wd.z>.5?vec4(0.,0.,c,r):vec4(c,r,0.,0.); }`;
const FV=`#version 300 es
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0.,1.);}`;
const FF=`#version 300 es
precision mediump float; out vec4 o; void main(){o=vec4(1.);}`;
// drops on the front glass: each is a small lens that shows the world upside down
const DV=`#version 300 es
uniform vec4 dr; uniform float asp; out vec2 q; void main(){ vec2 k=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.; q=k*1.25; vec2 p=dr.xy+q*vec2(dr.z/asp,-dr.z*(1.+dr.w)); gl_Position=vec4(p.x*2.-1.,1.-p.y*2.,0.,1.); }`;
const DF=`#version 300 es
precision highp float; in vec2 q; uniform vec4 dr; uniform vec3 sd; out vec4 o; ${NOISE}
void main(){ float an=atan(q.y,q.x); float w=1.+.10*vn(vec2(cos(an),sin(an))*1.7+sd.xy)+.05*vn(vec2(cos(an),sin(an))*4.1+sd.yx); float r=length(q*vec2(1.,q.y>0.?1.-.20*dr.w:1.))/w; float a=1.-smoothstep(.66,1.06,r); if(a<=0.)discard; float n=r*r; o=vec4(-q*(.50+.95*n)*dr.z*vec2(1.,-1.)*2.2, mix(1.05,.86,smoothstep(.35,1.02,r))+.13*(-q.y)*n, a*a*(3.-2.*a)*sd.z); }`;
export class Hand{
  constructor(L){ const gl=this.gl=L.gl; this.L=L; this.on=false; this.tro=[0,0,1/SZ,0]; this.rp=[]; this.last=null; this.live=0; this.drops=[]; this.wet=0; this.gap=process.env.DEV?6000:240;
    const pr=(v,f)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(x));gl.attachShader(p,x)}gl.linkProgram(p);const u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const k=gl.getActiveUniform(p,i).name;u[k]=gl.getUniformLocation(p,k)}return{p,u}};
    this.S=pr(SV,SF); this.K=pr(FV,FF); this.D=pr(DV,DF); this.tex=L.tx(gl.RGBA16F,N,N,gl.LINEAR); this.fb=this.target(this.tex); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT); this.glassSize() }
  target(t){ const gl=this.gl,f=gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER,f); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0); return f }
  glassSize(){ const gl=this.gl,L=this.L; if(this.gt){gl.deleteTexture(this.gt);gl.deleteFramebuffer(this.gf)} this.gw=Math.max(8,L.fw>>1); this.gh=Math.max(8,L.fh>>1); this.gt=L.tx(gl.RGBA16F,this.gw,this.gh,gl.LINEAR); this.gf=this.target(this.gt); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT); this.clean=true }
  // the hand at a place of the window. kind: 1 water, 3 sand
  move(p,kind,press,now){ if(!p){this.last=null;return} const l=this.last,d=p[2]; if(kind===1){ const s=l&&l.k===1?Math.hypot(p[0]-l.x,p[1]-l.y):1e3; if(press&&(!l||!l.p)||s>.10+d*.028){ this.ring(p[0],p[1],press?1:clamp(.30+(l&&l.k===1?s/(now-l.t+1)*22/d:0),.3,.72),now); this.last={x:p[0],y:p[1],k:1,t:now,p:press} } else if(l)l.p=press; return }
    if(kind!==3||d>26){this.last=null;return} if(l&&l.k===3&&now-l.t<this.gap&&Math.hypot(p[0]-l.x,p[1]-l.y)<d*.42){ if(Math.hypot(p[0]-l.x,p[1]-l.y)<.004)return; this.line(l.x,l.y,p[0],p[1],clamp(.0125*d,.045,.20)*(press?1.15:.82),press) } this.last={x:p[0],y:p[1],k:3,t:now,p:press} }
  ring(x,y,s,now){ this.rp.push([x,y,now,s]); if(this.rp.length>10)this.rp.shift() }
  line(x0,y0,x1,y1,w,press){ const gl=this.gl,S=this.S,T=this.tro; const u=(x1-T[0])/SZ,v=(y1-T[1])/SZ; if(!this.on||u<.06||v<.06||u>.94||v>.94){ T[0]=x1-SZ/2;T[1]=y1-SZ/2; gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT); this.on=true }
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb); gl.viewport(0,0,N,N); gl.useProgram(S.p); gl.uniform4f(S.u.seg,x0,y0,x1,y1); gl.uniform4f(S.u.wd,w,w*(press?.52:.34),press?1:0,0); gl.uniform4fv(S.u.tro,T); gl.enable(gl.BLEND); gl.blendEquation(gl.MAX); gl.blendFunc(gl.ONE,gl.ONE); gl.drawArrays(gl.TRIANGLE_STRIP,0,4); gl.blendEquation(gl.FUNC_ADD); gl.disable(gl.BLEND); this.live=14 }
  // sea water on the glass: k is how much of it there should be now
  splash(k,dt){ if(k>this.wet+.02)for(let n=Math.round((k-this.wet)*42);n>0;n--){ const b=Math.random(); this.drops.push({x:Math.random(),y:Math.random()*.96,r:b<.2?.024+Math.random()*.030:b<.6?.012+Math.random()*.012:.005+Math.random()*.007,v:0,g:0,a:0,t:-Math.random()*.55,l:3.2+Math.random()*6.5,s:Math.random()*99}) } this.wet=k>this.wet?k:this.wet+(k-this.wet)*(1-Math.exp(-dt*1.2));
    if(!this.drops.length)return false; for(const d of this.drops){ d.t+=dt; const big=d.r>.018; if(d.t>0){ d.a=ss(0,.07,d.t)*(1-ss(d.l*(k>.02?.62:.18),d.l*(k>.02?1:.42),d.t)); if(big&&d.t>.5){ d.v+=((Math.sin(d.t*1.7+d.s)*.5+.5>.55?.11:.004)-d.v)*(1-Math.exp(-dt*2.4)); d.y+=d.v*dt; d.x+=Math.sin(d.t*2.3+d.s)*d.v*dt*.22; d.g+=(clamp(d.v*5,0,.42)-d.g)*(1-Math.exp(-dt*4)) } } } this.drops=this.drops.filter(d=>d.t<d.l&&d.y<1.1&&!(d.t>.2&&d.a<=.002)); return true }
  step(dt,now){ const gl=this.gl; let busy=false; this.rp=this.rp.filter(r=>now-r[2]<4600); if(this.rp.length)busy=true;
    if(this.live>0){ this.live-=dt; busy=true; const K=this.K; gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb); gl.viewport(0,0,N,N); gl.useProgram(K.p); const a=Math.exp(-dt*.62),b=Math.exp(-dt*(this.live<5?.5:.02)); gl.enable(gl.BLEND); gl.blendColor(a,a,b,b); gl.blendFunc(gl.ZERO,gl.CONSTANT_COLOR); gl.blendFuncSeparate(gl.ZERO,gl.CONSTANT_COLOR,gl.ZERO,gl.CONSTANT_ALPHA); gl.drawArrays(gl.TRIANGLES,0,3); gl.disable(gl.BLEND); if(this.live<=0){this.on=false} }
    if(this.drops.length||!this.clean){ const D=this.D; gl.bindFramebuffer(gl.FRAMEBUFFER,this.gf); gl.viewport(0,0,this.gw,this.gh); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT); this.clean=!this.drops.length; if(this.drops.length){ busy=true; gl.useProgram(D.p); gl.uniform1f(D.u.asp,this.gw/this.gh); gl.enable(gl.BLEND); gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA); for(const d of this.drops){ if(d.t<=0||d.a<=0)continue; gl.uniform4f(D.u.dr,d.x,d.y,d.r*(.62+.38*ss(0,.12,d.t))*(1-.25*(1-d.a)),d.g); gl.uniform3f(D.u.sd,d.s,d.s*1.7,d.a); gl.drawArrays(gl.TRIANGLE_STRIP,0,4) } gl.disable(gl.BLEND) } }
    return busy }
  bind(u,now,sun){ const gl=this.gl; gl.activeTexture(gl.TEXTURE8); gl.bindTexture(gl.TEXTURE_2D,this.tex); gl.uniform1i(u.Tr,8); gl.uniform4f(u.tro,this.tro[0],this.tro[1],this.tro[2],this.on?1:0); gl.activeTexture(gl.TEXTURE9); gl.bindTexture(gl.TEXTURE_2D,this.gt); gl.uniform1i(u.Gl,9); gl.uniform1f(u.wet,this.drops.length?1:0); const a=new Float32Array(40); this.rp.forEach((r,i)=>a.set([r[0],r[1],(now-r[2])/1000,r[3]],i*4)); gl.uniform4fv(u['rp[0]'],a); gl.uniform1i(u.nr,this.rp.length); const e=sun[0]*Math.PI/180,z=sun[1]*Math.PI/180; gl.uniform3f(u.sunv,Math.sin(z)*Math.cos(e),Math.cos(z)*Math.cos(e),Math.sin(Math.max(e,.03))) }
}
