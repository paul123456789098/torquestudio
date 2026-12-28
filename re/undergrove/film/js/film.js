/* The film. A handful of traced frames, and for every pair of neighbours a map of what goes where.
   Between two frames the picture is built from both along those maps, so time has no steps. */
import {prog,tex,put,fbo,drop} from './gl.js';
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x;
/* the maps come small. here each point of a frame tries what its neighbours do and keeps the move under which the two frames agree */
const DEC=`uniform sampler2D F; uniform mat3 aF; uniform vec2 fSz; uniform float rF,row; vec4 low(vec2 p){ vec4 t=texture(F,vec2(p.x,clamp(p.y*.5,.51/fSz.y,.5-.51/fSz.y)+row*.5)); vec2 q=t.xy*2.-1.0039216; return vec4((aF*vec3(p-.5,1.)).xy+sign(q)*q*q*rF,t.z,1.); }`;
const FINE=DEC+`uniform sampler2D A,B,T; in vec2 v; out vec4 o;
void main(){ vec2 g=vec2(fSz.x,fSz.y*.5), c=(floor(v*g)+.5)/g, px=vec2(1./1600.,1./900.); vec3 a0=texture(A,v).rgb,a1=texture(A,v+px*vec2(2.,1.)).rgb,a2=texture(A,v-px*vec2(2.,1.)).rgb,a3=texture(A,v+px*vec2(-1.,2.)).rgb,a4=texture(A,v+px*vec2(1.,-2.)).rgb; float best=1e9,ph=1.; vec4 r=vec4(0.);
 for(int i=0;i<9;i++){ vec2 q=c+vec2(float(i%3)-1.,float(i/3)-1.)/g; vec4 m=low(clamp(q,.5/g,1.-.5/g)); vec2 u=v+m.xy; vec3 d=abs(a0-texture(B,u).rgb)*1.6+abs(a1-texture(B,u+px*vec2(2.,1.)).rgb)+abs(a2-texture(B,u-px*vec2(2.,1.)).rgb)+abs(a3-texture(B,u+px*vec2(-1.,2.)).rgb)+abs(a4-texture(B,u+px*vec2(1.,-2.)).rgb); float e=dot(d,vec3(.33))/5.6; if(any(lessThan(u,vec2(-.01)))||any(greaterThan(u,vec2(1.01)))) e=.09; float s=min(e,.09)+.22*dot(abs(a0-texture(A,q).rgb),vec3(.33))+.004*length((q-v)*g)+m.z*.004; if(s<best){ best=s; r=m; ph=e; } }
 /* the soft rim of a thing out of focus is wider than a cell: let it go with the thing it belongs to */
 float zo=low(c).z; for(int i=0;i<5;i++){ vec2 q=v+vec2(i==1?-.8:i==2?.8:0.,i==3?-.8:i==4?.8:0.)/vec2(96.,54.); vec4 m=texture(T,q); if(m.z>zo-.004) continue; vec2 u=v+m.xy; vec3 d=abs(a0-texture(B,u).rgb)*1.6+abs(a1-texture(B,u+px*vec2(2.,1.)).rgb)+abs(a2-texture(B,u-px*vec2(2.,1.)).rgb)+abs(a3-texture(B,u+px*vec2(-1.,2.)).rgb)+abs(a4-texture(B,u+px*vec2(1.,-2.)).rgb); float e=dot(d,vec3(.33))/5.6; if(any(lessThan(u,vec2(-.01)))||any(greaterThan(u,vec2(1.01)))) e=.09; float s=min(e,.09)+.010+m.z*.004; if(s<best){ best=s; r=m; ph=e; } }
 /* a rounded edge turns away from the lens and moves a little slower than its crest: slide along the move until the frames agree */
 if(ph>.016) for(int k=0;k<2;k++){ vec2 m0=r.xy; float h=k==0?.034:.015; for(int i=0;i<4;i++){ float g_=(i==0?-2.:i==1?-1.:i==2?1.:2.)*h; vec2 m=m0*(1.+g_),u=v+m; if(any(lessThan(u,vec2(0.)))||any(greaterThan(u,vec2(1.)))) continue; vec3 d=abs(a0-texture(B,u).rgb)*1.6+abs(a1-texture(B,u+px*vec2(2.,1.)).rgb)+abs(a2-texture(B,u-px*vec2(2.,1.)).rgb)+abs(a3-texture(B,u+px*vec2(-1.,2.)).rgb)+abs(a4-texture(B,u+px*vec2(1.,-2.)).rgb); float e=dot(d,vec3(.33))/5.6; if(e+.0025+abs(g_)*.03<ph){ ph=e; r.xy=m; } } }
 o=vec4(r.xyz,ph); }`;
