// between two pictures: every point is carried to where it is at this very moment, by the same matrices the renderer used. Then the camera: motion blur, live water, grain
import {mul,inv,mixM,flip,I,quat,rot} from './mat.js';
import {W,H,DW,DH} from './reel.js';
const VS=`#version 300 es
out vec2 w; void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);w=vec2(p.x,1.-p.y);gl_Position=vec4(p*2.-1.,0.,1.);}`;
const COMMON=`
precision highp float; precision highp int; precision highp usampler2D;
uniform highp sampler2D Mx; const vec2 S=vec2(${DW}.,${DH}.); const float HW=${(1152/2112).toFixed(8)};
vec3 mm(int set,int c,vec4 q){int y=set*64+c;return vec3(dot(texelFetch(Mx,ivec2(0,y),0),q),dot(texelFetch(Mx,ivec2(1,y),0),q),dot(texelFetch(Mx,ivec2(2,y),0),q));}
uniform vec3 Dz[4]; vec4 mv(int set,uvec4 d,vec4 q){ if((d.r&128u)>0u)q.xyz+=float(d.g|(d.b<<8u))/64.*Dz[set]; return q; } // a shadow or the edge of the water slides over the sand
vec4 back(uvec4 d,vec4 L,vec4 G,vec2 s){ // the point behind a pixel, in the space of that camera
  vec3 r=vec3((s.x-.5+L.y)*L.x,((.5-s.y)*HW+L.z)*L.x,-1.); int k=int(d.r&31u);
  if(k==0)return vec4(r,0.);
  if(k==1){float dz=dot(r,G.xyz);return vec4(r*(dz<-1e-5?min(-G.w/dz,1e5):1e5),1.);}
  return vec4(r*exp2((float(d.g|(d.b<<8u))-256.)/128.),1.); }`;
// every small tile of a picture flies to its place at this moment, what is nearer covers what is farther
const TILE=`#version 300 es${COMMON}
uniform usampler2D D; uniform vec4 L,G,crop; uniform int set; out vec2 off; flat out vec2 inf;
void main(){ int id=gl_VertexID>>2,k=gl_VertexID&3; ivec2 c=ivec2(id%${DW},id/${DW}); uvec4 d=texelFetch(D,c,0); vec2 s=(vec2(c)+vec2(k&1,k>>1)*1.3-.15)/S; vec4 q=back(d,L,G,s); vec3 p=mm(set,int(d.r&63u),mv(set,d,q));
  if(p.z<.02){gl_Position=vec4(3.,3.,3.,1.);return;} vec2 T=p.xy/p.z,w=(T-crop.xy)/crop.zw; off=s-T; float z=q.w==0.?1e6:p.z*((d.r&128u)>0u?.99:1.); inf=vec2(z,float(d.r)+1.); gl_Position=vec4(w*2.-1.,z>9e5?.999999:1.-.1/(z+.05),1.); }`;
