// ---------------------------------------------------------------- shared
export const COMMON=`
const float PI=3.14159265; const vec3 RB0=vec3(-.40824829,.70710678,.57735027),RB1=vec3(-.40824829,-.70710678,.57735027),RB2=vec3(.81649658,0.,.57735027); const vec3 LUM=vec3(.2126,.7152,.0722);
uniform vec3 uEye,uSun,uSunC; uniform vec4 uAmb;            // direction to the sun, its colour x strength; uAmb: sky gain, bounce gain, env on, spare
uniform highp sampler3D uSky; uniform sampler2D uNoise;
float sat(float x){return clamp(x,0.,1.);}
uint ih(uint x){x=(x^(x>>16))*0x45d9f3bu;x=(x^(x>>16))*0x45d9f3bu;return x^(x>>16);}
float hf(ivec2 c,int s){return float(ih(uint(c.x)*374761393u+uint(c.y)*668265263u+uint(s)*2246822519u)>>8)/16777216.;}
vec3 skyQ(vec3 d){ vec2 h=normalize(d.xz+1e-5), s=normalize(uSun.xz+1e-5); float c=clamp(dot(h,s),-1.,1.); float u=acos(c)/PI; float v=sqrt(max(d.y,0.)); float e=asin(clamp(uSun.y,-1.,1.))/(PI*.5);
  return vec3(u*(63./64.)+.5/64.,v*(63./64.)+.5/64.,sqrt(max(e,0.))*(7./8.)+.5/8.); }
vec3 skyC(vec3 d){ return textureLod(uSky,skyQ(d),0.).rgb; }`;
export const SUNLIB=`
#ifndef NL
#define NL 16
#endif
uniform sampler2DArrayShadow uSh; uniform vec4 uSA[NL*3]; uniform float uShN; uniform int uNL; uniform vec4 uSJ;      // every slice keeps its own three rows, so a few slices a frame can follow the sun
#ifdef TWOSH
uniform sampler2DArrayShadow uSh2; uniform vec4 uSB[NL*3]; uniform float uShN2;
#endif
#define SHB(NAME,T,R,J) float NAME(vec4 q,out float in_){ vec3 t=vec3(dot(R[0],q),dot(R[1],q),dot(R[2],q)); in_=0.; if(max(abs(t.x-.5),abs(t.y-.5))>.496||t.z>1.) return 1.; in_=1.; float a=texture(T,vec4(t.xy+J,0.,max(t.z,0.))); for(int i=1;i<4;i++){ int k=i*3; a+=texture(T,vec4(vec2(dot(R[k],q),dot(R[k+1],q))+J,float(i),max(dot(R[k+2],q),0.))); } if(a<.004||a>3.996) return a*.25; for(int i=4;i<NL;i++){ if(i>=uNL) break; int k=i*3; a+=texture(T,vec4(vec2(dot(R[k],q),dot(R[k+1],q))+J,float(i),max(dot(R[k+2],q),0.))); } return a/float(uNL); }
SHB(shA,uSh,uSA,uSJ.xy)
#ifdef TWOSH
SHB(shB,uSh2,uSB,uSJ.zw)
#endif
#define NP 8
uniform int uPn; uniform sampler2D uSdf; uniform vec3 uPo[NP],uPu[NP],uPv[NP],uPw[NP]; uniform vec4 uPr[NP],uPt[NP],uPk[NP]; uniform vec2 uPf[NP];   // plate: point, dual text axes, normal, rect in metres, rect in atlas, (range, thickness, on, soft), (solid margin, 1 = the margin ends in free air)
float geoVis(vec3 P,vec3 N){ float in_; float v=shA(vec4(P+N*uShN,1.),in_);
#ifdef TWOSH
  if(in_<.5) v=shB(vec4(P+N*uShN2,1.),in_);
#endif
  return v; }
float sdf(vec2 q,int k){ return (textureLod(uSdf,uPt[k].xy+q*uPt[k].zw,0.).r-.5)*2.*uPk[k].x; }
float plateVis(vec3 P,vec3 L,vec3 px,vec3 py,float blur){ float vis=1.; for(int k=0;k<uPn;k++){ if(uPk[k].z<.001) continue; float dn=dot(L,uPw[k]); if(abs(dn)<1e-3) continue; float t=dot(uPo[k]-P,uPw[k])/dn; if(t<0.) continue; vec3 X=P+L*t-uPo[k]; vec2 p=vec2(dot(X,uPu[k]),dot(X,uPv[k])); vec4 r=uPr[k]; float mg=uPf[k].x; float w0=.5*(t*.0093*uPk[k].w+blur); float ex=mg+(uPf[k].y>.5?w0*2.+.02:0.); if(p.x<r.x-ex||p.y<r.y-ex||p.x>r.z+ex||p.y>r.w+ex) continue;
    vec3 dX=px-L*(dot(px,uPw[k])/dn), dY=py-L*(dot(py,uPw[k])/dn); float aa=.5*max(length(vec2(dot(dX,uPu[k]),dot(dX,uPv[k]))),length(vec2(dot(dY,uPu[k]),dot(dY,uPv[k]))));
    float w=w0+aa; vec2 q=clamp((p-r.xy)/(r.zw-r.xy),0.,1.); float v=smoothstep(-w,w,sdf(q,k));
    if(uPk[k].y>0.){ vec3 X2=X+L*(uPk[k].y/dn); vec2 p2=vec2(dot(X2,uPu[k]),dot(X2,uPv[k])); vec2 q2=clamp((p2-r.xy)/(r.zw-r.xy),0.,1.); v=min(v,smoothstep(-w,w,sdf(q2,k))); }
    if(uPf[k].y>.5){ vec2 c=abs(p-(r.xy+r.zw)*.5)-(r.zw-r.xy)*.5-mg; float d=length(max(c,0.))+min(max(c.x,c.y),0.); v=max(v,smoothstep(-w,w,d)); }
    vis*=mix(1.,v,uPk[k].z); } return vis; }`;
export const GILIB=`
#ifdef LM
uniform sampler2DArray uL,uLC; uniform vec4 uLK; uniform vec3 uLI;      // light sets x 3 directions, their colours; uLK: scale of the sky set, of two bounce sets, blend; uLI: layers of the two bounce sets
vec3 giAt(vec2 uv,vec3 n,vec3 T,vec3 B,vec3 N){ vec3 t=vec3(dot(n,T),dot(n,B),dot(n,N)); vec3 w=max(vec3(dot(t,RB0),dot(t,RB1),dot(t,RB2)),0.); w*=w; w/=w.x+w.y+w.z+1e-4;
  vec3 s=texture(uL,vec3(uv,0.)).rgb; s*=s; vec3 cS=texture(uLC,vec3(uv,0.)).rgb*1.6; vec3 b0=texture(uL,vec3(uv,uLI.x)).rgb; b0*=b0; vec3 b1=texture(uL,vec3(uv,uLI.y)).rgb; b1*=b1; vec3 c0=texture(uLC,vec3(uv,uLI.x)).rgb*1.6,c1=texture(uLC,vec3(uv,uLI.y)).rgb*1.6;
  return (cS*dot(s,w)*uLK.x*uAmb.x+mix(c0*dot(b0,w)*uLK.y,c1*dot(b1,w)*uLK.z,uLK.w)*uAmb.y)*1.27; }
#endif
#ifdef PROBE
uniform highp sampler3D uPb; uniform vec3 uPA,uPB,uPN; uniform vec3 uPI;       // grid box, counts, (set0,set1,blend)
vec3 pbS(vec3 c,float set,float dir){ return textureLod(uPb,vec3((clamp(c.x,.5,uPN.x-.5)+set*uPN.x)/(uPN.x*4.),clamp(c.y,.5,uPN.y-.5)/uPN.y,(clamp(c.z,.5,uPN.z-.5)+dir*uPN.z)/(uPN.z*6.)),0.).rgb; }
vec3 probe(vec3 P,vec3 n){ vec3 c=(P-uPA)/(uPB-uPA)*(uPN-1.)+.5; vec3 w=n*n; vec3 d=vec3(n.x>0.?0.:1.,n.y>0.?2.:3.,n.z>0.?4.:5.); vec3 r=vec3(0.);
  r+=(pbS(c,0.,d.x)*uAmb.x+mix(pbS(c,uPI.x,d.x),pbS(c,uPI.y,d.x),uPI.z)*uAmb.y)*w.x; r+=(pbS(c,0.,d.y)*uAmb.x+mix(pbS(c,uPI.x,d.y),pbS(c,uPI.y,d.y),uPI.z)*uAmb.y)*w.y; r+=(pbS(c,0.,d.z)*uAmb.x+mix(pbS(c,uPI.x,d.z),pbS(c,uPI.y,d.z),uPI.z)*uAmb.y)*w.z; return r*1.27; }
#endif
#ifdef AMB6
uniform vec3 uA6[6]; vec3 amb6(vec3 n){ vec3 w=n*n; return (uA6[n.x>0.?0:1]*w.x+uA6[n.y>0.?2:3]*w.y+uA6[n.z>0.?4:5]*w.z)*1.27; }
#endif
`;
export const BRDF=`
float D_(float a2,float h){float d=(h*a2-h)*h+1.;return a2/(PI*d*d);} float G_(float a2,float v,float l){return .5/(l*sqrt(v*v*(1.-a2)+a2)+v*sqrt(l*l*(1.-a2)+a2)+1e-5);}
vec3 specSun(vec3 n,vec3 v,vec3 l,float r,vec3 f0){ vec3 h=normalize(v+l); float a=max(r*r,.0025),a2=a*a; float nl=sat(dot(n,l)),nv=max(dot(n,v),1e-3),nh=sat(dot(n,h)),lh=sat(dot(l,h)); vec3 F=f0+(1.-f0)*pow(1.-lh,5.); return F*(D_(a2,nh)*G_(a2,nv,nl)*nl); }
vec3 envF(vec3 f0,float r,float nv){ vec4 c0=vec4(-1.,-.0275,-.572,.022),c1=vec4(1.,.0425,1.04,-.04); vec4 q=r*c0+c1; float a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y; vec2 ab=vec2(-1.04,1.04)*a+q.zw; return f0*ab.x+ab.y; }
uniform samplerCube uEnv; uniform vec3 uEP,uEA,uEB; uniform float uEL;       // captured surroundings, box corrected
vec3 envC(vec3 P,vec3 R,float r){ vec3 a=(uEA-P)/R,b=(uEB-P)/R,m=max(a,b); float f=max(min(min(m.x,m.y),m.z),0.); vec3 d=P+R*f-uEP; return textureLod(uEnv,d,uEL*sqrt(r)*.92).rgb; }`;
// ---------------------------------------------------------------- everything built
export const ARCH_VS=`
layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec2 aUV; layout(location=3) in uvec2 aM;
uniform vec3 uB0,uB1; uniform mat4 uVP; out vec3 vP; out vec3 vN; out vec2 vUV; flat out uvec2 vM;
#ifdef MODEL
uniform mat3 uR; uniform vec4 uT; out vec3 vO; out vec3 vON;
#endif
void main(){ vec3 p=uB0+aP*uB1; vec3 n=aN;
#ifdef MODEL
  vO=p; vON=n; p=uR*p*uT.w+uT.xyz; n=uR*n;
#endif
  vP=p; vN=n; vUV=aUV; vM=aM; gl_Position=uVP*vec4(p,1.); }`;
