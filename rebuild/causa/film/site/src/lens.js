// between two pictures: every point is carried to where it is at this very moment, by the same matrices the renderer used. Then the camera: motion blur, live water, grain
import {mul,inv,mixM,flip,I,quat,rot} from './mat.js';
import {W,H,DW,DH,AR,PT} from './reel.js';
const VS=`#version 300 es
out vec2 w; void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);w=vec2(p.x,1.-p.y);gl_Position=vec4(p*2.-1.,0.,1.);}`;
const COMMON=`
precision highp float; precision highp int; precision highp usampler2D;
uniform highp sampler2D Mx; const vec2 S=vec2(${DW}.,${DH}.); const float HW=${AR.toFixed(8)};
vec3 mm(int set,int c,vec4 q){int y=set*64+c;return vec3(dot(texelFetch(Mx,ivec2(0,y),0),q),dot(texelFetch(Mx,ivec2(1,y),0),q),dot(texelFetch(Mx,ivec2(2,y),0),q));}
uniform vec3 Dz[4]; vec4 mv(int set,uvec4 d,vec4 q){ if((d.r&128u)>0u)q.xyz+=float(d.g|(d.b<<8u))/64.*Dz[set]; return q; } // a shadow or the edge of the water slides over the sand
vec4 back(uvec4 d,vec4 L,vec4 G,vec2 s){ // the point behind a pixel, in the space of that camera
  vec3 r=vec3((s.x-.5+L.y)*L.x,((.5-s.y)*HW+L.z)*L.x,-1.); int k=int(d.r&31u);
  if(k==0)return vec4(r,0.);
  if(k==1){float dz=dot(r,G.xyz);return vec4(r*(dz<-1e-5?min(-G.w/dz,1e5):1e5),1.);}
  return vec4(r*exp2(min((float(d.g|(d.b<<8u))-256.)/128.,17.)),1.); }`;
// every small tile of a picture flies to its place at this moment, what is nearer covers what is farther
const TILE=`#version 300 es${COMMON}
uniform usampler2D D; uniform vec4 L,G,crop,Lt,Gt; uniform int set; uniform mat3 Hr; uniform vec3 Ht; out vec2 off; flat out vec2 inf;
vec3 fly(uvec4 d,vec2 s,out float far){ vec4 q=back(d,L,G,s); far=q.w; vec3 e=mm(set,int(d.r&63u),mv(set,d,q)); float k_=(d.r&64u)>0u?max(0.,-dot(e,Gt.xyz)/Gt.w):q.w; vec3 h=Hr*e+Ht*k_; return vec3(h.x/Lt.x-(.5-Lt.y)*h.z,-h.y/(HW*Lt.x)-(.5+Lt.z/HW)*h.z,-h.z); }
void main(){ int id=gl_VertexID>>2,k=gl_VertexID&3; ivec2 c=ivec2(id%${DW},id/${DW}); uvec4 d=texelFetch(D,c,0); vec2 o=vec2(k&1,k>>1),s=(vec2(c)+o*1.3-.15)/S,T; float far,z;
  bool wt=(d.r&64u)>0u,sp=(d.r&95u)==31u; if(wt||(d.r&31u)>1u){ // water, spray and every solid thing are a cloth: tiles hold each other by the corners, unless one is much farther than the other
    s=(vec2(c)+o)/S; vec3 a=vec3(0.); float n=0.; for(int m=0;m<4;m++){ ivec2 e=c+ivec2((k&1)-1+(m&1),(k>>1)-1+(m>>1)); if(e.x<0||e.y<0||e.x>=${DW}||e.y>=${DH})continue; uvec4 h=texelFetch(D,e,0); if(wt?(h.r&64u)==0u:!sp&&(h.r!=d.r||abs(int(h.g|(h.b<<8u))-int(d.g|(d.b<<8u)))>9))continue; vec3 p=fly(h,s,far); if(p.z>.02){a+=vec3(p.xy/p.z,far==0.?0.:1./p.z);n+=1.;} } if(n<.5){gl_Position=vec4(3.,3.,3.,1.);return;} T=a.xy/n; z=n/max(a.z,1e-6); vec2 r=(o*.3-.15)/S; s+=r; T+=r;
  } else { vec3 p=fly(d,s,far); if(p.z<.02){gl_Position=vec4(3.,3.,3.,1.);return;} T=p.xy/p.z; z=far==0.?1e6:p.z*((d.r&128u)>0u?.99:1.); }
  vec2 w=(T-crop.xy)/crop.zw; off=s-T; inf=vec2(z,float(d.r)+1.); gl_Position=vec4(w*2.-1.,z>9e5?.999999:1.-.1/(z+.05),1.); }`;