const TILEF=`#version 300 es
precision highp float; in vec2 off; flat in vec2 inf; out vec4 o; void main(){o=vec4(off,inf);}`;
const FLOW=`#version 300 es${COMMON}
in vec2 w; layout(location=0) out vec4 o0; layout(location=1) out vec4 o1;
uniform usampler2D Di,Dj; uniform sampler2D Fi,Fj; uniform vec4 Li,Lj,Gi,Gj,crop; uniform float t,still;
void main(){
  vec2 T=crop.xy+vec2(w.x,1.-w.y)*crop.zw; ivec2 g=ivec2(gl_FragCoord.xy);
  if(still>.5){ uint r=texelFetch(Di,ivec2(clamp(T,0.,.9999)*S),0).r; o0=vec4(0.); o1=vec4(still>1.5?1.-t:1.,0.,0.,(r&64u)>0u?1.:(r&31u)==0u?2.:0.); return; }
  vec4 a=texelFetch(Fi,g,0),b=texelFetch(Fj,g,0); vec2 sa=T+a.xy,sb=T+b.xy; float va=a.w>.5&&sa.x>=0.&&sa.y>=0.&&sa.x<=1.&&sa.y<=1.?1.:0.,vb=b.w>.5&&sb.x>=0.&&sb.y>=0.&&sb.x<=1.&&sb.y<=1.?1.:0.;
  uint ra=uint(max(a.w-1.,0.)+.5),rb=uint(max(b.w-1.,0.)+.5); float tol=(ra&191u)==(rb&191u)?1.10:1.004; if(va*vb>0.){if(a.z>b.z*tol)va=0.; else if(b.z>a.z*tol)vb=0.;}
  float wa=(1.-t)*va,wb=t*vb; if(va+vb<.5){wa=1.-t;wb=t;a.xy=b.xy=vec2(0.);} vec2 v=vec2(0.);
  if(va>=vb){ if(va>0.){uvec4 e=texelFetch(Di,ivec2(clamp(sa,0.,.9999)*S),0);vec3 p=mm(2,int(ra&63u),mv(2,e,back(e,Li,Gi,sa)));if(p.z>.02)v=p.xy/p.z-sa;} } else {uvec4 e=texelFetch(Dj,ivec2(clamp(sb,0.,.9999)*S),0);vec3 p=mm(3,int(rb&63u),mv(3,e,back(e,Lj,Gj,sb)));if(p.z>.02)v=sb-p.xy/p.z;}
  uint r=wa>wb?ra:rb; o0=vec4(a.xy,b.xy); o1=vec4(wa/max(wa+wb,1e-5),clamp(v,-1.,1.),(r&64u)>0u?1.:(r&31u)==0u?2.:0.); }`;
const PIC=`#version 300 es
precision highp float; in vec2 w; out vec4 o;
uniform sampler2D Ci,Cj,A0,A1,Gr; uniform vec4 crop,cam,ray,seed; uniform float spd,time,px,grain,hot; uniform vec3 fx,fy,fz;
vec3 at(vec2 p,vec2 d){ ivec2 g=ivec2(min(p,.99999)*vec2(textureSize(A0,0))); vec4 a=texelFetch(A0,g,0); float k=texelFetch(A1,g,0).x; vec2 T=crop.xy+p*crop.zw+d; vec3 c=k>.004?texture(Ci,T+a.xy).rgb*k:vec3(0.); return k<.996?c+texture(Cj,T+a.zw).rgb*(1.-k):c; }
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float vn(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y)*2.-1.;}
void main(){
  vec2 c=w-.5; vec4 m=texelFetch(A1,ivec2(w*vec2(textureSize(A1,0))),0); vec2 d=vec2(0.);
  if(m.w>.5&&m.w<1.5){ // the water never stands still
    vec2 T=crop.xy+w*crop.zw; vec3 r=vec3((T.x-.5+ray.y)*ray.x,((.5-T.y)*${(1152/2112).toFixed(8)}+ray.z)*ray.x,-1.); vec3 g=vec3(dot(fx,r),dot(fy,r),dot(fz,r)); float l=g.z<-1e-4?-cam.z/g.z:1e4; if(l<900.){ vec2 q=cam.xy+g.xy*l; float a=vn(q*vec2(.9,2.1)+vec2(time*.35,time*.62))*.6+vn(q*vec2(2.3,5.1)+vec2(-time*.5,time*1.1))*.4, b=vn(q*vec2(1.3,2.9)+vec2(7.+time*.4,-time*.55)); d=vec2(b*.0007,a*.0016)*min(1.,14./l)*smoothstep(.0,.35,1.-exp(-l*.12))*hot; } }
  vec2 v=m.yz*spd/crop.zw; float L=length(v*vec2(1.,.55))*px; vec3 q;
  if(L<1.5)q=at(w,d); else{ int n=int(clamp(L/7.,3.,9.)); float j=h1(gl_FragCoord.xy+seed.xy*91.)-.5; q=vec3(0.); for(int i=0;i<n;i++){float f=(float(i)+.5+j)/float(n)-.5;q+=at(clamp(w+v*f,0.,1.),d);} q/=float(n); }
  float r2=dot(c,c); float e=r2*r2*.006; if(L<1.5&&e>.00004){ q.r=at(w+c*e,d).r; q.b=at(w-c*e,d).b; } // the edge of the glass
  vec2 gp=gl_FragCoord.xy/512.*seed.z; vec3 n=texture(Gr,gp+seed.xy).rgb+texture(Gr,gp*.61+seed.yx).rgb-1.; float l=dot(q,vec3(.3,.59,.11)); q+=n*grain*(.35+1.3*sqrt(clamp(l*(1.-l),0.,1.)));
  o=vec4(q*seed.w,1.); }`;