export const ARCH_FS=`
#ifndef KDA
#define KDA .95
#define KDN .9
#endif
in vec3 vP; in vec3 vN; in vec2 vUV; flat in uvec2 vM; out vec4 o;
#ifdef MODEL
in vec3 vO; in vec3 vON; uniform mat3 uR;
#define AMB6
#endif
uniform sampler2DArray uTA,uTN,uTa,uTn; uniform sampler2D uDet; uniform vec4 uJoin; uniform float uSlab; uniform vec4 uRefl; uniform vec3 uReflC;
`+COMMON+SUNLIB+GILIB+BRDF+`
#ifdef PAINT
uniform sampler2D uPaint; uniform int uQn; uniform vec3 uQo[3],uQu[3],uQv[3],uQc[3]; uniform vec4 uQt[3];       // painted text: corner, axes / size, colour, (atlas u0,v0,du,dv)
#endif
#ifdef AGE
uniform float uAge; uniform vec4 uAx,uQuiet;         // years; wall: right edge x, top y, centre x, floor y
#endif
#ifdef LM
uniform int uCn; uniform vec4 uCt[2],uCh[2];        // models on the bench: x,z,cos,sin / half sizes, height of the bench top, strength
#endif
#ifdef HOLE
uniform vec4 uHo;                           // plate index, wall front z, thickness, on
uniform vec4 uFt,uFq; uniform sampler2D uFoot;       // the foundation: top, on, range of the field, depth of the letters / its line: left x, bottom y, width, height in metres
float sdfF(vec2 p){ return (textureLod(uFoot,p/uFq.zw,0.).r-.5)*2.*uFt.z; }
#endif
vec4 g_a,g_n; vec2 g_dx,g_dy;
void smpA(vec2 st,float L,vec2 dx,vec2 dy){ g_a=textureGrad(uTA,vec3(st,L),dx,dy); g_n=textureGrad(uTN,vec3(st,L),dx,dy); }
void smpB(vec2 st,float L,vec2 dx,vec2 dy){ g_a=textureGrad(uTa,vec3(st,L),dx,dy); g_n=textureGrad(uTn,vec3(st,L),dx,dy); }
vec3 nmap(vec3 t,float k){ vec2 xy=(t.xy*2.-1.)*k; return vec3(xy,sqrt(max(1.-dot(xy,xy),.04))); }
// a drilled hole seen from the eye and lit by the sun: exact, no texture
vec4 hole(vec2 q,float R,float D,vec3 v,vec3 l,out float in_){ in_=0.; float r2=dot(q,q); if(r2>R*R||v.z<.02) return vec4(0.); in_=1.; vec2 e=-v.xy/v.z; vec2 b=q+e*D; if(dot(b,b)<R*R){ vec2 s=b+l.xy/max(l.z,.05)*D; float lit=l.z>.05&&dot(s,s)<R*R?1.:0.; return vec4(0.,0.,1.,lit*.9+.001); }
  float A=dot(e,e),B=dot(q,e),C=r2-R*R; float t=(-B+sqrt(max(B*B-A*C,0.)))/max(A,1e-6); vec2 p=q+e*t; vec3 n=vec3(-p/R,0.); vec2 s=p+l.xy/max(l.z,.05)*t; float lit=l.z>.05&&dot(s,s)<R*R*.995&&dot(n,l)>0.?1.:0.; return vec4(n,lit*.9+.001-.0005*t/D); }
float line_(float x,float w,float px){ return exp(-pow(x/max(w,px*.75),2.))*min(1.,2.*w/px); }
void main(){ vec3 N=normalize(vN); uint m=vM.x; float ob=float(vM.y); vec3 V=normalize(uEye-vP); vec3 P=vP,Nt=N; mat3 Q=mat3(1.); float K=1.;
#ifdef MODEL
  P=vO; Nt=normalize(vON); Q=uR; K=3.2;
#endif
  bool flat_=abs(Nt.y)>.707; vec3 T=flat_?vec3(1.,0.,0.):cross(vec3(0.,1.,0.),Nt); T=normalize(T-Nt*dot(T,Nt)); vec3 B=cross(Nt,T); vec3 Tw=Q*T,Bw=Q*B;
  vec3 U,Wv; vec2 uv; int ax=-1; if(m==18u||m==21u) ax=0; else if(m==17u||m==23u) ax=1; else if(m==19u||m==22u) ax=2; else if(m==33u) ax=flat_?0:1; vec3 aN=abs(Nt);
  if(ax==0){ Wv=vec3(1.,0.,0.); if(aN.y>=aN.z||aN.x>.8){ U=vec3(0.,0.,1.); uv=P.zx; } else { U=vec3(0.,1.,0.); uv=P.yx; } } else if(ax==2){ Wv=vec3(0.,0.,1.); if(aN.y>=aN.x||aN.z>.8){ U=vec3(1.,0.,0.); uv=P.xz; } else { U=vec3(0.,1.,0.); uv=P.yz; } } else if(ax==1){ Wv=vec3(0.,1.,0.); if(aN.x>aN.z){ U=vec3(0.,0.,1.); uv=P.zy; } else { U=vec3(1.,0.,0.); uv=P.xy; } }
  else if(flat_){ U=vec3(1.,0.,0.); Wv=vec3(0.,0.,1.); uv=P.xz; } else if(aN.x>aN.z){ U=vec3(0.,0.,1.); Wv=vec3(0.,1.,0.); uv=P.zy; } else { U=vec3(1.,0.,0.); Wv=vec3(0.,1.,0.); uv=P.xy; }
  vec2 dx=dFdx(uv),dy=dFdy(uv); float px=max(length(dx),length(dy)); vec3 dPx=dFdx(vP),dPy=dFdy(vP); vec3 Uw=Q*U,Ww=Q*Wv;
  vec3 vt=vec3(dot(V,Uw),dot(V,Ww),dot(V,N)), lt=vec3(dot(uSun,Uw),dot(uSun,Ww),dot(uSun,N));
  vec4 big=textureLod(uNoise,uv*.071*K+ob*.137,0.), med=texture(uNoise,uv*.31*K+ob*.071);
  vec3 alb=vec3(.4); vec3 nt=vec3(0.,0.,1.); float rough=.8,metal=0.,ao=1.,sunK=1.,wet=0.; float hl=0.; vec4 hh=vec4(0.); float bigK=1.; vec3 Pw=vP; bool inHole=false; float hz_=0.;
#ifdef HOLE
  if(m==0u&&uHo.w>.5&&N.z>.5) discard;
  if(m==0u&&uHo.w>.5&&abs(vP.z-uHo.y)<.012&&N.z<-.5){ int k=int(uHo.x); vec3 X=vP-uPo[k]; vec2 p=vec2(dot(X,uPu[k]),dot(X,uPv[k])); vec4 r=uPr[k]; if(p.x>r.x&&p.y>r.y&&p.x<r.z&&p.y<r.w){ float d=sdf((p-r.xy)/(r.zw-r.xy),k); if(d>0.){ vec3 rd=-V; float rz=dot(rd,uPw[k]); vec2 s=vec2(dot(rd,uPu[k]),dot(rd,uPv[k]))/rz; float z=0.,sl=max(length(s),1e-3); bool hit=false; for(int i=0;i<14;i++){ z+=max(d,.0006)/sl; if(z>uHo.z) break; d=sdf((p+s*z-r.xy)/(r.zw-r.xy),k); if(d<.0008){ hit=true; break; } } if(!hit) discard; inHole=true; hz_=z/uHo.z; vec2 pp=p+s*z; vec2 e=vec2(.010,0.); vec2 g=vec2(sdf((pp+e.xy-r.xy)/(r.zw-r.xy),k)-sdf((pp-e.xy-r.xy)/(r.zw-r.xy),k),sdf((pp+e.yx-r.xy)/(r.zw-r.xy),k)-sdf((pp-e.yx-r.xy)/(r.zw-r.xy),k)); N=normalize(uPu[k]*g.x+uPv[k]*g.y+1e-5); Pw=vP+rd*(z/rz); } } }
#endif
#ifdef HOLE
  int ft=0; float fz=0.,fc=1.; vec2 fn=vec2(0.,1.);         // 1 the poured face, 2 the side of a letter, 3 the ground seen through it
  if(m==9u&&N.z<-.8&&vP.y<uFt.x&&uFt.y>.5){ ft=1; vec2 p=vec2(uFq.x-vP.x,vP.y-uFq.y); if(p.x>0.&&p.y>0.&&p.x<uFq.z&&p.y<uFq.w){ float d=sdfF(p); fc=smoothstep(px*.75,-px*.75,d);
      if(d>-px){ vec2 q=vec2(V.x,-V.y)/max(-V.z,.05); float z=0.,sl=max(length(q),1e-3); d=max(d,0.); ft=3; for(int i=0;i<16;i++){ z+=max(d,.0004)/sl; if(z>uFt.w){ z=uFt.w; break; } d=sdfF(p+q*z); if(d<.0005){ ft=2; break; } } fz=z/uFt.w; vec2 b=p+q*z;
        if(ft==2){ const float e=.004; fn=normalize(vec2(sdfF(b+vec2(e,0.))-sdfF(b-vec2(e,0.)),sdfF(b+vec2(0.,e))-sdfF(b-vec2(0.,e)))+1e-5); uv=vec2(b.x+b.y,-z); }
        else { fz=sat(sdfF(b)/.030)*.55+.45*smoothstep(-.012,.030,sdfF(b+vec2(.012,.038))); uv+=vec2(-q.x,q.y)*z*3.+vec2(.61,.23); } } } if(ft<3) m=16u; }
#endif
#ifdef HOLE
  if(ft==1||ft==2){ smpA(uv/3.2+vec2(.13,.41),2.,dx/3.2,dy/3.2); alb=.37*pow(g_a.rgb/.37,vec3(1.15)); nt=nmap(g_n.rgb,.9); rough=.92; bigK=.45; } else
#endif
  if(inHole){ alb=vec3(.42,.40,.365)*(.92+.16*med.r); rough=.8; nt=vec3(0.,0.,1.); U=vec3(1.,0.,0.); Wv=vec3(0.,1.,0.); Uw=U; Ww=Wv; }
  else if(m==0u||m==38u){ float BW=m==38u?.0068:.128; float sc=m==38u?.052:1.; float c=floor(uv.x/BW),f=uv.x/BW-c; float L=3.6*sc; float yy=uv.y/L+hf(ivec2(c,ob),3); float r=floor(yy); ivec2 id=ivec2(int(c)+int(ob)*57,int(r)); float src=floor(hf(id,1)*16.);
      smpA(vec2((src+f)/16.,uv.y/(2.048*sc)+hf(id,2)),0.,dx/(2.048*sc),dy/(2.048*sc)); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.16); float j=abs(fract(yy)-.5)*L; j=L*.5-j; alb*=1.-.45*line_(j,.0022*sc,px); nt=nmap(g_n.rgb,1.15); rough=g_n.b;
      if(m==0u){ float lift=uv.y-uJoin.z; float lj=abs(fract(lift/2.72+.5)-.5)*2.72; alb*=1.-.30*line_(lj,.003,px); alb*=1.+(hf(ivec2(floor(lift/2.72),int(ob)),9)-.5)*.10; } }
  else if(m==1u||m==13u||m==14u){ vec2 g=m==13u?vec2(1.2,2.4):vec2(2.4,1.2); if(m==14u) g=vec2(2.4,40.); vec2 w=uv-uJoin.xy; if(m==14u) w.y+=20.; ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; id+=int(ob)*31; vec2 of=vec2(hf(id,1),hf(id,2)); smpA(uv/2.4+of,1.,dx/2.4,dy/2.4); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.13); alb*=mix(vec3(1.),vec3(1.012,1.,.978),hf(id,5)*2.-1.); nt=nmap(g_n.rgb,1.); rough=g_n.b;
      vec2 e=min(f,g-f); float jd=min(e.x,e.y); bool vx=e.x<e.y; const float JW=.0045,JD=.006; float cov=min(1.,JW*2./px);
      if(px<.004&&jd<JW){ float q=vx?(f.x<g.x*.5?f.x:f.x-g.x):(f.y<g.y*.5?f.y:f.y-g.y); float ev=vx?vt.x:vt.y, lv=vx?lt.x:lt.y; float b=q-ev/max(vt.z,.05)*JD; if(abs(b)<JW){ sunK=abs(b+lv/max(lt.z,.05)*JD)<JW?1.:0.; ao=.45; } else { float sd=sign(-b); nt=vx?vec3(sd,0.,.05):vec3(0.,sd,.05); ao=.55; sunK=sd*lv>0.?.6:0.; } alb*=.86; }
      else { alb*=1.-.62*exp(-pow(jd/max(JW,px*.8),2.))*cov; alb*=1.-.10*exp(-jd/.02); }
      bool holes=!flat_&&m!=14u&&!(uJoin.w>0.&&P.y>uJoin.w);
#ifdef PAINT
      for(int k=0;k<uQn;k++){ vec3 X=P-uQo[k]; vec2 q=vec2(dot(X,uQu[k])/dot(uQu[k],uQu[k]),dot(X,uQv[k])/dot(uQv[k],uQv[k])); if(q.x>-.02&&q.x<1.02&&q.y>.12&&q.y<1.04&&abs(dot(X,cross(uQu[k],uQv[k])))<.2) holes=false; }
#endif
#ifdef AGE
      if(P.x>uQuiet.x&&P.x<uQuiet.y&&P.y>uQuiet.z&&P.y<uQuiet.w) holes=false;
#endif
      if(holes){ vec2 tg=m==13u?vec2(.6,.8):vec2(.8,.6); vec2 tf=(fract(w/tg)-.5)*tg; const float R=.0135,D=.017; float d=length(tf); alb*=1.-.16*exp(-pow(max(d-R,0.)/.012,2.)); if(px<.006){ hh=hole(tf,R,D,vt,lt,hl); if(hl>0.){ nt=hh.xyz; sunK=hh.w>.5?1.:0.; ao=nt.z>.5?.34:.42; alb*=.92; rough=.9; } } else alb*=1.-.75*smoothstep(R+px,R-px*.5,d)*min(1.,pow(R*2./px,2.)); } }
  else if(m==2u||m==16u){ vec2 g=vec2(3.6,3.6); vec2 w=uv-uJoin.xy; ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; vec2 of=vec2(hf(id,1),hf(id,2)); smpA(uv/3.2+of,2.,dx/3.2,dy/3.2); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.10); alb=.37*pow(alb/.37,vec3(1.45))*.92; nt=nmap(g_n.rgb,.9); rough=g_n.b; if(m==2u){ vec2 e=min(f,g-f); float jd=min(e.x,e.y); alb*=1.-.70*exp(-pow(jd/max(.0022,px*.7),2.))*min(1.,.0044/px); } else { alb*=vec3(1.10,1.09,1.06); rough=.92; } }
  else if(m==3u||m==15u){ smpA(uv/.8,3.,dx/.8,dy/.8); alb=g_a.rgb; nt=nmap(g_n.rgb,.8); rough=g_n.b; if(m==15u){ nt=vec3(0.,0.,1.); rough=.13+.05*med.g; alb*=.80; bigK=.4; } else { float yy=P.y-uSlab; float ro=yy>-.225?-.052:-.398; vec2 q=vec2(mod(uv.x+(ro<-.2?.075:0.),.15)-.075,yy-ro); float d=length(q); const float R=.0095; float s=smoothstep(R+px*.6,R-px*.6,d); vec3 st=vec3(.44,.42,.40); alb=mix(alb*(1.-.34*exp(-pow(max(d-R,0.)/.010,2.))*vec3(.7,.9,1.1)),st,s); metal=s*.9; rough=mix(rough,.34,s); } }
  else if(m==9u||m==8u||m==36u){ vec2 s1=uv; float tl=m==9u?2.4:m==36u?.5:1.2; vec2 s2=m==9u?vec2(-uv.x*.83+.37,uv.y*.91+.41):vec2(uv.x*.80-uv.y*.55,uv.x*.55+uv.y*.80)*.93+.31; vec2 c=m==9u?vec2(-.83,.91):vec2(1.); float L=m==9u?4.:2.; vec4 a1,n1; float bl=smoothstep(.40,.60,textureLod(uNoise,uv*(m==9u?.19:.33)*K,0.).a*.8+.2*med.b);
      if(m==9u){ smpA(s1/tl,L,dx/tl,dy/tl); a1=g_a; n1=g_n; smpA(s2/tl,L,dx*c/tl,dy*c/tl); g_n.x=1.-g_n.x; } else { smpB(s1/tl,L,dx/tl,dy/tl); a1=g_a; n1=g_n; smpB(s2/tl,L,dx/tl,dy/tl); vec2 q=g_n.xy*2.-1.; g_n.xy=vec2(q.x*.80+q.y*.55,-q.x*.55+q.y*.80)*.5+.5; }
      float hb=smoothstep(.35,.65,bl+(dot(a1.rgb-g_a.rgb,vec3(1.)))*.35); alb=mix(g_a.rgb,a1.rgb,hb); nt=nmap(mix(g_n.rgb,n1.rgb,hb),m==9u?1.:1.15);
#ifdef HOLE
      if(m==9u) nt=nmap(mix(g_n.rgb,n1.rgb,hb),2.1);
#endif
      rough=.92; if(m==36u) alb=mix(alb,vec3(.42,.35,.24),.55); }
  else if(m==10u){ float tl=1.6/K; vec2 g=vec2(1.5,.75); vec2 w=uv; if(flat_) g=vec2(1.2,1.2); w.x+=mod(floor(w.y/g.y),2.)*g.x*.5*(flat_?0.:1.); ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; smpB(uv/tl+vec2(hf(id,1),hf(id,2)),3.,dx/tl,dy/tl); alb=g_a.rgb*(1.+(hf(id,4)-.5)*.10); nt=nmap(g_n.rgb,.8); rough=g_n.b;
#ifndef MODEL
      vec2 e=min(f,g-f); float jd=min(e.x,e.y); alb*=1.-.55*exp(-pow(jd/max(.0016,px*.7),2.))*min(1.,.0032/px);
#endif
      if(flat_) rough=.34+.1*med.g; else rough=max(rough,.52); }
  else if(m==5u){ smpB(uv/1.2+vec2(hf(ivec2(ob,1),1),hf(ivec2(ob,1),2)),0.,dx/1.2,dy/1.2); alb=g_a.rgb; nt=nmap(g_n.rgb,.8); rough=g_n.b;
#ifdef LM
      vec2 g=vec2(1.2,2.4); vec2 w=uv; vec2 f=mod(w,g); vec2 e=min(f,g-f); float jd=min(e.x,e.y); alb*=1.-.7*exp(-pow(jd/max(.0018,px*.7),2.))*min(1.,.0036/px); vec2 sc=vec2(mod(w.x,.6)-.3,mod(w.y,.3)-.15); alb*=1.-.5*smoothstep(.0045+px,.0045-px,length(sc))*min(1.,pow(.009/px,2.));
#endif
      }
  else if(m==11u||m==28u||m==12u||m==39u||m==40u){ float tl=.4; smpB(uv/tl+hf(ivec2(ob,3),1),4.,dx/tl,dy/tl); alb=g_a.rgb; nt=nmap(g_n.rgb,m==11u?.7:.35); rough=.82; if(m==28u) alb=mix(alb,vec3(.66,.65,.625),.72); else if(m==12u) alb=vec3(.70,.69,.66); else if(m==39u) alb=vec3(.58,.36,.10); else if(m==40u) alb=vec3(.42,.17,.10); alb*=1.+(hf(ivec2(ob,7),2)-.5)*.06; }
  else if(m>=17u&&m<=23u||m==33u){ bool pine=m<20u; bool wall=m==20u; float tl=wall?1.2:(pine?.5:1.2)/K*(K>1.?1.6:1.); vec2 of=wall?vec2(0.):vec2(hf(ivec2(ob,11),1),hf(ivec2(ob,11),2)); vec2 st=uv/tl+of; if(!pine){ if(!wall){ float bx=uv.x/.2*(K>1.?4.:1.)+of.y; st.x=(floor(of.x*6.)+.10+.8*fract(bx))/6.;
#if defined(LM) && !defined(MODEL)
        if(m==21u&&flat_){ ivec2 b2=ivec2(int(floor(bx)),ob); float bl2=floor((uv.y+hf(b2,6)*3.7)/3.7); ivec2 b3=ivec2(b2.x*7+int(bl2)*13,ob); st.x=(floor(hf(b3,4)*5.99)+.10+.8*fract(bx))/6.; st.y+=hf(b3,5)*5.; if(hf(b3,7)>.5) st.y=-st.y; }       // every plank is its own piece of wood
#endif
      } smpA(st,5.,dx/tl,dy/tl); } else { st.x=(floor(of.x*4.)+.10+.8*fract(uv.x/.125+of.y))/4.; smpB(st,1.,dx/tl,dy/tl); }
      alb=g_a.rgb*(1.+(hf(ivec2(ob,13),3)-.5)*.22); nt=nmap(g_n.rgb,.8); rough=g_n.b; if(m==33u) alb*=vec3(.86,.72,.60);
#ifdef LM
#ifndef MODEL
      if(!pine) alb=vec3(.43,.27,.145)*pow(alb/vec3(.43,.27,.145),vec3(1.5));
      if(m==21u&&flat_){ float bj=abs(fract(uv.x/.2+of.y)-.5)*.2; bj=.1-bj; alb*=1.-.62*line_(bj,.0011,px); float bl=(uv.y+hf(ivec2(int(floor(uv.x/.2+of.y)),ob),6)*3.7)/3.7; float be=(.5-abs(fract(bl)-.5))*3.7; alb*=1.-.55*line_(be,.0011,px); alb*=1.+(hf(ivec2(int(floor(uv.x/.2+of.y)),int(floor(bl))),8)-.5)*.20; }
#endif
#endif
 if(aN[ax<0?0:ax]>.9&&!wall) alb*=.72; }
  else if(m==4u){ alb=vec3(.40,.405,.41)*(.86+.28*med.b); metal=1.; rough=.36+.22*med.r; }
  else if(m==6u){ vec4 sp=texture(uNoise,uv*9.); alb=vec3(.56,.57,.58)*(.80+.4*sp.r); metal=1.; rough=.34+.22*sp.g; }
  else if(m==7u){ smpB(uv/.5,5.,dx/.5,dy/.5); alb=g_a.rgb*1.05; nt=nmap(g_n.rgb,.6); rough=.8; }
  else if(m==24u){ alb=vec3(.78,.56,.27)*(.9+.2*med.g); metal=1.; rough=.22+.16*med.r; }
  else if(m==25u){ vec4 sp=texture(uNoise,uv*3.1); float wr=smoothstep(.66,.74,sp.r*.7+sp.g*.4); alb=mix(vec3(.43,.055,.022)*(.86+.28*med.b),vec3(.30,.27,.24),wr*.7); rough=.42+.25*sp.b; }
  else if(m==26u){ alb=vec3(.022); rough=.5; }
  else if(m==27u){ alb=vec3(.80,.62,.06); rough=.7; }
  else if(m==29u){ alb=vec3(.012,.015,.016); rough=.05; }
  else if(m==30u){ vec2 w=uv*900.; float t=sin(w.x)*sin(w.y)*sat(1.-px*500.); alb=vec3(.60,.47,.32)*(1.+(hf(ivec2(ob,5),1)-.5)*.3)*(1.+.12*t); rough=.95; }
  else if(m==31u){ vec2 g=vec2(.0118,.0036); vec2 w=uv; w.x+=mod(floor(w.y/g.y),2.)*g.x*.5; ivec2 id=ivec2(floor(w/g)); vec2 f=w-vec2(id)*g; vec2 e=min(f,g-f); float jt=smoothstep(.0003+px*.5,.0003-px*.5,min(e.x,e.y)); alb=vec3(.47,.255,.12)*(.80+.40*hf(id,1)); alb=mix(alb,vec3(.46,.40,.32),jt*sat(1.4-px/.0009)); nt=vec3((hf(id,2)-.5)*.12,(hf(id,3)-.5)*.12,1.); rough=.9; }
  else if(m==32u){ vec2 w=uv/.0155; vec2 iw=floor(w); float d1=9.,d2=9.; ivec2 bi=ivec2(0); for(int j=-1;j<=1;j++) for(int i=-1;i<=1;i++){ ivec2 c=ivec2(iw)+ivec2(i,j); vec2 q=vec2(c)+vec2(hf(c,1),hf(c,2))*.8+.1-w; q.y*=1.5; float d=dot(q,q); if(d<d1){ d2=d1; d1=d; bi=c; } else if(d<d2) d2=d; } float ed=sqrt(d2)-sqrt(d1); float jt=1.-smoothstep(.04,.20,ed); alb=mix(vec3(.44,.385,.30)*(.72+.56*hf(bi,3)),vec3(.40,.36,.295),jt*.75); nt=vec3((hf(bi,4)-.5)*.35,(hf(bi,5)-.5)*.35,1.); ao=1.-.35*jt; rough=.95; }
  else if(m==34u){ alb=vec3(.46,.185,.080)*(.78+.44*hf(ivec2(ob,floor(uv.y*40.)),2)); rough=.8; }
  else if(m==35u){ alb=vec3(.10,.155,.11)*(.85+.3*med.b); rough=.55; }
  else if(m==37u){ alb=vec3(.03,.15,.17); rough=.06; }
#ifndef MODEL
  { float kd=m==2u||m==16u?1.:m==1u||m==13u||m==14u?.85:m==0u?.60:m==10u?.40:m==11u?.5:0.;       // grain, pores and trowel marks for the eye that comes close
    if(kd>0.&&hl==0.&&!inHole){ const mat2 R2=mat2(.8290,.5592,-.5592,.8290); vec4 a=textureGrad(uDet,uv/.56,dx/.56,dy/.56),b=textureGrad(uDet,(R2*uv)/.87+.37,(R2*dx)/.87,(R2*dy)/.87); float da=(a.r-.5)+(b.r-.5)*.8; vec2 dn=(a.gb-.5)+((b.gb-.5)*R2)*.8; alb*=1.+da*kd*KDA; nt=normalize(vec3(nt.xy+dn*kd*KDN,nt.z)); rough=clamp(rough-da*.25*kd,.05,1.); } }
#endif
  alb*=1.+((big.r-.5)*.20+(med.r-.5)*.08)*bigK; if(m<3u||m==13u||m==14u) alb*=1.-.13*smoothstep(.60,.86,big.g)*(flat_?.5:1.);
#ifdef AGE
  if(m==1u&&N.z<-.5){ float A=uAge; vec2 w=vec2(uAx.x-vP.x,uAx.y-vP.y); vec4 n1=textureLod(uNoise,w*vec2(.23,.05),0.),n2=texture(uNoise,w*vec2(1.7,.22)),n3=texture(uNoise,w*.55),n4=texture(uNoise,w*2.3);
    float top=exp(-w.y*(2.6-1.7*n1.r)); float run=smoothstep(.42,.86,n2.r*.62+n2.g*.30+top*.42); float d1=run*top*smoothstep(.2,9.,A+n1.g*2.); float gen=smoothstep(.50,.92,n3.r*.6+n3.b*.5)*smoothstep(1.,11.,A)*.55;
    float s=0.; vec2 q; float sx,len; q=w-vec2(uAx.w,1.655); sx=.020+.045*n2.b; len=.16*A*(.7+.5*n1.b); s+=exp(-pow((q.x+(n4.r-.5)*.05*sat(q.y*3.))/(.035+q.y*.03),2.))*smoothstep(0.,.01,q.y)*smoothstep(len,len*.25,q.y); q=w-vec2(uAx.w+1.28,1.655); s+=exp(-pow((q.x+(n4.g-.5)*.05*sat(q.y*3.))/(.030+q.y*.03),2.))*smoothstep(0.,.01,q.y)*smoothstep(len,len*.25,q.y);
    q=w-vec2(uAx.z,.64); float gl=exp(-pow((q.x+(n4.b-.5)*.09*sat(q.y*2.)+(n2.a-.5)*.10*sat(q.y))/(.055+q.y*.09),2.))*smoothstep(-.005,.02,q.y); float scu=gl*smoothstep(.22*A+.05,.05*A,q.y)*smoothstep(.1,1.6,A);
    float splash=exp(-max(2.34-w.y,0.)*(5.5-2.*n3.g))*smoothstep(.3,8.,A)*(.55+.6*n4.r); float dk=sat(d1*.85+gen*.5+s*.62+scu*.75+splash*.7);
    alb*=mix(1.,1.10,smoothstep(0.,6.,A)); alb=mix(alb,alb*vec3(.46,.45,.43),dk); float moss=smoothstep(4.,10.,A)*(scu*smoothstep(.38,.75,n4.g+.25*n3.r)+splash*.8*smoothstep(.45,.8,n4.g+.2*n2.r)); alb=mix(alb,vec3(.115,.135,.045)*(.7+.7*n4.a),sat(moss)*.85); rough=mix(rough,.95,dk*.5);
    float li=smoothstep(2.5,9.,A)*exp(-pow((w.x-uAx.z-.09+(n2.g-.5)*.12)/.014,2.))*smoothstep(.7,1.0,w.y)*smoothstep(2.0,1.4,w.y)*(.5+n4.r*.7); alb=mix(alb,vec3(.66,.645,.60),sat(li)*.8);
    // the crack: starts at the corner of the window in year two and walks
    float cy=w.y-1.66, cx=w.x-uAx.w; float wob=(textureLod(uNoise,vec2(.13,w.y*.9),0.).r-.5)*.34+(textureLod(uNoise,vec2(.57,w.y*4.7),0.).g-.5)*.055+(textureLod(uNoise,vec2(.77,w.y*19.),0.).b-.5)*.012; float reach=smoothstep(1.6,9.5,A)*.74; float cd=abs(cx+.02+cy*.42+wob*sat(cy*4.)); float cw=.0011*smoothstep(1.5,8.,A)*(1.15-cy/max(reach,.01)); if(cy>0.&&cy<reach){ float c=smoothstep(cw+px*.7,cw-px*.7,cd)*min(1.,cw*2.6/px); alb*=1.-.86*c; alb*=1.-.20*exp(-cd/.02)*smoothstep(3.,10.,A); ao*=1.-.5*c; } }
#endif
#ifdef PAINT
  for(int k=0;k<uQn;k++){ vec3 X=vP-uQo[k]; vec3 nn=cross(uQu[k],uQv[k]); if(abs(dot(X,nn))/length(nn)>.03||abs(dot(N,normalize(nn)))<.9) continue; vec2 q=vec2(dot(X,uQu[k])/dot(uQu[k],uQu[k]),dot(X,uQv[k])/dot(uQv[k],uQv[k])); if(q.x<0.||q.y<0.||q.x>1.||q.y>1.) continue; vec2 qx=vec2(dot(dPx,uQu[k])/dot(uQu[k],uQu[k]),dot(dPx,uQv[k])/dot(uQv[k],uQv[k])),qy=vec2(dot(dPy,uQu[k])/dot(uQu[k],uQu[k]),dot(dPy,uQv[k])/dot(uQv[k],uQv[k])); float a=textureGrad(uPaint,uQt[k].xy+q*uQt[k].zw,qx*uQt[k].zw,qy*uQt[k].zw).r; a=sat(a*1.45-.03); a*=.98-.025*smoothstep(.62,.88,med.g); alb=mix(alb,uQc[k],a); rough=mix(rough,.62,a); nt=normalize(mix(nt,vec3(0.,0.,1.),a*.6)); }
#endif
  vec3 n=normalize(Uw*nt.x+Ww*nt.y+N*nt.z); if(inHole) n=N; if(dot(n,V)<.02) n=normalize(n+V*(.04-dot(n,V)));
#if defined(LM) && !defined(MODEL)
  vec3 G=giAt(vUV,inHole?normalize(vN):n,Tw,Bw,normalize(vN))*ao; if(inHole) G=G*.32+skyC(normalize(vec3(-.25,.10,1.)))*uAmb.x*(.07+.40*hz_*hz_);
#ifdef HOLE
  if(m==9u&&N.z<-.8) G*=vec3(1.42,1.06,.74)*(.55+.62*max(0.,n.y*1.5+.42)); else if(m==8u) G*=vec3(1.14,1.,.84);
#endif
#endif
#ifdef PROBE
  vec3 G=probe(vP,n)*ao;
#endif
#ifdef MODEL
  vec3 t3=vec3(dot(n,Tw),dot(n,Bw),dot(n,N)); vec3 w3=max(vec3(dot(t3,RB0),dot(t3,RB1),dot(t3,RB2)),0.); w3*=w3; w3/=w3.x+w3.y+w3.z+1e-4; vec3 A3=textureLod(uL,vec3(vUV,0.),0.).rgb; A3*=A3*uLK.x; vec3 G=(amb6(mat3(Tw,Bw,N)*RB0)*A3.x*w3.x+amb6(mat3(Tw,Bw,N)*RB1)*A3.y*w3.y+amb6(mat3(Tw,Bw,N)*RB2)*A3.z*w3.z)*textureLod(uLC,vec3(vUV,0.),0.).rgb*1.6*ao;
#endif
#if defined(LM) && !defined(MODEL)
  for(int k=0;k<uCn;k++){ if(abs(vP.y-uCh[k].z)>.02&&N.y>.5) continue; vec2 q=vP.xz-uCt[k].xy; q=vec2(q.x*uCt[k].z-q.y*uCt[k].w,q.x*uCt[k].w+q.y*uCt[k].z); vec2 e=abs(q)-uCh[k].xy; float d=length(max(e,0.))+min(max(e.x,e.y),0.); float a=N.y>.5?.10+.90*smoothstep(-.10,.16,d)-.0*d:1.; a*=1.-.22*exp(-max(d,0.)/.22); G*=mix(1.,a,uCh[k].w); }
#endif
  float nl=dot(N,uSun); float vis=0.; if(nl>.001){ vis=geoVis(Pw,N); if(vis>0.) vis*=plateVis(Pw,uSun,dPx,dPy,0.); vis*=smoothstep(.0,.06,nl)*sunK; }
  vec3 dif=alb*(1.-metal); vec3 f0=mix(vec3(.04),alb,metal); float nv=max(dot(n,V),.02);
  vec3 col=dif*(G+uSunC*vis*max(dot(n,uSun),0.)/PI); col+=uSunC*vis*specSun(n,V,uSun,rough,f0);
  vec3 R=reflect(-V,n); vec3 rc=R.y>0.?skyC(normalize(R+vec3(0.,.05,0.)))*uAmb.x:G*.35; float occ=sat(dot(G,vec3(.33))*3.2/(dot(rc,vec3(.33))+.02)); rc=mix(rc*occ,G,rough*rough);
  if(uAmb.z>.5) rc=mix(envC(vP,R,rough),G,smoothstep(.24,.46,rough));
  if(uRefl.w>0.&&m==2u){ float tt=(uRefl.x-vP.z)/min(R.z,-1e-3); vec3 Q2=vP+R*tt; if(R.z<0.&&Q2.y>0.){ float bl=tt*rough*.55, sp=bl*.9+.05, on=smoothstep(uRefl.z+sp,uRefl.z-sp,Q2.x)*smoothstep(uRefl.y+sp,uRefl.y-sp,Q2.y)*smoothstep(0.,.25,-R.z); if(on>0.){ float lv=0.; if(uSun.z>0.){ vec3 X=Q2+uSun*(dot(uPo[0]-Q2,uPw[0])/dot(uSun,uPw[0]))-uPo[0]; vec2 p=vec2(dot(X,uPu[0]),dot(X,uPv[0])); if(p.x>uPr[0].x&&p.y>uPr[0].y&&p.x<uPr[0].z&&p.y<uPr[0].w) lv=plateVis(Q2,uSun,dPx,dPy,bl); } rc=mix(rc,uReflC*(vec3(.13,.17,.23)+uSunC*lv*max(uSun.z,0.)/PI),on); } } }
  col+=rc*envF(f0,rough,nv)*ao;
#ifdef HOLE
  if(ft>0){ vec3 E=uSunC*.19+vec3(.13,.17,.23); E=mix(E,vec3(dot(E,vec3(.2126,.7152,.0722))),.62)*1.02; vec3 lf=normalize(vec3(.42,.74,-.52)); float up=uFt.x-vP.y; vec3 fa=ft==3?vec3(.355,.345,.325):alb; float rel=ft==1?clamp(dot(n,lf)/dot(N,lf),.4,1.7):1.; vec3 face=fa*E*mix(1.,rel,.8)*(1.-.62*exp(-max(up,0.)/.012))*(1.-.10*exp(-max(up,0.)/.11));
    if(ft==1) col=face; else { vec3 c=ft==2?alb*E*(.20+.62*sat(fn.y*.55-fn.x*.25+.25))*(1.-.45*fz):alb*vec3(.98,.90,.80)*E*(.07+.27*fz)*(.70+.6*sat(dot(n,lf))); col=mix(c,face,fc); } }
#endif
  o=vec4(col,1.); }`;