const TILEF=`#version 300 es
precision highp float; in vec2 off; flat in vec2 inf; out vec4 o; void main(){o=vec4(off,inf);}`;
const FLOW=`#version 300 es${COMMON}
in vec2 w; layout(location=0) out vec4 o0; layout(location=1) out vec4 o1;
uniform usampler2D Di,Dj; uniform sampler2D Fi,Fj; uniform vec4 Li,Lj,Gi,Gj,crop,Lh,Gh; uniform float t,still,rs;
void main(){
  vec2 T=crop.xy+vec2(w.x,1.-w.y)*crop.zw; ivec2 g=ivec2(gl_FragCoord.xy);
  if(still>.5){ uint r=texelFetch(Di,ivec2(clamp(T,0.,.9999)*S),0).r; o0=vec4(0.); o1=vec4(still>1.5?1.-t:1.,0.,0.,(r&64u)>0u?1.:(r&31u)==0u?2.:(r&31u)==1u?3.:0.); return; }
  vec4 a=texelFetch(Fi,g,0),b=texelFetch(Fj,g,0); vec2 sa=T+a.xy,sb=T+b.xy; if(a.w<.5&&b.w<.5){ // nobody saw what is there: take the next thing behind the one that has just moved away, as close as it can be found
    vec2 sz=vec2(textureSize(Fi,0)); float zn=1e9,bz=1e9,cn=0.; vec4 fa=vec4(0.),fb=vec4(0.),xa=fa,xb=fb; for(int r=1;r<8;r++){ vec4 X[8],Y[8]; vec2 Q[8]; for(int k=0;k<8;k++){ float an=float(k)*.7854; ivec2 o=ivec2(round(vec2(cos(an),sin(an))*float(r*r+1)*rs)); if(r==1)o=ivec2(sign(vec2(cos(an),sin(an))*step(vec2(.1),abs(vec2(cos(an),sin(an))))));
        ivec2 h=g+o; X[k]=Y[k]=vec4(0.); if(any(lessThan(h,ivec2(0)))||any(greaterThanEqual(h,ivec2(sz))))continue; vec2 dt=vec2(o)/sz*crop.zw; X[k]=texelFetch(Fi,h,0); Y[k]=texelFetch(Fj,h,0); X[k].xy+=dt; Y[k].xy+=dt; X[k].z=min(X[k].z,6e4); Y[k].z=min(Y[k].z,6e4); if(X[k].w>.5&&X[k].z<zn){zn=X[k].z;cn=X[k].w;} if(Y[k].w>.5&&Y[k].z<zn){zn=Y[k].z;cn=Y[k].w;} }
      bool mv=(uint(max(cn-1.,0.)+.5)&31u)>2u; // a moving thing does not hide itself: look for something else behind it
      for(int k=0;k<8;k++){ if(X[k].w>.5&&xa.w<.5&&xb.w<.5)xa=X[k]; if(Y[k].w>.5&&xb.w<.5&&xa.w<.5)xb=Y[k]; if(X[k].w>.5&&X[k].z>zn*1.008&&X[k].z<bz*.995&&!(mv&&abs(X[k].w-cn)<.5)){bz=X[k].z;fa=X[k];fb=vec4(0.);} if(Y[k].w>.5&&Y[k].z>zn*1.008&&Y[k].z<bz*.995&&!(mv&&abs(Y[k].w-cn)<.5)){bz=Y[k].z;fb=Y[k];fa=vec4(0.);} }
      if(bz<9e8)break; }
    if(bz>9e8){fa=xa;fb=xb;} a=fa;b=fb;sa=T+a.xy;sb=T+b.xy; }
  float va=a.w>.5&&sa.x>=0.&&sa.y>=0.&&sa.x<=1.&&sa.y<=1.?1.:0.,vb=b.w>.5&&sb.x>=0.&&sb.y>=0.&&sb.x<=1.&&sb.y<=1.?1.:0.;
  uint ra=uint(max(a.w-1.,0.)+.5),rb=uint(max(b.w-1.,0.)+.5); float tol=(ra&191u)==(rb&191u)?1.10:1.004; float ka=1.,kb=1.; if(va*vb>0.&&(ra&rb&64u)==0u&&(ra&95u)!=31u&&(rb&95u)!=31u){ if(a.z>b.z*tol)ka=1.-smoothstep(.02,.35,t); else if(b.z>a.z*tol)kb=1.-smoothstep(.02,.35,1.-t); } // next to a real picture that picture is right
  if(va*vb>0.){ vec2 qa=min(sa,1.-sa),qb=min(sb,1.-sb); ka*=clamp(min(qa.x,qa.y)*26.,.002,1.); kb*=clamp(min(qb.x,qb.y)*26.,.002,1.); } // no seam where one of the pictures ends
  float wa=(1.-t)*va*ka,wb=t*vb*kb; if(va+vb<.5){wa=1.-t;wb=t;a.xy=b.xy=vec2(0.);} vec2 v=vec2(0.);
  if(wa>=wb){ if(va>0.){uvec4 e=texelFetch(Di,ivec2(clamp(sa,0.,.9999)*S),0);vec3 p=mm(2,int(ra&63u),mv(2,e,back(e,Li,Gi,sa)));if(p.z>.02)v=p.xy/p.z-sa;} } else {uvec4 e=texelFetch(Dj,ivec2(clamp(sb,0.,.9999)*S),0);vec3 p=mm(3,int(rb&63u),mv(3,e,back(e,Lj,Gj,sb)));if(p.z>.02)v=sb-p.xy/p.z;}
  uint r=wa>wb?ra:rb; o0=vec4(a.xy,b.xy); float zz=wa>wb?a.z:b.z; o1=vec4(wa/max(wa+wb,1e-5),clamp(v,-1.,1.),((r&64u)>0u?1.:(r&31u)==0u?2.:(r&31u)==1u||(r&31u)==2u&&abs(zz*-dot(vec3((T.x-.5+Lh.y)*Lh.x,((.5-T.y)*HW+Lh.z)*Lh.x,-1.),Gh.xyz)/Gh.w-1.)<.2?3.:0.)+clamp(log2(max(zz,1.))/20.,0.,.96)); }`;
