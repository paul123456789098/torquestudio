// what happens between a picture on the reel and the screen: shutter, exposure, the water line, the grain
import {G} from './gl.js'; import {Reel} from './reel.js'; const plain=()=>Reel.plain;
const TONE=`
vec3 inv(vec3 c){ c=pow(c,vec3(2.2)); return c/(1.03-min(c,vec3(1.)));}
vec3 fwd(vec3 x){ return pow(1.03*x/(1.+x),vec3(1./2.2)); }`;
// one instant, guessed from its two neighbours; added up over the time the shutter is open
const OPEN=`uniform sampler2D a,b,m; uniform float k,w,fr; uniform vec2 S; uniform vec4 C; uniform int mode; out vec4 o; ${TONE}
void main(){ vec2 u=gl_FragCoord.xy/S;
 if(mode==1){ vec2 h=.5/vec2(textureSize(a,0)); vec3 c=vec3(0.); vec2 q=C.xy+clamp(u,0.,1.)*C.zw; vec2 e=C.zw/vec2(S.x/S.y,1.)*.012; for(int i=0;i<24;i++){ float r=sqrt((float(i)+.5)/24.)*1.5,t=float(i)*2.39996; c+=inv(texture(a,clamp(q+vec2(cos(t),sin(t))*r*e,C.xy+h,C.xy+C.zw-h)).rgb); } o=vec4(c/24.*w,w); return; }
 if(k<=0.){ o=vec4(inv(texture(a,u).rgb)*w,w); return; }
 vec2 fa=vec2(0.),fb=vec2(0.); if(fr>0.){ vec2 g=1./vec2(textureSize(m,0)), q=clamp(u*.5,g,.5-g); fa=(vec2(texture(m,q).r,texture(m,q+vec2(.5,0.)).r)-.5)*2.*fr; fb=(vec2(texture(m,q+vec2(0.,.5)).r,texture(m,q+vec2(.5,.5)).r)-.5)*2.*fr; }
 vec2 A=vec2(1.,S.x/S.y); vec3 p=inv(texture(a,u-fa*A*k).rgb),n=inv(texture(b,u-fb*A*(1.-k)).rgb); o=vec4(mix(p,n,k)*w,w); }`;
// light is light: exposures add, a brighter one burns out softly
const DEV=`uniform sampler2D t,t2,t3; uniform vec2 S; uniform float e,e2,e3; out vec4 o; ${TONE}
void main(){ ivec2 p=ivec2(gl_FragCoord.xy); vec4 c=texelFetch(t,p,0); vec3 x=c.rgb/max(c.a,1e-4)*e; if(e2>0.){ vec4 d=texelFetch(t2,p,0); x+=d.rgb/max(d.a,1e-4)*e2; } if(e3>0.){ vec4 d=texelFetch(t3,p,0); x+=d.rgb/max(d.a,1e-4)*e3; } o=vec4(fwd(x),1.); }`;
// the stride, laid end to end as far as the runner has got
const LONG=`uniform sampler2D t,t2; uniform vec2 S; uniform vec4 V,B; uniform float P,k,e,gain; out vec4 o; ${TONE}
vec3 at(sampler2D s,vec2 u,float l){ if(u.x<0.||u.x>1.||u.y<0.||u.y>1.) return vec3(0.); return inv(textureLod(s,u,l).rgb); }
void main(){ vec2 u=gl_FragCoord.xy/S; vec2 q=vec2(V.x+(u.x-.5)*V.z,V.y+(u.y-.5)*V.w); float l=log2(max(1.,V.z*3360./S.x)); vec3 c=vec3(0.); float i=floor(q.x/P);
 for(float j=-1.;j<=1.;j++){ float n=i+j-0.; if(n<0.||n>k) continue; vec2 p=vec2(q.x-n*P,q.y); vec3 q3=n>=k?at(t,p,l):at(t2,p,l); if(k>0.) q3*=smoothstep(1.,.93,p.y)*(n<.5?smoothstep(0.,.05,p.x):1.); c+=q3; } c*=e*gain; if(B.w>0.){ float d=(u.y-B.y)*S.y,x=(u.x-B.x)*S.x, on=smoothstep(-2.,2.,x), h=S.y/827., r=length(vec2(min(x,0.),d)); c+=B.w*(on*vec3(1.,.95,.88)*3.2*exp(-d*d/(1.1*h*h))+vec3(1.,.62,.34)*.34*exp(-r/(7.*h))+vec3(1.,.40,.16)*.034*exp(-r/(60.*h))); } o=vec4(fwd(c),1.); }`;