// ---------------------------------------------------------------- depth from the sun, one slice per point of its disc
const LSP=`uniform vec3 uSX,uSY,uSun,uShC; uniform vec4 uShS,uO; vec4 lsp(vec3 w){ vec3 q=w-uShC; vec3 s=vec3(dot(q,uSX),dot(q,uSY),dot(q,uSun)); return vec4(((s.xy-s.z*uO.xy)*uShS.xy+uO.zw)*2.,max((.5-s.z*uShS.z)*2.-1.,-1.),1.); }`;
export const SH_VS=`layout(location=0) in vec3 aP; uniform vec3 uB0,uB1; uniform mat3 uR; uniform vec4 uT; `+LSP+` void main(){ gl_Position=lsp(uR*(uB0+aP*uB1)*uT.w+uT.xyz); }`;
export const SH_FS=`void main(){}`;
// ---------------------------------------------------------------- trees and grass: one mesh, placed by uT (position, scale) and uC (cos, sin)
const WIND=`uniform float uTm,uWind,uGrow; uniform vec4 uT; uniform vec2 uC; vec3 sway(vec3 p,float w,float ph){ float a=sin(uTm*.9+p.x*.6)+.5*sin(uTm*1.7+p.z*1.1+1.3); vec3 d=vec3(a*.05+.02*sin(uTm*3.1+ph),.012*sin(uTm*2.3+ph*2.),.03*sin(uTm*1.3+p.y)); return p+d*w*w*3.2*uWind; } vec3 plc(vec3 p){ return vec3(p.x*uC.x+p.z*uC.y,p.y,-p.x*uC.y+p.z*uC.x)*uT.w+uT.xyz; } vec3 rt(vec3 p){ return vec3(p.x*uC.x+p.z*uC.y,p.y,-p.x*uC.y+p.z*uC.x); }`;
export const TRUNK_VS=`layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec3 aU; uniform mat4 uVP; out vec3 vP,vN; out vec2 vU; `+WIND+` void main(){ vec3 p=plc(sway(aP,aU.z,0.)); vP=p; vN=rt(aN); vU=aU.xy; gl_Position=uVP*vec4(p,1.); }`;
export const TRUNK_SH=`layout(location=0) in vec3 aP; layout(location=2) in vec3 aU; `+LSP+WIND+` void main(){ gl_Position=lsp(plc(sway(aP,aU.z,0.))); }`;
export const TRUNK_FS=`in vec3 vP,vN; in vec2 vU; out vec4 o; uniform vec3 uGnd;
`+COMMON+SUNLIB+`
void main(){ vec3 N=normalize(vN),V=normalize(uEye-vP); vec4 a=texture(uNoise,vec2(vU.x*2.,vU.y*.55)), b=texture(uNoise,vec2(vU.x*6.,vU.y*1.7)); float cr=smoothstep(.38,.62,a.g*.6+b.g*.5); vec3 T=normalize(cross(vec3(0.,1.,0.),N)); vec3 n=normalize(N+T*(dFdx(cr)+dFdy(cr))*1.2+(vec3(a.r,b.r,b.b)-.5)*.7);
  vec3 alb=mix(vec3(.085,.070,.055),vec3(.30,.275,.235),cr)*(.8+.5*b.r); float vis=geoVis(vP,N)*plateVis(vP,uSun,dFdx(vP),dFdy(vP),0.); vec3 am=mix(uGnd,skyC(vec3(n.x*.3,.75,n.z*.3))*uAmb.x*1.6,n.y*.5+.5)*(.35+.4*cr); vec3 c=alb*(am+uSunC*vis*max(dot(n,uSun),0.)/PI); o=vec4(c,1.); }`;