/* the nearest and quickest thing in each patch, so that a thin blade is not lost between two frames */
const FAST=DEC+`in vec2 v; out vec4 o; void main(){ vec2 g=vec2(fSz.x,fSz.y*.5), c=v; vec4 r=vec4(0.,0.,9.,1.); for(int y=-7;y<=7;y+=2) for(int x=-7;x<=7;x+=2){ vec4 m=low(clamp(c+vec2(x,y)*2./g,.5/g,1.-.5/g)); if(m.z<r.z) r=m; } o=r; }`;
const SAMPLE=`
uniform sampler2D A,B,Fa,Fb,Ta,Tb,Sf; uniform float al,k0,blur,sharp,one,hasD,sk,tm; uniform vec2 uvS,uvO,aSz,bSz,par,hand,push;
in vec2 v; out vec4 o;
/* Catmull-Rom in five reads: a frame enlarged this way keeps its bite */
vec3 cat(sampler2D t,vec2 u,vec2 s){ vec2 p=u*s,c=floor(p-.5)+.5,f=p-c,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w12=w1+w2,d=w2/w12; vec2 a=(c-1.)/s,b=(c+d)/s,e=(c+2.)/s; vec4 r=vec4(texture(t,vec2(b.x,a.y)).rgb,1.)*(w12.x*w0.y)+vec4(texture(t,vec2(a.x,b.y)).rgb,1.)*(w0.x*w12.y)+vec4(texture(t,b).rgb,1.)*(w12.x*w12.y)+vec4(texture(t,vec2(e.x,b.y)).rgb,1.)*(w3.x*w12.y)+vec4(texture(t,vec2(b.x,e.y)).rgb,1.)*(w12.x*w3.y); return max(r.rgb/r.a,0.); }
vec3 A_(vec2 u){ return sharp>.5?cat(A,u,aSz):texture(A,u).rgb; }
vec3 B_(vec2 u){ return sharp>.5?cat(B,u,bSz):texture(B,u).rgb; }
/* towards the rim of a frame it hands over to its neighbour, without a seam */
float rimw(vec2 u){ vec2 e=min(u,1.-u); return max(smoothstep(-.003,.075,min(e.x*1.4,e.y)),1e-3); }
float inv(float d){ return exp(-d*8.006368)*50.; }   /* 1/metre from the log depth */
const vec2 AS=vec2(1.7778,1.);
void main(){ vec2 p=(v-.5)*uvS+.5+uvO;
  /* what grows gives way: to the wind always, to a hand when it brushes past */
  if(sk>0.){ float w=texture(Sf,p).r*sk; vec2 e=(p-hand)*AS; vec2 br=vec2(sin(tm*1.13+p.x*8.+p.y*3.)*.55+sin(tm*2.41+p.x*19.-p.y*7.)*.28,sin(tm*1.57+p.x*11.)*.22)*.0017*(.7+.3*sin(tm*.37)); p-=w*(br+push*exp(-dot(e,e)/.016)); }
  /* the hand moves the lens a little: near things slide against far ones */
  if(hasD>.5){ float d=inv(al<.5?texture(Fa,p).z:texture(Fb,p).z); vec2 q=p-par*(d-k0); d=inv(al<.5?texture(Fa,q).z:texture(Fb,q).z); p-=par*(d-k0); }
  if(one>.5){ o=vec4(A_(clamp(p,.0005,.9995)),1.); return; }
  float be=1.-al; vec2 M[4]; vec2 a,b,m;
  a=p; for(int i=0;i<3;i++) a=p-al*texture(Fa,a).xy; M[0]=texture(Fa,a).xy;
  b=p; for(int i=0;i<3;i++) b=p-be*texture(Fb,b).xy; M[1]=-texture(Fb,b).xy;
  a=p-al*texture(Ta,p).xy; for(int i=0;i<2;i++) a=p-al*texture(Fa,a).xy; M[2]=texture(Fa,a).xy;
  b=p-be*texture(Tb,p).xy; for(int i=0;i<2;i++) b=p-be*texture(Fb,b).xy; M[3]=-texture(Fb,b).xy;
  /* most of the picture is of one mind: then one look is enough */
  { vec2 q=max(abs(M[0]-M[1]),max(abs(M[0]-M[2]),abs(M[0]-M[3]))); if(max(q.x*1.7778,q.y)<.0009&&blur<.012){ a=p-al*M[0]; b=p+be*M[0]; { float xa=rimw(a)*be,xb=rimw(b)*al; o=vec4(mix(A_(clamp(a,.0005,.9995)),B_(clamp(b,.0005,.9995)),xb/(xa+xb)),1.); return; } } }
  vec3 c=vec3(0.); float W=0.; vec2 bm=M[0]; float bw=-1.,bf=al; vec3 fb=vec3(0.); float zb=1e9; vec4 S[4]; float Z[4];
  for(int i=0;i<4;i++){ m=M[i]; a=p-al*m; b=p+be*m; vec4 fa=texture(Fa,a),fo=texture(Fb,b); float t=.0016+.045*length(m*AS), ea=length((fa.xy-m)*AS)/t, eb=length((fo.xy+m)*AS)/t; float xa=rimw(a),xb=rimw(b),va=exp(-ea*ea)*step(.002,xa),vb=exp(-eb*eb)*step(.002,xb); float z=min(va>.3?fa.z:9.,vb>.3?fo.z:9.); S[i]=vec4(va,vb,xa,xb); Z[i]=z; if(max(va,vb)>.3) zb=min(zb,z); }
  for(int i=0;i<4;i++){ m=M[i]; a=p-al*m; b=p+be*m; float va=S[i].x,vb=S[i].y, qa=be*S[i].z,qb=al*S[i].w, w=max(va*vb,.30*max(va,vb)); w*=exp(-max(Z[i]-zb,0.)*90.); w+=1e-5; float f0=qb/(qa+qb), f=qb*vb/(qa*va+qb*vb+1e-7); f=mix(f0,f,clamp((va+vb)*2.,0.,1.)); if(w>bw){ bw=w; bm=m; bf=f; } if(blur<.012){ c+=mix(A_(a),B_(b),f)*w; W+=w; } }
  if(blur<.012){ o=vec4(c/W,1.); return; }
  vec2 q=bm*blur; a=p-al*bm; b=p+be*bm; float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5; for(int i=0;i<9;i++){ float s=(float(i)+j-4.)/9.; c+=mix(texture(A,a+q*s).rgb,texture(B,b+q*s).rgb,bf); } o=vec4(c/9.,1.); }`;