const LOOK=`uniform sampler2D L0,L1,Z0,Z1,N,Dp; uniform vec2 R,S0,S1,M,go; uniform float wet; uniform sampler2D T0; uniform vec4 V0,V1,C0,C1,W; uniform float on1,grain,dark,veil; uniform vec4 D; out vec4 o;
vec3 cr(sampler2D t,vec2 u,vec2 s){ vec2 p=u*s,c=floor(p-.5)+.5,f=p-c; vec2 w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w12=w1+w2; vec2 a=(c-1.)/s,b=(c+w2/w12)/s,d=(c+2.)/s;
 vec4 r=vec4(texture(t,vec2(b.x,b.y)).rgb,1.)*w12.x*w12.y+vec4(texture(t,vec2(b.x,a.y)).rgb,1.)*w12.x*w0.y+vec4(texture(t,vec2(a.x,b.y)).rgb,1.)*w0.x*w12.y+vec4(texture(t,vec2(d.x,b.y)).rgb,1.)*w3.x*w12.y+vec4(texture(t,vec2(b.x,d.y)).rgb,1.)*w12.x*w3.y; return max(r.rgb/r.a,0.); }
vec2 look(vec2 u,vec4 V,sampler2D Z,vec4 C){ vec2 q=V.zw+(u-V.zw)*V.xy; if(M.x!=0.||M.y!=0.){ float z=texture(Z,C.xy+clamp(q,.01,.99)*C.zw).r; q+=M*(z-.45); } return q; }
vec3 one(vec2 u){ return cr(L0,look(u,V0,Z0,C0),S0); } vec3 two(vec2 u){ return cr(L1,look(u,V1,Z1,C1),S1); }
float surf(float x,float t){ return sin(x*5.3+t*1.9)*.52+sin(x*11.7-t*2.7+1.3)*.27+sin(x*23.+t*4.1)*.10; }
// drops that have landed on the front of the lens: too close to be sharp, each one a small upside-down picture
vec3 lens(vec3 c,vec2 u){ if(wet<=0.) return c; vec4 d=texture(Dp,u); float on=d.a*smoothstep(d.b-.02,d.b+.02,wet); if(on<=.003) return c; vec2 n=d.rg*2.-1.; vec2 v=V0.zw+(clamp(u-n*vec2(.085,.14),0.,1.)-V0.zw)*V0.xy, h=.6/vec2(textureSize(T0,0)); vec2 q=clamp(C0.xy+v*C0.zw,C0.xy+h,C0.xy+C0.zw-h); vec3 r=texture(T0,q).rgb; r=r*(1.12-.34*n.y)+vec3(.035,.042,.05)*smoothstep(.5,1.,length(n)); return mix(c,r,on*.90); }
void main(){ vec2 u=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y)/R; vec3 c; float a=R.x/R.y;
 if(on1<.5) c=lens(one(u),u);
 else if(W.w<0.) c=u.y<W.x?one(vec2(u.x,u.y+1.-W.x)):two(vec2(u.x,u.y-W.x));
 else { float x=u.x*a,y=W.x+W.y*surf(x,W.z),sl=W.y*(surf(x+.02,W.z)-surf(x-.02,W.z))/.04,d=u.y-y,th=W.w;
  if(d>0.){ float e=exp(-d*9.); vec2 v=u; v.x+=e*sl*.10+e*.012*sin(u.y*60.+W.z*3.); v.y+=e*.035*sin(x*9.+W.z*1.7); c=two(clamp(v,0.,1.)); c+=vec3(.10,.15,.20)*exp(-d*34.)+c*.5*exp(-d*60.); c*=smoothstep(0.,.004,d)*.75+.25; }
  else if(d>-th-2.5/R.y){ float t=min(1.,-d/th), g=1.-t; vec2 v=vec2(u.x+sl*.12*g+.02*sin(x*7.+W.z)*g,y-th-g*g*.34); vec3 r=one(clamp(v,0.,1.)); float edge=smoothstep(0.,.10,t)*smoothstep(1.,.86,t); c=mix(r*.10,r*1.15,edge)+vec3(.75,.84,.92)*pow(max(0.,1.-abs(t-.80)*9.),2.)*(.10+.5*dot(r,vec3(.33))); float q=smoothstep(-th-2.5/R.y,-th+.5/R.y,d); if(q<1.) c=mix(lens(one(vec2(u.x+sl*.02,u.y)),u),c,q); }
  else { vec2 v=u; float e=exp((d+th)*60.); v.x+=sl*.02*e; c=lens(one(v),u); } }
 c*=mix(1.,D.w,smoothstep(D.z,0.,length((u-D.xy)*vec2(a,1.)))*step(.001,D.z)); c=c*dark+vec3(1.,.96,.90)*veil*1.15;
 vec2 g=gl_FragCoord.xy/256.; vec4 n=texture(N,g/go.y+go.x*vec2(.731,.417)),n2=texture(N,g/(go.y*2.3)+go.x*vec2(.313,.877)); float l=clamp(dot(c,vec3(.3,.55,.15)),0.,1.); float s=grain*(.30+1.25*sqrt(max(l*(1.05-l),0.))); c+=((n.a-.5)*1.5+(n.rgb-.5)*.7+(n2.a-.5)*.8)*s*3.2; o=vec4(c,1.); }`;