const LEAFV=`layout(location=0) in vec4 aA; layout(location=1) in vec4 aD; layout(location=2) in vec4 aE; uniform float uLw,uCard,uHx; vec2 g_c; float g_j; vec3 g_t;
void leaf(out vec3 q,out vec3 n,out float sd){ g_j=aA.w<0.?1.:0.; vec3 d=aD.xyz,p=aA.xyz; n=aE.xyz; float gs=uGrow*1.25-aE.w, gk=g_j>.5?step(0.,gs):sat_(gs*4.); float L=abs(aA.w)*gk,w=g_j>.5?0.:aD.w,ph=aE.w*40.; if(uCard>.5&&L<.0025) L=0.;
  d=normalize(d+vec3(.10*sin(uTm*2.7+ph),.14*sin(uTm*3.3+ph*1.7),.10*cos(uTm*2.9+ph))*uWind*(1.-g_j)); vec3 sv=normalize(cross(d,n)); g_t=sv;
  if(uCard>1.5){ int sg=gl_VertexID/6,k=gl_VertexID%6; float t=(float(sg)+((k==2||k==4||k==5)?1.:0.))/5.; sd=(k==1||k==2||k==4)?1.:-1.; vec3 h=normalize(vec3(d.x+1e-4,0.,d.z)); float B=.20+.95*fract(ph*7.13); vec3 cu=h*.62-vec3(0.,.30,0.); q=p+L*(d*t+cu*B*t*t)+sv*sd*uLw*L*pow(1.-t*.99,.7)*(.65+1.3*t*(1.-t)); n=normalize(cross(sv,d+cu*B*2.*t)); g_c=vec2(sd,t); }       // a blade of grass in five lengths, falling outwards
  else if(uCard>.5){ int i=gl_VertexID%6; int k=i<3?i:(i==3?0:i==4?2:3); vec2 c=vec2(k==1||k==2?1.:-1.,k>=2?1.:0.); g_c=c; sd=c.x; q=g_j>.5?p+sv*aD.w*(.30+.70*sat_(gs*1.5))*sign(L)*c.x+d*L*c.y:p+sv*L*uLw*c.x+d*L*c.y+n*L*(.10*(1.-abs(c.x))-.16*c.y*c.y); }
  else if(uHx>.5){ int k=gl_VertexID%12; int m=k==0?0:(k==1||k==3||k==6)?1:(k==2||k==8)?2:(k==4||k==9)?3:(k==5||k==7||k==11)?4:5; float t=m==0?0.:m<3?.30:m<5?.68:1., x=m==0||m==5?0.:m<3?.86:.78; sd=m==1||m==3?1.:m==2||m==4?-1.:0.; q=p+d*L*t+sv*L*uLw*x*sd-n*L*.10*t*t; g_c=vec2(sd,t); }       // olive leaf, six corners
  else { int i=gl_VertexID%6; int k=i<3?i:(i==3?0:i==4?2:3); vec3 m=p+d*L*.45,b=sv*L*uLw; q=k==0?p:k==1?m+b:k==2?p+d*L:m-b; sd=k==1?1.:k==3?-1.:0.; g_c=vec2(sd,k==0?0.:k==2?1.:.45); }
  g_t=rt(g_t); q=plc(sway(q,w,ph)); n=rt(n); }`;