export class Reel{
  /* m: manifest of one shot. get(name) gives bytes */
  constructor(gl,m,get,o={}){ this.gl=gl; this.m=m; this.n=m.n; this.get=get; this.T=new Map(); this.F=new Map(); this.fq=new Set(); this.free=[]; this.q=[]; this.pend=new Set(); this.dyn={}; this.max=o.max||32; this.ok=m.k&&typeof VideoDecoder!=='undefined'; this.onframe=o.onframe||(()=>{}); if(this.ok){ this.bytes=get(m.v); this.gop=[]; m.k.forEach((c,i)=>{ if(c[2]) this.gop.push(i); }); } }
  async open(){ if(!this.ok||this.dec) return; const c={codec:this.m.codec,codedWidth:this.m.w,codedHeight:this.m.h,optimizeForLatency:true,colorSpace:{primaries:'bt709',transfer:'iec61966-2-1',matrix:'bt709',fullRange:false}}; this.dec=new VideoDecoder({output:f=>{ this.q.push(f); this.onframe(); },error:e=>{ console.warn('film',e.message); this.dec=null; this.ok=false; }}); try{ this.dec.configure(c); }catch(e){ this.ok=false; } }
  gopOf(i){ let g=0; while(g+1<this.gop.length&&this.gop[g+1]<=i) g++; return g; }
  span(g){ return [this.gop[g],(this.gop[g+1]??this.n)-1]; }
  has(i){ return !!this.dyn[i]||this.T.has(i); }
  tex(i){ const d=this.dyn[i]; if(d&&d.tex) return d.tex; return this.T.get(i)||null; }
  /* where the film comes to rest there is a much larger still: it takes the place of that frame */
  high(t,calm){ const h=this.m.hi; if(!h) return; for(const k in h){ const d=Math.abs(+k-t); if(d<(calm?2.6:.9)&&!this.dyn[k]&&!this.hq?.has(k)){ (this.hq??=new Set()).add(k); createImageBitmap(new Blob([this.get(h[k])],{type:'image/avif'}),{colorSpaceConversion:'none',premultiplyAlpha:'none'}).then(b=>{ this.hq.delete(k); if(this.gone){ b.close(); return; } this.dyn[k]={tex:put(this.gl,tex(this.gl,b.width,b.height),b),own:1}; b.close(); this.onframe(); }); } else if(d>7&&this.dyn[k]&&this.dyn[k].own){ drop(this.gl,this.dyn[k].tex); delete this.dyn[k]; } } }
  /* a browser that cannot decode the reel still gets its key pictures */
  still(t){ const a=this.m.alt; if(!a) return; const k=Object.keys(a).map(Number).sort((x,y)=>Math.abs(x-t)-Math.abs(y-t)); this.aq??=new Set(); for(const i of k.slice(0,3)) if(!this.T.has(i)&&!this.aq.has(i)){ this.aq.add(i); createImageBitmap(new Blob([this.get(a[i])],{type:'image/avif'}),{colorSpaceConversion:'none'}).then(b=>{ this.aq.delete(i); if(!this.gone) this.T.set(i,put(this.gl,tex(this.gl,b.width,b.height),b)); b.close(); this.onframe(); }); } for(const i of k.slice(6)) if(this.T.has(i)){ drop(this.gl,this.T.get(i)); this.T.delete(i); } }
  maps(t,d){ const i0=Math.floor(t); for(const j of [0,d,-d,2*d,3*d,4*d]){ const i=Math.max(0,i0+j); if(i>=Math.max(1,this.n-1)||!this.m.f||!this.m.f[i]||this.F.has(i)||this.fq.has(i)) continue; this.fq.add(i); createImageBitmap(new Blob([this.get(this.m.f[i].b)],{type:'image/avif'}),{colorSpaceConversion:'none',premultiplyAlpha:'none'}).then(b=>{ this.F.set(i,put(this.gl,tex(this.gl,b.width,b.height),b)); b.close(); this.fq.delete(i); this.onframe(); }); } if(this.F.size>16) for(const [i,x] of this.F) if(Math.abs(i-i0)>7){ drop(this.gl,x); this.F.delete(i); } }
  /* keep what lies round the playhead, ask for what is missing, a little more in the direction of travel */
  tend(t,dir){ this.gone=false; this.maps(t,dir<0?-1:1); this.high(t,Math.abs(dir)<14); if(!this.ok){ this.still(t); return; } this.open(); const g=this.gopOf(clamp(Math.floor(t),0,this.n-1)), want=[g]; const N=this.gop.length, d=dir<0?-1:1; for(const j of [d,-d,2*d]) if(g+j>=0&&g+j<N) want.push(g+j); const keep=new Set(want);
    for(const [i,x] of this.T) if(!keep.has(this.gopOf(i))){ this.T.delete(i); this.free.push(x); }
    for(const w of want){ if(this.pend.size>1) break; if(this.pend.has(w)) continue; const [a,b]=this.span(w); let miss=false; for(let i=a;i<=b;i++) if(!this.T.has(i)) miss=true; if(!miss) continue; this.pend.add(w); for(let i=a;i<=b;i++){ const c=this.m.k[i]; try{ this.dec.decode(new EncodedVideoChunk({type:c[2]?'key':'delta',timestamp:i*1000,data:this.bytes.subarray(c[0],c[0]+c[1])})); }catch(e){ this.ok=false; return; } } this.dec.flush().then(()=>{ this.done=w; this.pend.delete(w); this.onframe(); }).catch(()=>this.pend.delete(w)); } }
  /* decoded frames go to the card a few at a time */
  pump(n=2){ let c=0; while(this.q.length&&c<n){ const f=this.q.shift(), i=Math.round(f.timestamp/1000); if(!this.T.has(i)){ const x=this.free.pop()||tex(this.gl,this.m.w,this.m.h); put(this.gl,x,f); this.T.set(i,x); c++; } f.close(); } return c; }
  near(i){ let b=-1,d=1e9; for(const j of this.T.keys()) if(Math.abs(j-i)<d){ d=Math.abs(j-i); b=j; } for(const j in this.dyn) if(this.dyn[j].tex&&Math.abs(j-i)<d){ d=Math.abs(j-i); b=+j; } return b; }
  drop(){ for(const x of this.T.values()) this.free.push(x); this.T.clear(); for(const x of this.free) drop(this.gl,x); this.free=[]; for(const x of this.F.values()) drop(this.gl,x); this.F.clear(); for(const f of this.q) f.close(); this.q=[]; if(this.dec){ try{ this.dec.close(); }catch(e){} this.dec=null; } this.pend.clear(); this.gone=true; for(const k in this.dyn) if(this.dyn[k].own){ drop(this.gl,this.dyn[k].tex); delete this.dyn[k]; } }
}
const mat=a=>[a[0],a[3],0,a[1],a[4],0,a[2],a[5],0];
export class Projector{
  constructor(gl){ this.gl=gl; this.p=prog(gl,SAMPLE); this.fine=prog(gl,FINE); this.fast=prog(gl,FAST); this.Q=[]; this.none=tex(gl,1,1); }
  /* full motion for the pair (i,i+1) of a reel, kept for the last few pairs */
  pair(r,i,A,B,F){ let q=this.Q.find(x=>x.r===r&&x.i===i&&x.A===A.t&&x.B===B.t); if(q){ q.n=performance.now(); return q; } const gl=this.gl, keep=gl.getParameter(gl.FRAMEBUFFER_BINDING), vp=gl.getParameter(gl.VIEWPORT); if(this.Q.length<4){ q={a:fbo(gl,960,540,{f:gl.RGBA16F}),b:fbo(gl,960,540,{f:gl.RGBA16F}),ta:fbo(gl,96,54,{f:gl.RGBA16F}),tb:fbo(gl,96,54,{f:gl.RGBA16F})}; this.Q.push(q); } else q=this.Q.reduce((a,b)=>a.n<b.n?a:b); Object.assign(q,{r,i,A:A.t,B:B.t,n:performance.now()}); const m=r.m.f[i], fSz=[F.w,F.h];
    for(const [t,ta,X,Y,g,row] of [[q.a,q.ta,A,B,m.F,0],[q.b,q.tb,B,A,m.G,1]]){ const u={aF:mat(g.a),rF:g.r,fSz,row}; gl.bindFramebuffer(gl.FRAMEBUFFER,ta.f); gl.viewport(0,0,96,54); this.fast.use(u,{F}); gl.tri(); gl.bindFramebuffer(gl.FRAMEBUFFER,t.f); gl.viewport(0,0,960,540); this.fine.use(u,{F,A:X,B:Y,T:ta}); gl.tri(); } gl.bindFramebuffer(gl.FRAMEBUFFER,keep); gl.viewport(...vp); return q; }
  /* draw reel r at time t into the bound target. view: {s,o}, blur: share of a frame the shutter stays open, par: sideways step of the lens, k0: what stays put (1/metre) */
  draw(r,t,view,blur=0,par=[0,0],k0=1.6,soft=null){ const gl=this.gl; t=clamp(t,0,r.n-1); let i=Math.min(Math.floor(t),Math.max(r.n-2,0)), al=t-i; const A=r.tex(i),B=r.n>1?r.tex(i+1):A,F=r.F.get(i); const base={uvS:view.s,uvO:view.o,k0,par,sk:soft?soft.k:0,tm:soft?soft.time:0,hand:soft?soft.hand:[0,0],push:soft?soft.push:[0,0]}, Sf=soft?soft.tex:this.none;
    if(r.n===1||!A||!B||!F||al<.0008||al>.9992){ let e=al>.5&&r.n>1?1:0, X=e?B:A, ok=!!X; if(!X){ const q=r.near(t); if(q<0) return false; X=r.tex(q); } const q=A&&B&&F?this.pair(r,i,A,B,F):null; this.p.use({...base,one:1,al:e,hasD:q?1:0,aSz:[X.w,X.h],bSz:[1,1],sharp:1,blur:0},{A:X,B:X,Fa:q?q.a:this.none,Fb:q?q.b:this.none,Ta:this.none,Tb:this.none,Sf}); gl.tri(); return ok; }
    const q=this.pair(r,i,A,B,F); this.p.use({...base,one:0,al,blur,hasD:1,sharp:blur<.25?1:0,aSz:[A.w,A.h],bSz:[B.w,B.h]},{A,B,Fa:q.a,Fb:q.b,Ta:q.ta,Tb:q.tb,Sf}); gl.tri(); return true; }
}