export class Film{
  constructor(cv,opt={}){ this.cv=cv; const g=this.g=new G(cv,opt.keep); this.P={open:g.program(OPEN),dev:g.program(DEV),long:g.program(LONG),look:g.program(LOOK)}; const gl=g.gl; const n=new Uint8Array(256*256*4); let s=7; const r=()=>{ s=(s*1664525+1013904223)>>>0; return s/4294967296; }; for(let i=0;i<n.length;i++){ const v=(r()+r()+r()+r())/4; n[i]=Math.max(0,Math.min(255,Math.round(127.5+(v-.5)*300))); }
    this.noise=g.tex(256,256); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,256,256,0,gl.RGBA,gl.UNSIGNED_BYTE,n); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.REPEAT); this.drops=this.rain(); this.black=g.tex(1,1); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([0,0,0,255])); this.T={}; this.g.ready(this.P.open); this.g.ready(this.P.dev); this.g.ready(this.P.look); }
  // where water lands on the glass, how it bends the picture, and in what order it arrives
  rain(){ const W=1024,H=560,p=new Uint8Array(W*H*4), gl=this.g.gl; for(let i=0;i<p.length;i+=4){ p[i]=p[i+1]=128; p[i+2]=255; } let s=91; const r=()=>{ s=(s*1664525+1013904223)>>>0; return s/4294967296; }; const list=[]; for(let i=0;i<46;i++){ const q=Math.pow(r(),2.4); list.push([W*(.03+.94*r()),H*(.04+.90*r()),7+40*q,.10+.86*r(),r()*6.28,1+.35*r()]); } list.sort((a,b)=>a[2]-b[2]);
    for(const [x,y,R,o,ph,sq] of list) for(let j=Math.max(0,y-R*1.7|0);j<Math.min(H,y+R*1.7);j++) for(let i=Math.max(0,x-R*1.5|0);i<Math.min(W,x+R*1.5);i++){ const dx=(i-x)/R,dy=(j-y)/(R*sq), t=Math.atan2(dy,dx), k=1+.10*Math.sin(2*t+ph)+.06*Math.sin(3*t-ph), d=Math.hypot(dx,dy)/k; if(d>=1.16) continue; const m=d<.62?1:Math.max(0,1-(d-.62)/.54), a=m*m*(3-2*m), e=(j*W+i)*4; if(a*255<p[e+3]) continue; const b=Math.min(1,d); p[e]=128+127*dx/Math.max(d,1e-3)*b*b/k; p[e+1]=128+127*dy/Math.max(d,1e-3)*b*b/k; p[e+2]=o*255; p[e+3]=a*255; }
    const t=this.g.tex(W,H); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,W,H,0,gl.RGBA,gl.UNSIGNED_BYTE,p); return t; }
  size(w,h,d){ this.w=w; this.h=h; this.d=d; const W=Math.round(w*d),H=Math.round(h*d); if(this.cv.width!==W||this.cv.height!==H){ this.cv.width=W; this.cv.height=H; } }
  buf(k,w,h){ const t=this.T[k]; if(t&&t.w===w&&t.h===h) return t; if(t) this.g.free(t); return this.T[k]=this.g.target(w,h); }
  // expose reel r from moment f0 to moment f1 onto a buffer; returns false while only the small picture is there
  expose(r,f0,f1,key,taps=8,size){ const g=this.g,h=r.h,to=size?this.buf(key,size[0],size[1]):this.buf(key,h.w,h.h); const span=Math.abs(f1-f0), n=span<.02?1:Math.min(taps,Math.max(2,Math.ceil(span*1.6)+1)); const use=[]; for(let j=0;j<n;j++){ const f=Math.max(0,Math.min(r.n-1,n===1?f1:f1+(f0-f1)*j/n)); if(r.has(f)) use.push(f); }
    g.clear(to); const S=[to.w,to.h]; if(!use.length){ const i=r.near(f1), q=r.frame(i); if(q&&Math.abs(i-f1)<=(plain()?8:r.S.m?2.5:9)) { g.draw(this.P.open,{a:q,b:q,m:this.black,k:0,w:1,fr:0,S,C:[0,0,1,1],mode:0},to,true); return true; } g.draw(this.P.open,{a:r.small,b:r.small,m:this.black,k:0,w:1,fr:0,S,C:r.cell(f1),mode:1},to,true); return false; }
    const w=1/use.length; for(const f of use){ const i=Math.floor(f), k=f-i, a=r.frame(i), b=k>1e-3?r.frame(Math.min(r.n-1,i+1)):a, m=k>1e-3&&r.flow(i); g.draw(this.P.open,{a,b,m:m||this.black,k:k>1e-3?k:0,w,fr:m?h.fr:0,S,C:[0,0,1,1],mode:0},to,true); } return true; }
  develop(src,e,to,src2,e2=0,src3,e3=0){ const t=this.buf(to,src.w,src.h); this.g.draw(this.P.dev,{t:src,t2:src2||this.black,t3:src3||this.black,S:[src.w,src.h],e,e2,e3},t); return t; }
  // V: how much of the picture is seen and round which point
  cover(w,h){ const a=this.w/this.h, b=w/h; return a>b?[1,b/a]:[a/b,1]; }
  show(q){ const g=this.g; const u={L0:q.L0,L1:q.L1||q.L0,Z0:q.Z0||this.black,Z1:q.Z1||q.Z0||this.black,N:this.noise,Dp:this.drops,T0:q.T0||this.black,wet:q.wet||0,R:[this.cv.width,this.cv.height],S0:[q.L0.w,q.L0.h],S1:q.L1?[q.L1.w,q.L1.h]:[1,1],M:q.M||[0,0],V0:q.V0,V1:q.V1||[1,1,.5,.5],C0:q.C0||[0,0,1,1],C1:q.C1||[0,0,1,1],W:q.W||[2,0,0,0],on1:q.L1?1:0,grain:q.grain??.03,go:[q.seed||0,Math.max(1,this.d*.8)],dark:q.dark??1,veil:q.veil||0,D:q.D||[0,0,0,1]}; g.draw(this.P.look,u,null); }
}