export const LEAF_VS=`float sat_(float x){return clamp(x,0.,1.);} `+WIND+LEAFV+` uniform mat4 uVP; out vec2 vC; out vec3 vP,vN,vT; flat out float vR,vJ; out float vS; void main(){ vec3 q,n; leaf(q,n,vS); vC=g_c; vJ=g_j; vT=g_t; vP=q; vN=n; vR=aE.w; gl_Position=uVP*vec4(q,1.); }`;
// three-lobed leaf of a Boston ivy with a toothed edge: half width at a given height
const CARD=`float lobe(float t){ float a=.93*pow(clamp(t/.56,0.,1.),.42), b=.52*pow(clamp((1.-t)/.42,0.,1.),.66); return mix(a,b,smoothstep(.55,.67,t))+.045*(fract(t*9.5)-.6)*smoothstep(.10,.25,t); }
bool cutLeaf(vec2 c){ return abs(c.x)>lobe(c.y); }`;
export const LEAF_SH=`float sat_(float x){return clamp(x,0.,1.);} `+LSP+WIND+LEAFV+` out vec2 vC; flat out float vK; void main(){ vec3 q,n; float s; leaf(q,n,s); vC=g_c; vK=g_j>.5?0.:uCard; gl_Position=lsp(q); }`;
export const LEAF_SHF=`in vec2 vC; flat in float vK; `+CARD+` void main(){ if(vK>.5&&cutLeaf(vC)) discard; }`;
export const LEAF_FS=`in vec3 vP,vN,vT; in vec2 vC; flat in float vR,vJ; in float vS; out vec4 o; uniform vec3 uGnd,uTreeC,uLc0,uLc1,uLu,uLt; uniform float uTreeR,uCard,uWz; `+CARD+`
`+COMMON+SUNLIB+BRDF+`
void main(){ bool cd=uCard>.5&&uCard<1.5&&vJ<.5; if(cd&&cutLeaf(vC)) discard; vec3 V=normalize(uEye-vP),N=normalize(vN); float bk=dot(N,V)<0.?1.:0.; if(bk>.5) N=-N; vec3 top=mix(uLc0,uLc1,vR); vec3 alb=mix(top,uLu,bk); float cl_=1.,ru_=.42;
  if(uCard>1.5){ alb*=mix(.70,1.18,smoothstep(0.,.9,vC.y))*(.72+.56*fract(vR*57.3)); alb*=1.-.22*smoothstep(.55,.0,abs(vS)); cl_=mix(.80,1.9,smoothstep(0.,.5,vC.y)); N=normalize(N+normalize(vT)*vS*.5); ru_=.5; }
  else if(uCard<.5){ float rb=smoothstep(.16,.02,abs(vS)); alb*=.74+.52*fract(vR*83.1); alb=mix(alb,alb*vec3(1.5,1.25,.7),smoothstep(.75,.95,fract(vR*29.7))*.6); alb=mix(alb,alb*1.5+vec3(.02,.022,.012),rb*.65); alb*=1.-.22*smoothstep(.5,.95,abs(vS)); N=normalize(N+normalize(vT)*vS*(bk>.5?-.34:.34)); ru_=.36; }
  else cl_=mix(.85,1.75,smoothstep(-.002,.034,uWz-vP.z));       // leaves that lie against the wall sit in the shade of the others
  if(vJ>.5){ alb=mix(vec3(.085,.055,.034),vec3(.20,.145,.10),texture(uNoise,vec2(vP.y*1.9,vC.x*.2+vR)).r); N=normalize(N*sqrt(max(1.-vC.x*vC.x*.92,.05))+normalize(vT)*vC.x*.95); ru_=.75; }
  else if(cd){ vec2 c=vec2(abs(vC.x),vC.y); float r1=fract(vR*173.3),r2=fract(vR*61.7+.31),r3=fract(vR*311.7+.17); float mo=texture(uNoise,vC*.30+vR*7.3).r,m2=texture(uNoise,vC*1.7+vR*3.1).g;
    float v0=c.x+.55*max(0.,c.y-.96), v1=c.y<.64?abs(c.x*.56-(c.y-.02)*.83):1.; float hv=exp(-v0*v0/(.0011*(1.3-c.y)))+exp(-v1*v1/.0009); float sv=abs(fract((c.y-c.x*.80)*5.+.3)-.5)*.2; float hs=exp(-sv*sv/.00022)*smoothstep(.03,.12,v0)*smoothstep(.02,.09,v1);
    float edge=lobe(c.y)-c.x; vec3 gr=mix(uLc0,uLc1,r1)*mix(vec3(1.),vec3(1.25,1.12,.8),r3*r3); float au=smoothstep(.66,.92,r2); vec3 wm=mix(vec3(.205,.030,.014),vec3(.250,.092,.020),r3); float tn=sat(au*(1.75-edge*1.9+(mo-.5)*1.6)-hv*.45*(1.-au*.5)); alb=mix(gr,wm,tn); alb=mix(alb,vec3(.30,.20,.06),smoothstep(.70,.88,fract(vR*97.1))*.5*(1.-tn));
    alb*=.72+.56*mo; alb*=1.-.25*smoothstep(.62,.80,m2); alb=mix(alb,alb*1.55+vec3(.020,.024,.008),sat(hv*.75+hs*.30)); alb*=mix(.62,1.,smoothstep(.0,.05,edge));       // darker rim, pale veins, blotches
    float hh=(-.0022*hv-.0009*hs+.0042*sqrt(sat(edge*1.3+.02))-.0050*c.y*c.y)*.85; vec3 sx=dFdx(vP),sy=dFdy(vP),q1=cross(sy,N),q2=cross(N,sx); float dt=dot(sx,q1); vec3 g=sign(dt)*(dFdx(hh)*q1+dFdy(hh)*q2); float gm=length(g)/max(abs(dt),1e-12); g*=min(1.,.85/max(gm,1e-4)); vec3 N2=abs(dt)*N-g; float nq=dot(N2,N2); if(nq>1e-26) N=N2/sqrt(nq); cl_*=.80+.20*smoothstep(0.,.25,c.y); if(bk>.5) alb=mix(alb,uLu,.45); ru_=.36+.18*m2; }
  float vis=geoVis(vP,uSun*.6)*plateVis(vP,uSun,dFdx(vP),dFdy(vP),0.); float nl=dot(N,uSun); float ins=sat(length((vP-uTreeC)*vec3(1.,1.15,1.))/uTreeR); vec3 am=mix(uGnd,skyC(vec3(N.x*.3,.7,N.z*.3))*uAmb.x*1.5,N.y*.5+.5)*mix(.28,1.,ins*ins);
  am*=cl_; vis*=uCard>.5&&uCard<1.5?mix(.62,1.,sat(cl_*1.1-.93)):1.; vec3 c=alb*(am+uSunC*vis*max(nl,0.)/PI)+uLt*uSunC*vis*max(-nl,0.)/PI; c+=uSunC*vis*specSun(N,V,uSun,ru_,vec3(.045))*(1.-bk*.7); if(uCard<1.5&&vJ<.5){ vec3 rr=reflect(-V,N); rr.y=abs(rr.y)+.05; c+=skyC(normalize(rr))*uAmb.x*cl_*(.022+.25*pow(1.-max(dot(N,V),0.),5.))*.7; } if(any(isnan(c))||any(isinf(c))) discard; o=vec4(c,1.); }`;