const PVS=`#version 300 es
precision highp float; out vec2 w; flat out vec3 fl; uniform sampler2D Ci,Cj,A0,A1; uniform vec4 crop; uniform vec3 sunp;
vec3 at(vec2 p){ ivec2 g=ivec2(clamp(p,0.,.99999)*vec2(textureSize(A0,0))); vec4 a=texelFetch(A0,g,0); float k=texelFetch(A1,g,0).x; vec2 T=crop.xy+p*crop.zw; return textureLod(Ci,T+a.xy,0.).rgb*k+textureLod(Cj,T+a.zw,0.).rgb*(1.-k); }
void main(){ vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);w=vec2(p.x,1.-p.y);gl_Position=vec4(p*2.-1.,0.,1.); fl=vec3(sunp.xy,0.); if(sunp.z>0.){ float v=0.; for(int i=0;i<13;i++){ float a=float(i)*2.4,r=sqrt(float(i)/13.)*.0085; vec2 q=sunp.xy+vec2(cos(a)*.547,sin(a))*r; if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){ vec3 c=at(q); v+=smoothstep(.62,.93,dot(c,vec3(.3,.59,.11))); } } vec2 o=max(vec2(0.),abs(sunp.xy-.5)-.5); fl.z=v/13.*sunp.z*exp(-dot(o,o)*90.); } }`;
const PIC=`#version 300 es
precision highp float; in vec2 w; flat in vec3 fl; out vec4 o;
uniform sampler2D Ci,Cj,A0,A1,Gr; uniform vec4 crop,cam,ray,seed; uniform float spd,time,px,grain,hot,wet; uniform vec3 fx,fy,fz,sunv; uniform sampler2D Tr,Gl; uniform vec4 tro,rp[10],lr; uniform vec2 la; uniform int nr;
uniform sampler2D Sg; uniform vec4 sgr; uniform mat3 T2R,T2I,T2J,I2R,J2R,bT2R,bT2I,bT2J,bI2R,bJ2R; uniform float sgn,tt;
bool crisp=false; const vec2 TS=vec2(${W}.,${H}.);
vec3 tx(sampler2D C,vec2 u){ if(!crisp)return textureLod(C,u,0.).rgb; // a sharper way to enlarge: five looks instead of one
  vec2 p=u*TS,c=floor(p-.5)+.5,f=p-c,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w=w1+w2,q=(c+w2/w)/TS,a=(c-1.)/TS,b=(c+2.)/TS; float k=w.x*w.y,l=w0.x*w.y,r=w3.x*w.y,t=w.x*w0.y,d=w.x*w3.y;
  vec3 m=textureLod(C,q,0.).rgb; vec3 o=(m*k+textureLod(C,vec2(a.x,q.y),0.).rgb*l+textureLod(C,vec2(b.x,q.y),0.).rgb*r+textureLod(C,vec2(q.x,a.y),0.).rgb*t+textureLod(C,vec2(q.x,b.y),0.).rgb*d)/(k+l+r+t+d); return clamp(o,0.,1.); }
vec2 sgA(mat3 h,vec2 s){ vec3 q=h*vec3(s,1.); vec2 u=(q.xy/q.z-sgr.xy)/sgr.zw; return min(u.x,u.y)<=0.||max(u.x,u.y)>=1.?vec2(0.):textureLod(Sg,u,0.).rg; }
float inI(vec2 s){ return max(sgA(I2R,s).r,sgA(bI2R,s).g); } float inJ(vec2 s){ return max(sgA(J2R,s).r,sgA(bJ2R,s).g); }
float vi(vec2 s){ s=(s*2.-1.)*vec2(${AR>1?(1/AR).toFixed(6):'1.'},${AR>1?'1.':AR.toFixed(6)}); float r=dot(s,s); return 1.-.22*r/(1.+.25*r); }
vec3 vg(vec3 c,vec2 s,float o){ float m=pow(o/vi(s),1.486); return c*m/(1.-c+c*m); } // the corners of a picture are darker: when it is carried elsewhere that must not travel with it
vec3 bk(vec2 p,vec2 d){ ivec2 g=ivec2(min(p,.99999)*vec2(textureSize(A0,0))); vec4 a=texelFetch(A0,g,0); float k=texelFetch(A1,g,0).x; vec2 T0=crop.xy+p*crop.zw,T=T0+d,si=T+a.xy,sj=T+a.zw;
  float vo=vi(T0); if(sgn<.5){ vec3 c=k>.004?vg(tx(Ci,si),si,vo)*k:vec3(0.); return k<.996?c+vg(tx(Cj,sj),sj,vo)*(1.-k):c; }
  // the sign is a layer of its own: behind it goes what is behind it, and it lies on top
  float wi=k>.004?k*(1.-smoothstep(.03,.30,inI(si))):0.,wj=k<.996?(1.-k)*(1.-smoothstep(.03,.30,inJ(sj))):0.; vec3 c=vec3(0.); if(wi+wj>.02)c=((wi>.004?vg(tx(Ci,si),si,vo)*wi:vec3(0.))+(wj>.004?vg(tx(Cj,sj),sj,vo)*wj:vec3(0.)))/(wi+wj);
  else { float n=0.; for(int q=0;q<14;q++){ float an=float(q)*2.4,r=.0022+.0010*float(q); vec2 o=vec2(cos(an),sin(an)*1.83)*r; if(inI(si+o)<.04){c+=textureLod(Ci,si+o,0.).rgb;n+=1.;} if(inJ(sj+o)<.04){c+=textureLod(Cj,sj+o,0.).rgb;n+=1.;} } c=n>0.?c/n:textureLod(Ci,si,0.).rgb; }
  return c; }
vec4 ly(mat3 R,mat3 A,mat3 B,vec2 T0,vec2 ch){ float al=dot(sgA(R,T0),ch); if(al<=.004)return vec4(0.); vec2 t=T0; if(al<.99){ vec2 e=vec2(.0007,.0013),G=vec2(dot(sgA(R,T0+vec2(e.x,0.))-sgA(R,T0-vec2(e.x,0.)),ch),dot(sgA(R,T0+vec2(0.,e.y))-sgA(R,T0-vec2(0.,e.y)),ch)); t+=G/max(length(G),.02)*e*(1.-al)*1.3; } vec3 q1=A*vec3(t,1.),q2=B*vec3(t,1.); return vec4((tx(Ci,q1.xy/q1.z)*(1.-tt)+tx(Cj,q2.xy/q2.z)*tt)*al,al); }
vec4 sg(vec2 T0){ vec4 b=ly(bT2R,bT2I,bT2J,T0,vec2(0.,1.)); if(b.a>.995)return b; return b+ly(T2R,T2I,T2J,T0,vec2(1.,0.))*(1.-b.a); } // the letters, and the face of the beam in front of their feet
vec3 at(vec2 p,vec2 d){ if(sgn<.5)return bk(p,d); vec4 e=sg(crop.xy+p*crop.zw); return e.a>.995?e.rgb:bk(p,d)*(1.-e.a)+e.rgb; }
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float vn(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y)*2.-1.;}
const float HW_=${AR.toFixed(8)};
vec2 rings(vec2 q){ vec2 g=vec2(0.); for(int i=0;i<10;i++){ if(i>=nr)break; vec2 e=q-rp[i].xy; float r=length(e)+1e-3,a=rp[i].z,c=r-a*(1.15+.25*rp[i].w); if(c>1.1)continue; float n=1.+a*1.6; g+=e/r*cos(c*15./(1.+a*.35))*exp(-c*c*7./n)*exp(-a*1.05)*smoothstep(0.,.10,a)*rp[i].w; } return g; }
float hh(vec2 u){ vec4 t=textureLod(Tr,u,0.); float g=max(t.x,t.z); return max(t.y,t.w)*(1.-min(1.,g*34.))-g; }
vec4 sand(vec2 q){ vec2 u=(q-tro.xy)*tro.z; if(min(u.x,u.y)<.004||max(u.x,u.y)>.996)return vec4(1.,1.,1.,0.); const float e=1./1280.; float h=hh(u),hx=hh(u+vec2(e,0.))-hh(u-vec2(e,0.)),hy=hh(u+vec2(0.,e))-hh(u-vec2(0.,e)); vec2 sd=normalize(sunv.xy); float te=sunv.z/length(sunv.xy),sh=0.; for(int i=1;i<9;i++){ float l=float(i)*float(i)*.0052+.006; sh=max(sh,smoothstep(0.,.006,hh(u+sd*l*tro.z)-h-l*te)); } float on=abs(hx)+abs(hy)+abs(h)+sh*.02; if(on<1e-4)return vec4(1.,1.,1.,0.);
  vec3 n=normalize(vec3(-hx/.025,-hy/.025,1.)); const vec3 A=vec3(.098,.086,.078),B=vec3(1.08,1.,.86); vec3 f=(A*(1.-min(.45,max(0.,-h)*7.))+B*max(dot(n,sunv),0.)*(1.-sh))/(A+B*sunv.z)*(1.-min(.22,max(0.,-h)*5.)); return vec4(min(f,vec3(2.1)),min(1.,on*260.)); }
void main(){
  vec2 c=w-.5; vec4 m=texelFetch(A1,ivec2(w*vec2(textureSize(A1,0))),0); float z0=exp2(fract(m.w)*20.); m.w=floor(m.w); vec2 d=vec2(0.),gq=vec2(1e6),gd=vec2(0.); float gn=0.;
  if(m.w>.5&&m.w<1.5||m.w>2.5&&tro.w>.5){ // the water never stands still
    vec2 T=crop.xy+w*crop.zw; vec3 r=vec3((T.x-.5+ray.y)*ray.x,((.5-T.y)*${AR.toFixed(8)}+ray.z)*ray.x,-1.); vec3 g=vec3(dot(fx,r),dot(fy,r),dot(fz,r)); float l=g.z<-1e-4?-cam.z/g.z:1e4; if(l<900.&&m.w>2.5){gq=cam.xy+g.xy*l; gd=normalize(g.xy)*l*l/max(cam.z,.2)*ray.x/px;} else if(l<900.){ vec2 q=cam.xy+g.xy*l; if(nr>0&&l<90.){ vec2 rg=rings(q); vec2 vd=normalize(g.xy); float al=dot(rg,vd),ac=dot(rg,vec2(vd.y,-vd.x)); d=vec2(ac*.022,al*.085)*min(1.,16./l); gn=(al+ac*.35)*min(1.,24./l); if(texelFetch(A1,ivec2(clamp(w+d,0.,.9999)*vec2(textureSize(A1,0))),0).w>=3.){d=vec2(0.);gn*=.25;} } float a=vn(q*vec2(.9,2.1)+vec2(time*.35,time*.62))*.6+vn(q*vec2(2.3,5.1)+vec2(-time*.5,time*1.1))*.4, b=vn(q*vec2(1.3,2.9)+vec2(7.+time*.4,-time*.55)); d+=vec2(b*.0007,a*.0016)*min(1.,14./l)*smoothstep(.0,.35,1.-exp(-l*.12))*hot; } }
  // the shutter is open for half a frame: what moves is smeared over what stands, never the other way round
  vec2 A1s=vec2(textureSize(A1,0)),pp=vec2(px,px*A1s.y/A1s.x),v=m.yz*spd/crop.zw,vm=v; float L0=length(v*pp),L=L0,j=0.; vec3 q; if(abs(spd)>.01){ j=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy)+floor(seed.xy*61.)*vec2(5.588238,5.588238),vec2(.06711056,.00583715)))); for(int i=0;i<7;i++){ float an=(j+float(i))*.8976,r=(.12+.88*fract(j*7.+float(i)*.382))*px*.017; vec2 e=texelFetch(A1,ivec2(clamp(w+vec2(cos(an),sin(an))*r/pp,0.,.9999)*A1s),0).yz*spd/crop.zw; float l=length(e*pp); if(l>L*1.15+1.){L=l;vm=e;} } }
  vec4 e0=vec4(0.); vec2 us=vec2(0.); if(sgn>.5){ vec2 T0=crop.xy+w*crop.zw; vec3 a=bT2I*vec3(T0,1.),b=bT2J*vec3(T0,1.); us=(b.xy/b.z-a.xy/a.z)*spd; if(length(us/crop.zw*pp)<1.5){crisp=true;e0=sg(T0);crisp=false;} else { for(int i=0;i<6;i++)e0+=sg(T0+us*((float(i)+j)/6.-.5)); e0/=6.; } }
  if(e0.a>.995)q=e0.rgb; else { if(L<1.5){crisp=true;q=bk(w,d);crisp=false;} else{ int n=int(clamp(L/5.,4.,13.)); float W=1./max(L0*.5,1.),k0=max(L0*.5,.5); q=bk(w,d)*W; for(int i=0;i<n;i++){ float f=(float(i)+j)/float(n)-.5,T=abs(f)*L; vec2 y=clamp(w+vm*f,0.,.9999); vec4 e=texelFetch(A1,ivec2(y*A1s),0); float ky=max(length(e.yz*spd/crop.zw*pp)*.5,.5),zy=exp2(fract(e.w)*20.),fr=clamp(1.-(zy/z0-1.)*14.,0.,1.),bh=clamp(1.-(z0/zy-1.)*14.,0.,1.);
      float a=fr*max(0.,1.-T/ky)+bh*max(0.,1.-T/k0)+(1.-smoothstep(.95*ky,1.05*ky,T))*(1.-smoothstep(.95*k0,1.05*k0,T))*2.; if(a>.001){q+=bk(y,d)*a;W+=a;} } q/=W; } q=q*(1.-e0.a)+e0.rgb; }
  float r2=dot(c,c); float e=r2*r2*.006; if(L<1.5&&e>.00004){ q.r=at(w+c*e,d).r; q.b=at(w-c*e,d).b; } // the edge of the glass
  if(la.x>.003){ // the lamp under a slab that the hand is on, and its light in the water
    vec2 T=crop.xy+w*crop.zw; vec3 r=vec3((T.x-.5+ray.y)*ray.x,((.5-T.y)*HW_+ray.z)*ray.x,-1.),g=vec3(dot(fx,r),dot(fy,r),dot(fz,r)); float k=(la.y-cam.y)/g.y; vec3 p=vec3(cam.x+g.x*k,la.y,cam.z+g.z*k); bool wt=m.w>.5&&m.w<1.5; if(k>0.&&(wt?p.z<0.:p.z>-.2)){ float z=abs(p.z),e=smoothstep(lr.x-.05,lr.x+.05,p.x)*smoothstep(lr.y+.05,lr.y-.05,p.x)*smoothstep(lr.w+.06,lr.w-.06,z); q*=1.+la.x*e*vec3(1.,.90,.74)*(.10+.46*exp(-z*.42)); } }
  if(gq.x<9e5){ vec4 s0=sand(gq),s1=sand(gq+gd*.34),s2=sand(gq-gd*.34); float k=(s0.a+s1.a+s2.a)/3.; if(k>.002){ vec3 f=(mix(vec3(1.),s0.rgb,s0.a)+mix(vec3(1.),s1.rgb,s1.a)+mix(vec3(1.),s2.rgb,s2.a))/3.; q*=sqrt(f); } } q*=1.+clamp(gn*1.15,-.38,.30);
  if(wet>.5){ vec4 g=texture(Gl,vec2(w.x,1.-w.y)); if(g.a>.003){ vec2 z=clamp(w+g.xy/max(g.a,.02)*1.,.002,.998); vec3 k=(at(z,vec2(0.))+at(clamp(z+vec2(.008,.005),.002,.998),vec2(0.))+at(clamp(z-vec2(.008,.005),.002,.998),vec2(0.))+at(clamp(z+vec2(-.005,.010),.002,.998),vec2(0.))+at(clamp(z-vec2(-.005,.010),.002,.998),vec2(0.)))/5.; q=mix(q,k*(g.z/max(g.a,.02)),g.a); } }
  if(fl.z>.004){ // what a lens does when the sun looks into it: a veil, and a few reflections between the glasses
    const vec2 as=vec2(1.828,1.); vec2 u=(w-.5)*as,v_=(fl.xy-.5)*as; float r=length(u-v_); vec3 g=vec3(1.,.74,.42)*(.13/(1.+r*r*46.)+.055/(1.+r*r*5.));
    float a1=length(u+v_*.42),a2=length(u+v_*.78),a3=length(u+v_*1.36),a4=length(u-v_*.46); g+=vec3(.42,.62,.34)*.050*smoothstep(.052,.034,a1)*(.55+.45*smoothstep(.0,.05,a1)); g+=vec3(.85,.42,.20)*.040*smoothstep(.105,.080,a2)*smoothstep(.02,.10,a2); g+=vec3(.30,.42,.75)*.046*smoothstep(.150,.110,a3)*(.35+.65*smoothstep(.04,.13,a3)); g+=vec3(.95,.60,.30)*.036*smoothstep(.028,.016,a4); q=1.-(1.-q)*(1.-min(g*fl.z,.9)); }
  vec2 gp=gl_FragCoord.xy/512.*seed.z; vec3 n=texture(Gr,gp+seed.xy).rgb+texture(Gr,gp*.61+seed.yx).rgb-1.; float l=dot(q,vec3(.3,.59,.11)); q+=n*grain*(.35+1.3*sqrt(clamp(l*(1.-l),0.,1.)));
  o=vec4(q*seed.w,1.); }`;