export class Lens{
  constructor(cv){ const gl=this.gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,desynchronized:false,powerPreference:'high-performance',preserveDrawingBuffer:!!(process.env.DEV)}); this.cv=cv; this.float=gl.getExtension('EXT_color_buffer_float')||gl.getExtension('EXT_color_buffer_half_float'); gl.disable(gl.DITHER);
    const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x}, pr=(f,v=VS)=>{const p=gl.createProgram();const a=sh(gl.VERTEX_SHADER,v),b=sh(gl.FRAGMENT_SHADER,f);gl.attachShader(p,a);gl.attachShader(p,b);gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))console.error(gl.getShaderInfoLog(a)||gl.getShaderInfoLog(b)||gl.getProgramInfoLog(p));const u={};const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const k=gl.getActiveUniform(p,i).name;u[k]=gl.getUniformLocation(p,k)}return{p,u}};
    this.A=pr(FLOW); this.B=pr(PIC); this.T=pr(TILEF,TILE); this.vao=gl.createVertexArray(); gl.bindVertexArray(this.vao); { const n=DW*DH,ix=new Uint32Array(n*6); for(let i=0,k=0;i<n;i++){const v=i*4;ix[k++]=v;ix[k++]=v+1;ix[k++]=v+2;ix[k++]=v+2;ix[k++]=v+1;ix[k++]=v+3} gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,ix,gl.STATIC_DRAW); this.ni=n*6 } this.mx=new Float32Array(3*256*4); this.mt=this.tx(gl.RGBA32F,3,256,gl.NEAREST);
    const N=512,g=new Uint8Array(N*N*4),r=()=>{let u=0;for(let i=0;i<3;i++)u+=Math.random();return u/3-.5}; const f=[0,1,2,3].map(()=>{const a=new Float32Array(N*N);for(let i=0;i<a.length;i++)a[i]=r();const b=new Float32Array(N*N),c=new Float32Array(N*N),K=[.12,.76,.12];for(let y=0;y<N;y++)for(let x=0;x<N;x++){const q=y*N;b[q+x]=a[q+(x+N-1)%N]*K[0]+a[q+x]*K[1]+a[q+(x+1)%N]*K[2]}for(let y=0;y<N;y++)for(let x=0;x<N;x++)c[y*N+x]=b[((y+N-1)%N)*N+x]*K[0]+b[y*N+x]*K[1]+b[((y+1)%N)*N+x]*K[2];return c}); for(let i=0;i<N*N;i++)for(let k=0;k<3;k++)g[i*4+k]=Math.max(0,Math.min(255,127.5+(f[k][i]*.6+f[3][i]*.8)*430));
    this.gr=this.tx(gl.RGBA8,N,N,gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.REPEAT); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,N,N,gl.RGBA,gl.UNSIGNED_BYTE,g); this.fb=gl.createFramebuffer(); this.size(8,8,1) }
  tx(f,w,h,l){ const gl=this.gl,t=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D,t); gl.texStorage2D(gl.TEXTURE_2D,1,f,w,h); for(const k of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,l); for(const k of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE); return t }
  size(w,h,dpr){ const gl=this.gl; this.w=w;this.h=h;this.dpr=dpr; this.cv.width=Math.round(w*dpr); this.cv.height=Math.round(h*dpr); this.fw=Math.round(w*dpr/2); this.fh=Math.round(h*dpr/2); for(const k of ['a0','a1','ti','tj'])if(this[k])gl.deleteTexture(this[k]); for(const k of ['a0','a1','ti','tj'])this[k]=this.tx(gl.RGBA16F,this.fw,this.fh,gl.NEAREST); if(this.rz)gl.deleteRenderbuffer(this.rz); this.rz=gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER,this.rz); gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT24,this.fw,this.fh); this.fi=this.fi||gl.createFramebuffer(); this.fj=this.fj||gl.createFramebuffer(); for(const[f,t]of [[this.fi,this.ti],[this.fj,this.tj]]){gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,this.rz)} gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.a0,0); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT1,gl.TEXTURE_2D,this.a1,0); gl.drawBuffers([gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1]);
    const s=Math.max(w/(W*.97),h/(H*.97)); this.crop=[.5-w/2/(s*W),.5-h/2/(s*H),w/(s*W),h/(s*H)] }
  static cam(m){ return{c:m.c,a:m.a,s:m.s} }
  static mid(p,q,t){ return t<=0?p:t>=1?q:{c:mixM(p.c,q.c,t),a:p.a+(q.a-p.a)*t,s:[p.s[0]+(q.s[0]-p.s[0])*t,p.s[1]+(q.s[1]-p.s[1])*t]} }
  static view(k){ const V=inv(k.c),r=2112/1152; const K=[1/k.a,0,-(.5-k.s[0]),0, 0,-r/k.a,-(.5+k.s[1]*r),0, 0,0,-1,0]; return mul(K,V) }
  // where a point of the world is in the window, 0..1 ; z is the distance
  point(x,y,z){ const m=this.now,X=m[0]*x+m[1]*y+m[2]*z+m[3],Y=m[4]*x+m[5]*y+m[6]*z+m[7],Z=m[8]*x+m[9]*y+m[10]*z+m[11]; return[(X/Z-this.crop[0])/this.crop[2],(Y/Z-this.crop[1])/this.crop[3],Z] }
  sets(P,Q,t,cam){ // P,Q: what is known about the two pictures
    const o=this.mx, put=(set,c,M)=>o.set(M,(set*64+c)*12), wi=P.c,wj=Q.c, vt=this.now=Lens.view(cam),vi=Lens.view(P),vj=Lens.view(Q); const ids=new Set([...Object.keys(P.o),...Object.keys(Q.o)]);
    this.dz=new Float32Array(12); if(P.d&&Q.d){ const dt=[P.d[0]+(Q.d[0]-P.d[0])*t,P.d[1]+(Q.d[1]-P.d[1])*t]; [[P,dt,P.d],[Q,dt,Q.d],[P,Q.d,P.d],[Q,P.d,Q.d]].forEach(([m,a,b],i)=>{const x=a[0]-b[0],y=a[1]-b[1],c=m.c;this.dz.set([c[0]*x+c[4]*y,c[1]*x+c[5]*y,c[2]*x+c[6]*y],i*3)}) }
    const D=P.o[3]||Q.o[3]; if(D){const m=mixM(P.o[3]||D,Q.o[3]||D,t); this.disc=[m[3],m[7],m[11]]} else this.disc=null;
    const base=[mul(vt,wi),mul(vt,wj),mul(vj,wi),mul(vi,wj)]; for(let s=0;s<4;s++)for(let c=0;c<64;c++)put(s,c,base[s]);
    for(const id of ids){ const a=P.o[id]||Q.o[id],b=Q.o[id]||P.o[id],m=mixM(a,b,t),k=+id; const ia=inv(a),ib=inv(b);
      const f=(V,B,A,w)=>mul(mul(V,mul(B,A)),w), g=(V,B,A,w)=>mul(mul(V,flip(mul(B,A))),w);
      put(0,k,f(vt,m,ia,wi));put(1,k,f(vt,m,ib,wj));put(2,k,f(vj,b,ia,wi));put(3,k,f(vi,a,ib,wj)); put(0,k+32,g(vt,m,ia,wi));put(1,k+32,g(vt,m,ib,wj));put(2,k+32,g(vj,b,ia,wi));put(3,k+32,g(vi,a,ib,wj)) } }
  draw({P,Q,ei,ej,t,cam,cut=false,spd=0,time=0,grain=.022,flick=1,hot=1}){
    const gl=this.gl,{A,B}=this, same=ei===ej; cam=cam||Lens.mid(P,Q,t); const still=cut||same&&cam===P; this.sets(P,Q,t,cam);
    gl.bindVertexArray(this.vao); gl.activeTexture(gl.TEXTURE4); gl.bindTexture(gl.TEXTURE_2D,this.mt); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,3,256,gl.RGBA,gl.FLOAT,this.mx);
    const T=(u,x)=>{gl.activeTexture(gl.TEXTURE0+u);gl.bindTexture(gl.TEXTURE_2D,x)};
    const four=p=>[p.a,p.s[0],p.s[1],0],low=p=>[p.c[8],p.c[9],p.c[10],p.c[11]]; gl.viewport(0,0,this.fw,this.fh);
    if(!still){ const K=this.T; gl.useProgram(K.p); gl.uniform1i(K.u.D,0); gl.uniform1i(K.u.Mx,4); gl.uniform4fv(K.u.crop,this.crop); gl.uniform3fv(K.u['Dz[0]'],this.dz); gl.enable(gl.DEPTH_TEST); gl.clearColor(0,0,0,0); for(const[f,e,p,n]of [[this.fi,ei,P,0],[this.fj,ej,Q,1]]){ gl.bindFramebuffer(gl.FRAMEBUFFER,f); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT); if(n&&same)break; T(0,e.q); gl.uniform4fv(K.u.L,four(p)); gl.uniform4fv(K.u.G,low(p)); gl.uniform1i(K.u.set,n); gl.drawElements(gl.TRIANGLES,this.ni,gl.UNSIGNED_INT,0) } gl.disable(gl.DEPTH_TEST) }
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb); gl.useProgram(A.p); T(6,this.ti);T(7,this.tj); gl.uniform1i(A.u.Fi,6);gl.uniform1i(A.u.Fj,7); T(0,ei.q);T(1,ej.q); gl.uniform1i(A.u.Di,0);gl.uniform1i(A.u.Dj,1);gl.uniform1i(A.u.Mx,4);
    const L=(u,p)=>gl.uniform4f(u,p.a,p.s[0],p.s[1],0),G=(u,p)=>gl.uniform4f(u,p.c[8],p.c[9],p.c[10],p.c[11]); L(A.u.Li,P);L(A.u.Lj,Q);G(A.u.Gi,P);G(A.u.Gj,Q); gl.uniform4fv(A.u.crop,this.crop); gl.uniform3fv(A.u['Dz[0]'],this.dz); gl.uniform1f(A.u.t,t); gl.uniform1f(A.u.still,cut?2:still?1:0); gl.drawArrays(gl.TRIANGLES,0,3);
    gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,this.cv.width,this.cv.height); gl.useProgram(B.p); T(0,ei.c);T(1,ej.c);T(2,this.a0);T(3,this.a1);T(5,this.gr); const u=B.u; gl.uniform1i(u.Ci,0);gl.uniform1i(u.Cj,1);gl.uniform1i(u.A0,2);gl.uniform1i(u.A1,3);gl.uniform1i(u.Gr,5);
    const c=cam.c; gl.uniform4fv(u.crop,this.crop); gl.uniform4f(u.cam,c[3],c[7],c[11],0); gl.uniform4f(u.ray,cam.a,cam.s[0],cam.s[1],0); gl.uniform3f(u.fx,c[0],c[1],c[2]);gl.uniform3f(u.fy,c[4],c[5],c[6]);gl.uniform3f(u.fz,c[8],c[9],c[10]); const q=Math.floor(time*24); const rn=s=>{const x=Math.sin(q*127.1+s*311.7)*43758.5453;return x-Math.floor(x)}; gl.uniform4f(u.seed,rn(1),rn(2),1/Math.max(.75,this.dpr*.62),flick*(1+(rn(3)-.5)*.007)); gl.uniform1f(u.spd,spd); gl.uniform1f(u.time,time%600); gl.uniform1f(u.px,this.cv.width); gl.uniform1f(u.grain,grain); gl.uniform1f(u.hot,hot); gl.drawArrays(gl.TRIANGLES,0,3) }
}
// a held camera: it breathes. A turn and a step in its own space, small
export const held=(k,yaw,pitch,roll,x,y,z)=>{ const q=rot([pitch/2,yaw/2,roll/2,Math.sqrt(1-(pitch*pitch+yaw*yaw+roll*roll)/4)],x,y,z); return{c:mul(k.c,q),a:k.a,s:k.s} };