// ---------------------------------------------------------------- sky and sea
export const SKY_FS=`in vec2 uv; out vec4 o; uniform vec3 uRx,uRy,uRz; uniform vec4 uFr; uniform float uSea,uTm;
`+COMMON+`
uniform sampler2D uWav;
// one layer of ripples: the tile turned and scaled, slopes turned back
vec2 rip(mat2 m,float k,vec2 p,vec2 gx,vec2 gy,vec2 off){ vec2 s=textureGrad(uWav,m*p*k+off,m*gx*k,m*gy*k).rg; return s*m; }
vec3 seaC(vec3 d,float t,vec2 p,vec2 gx,vec2 gy){ float fp=max(length(gx),length(gy)), lost=sat((log2(max(fp,1e-4))+4.5)/9.5); float gu=textureGrad(uNoise,p*.0016+vec2(uTm*.0004,.3),gx*.0016,gy*.0016).r; gu=mix(mix(.62,1.38,smoothstep(.30,.68,gu)),1.,smoothstep(.40,.75,lost));
  vec2 w=rip(mat2(.978,.208,-.208,.978),1./93.,p,gx,gy,vec2(uTm*.0016,-uTm*.0040))*.040; w+=rip(mat2(.956,-.292,.292,.956),1./17.3,p,gx,gy,vec2(-uTm*.005,uTm*.017))*.050*gu; w+=rip(mat2(.766,.643,-.643,.766),1./3.7,p,gx,gy,vec2(uTm*.02,uTm*.05))*.046*gu;
  vec3 n=normalize(vec3(-w.x,1.,-w.y)); vec3 r=reflect(d,n); r.y=abs(r.y)+.030+.030*lost; r=normalize(r); float f=.02+.98*pow(1.-max(dot(-d,n),0.),5.); f*=mix(.80,.60,lost); vec3 c=mix(vec3(.0035,.020,.036)*(uSunC.g*.55+.6),skyC(r)*uAmb.x,f);
  vec3 h=normalize(uSun-d); vec2 dv=-h.xz/h.y-w; float s2=.0016+.0125*lost*gu; float g=exp(-dot(dv,dv)/s2)/(PI*s2); float fh=.02+.98*pow(1.-max(dot(h,uSun),0.),5.); c+=uSunC*g*fh*.026/max(-d.y,.03)*gu;
  float hz=1.-exp(-t*.000075); vec3 fog=skyC(normalize(vec3(d.x,.012,d.z)))*uAmb.x*.93; return mix(c,fog,hz); }
void main(){ vec2 p=mix(uFr.xy,uFr.zw,uv); vec3 d=normalize(uRx*p.x+uRy*p.y-uRz); vec3 c; float dy=min(d.y,-1e-4), ts=(uSea-uEye.y)/dy; vec2 ps=uEye.xz+d.xz*ts, gx=dFdx(ps), gy=dFdy(ps); if(d.y<0.&&uSea>-900.) c=seaC(d,ts,ps,gx,gy); else { vec3 q=skyQ(d); const float K=1./64.; c=.25*uAmb.x*(textureLod(uSky,q+vec3(-.75,-.25,0.)*K,0.).rgb+textureLod(uSky,q+vec3(.25,-.75,0.)*K,0.).rgb+textureLod(uSky,q+vec3(.75,.25,0.)*K,0.).rgb+textureLod(uSky,q+vec3(-.25,.75,0.)*K,0.).rgb); float a=atan(d.x,-d.z); float h=(textureLod(uNoise,vec2(a*.35+.13,.31),0.).r*.7+textureLod(uNoise,vec2(a*1.9,.77),0.).g*.3); float r=smoothstep(.50,.62,textureLod(uNoise,vec2(a*.11+.45,.1),0.).b)*(.012+.030*h); if(d.y<r) c=mix(c,vec3(.10,.155,.24)*dot(skyC(vec3(d.x,.05,d.z)),vec3(.6))*uAmb.x*1.6,.42*smoothstep(0.,.0012,r-d.y)); }
  float sd=dot(d,uSun); if(uAmb.w<.5) c+=uSunC*(smoothstep(.99998,.999994,sd)*18.+pow(max(sd,0.),900.)*.12+pow(max(sd,0.),60.)*.012); o=vec4(c,1.); }`;
