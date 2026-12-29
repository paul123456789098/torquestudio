/* light caught in water drops and dust, far out of focus. drawn through the same lens as the frames: same place, same iris, same focus */
import {prog} from './gl.js';
const VS=`#version 300 es
layout(location=0) in vec2 q; layout(location=1) in vec4 P; layout(location=2) in vec4 C;
uniform vec3 cp,cr,cu,cf,L,wind; uniform vec2 uvS,uvO,px; uniform float t,gain,minz,rmin,wrap,cnt; uniform sampler2D F; uniform float hasF,row; out vec2 w; out vec4 c; out float R;
float dep(vec2 p){ return 20.*exp(texture(F,vec2(p.x,clamp(p.y*.5,.003,.497)+row*.5)).z*8.006368); }
void main(){ float ph=C.w*6.2831853; vec3 X=P.xyz+wind*vec3(sin(t*.23+ph*3.),.6*sin(t*.17+ph*5.),sin(t*.19+ph*7.))*(.6+C.w); if(wrap>0.) X.y+=mod(t*(3.+5.*C.w)+ph*40.,wrap)-wrap*.5;
  vec3 d=X-cp; float z=dot(d,cf); vec2 p=vec2(.5+dot(d,cr)/z*L.x/36.,.5-dot(d,cu)/z*L.x/20.25), u=(p-.5-uvO)/uvS+.5; float r=max(L.y*abs(z-L.z)/max(z,1.)*L.x/(L.z-L.x)/72.*px.x/uvS.x,rmin); R=r;
  float vis=1.; if(hasF>.5){ vis=0.; vec2 e=vec2(r*uvS.x/px.x,r*uvS.y/px.y)*.62; for(int i=0;i<5;i++){ vec2 o=i==0?vec2(0.):i==1?vec2(1.,0.):i==2?vec2(-1.,0.):i==3?vec2(0.,1.):vec2(0.,-1.); vis+=smoothstep(.72,.90,dep(clamp(p+o*e,0.,1.))/z); } vis*=.2; }
  float tw=.62+.38*sin(t*(.5+1.7*fract(C.w*7.3))+ph+dot(cp,vec3(.031,.027,.019))*(1.+3.*fract(C.w*3.7))); float I=P.w*gain*(1.-smoothstep(cnt-5.,cnt+5.,float(gl_InstanceID)))*tw*tw*vis*step(minz,z)*step(-.2,u.x)*step(u.x,1.2); c=vec4(C.rgb*I,1.)/max(r*r,2.)*260.; c.a=ph; w=q*(1.+1.5/r); vec2 s=u+q*(r+1.5)/px; if(I<.0004||z<20.) s=vec2(-9.); gl_Position=vec4(s.x*2.-1.,s.y*2.-1.,0.,1.); }`;
const FS=`in vec2 w; in vec4 c; in float R; out vec4 o; void main(){ float r=length(w),a=atan(w.y,w.x)+.3,k=.69813170; float e=cos(k*.5)/cos(mod(a,k)-k*.5); e=mix(1.,e,smoothstep(3.,9.,R)*.5); float q=r/e, m=clamp((1.-q)*R/(1.+R*.045)+.5,0.,1.); m*=.70+.30*q*q*q; vec3 x=c.rgb*m; o=vec4(1.-exp(-x),1.); }`;
export class Lights{
  constructor(gl){ this.gl=gl; this.p=prog(gl,FS,VS); this.q=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,this.q); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW); }
  /* list: [x,y,z,intensity,r,g,b,phase]* */
  make(list){ const gl=this.gl,b=gl.createBuffer(),v=gl.createVertexArray(); gl.bindVertexArray(v); gl.bindBuffer(gl.ARRAY_BUFFER,this.q); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0); gl.bindBuffer(gl.ARRAY_BUFFER,b); gl.bufferData(gl.ARRAY_BUFFER,list instanceof Float32Array?list:new Float32Array(list),gl.STATIC_DRAW); for(const [i,o] of [[1,0],[2,16]]){ gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i,4,gl.FLOAT,false,32,o); gl.vertexAttribDivisor(i,1); } gl.bindVertexArray(gl.vaoTri); return {v,n:list.length/8}; }
  draw(s,cam,o){ if(!s||!s.n||o.gain<=0) return; const gl=this.gl; this.p.use({cp:cam.p,cr:cam.r,cu:cam.u,cf:cam.f,L:[42,42/cam.a,cam.s],uvS:o.view.s,uvO:o.view.o,px:o.px,t:o.t,gain:o.gain,minz:o.minz||0,rmin:o.rmin||1.4,hasF:o.F?1:0,row:o.row||0,wind:o.wind||[0,0,0],wrap:o.wrap||0,cnt:o.cnt||1e4},{F:o.F||o.dummy}); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_COLOR); gl.bindVertexArray(s.v); gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,s.n); gl.disable(gl.BLEND); gl.bindVertexArray(gl.vaoTri); }
}
const lerp=(a,b,t)=>a+(b-a)*t, nz=v=>{ const l=Math.hypot(...v)||1; return v.map(x=>x/l); };
export function camAt(list,t){ const i=Math.min(Math.max(0,Math.floor(t)),Math.max(0,list.length-2)), a=list[i], b=list[Math.min(i+1,list.length-1)], f=Math.min(1,Math.max(0,t-i)), v=k=>a[k].map((x,j)=>lerp(x,b[k][j],f)); return {p:v('p'),r:nz(v('r')),u:nz(v('u')),f:nz(v('f')),a:lerp(a.a,b.a,f),s:lerp(a.s,b.s,f)}; }