// a plane of a thing as the camera sees it: three by three
const UP=PT?2:1,OUT=PT?1:2; const hom=(V,M,z=0)=>{ const o=new Float64Array(9); for(let r=0;r<3;r++){ const a=V[r*4],b=V[r*4+1],c=V[r*4+2]; o[r*3]=a*M[0]+b*M[4]+c*M[8]; o[r*3+1]=a*M[UP]+b*M[4+UP]+c*M[8+UP]; o[r*3+2]=a*(M[3]+z*M[OUT])+b*(M[7]+z*M[4+OUT])+c*(M[11]+z*M[8+OUT])+V[r*4+3] } return o };
const inv3=m=>{ const[a,b,c,d,e,f,g,h,i]=m,A=e*i-f*h,B=f*g-d*i,C=d*h-e*g,k=1/(a*A+b*B+c*C); return[A*k,(c*h-b*i)*k,(b*f-c*e)*k,B*k,(a*i-c*g)*k,(c*d-a*f)*k,C*k,(b*g-a*h)*k,(a*e-b*d)*k] };
const mul3=(A,B)=>{ const o=new Float64Array(9); for(let r=0;r<3;r++)for(let c=0;c<3;c++)o[r*3+c]=A[r*3]*B[c]+A[r*3+1]*B[3+c]+A[r*3+2]*B[6+c]; return o };
export class Lens{
  constructor(cv){ const gl=this.gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,desynchronized:false,powerPreference:'high-performance',preserveDrawingBuffer:!!(process.env.DEV)}); this.cv=cv; this.float=gl.getExtension('EXT_color_buffer_float')||gl.getExtension('EXT_color_buffer_half_float'); gl.disable(gl.DITHER);
    const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x}, pr=(f,v=VS)=>{const p=gl.createProgram();const a=sh(gl.VERTEX_SHADER,v),b=sh(gl.FRAGMENT_SHADER,f);gl.attachShader(p,a);gl.attachShader(p,b);gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))console.error(gl.getShaderInfoLog(a)||gl.getShaderInfoLog(b)||gl.getProgramInfoLog(p));const u={};const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const k=gl.getActiveUniform(p,i).name;u[k]=gl.getUniformLocation(p,k)}return{p,u}};
    this.A=pr(FLOW); this.B=pr(PIC,PVS); this.T=pr(TILEF,TILE); this.vao=gl.createVertexArray(); gl.bindVertexArray(this.vao); { const n=DW*DH,ix=new Uint32Array(n*6); for(let i=0,k=0;i<n;i++){const v=i*4;ix[k++]=v;ix[k++]=v+1;ix[k++]=v+2;ix[k++]=v+2;ix[k++]=v+1;ix[k++]=v+3} gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,ix,gl.STATIC_DRAW); this.ni=n*6 } this.mx=new Float32Array(3*256*4); this.mt=this.tx(gl.RGBA32F,3,256,gl.NEAREST);
    const N=512,g=new Uint8Array(N*N*4),r=()=>{let u=0;for(let i=0;i<3;i++)u+=Math.random();return u/3-.5}; const f=[0,1,2,3].map(()=>{const a=new Float32Array(N*N);for(let i=0;i<a.length;i++)a[i]=r();const b=new Float32Array(N*N),c=new Float32Array(N*N),K=[.12,.76,.12];for(let y=0;y<N;y++)for(let x=0;x<N;x++){const q=y*N;b[q+x]=a[q+(x+N-1)%N]*K[0]+a[q+x]*K[1]+a[q+(x+1)%N]*K[2]}for(let y=0;y<N;y++)for(let x=0;x<N;x++)c[y*N+x]=b[((y+N-1)%N)*N+x]*K[0]+b[y*N+x]*K[1]+b[((y+1)%N)*N+x]*K[2];return c}); for(let i=0;i<N*N;i++)for(let k=0;k<3;k++)g[i*4+k]=Math.max(0,Math.min(255,127.5+(f[k][i]*.6+f[3][i]*.8)*430));
    this.gr=this.tx(gl.RGBA8,N,N,gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.REPEAT); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,N,N,gl.RGBA,gl.UNSIGNED_BYTE,g); this.fb=gl.createFramebuffer(); this.size(8,8,1) }
  tx(f,w,h,l){ const gl=this.gl,t=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D,t); gl.texStorage2D(gl.TEXTURE_2D,1,f,w,h); for(const k of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,l); for(const k of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE); return t }
  size(w,h,dpr){ const gl=this.gl; this.w=w;this.h=h;this.dpr=dpr; this.cv.width=Math.round(w*dpr); this.cv.height=Math.round(h*dpr); this.fw=Math.round(w*dpr/2); this.fh=Math.round(h*dpr/2); for(const k of ['a0','a1','ti','tj'])if(this[k])gl.deleteTexture(this[k]); for(const k of ['a0','a1','ti','tj'])this[k]=this.tx(gl.RGBA16F,this.fw,this.fh,gl.NEAREST); if(this.rz)gl.deleteRenderbuffer(this.rz); this.rz=gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER,this.rz); gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT24,this.fw,this.fh); this.fi=this.fi||gl.createFramebuffer(); this.fj=this.fj||gl.createFramebuffer(); for(const[f,t]of [[this.fi,this.ti],[this.fj,this.tj]]){gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,this.rz)} gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.a0,0); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT1,gl.TEXTURE_2D,this.a1,0); gl.drawBuffers([gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1]);
    const s=Math.max(w/(W*.97),h/(H*.97)); this.crop=[.5-w/2/(s*W),.5-h/2/(s*H),w/(s*W),h/(s*H)] }
  // on a short screen the picture is taller than the window: 0 keeps its top, 1 its bottom
  anchor(a){ const c=this.crop; c[1]=c[3]>.96?.5-c[3]/2:.015+(.97-c[3])*a }
  static cam(m){ return{c:m.c,a:m.a,s:m.s} }
  static mid(p,q,t){ return t<=0?p:t>=1?q:{c:mixM(p.c,q.c,t),a:p.a+(q.a-p.a)*t,s:[p.s[0]+(q.s[0]-p.s[0])*t,p.s[1]+(q.s[1]-p.s[1])*t]} }
  static view(k){ const V=inv(k.c),r=1/AR; const K=[1/k.a,0,-(.5-k.s[0]),0, 0,-r/k.a,-(.5+k.s[1]*r),0, 0,0,-1,0]; return mul(K,V) }
  // where a point of the world is in the window, 0..1 ; z is the distance
  point(x,y,z){ const m=this.now,X=m[0]*x+m[1]*y+m[2]*z+m[3],Y=m[4]*x+m[5]*y+m[6]*z+m[7],Z=m[8]*x+m[9]*y+m[10]*z+m[11]; return[(X/Z-this.crop[0])/this.crop[2],(Y/Z-this.crop[1])/this.crop[3],Z] }
  // the beach under a place of the window: x, y, how far
  beach(px,py){ const k=this.seen; if(!k)return null; const c=this.crop,u=c[0]+px/this.w*c[2],v=c[1]+py/this.h*c[3],r=[(u-.5+k.s[0])*k.a,((.5-v)*AR+k.s[1])*k.a,-1],m=k.c,f=i=>m[i]*r[0]+m[i+1]*r[1]+m[i+2]*r[2],z=f(8); if(z>-1e-4)return null; const l=-m[11]/z; return l>90?null:[m[3]+f(0)*l,m[7]+f(4)*l,l] }
  sets(P,Q,t,cam){ // P,Q: what is known about the two pictures
    const o=this.mx, put=(set,c,M)=>o.set(M,(set*64+c)*12), wi=P.c,wj=Q.c, vt=inv(cam.c),vi=Lens.view(P),vj=Lens.view(Q); const ids=new Set([...Object.keys(P.o),...Object.keys(Q.o)]);
    this.dz=new Float32Array(12); if(P.d&&Q.d){ const dt=[P.d[0]+(Q.d[0]-P.d[0])*t,P.d[1]+(Q.d[1]-P.d[1])*t]; [[P,dt,P.d],[Q,dt,Q.d],[P,Q.d,P.d],[Q,P.d,Q.d]].forEach(([m,a,b],i)=>{const x=a[0]-b[0],y=a[1]-b[1],c=m.c;this.dz.set([c[0]*x+c[4]*y,c[1]*x+c[5]*y,c[2]*x+c[6]*y],i*3)}) }
    const D=P.o[3]||Q.o[3]; if(D){const m=mixM(P.o[3]||D,Q.o[3]||D,t); this.disc=[m[3],m[7],m[11]]} else this.disc=null;
    const base=[mul(vt,wi),mul(vt,wj),mul(vj,wi),mul(vi,wj)]; for(let s=0;s<4;s++)for(let c=0;c<64;c++)put(s,c,base[s]);
    for(const id of ids){ const a=P.o[id]||Q.o[id],b=Q.o[id]||P.o[id],m=mixM(a,b,t),k=+id; const ia=inv(a),ib=inv(b);
      const f=(V,B,A,w)=>mul(mul(V,mul(B,A)),w), g=(V,B,A,w)=>mul(mul(V,flip(mul(B,A))),w);
      put(0,k,f(vt,m,ia,wi));put(1,k,f(vt,m,ib,wj));put(2,k,f(vj,b,ia,wi));put(3,k,f(vi,a,ib,wj)); put(0,k+32,g(vt,m,ia,wi));put(1,k+32,g(vt,m,ib,wj));put(2,k+32,g(vj,b,ia,wi));put(3,k+32,g(vi,a,ib,wj)) } }
  draw({P,Q,ei,ej,t,cam,cut=false,spd=0,time=0,grain=.022,flick=1,hot=1,sun=[15,-122],hold=I,sign=null,lamp=null}){
    const gl=this.gl,{A,B}=this, same=ei===ej; cam=cam||Lens.mid(P,Q,t); const still=cut||same&&cam===P&&hold===I, tri=cam, hi=inv(hold); cam=hold===I?cam:{c:mul(cam.c,hold),a:cam.a,s:cam.s}; this.seen=cam; this.now=Lens.view(cam); this.sets(P,Q,t,tri);
    gl.bindVertexArray(this.vao); gl.activeTexture(gl.TEXTURE4); gl.bindTexture(gl.TEXTURE_2D,this.mt); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,3,256,gl.RGBA,gl.FLOAT,this.mx);
    const T=(u,x)=>{gl.activeTexture(gl.TEXTURE0+u);gl.bindTexture(gl.TEXTURE_2D,x)};
    const four=p=>[p.a,p.s[0],p.s[1],0],low=p=>[p.c[8],p.c[9],p.c[10],p.c[11]]; gl.viewport(0,0,this.fw,this.fh);
    if(!still){ const K=this.T; gl.useProgram(K.p); gl.uniform1i(K.u.D,0); gl.uniform1i(K.u.Mx,4); gl.uniform4fv(K.u.crop,this.crop); gl.uniform3fv(K.u['Dz[0]'],this.dz); gl.uniform4fv(K.u.Lt,four(tri)); gl.uniform4fv(K.u.Gt,low(tri)); gl.uniformMatrix3fv(K.u.Hr,true,[hi[0],hi[1],hi[2],hi[4],hi[5],hi[6],hi[8],hi[9],hi[10]]); gl.uniform3f(K.u.Ht,hi[3],hi[7],hi[11]); gl.enable(gl.DEPTH_TEST); gl.clearColor(0,0,0,0); for(const[f,e,p,n]of [[this.fi,ei,P,0],[this.fj,ej,Q,1]]){ gl.bindFramebuffer(gl.FRAMEBUFFER,f); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT); if(n&&same)break; T(0,e.q); gl.uniform4fv(K.u.L,four(p)); gl.uniform4fv(K.u.G,low(p)); gl.uniform1i(K.u.set,n); gl.drawElements(gl.TRIANGLES,this.ni,gl.UNSIGNED_INT,0) } gl.disable(gl.DEPTH_TEST) }
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb); gl.useProgram(A.p); T(6,this.ti);T(7,this.tj); gl.uniform1i(A.u.Fi,6);gl.uniform1i(A.u.Fj,7); T(0,ei.q);T(1,ej.q); gl.uniform1i(A.u.Di,0);gl.uniform1i(A.u.Dj,1);gl.uniform1i(A.u.Mx,4);
    const L=(u,p)=>gl.uniform4f(u,p.a,p.s[0],p.s[1],0),G=(u,p)=>gl.uniform4f(u,p.c[8],p.c[9],p.c[10],p.c[11]); L(A.u.Li,P);L(A.u.Lj,Q);G(A.u.Gi,P);G(A.u.Gj,Q); gl.uniform4fv(A.u.crop,this.crop); gl.uniform3fv(A.u['Dz[0]'],this.dz); gl.uniform1f(A.u.t,t); gl.uniform1f(A.u.rs,this.fh/827); L(A.u.Lh,cam);G(A.u.Gh,cam); gl.uniform1f(A.u.still,cut?2:still?1:0); gl.drawArrays(gl.TRIANGLES,0,3);
    gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,this.cv.width,this.cv.height); gl.useProgram(B.p); T(0,ei.c);T(1,ej.c);T(2,this.a0);T(3,this.a1);T(5,this.gr); const u=B.u; gl.uniform1i(u.Ci,0);gl.uniform1i(u.Cj,1);gl.uniform1i(u.A0,2);gl.uniform1i(u.A1,3);gl.uniform1i(u.Gr,5);
    const c=cam.c; gl.uniform4fv(u.crop,this.crop); gl.uniform4f(u.cam,c[3],c[7],c[11],0); gl.uniform4f(u.ray,cam.a,cam.s[0],cam.s[1],0); gl.uniform3f(u.fx,c[0],c[1],c[2]);gl.uniform3f(u.fy,c[4],c[5],c[6]);gl.uniform3f(u.fz,c[8],c[9],c[10]); gl.uniform2f(u.la,lamp?lamp.a:0,lamp?lamp.y:0); if(lamp)gl.uniform4f(u.lr,lamp.x0,lamp.x1,0,lamp.h); gl.uniform1f(u.sgn,sign?1:0); if(sign){ const O=mixM(P.o[4],Q.o[4],t),vp=Lens.view(P),vq=Lens.view(Q),vs=Lens.view(sign.m); T(10,sign.tex); gl.uniform1i(u.Sg,10); gl.uniform4fv(u.sgr,sign.r); gl.uniform1f(u.tt,t); const M=(l,m)=>gl.uniformMatrix3fv(l,true,m); for(const[p,z]of [['',0],['b',PT?-1.2:.224]]){ const ht=hom(this.now,O,z),hi_=hom(vp,P.o[4],z),hj=hom(vq,Q.o[4],z),hr=hom(vs,sign.m.o[4],z),ti=inv3(ht); M(u[p+'T2R'],mul3(hr,ti));M(u[p+'T2I'],mul3(hi_,ti));M(u[p+'T2J'],mul3(hj,ti));M(u[p+'I2R'],mul3(hr,inv3(hi_)));M(u[p+'J2R'],mul3(hr,inv3(hj))) } } else gl.uniform1i(u.Sg,10);
    const q=Math.floor(time*24); const rn=s=>{const x=Math.sin(q*127.1+s*311.7)*43758.5453;return x-Math.floor(x)}; gl.uniform4f(u.seed,rn(1),rn(2),1/Math.max(.75,this.dpr*.62),flick*(1+(rn(3)-.5)*.007)); gl.uniform1f(u.spd,spd); gl.uniform1f(u.time,time%600); gl.uniform1f(u.px,this.cv.width); gl.uniform1f(u.grain,grain); gl.uniform1f(u.hot,hot); { const e=sun[0]*Math.PI/180,z=sun[1]*Math.PI/180,p=this.point(cam.c[3]+Math.sin(z)*Math.cos(e)*1e5,cam.c[7]+Math.cos(z)*Math.cos(e)*1e5,cam.c[11]+Math.sin(e)*1e5); gl.uniform3f(u.sunp,p[0],p[1],p[2]>0&&sun[2]!==0?1:0) } if(this.hand)this.hand.bind(u,performance.now(),sun); gl.drawArrays(gl.TRIANGLES,0,3) }
}
// a held camera: it breathes. A turn and a step in its own space, small
export const held=(yaw,pitch,roll,x,y,z)=>rot([pitch/2,yaw/2,roll/2,Math.sqrt(1-(pitch*pitch+yaw*yaw+roll*roll)/4)],x,y,z);