// ---------------------------------------------------------------- picture
export const POST_FS=`in vec2 uv; out vec4 o; uniform sampler2D uC,uBl; uniform vec4 uG,uRg; uniform vec4 uCdl; uniform float uDi;
vec3 agxC(vec3 x){ vec3 x2=x*x,x4=x2*x2; return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232; }
vec3 agx(vec3 c){ const mat3 A=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859); const mat3 B=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);
  const mat3 S=mat3(.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956), I=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187); c=A*(S*c); c=clamp((log2(max(c,1e-10))+12.47393)/(4.026069+12.47393),0.,1.); c=agxC(c); c=pow(max(c*uCdl.x+uCdl.y,0.),vec3(uCdl.z)); float l=dot(c,vec3(.2126,.7152,.0722)); c=l+(c-l)*uCdl.w; c=B*c; c=pow(max(c,0.),vec3(2.2)); return clamp(I*c,0.,1.); }
void main(){ vec3 c=textureLod(uC,min(uv*uRg.xy,uRg.zw),0.).rgb; c+=textureLod(uBl,uv,0.).rgb*uG.y; c*=uG.x; c=agx(c); c=mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c)); float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))); o=vec4(c+(n-.5)/255.*uDi,1.); }`;
export const DOWN_FS=`in vec2 uv; out vec4 o; uniform sampler2D uC; uniform vec4 uP,uRg; vec3 g(vec2 p){ return textureLod(uC,min(p,uRg.zw),0.).rgb; } void main(){ vec2 e=uP.xy,u=uv*uRg.xy; vec3 c=g(u)*4.; c+=g(u+e*vec2(-1,-1))+g(u+e*vec2(1,-1))+g(u+e*vec2(-1,1))+g(u+e*vec2(1,1)); c/=8.; if(uP.z>0.) c=min(c,vec3(uP.w)); o=vec4(c,1.); }`;
// the edge of a floor passing by: aggregate and strands, lit by the same sun
export const WAV_FS=`in vec2 uv; out vec4 o; float q(float n){ return fract(sin(n*127.1+11.7)*4375.85453); }
void main(){ vec2 s=vec2(0.); for(int i=0;i<120;i++){ float f=float(i); float k=2.5*pow(34.,(f+q(f))/120.); float a=(q(f+200.)+q(f+400.)+q(f+600.)-1.5)*1.5; vec2 K=floor(k*vec2(sin(a),cos(a))+.5); float l=max(length(K),1.); float ph=6.2831853*(dot(K,uv)+q(f+800.)); s+=K/l*cos(ph)*exp(sin(ph)-1.); } o=vec4(s*.278,0.,1.); }`;
export const DET_FS=`in vec2 uv; uniform sampler2D uC; out vec4 o; float h(ivec2 p){ return texelFetch(uC,ivec2(1024+(p.x&1023),p.y&1023),0).r; } void main(){ ivec2 p=ivec2(gl_FragCoord.xy); vec2 g=vec2(h(p-ivec2(1,0))-h(p+ivec2(1,0)),h(p-ivec2(0,1))-h(p+ivec2(0,1))); o=vec4(texelFetch(uC,p,0).r,clamp(g*1.4+.5,0.,1.),h(p)); }`;
export const SLAB_FS=`in vec2 uv; out vec4 o; uniform sampler2DArray uTA; uniform vec4 uBd; uniform vec3 uSunC; uniform float uAs; void main(){ float y=(uv.y-uBd.x)/(uBd.y-uBd.x); vec2 w=vec2(uv.x*uAs,uv.y-uBd.x)*2.5; vec3 a=textureGrad(uTA,vec3(w/.8,3.),dFdx(w)/.8,dFdy(w)/.8).rgb; vec2 q=vec2(mod(w.x,.15)-.075,w.y-.05); float h=smoothstep(.0105,.0088,length(q)); a=mix(a*(1.-.3*exp(-pow(max(length(q)-.0095,0.)/.010,2.))),vec3(.44,.42,.40),h); float e=smoothstep(0.,.03,y)*smoothstep(1.,.97,y); vec3 c=a*(uSunC*.19+vec3(.13,.17,.23))*mix(.35,1.,e); o=vec4(c,1.); }`;
export const COPY_FS=`in vec2 uv; out vec4 o; uniform sampler2D uC; uniform float uK; void main(){ o=vec4(textureLod(uC,uv,0.).rgb,uK); }`;
