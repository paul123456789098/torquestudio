import * as THREE from 'three';
import {COMMON} from './glsl.js'; import {U,V2,V3,V4,T1} from './core.js';
// one physically based shader with switches; every object on the wall uses it
const VS=/* glsl */`
in vec2 aAt; centroid out vec3 vP; centroid out vec3 vN; out vec2 vU; out vec2 vA; out vec3 vL; centroid out vec3 vNl; centroid out vec3 vVl; uniform vec3 uCam;
#ifdef INST
in mat4 aI; in vec4 aC; out vec4 vC;
#endif
#ifdef PAPER
uniform vec4 uBd; uniform vec2 uBs;
vec3 pap(vec2 p){ float t=clamp(-p.y/uBs.y,0.,1.); return vec3(p.x,p.y+uBd.x*uBd.x*uBs.y*t*t*t*.16,uBd.x*uBs.y*t*t*.5+uBd.y*t*sin(t*5.2-uBd.z+p.x*.07)+uBd.w*t*t*p.x/uBs.x*6.); }
#endif
void main(){ vec3 q=position, n=normal;
#ifdef PAPER
  q=pap(position.xy); { vec3 a=pap(position.xy+vec2(.2,0.))-q,b=pap(position.xy+vec2(0.,.2))-q; n=normalize(cross(a,b)); }
#endif
#ifdef INST
  q=(aI*vec4(q,1.)).xyz; n=mat3(aI)*n; vC=aC;
#endif
#ifdef BEND
  BEND
#endif
  vL=q; vNl=n; vec4 w=modelMatrix*vec4(q,1.); vP=w.xyz; vN=normalize(mat3(modelMatrix)*n); vVl=(uCam-w.xyz)*mat3(modelMatrix); vU=uv; vA=aAt; gl_Position=projectionMatrix*viewMatrix*w; }`;
export const OBJ='precision highp float; precision highp sampler2DShadow; precision highp sampler2DArray;\n'+COMMON+/* glsl */`
centroid in vec3 vP; centroid in vec3 vN; in vec2 vU; in vec2 vA; in vec3 vL; centroid in vec3 vNl; centroid in vec3 vVl; layout(location=0) out vec4 o;
#ifdef INST
in vec4 vC;
#endif
#ifdef TILEPIC
uniform sampler2DArray tPics;
#endif
uniform sampler2DShadow tShadow; uniform mat4 uShM; uniform vec3 uShP; // texel, bias, softness
uniform sampler2D tAO,tTeak,tSmudge,tBrush,tGlaze,tGlow,tDecal,tMap; uniform vec4 uGlowR; uniform vec3 uGlowK; uniform vec4 uDecalR; uniform vec3 uCol; uniform vec3 uEm; uniform vec4 uPar; uniform float uMode; uniform float uSunWall; uniform int uNL; uniform vec4 uPL[20]; uniform vec3 uPC[20];
float shadow(vec3 P,vec3 N){
  vec4 s=uShM*vec4(P+N*(.10+.30*(1.-sat(dot(N,uSunDir))))+uSunDir*.12,1.); vec3 c=s.xyz*.5+.5; if(c.x<=0.||c.y<=0.||c.x>=1.||c.y>=1.||c.z>=1.) return 1.;
  float a=0.; float r=uShP.x*uShP.z; for(int i=0;i<9;i++){ vec2 d=vec2(float(i%3)-1.,float(i/3)-1.); a+=texture(tShadow,vec3(c.xy+d*r,c.z-uShP.y)); } return a/9.;
}
vec3 envW(vec3 P,vec3 R,float rough){ // room in front, the lit wall behind
  vec3 e=envSpec(R,rough); if(R.z<-.03&&P.z>0.){ vec3 h=P+R*(P.z/-R.z); e+=uSunCol*uSunWall*sunMask(vec3(h.xy,0.))*uSunDir.z*.24*smoothstep(.03,.2,-R.z); } return e; }
vec2 envAB(float r,float nv){ vec4 q=r*vec4(-1.,-.0275,-.572,.022)+vec4(1.,.0425,1.04,-.04); float a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y; return vec2(-1.04,1.04)*a+q.zw; }
struct S{vec3 P,N,V,alb;float metal,rough,ao,coat,coatR;vec3 em,T;float an,f0;};
vec3 lit(S s){
  vec3 N=s.N,V=s.V; float nv=max(dot(N,V),.02); vec3 F0=mix(vec3(s.f0),s.alb,s.metal); vec3 R=reflect(-V,N); vec2 ab=envAB(s.rough,nv);
  float so=sat(pow(nv+s.ao,exp2(-16.*s.rough-1.))-1.+s.ao); so=mix(so,1.,s.metal*.5); vec3 ms=1.+s.metal*F0*(1./max(ab.x+ab.y,.3)-1.); vec3 e; // rough metal keeps the light that bounces between its scratches
  if(s.an>0.){ vec3 B=normalize(cross(N,s.T)); e=vec3(0.); float w=0.; for(int i=0;i<7;i++){ float k=(float(i)-3.)/3.; float g=exp(-k*k*1.7); vec3 n=normalize(N+B*k*s.an); e+=envW(s.P,reflect(-V,n),s.rough)*g; w+=g; } e/=w; }
  else e=envW(s.P,R,s.rough);
  vec3 c=s.alb*(1.-s.metal)*shIrr(N)*s.ao/PI+e*(F0*ab.x+ab.y)*ms*so;
  float nl=dot(N,uSunDir); if(nl>0.){ float sm=sunMask(s.P)*shadow(s.P,N)*smoothstep(.005,.15,nl); if(sm>.001){ vec3 H=normalize(uSunDir+V); float nh=max(dot(N,H),0.),a=max(s.rough*s.rough,.004);
      if(s.an>0.){ vec3 B=normalize(cross(N,s.T)); float bh=dot(B,H),th=dot(s.T,H),at=a*.7,ab_=max(s.an*.55,a); float d=th*th/(at*at)+bh*bh/(ab_*ab_)+nh*nh; c+=uSunCol*sm*nl*fresnel(F0,max(dot(V,H),0.))*smithV(nv,nl,ab_)/(PI*at*ab_*d*d); }
      else c+=uSunCol*sm*nl*fresnel(F0,max(dot(V,H),0.))*ggx(nh,a)*smithV(nv,nl,a);
      c+=s.alb*(1.-s.metal)/PI*uSunCol*sm*nl; } }
  for(int i=0;i<uNL;i++){ vec3 d=uPL[i].xyz-s.P; float r2=dot(d,d); if(r2>14000.||r2<uPL[i].w*1.05) continue; float r1=sqrt(r2), wn=sat(1.-r2*r2/1.96e8); wn*=wn; vec3 l=d/r1; float nL=max(dot(N,l),0.); if(nL<=0.) continue; vec3 E=uPC[i]/(r2+uPL[i].w)*nL*wn; vec3 h=normalize(l+V); float a=clamp(s.rough*s.rough+sqrt(uPL[i].w)/(r1*2.2),.01,1.),a0=max(s.rough*s.rough,.005); vec3 f=fresnel(F0,max(dot(V,h),0.)); c+=E*(s.alb*(1.-s.metal)/PI*s.ao+f*ggx(max(dot(N,h),0.),a)*smithV(nv,nL,a0)*(a0*a0)/(a*a)*4.); }
  if(s.coat>0.){ float f=.04+.96*p5(1.-nv); f*=s.coat; c=c*(1.-f)+envW(s.P,R,s.coatR)*f*so; }
  return c+s.em;
}
// light of the printed glass falling on what surrounds it: uGlowR = rect on the wall (x0,y0,w,h), z in uGlowK.y
vec3 glow(vec3 P,vec3 N){ if(uGlowK.x<=0.) return vec3(0.); vec2 u=(P.xy-uGlowR.xy)/uGlowR.zw; vec2 q=clamp(u,.04,.96); vec3 c=vec3(q*uGlowR.zw+uGlowR.xy,uGlowK.y); vec3 d=c-P; float r=length(d)+1e-3; vec3 D=d/r;
  float dist=length((u-q)*uGlowR.zw)+max(P.z-uGlowK.y,0.); vec3 g=textureLod(tGlow,vec2(q.x,q.y),clamp(1.2+log2(1.+dist*.45),1.5,5.)).rgb; float f=sat(dot(N,normalize(D+vec3(0.,0.,.0)))*.75+.25)*exp(-dist*.085)*sat((P.z-uGlowK.y)*.5+1.); return g*f*uGlowK.x; }
#ifdef BULBS
uniform vec4 uBox,uGrid; uniform float uLamp;
vec3 bulbL(vec3 P,vec3 N){ vec2 g=(P.xy-uBox.xy)/uGrid.xy, c=floor(g+.5); float s=0.; for(int j=-1;j<=1;j++) for(int i=-1;i<=1;i++){ vec2 q=c+vec2(i,j); if(abs(q.x)>uGrid.z||abs(q.y)>uGrid.w) continue; vec3 d=vec3(uBox.xy+q*uGrid.xy,uBox.w)-P; float r2=dot(d,d); s+=max(dot(N,d)/sqrt(r2),0.)/(r2+7.); } return vec3(1.,.78,.50)*s*uLamp*26.; }
#endif
vec4 pack(vec3 c,float a){ c=max(c,0.); return vec4(c/(1.+max(c.r,max(c.g,c.b)))*a,a); }
`;
const BODY={
std:/* glsl */`
void main(){ S s; s.P=vP; s.N=normalize(vN); s.V=normalize(vec3(uCam.xy,uCam.z)-vP); if(dot(s.N,s.V)<0.) s.N=-s.N; vec4 at=texture(tAO,vA); s.ao=mix(1.,at.r,.95); float edge=sat((1.-at.g)*1.6), crev=1.-at.b; s.coat=0.;s.coatR=.1;s.em=vec3(0.);s.T=vec3(1.,0.,0.);s.an=0.;s.f0=.04;s.metal=0.;s.rough=.5;
  vec4 sm=texture(tSmudge,vU/48.+uPar.xy);
#if defined(TEAK)
  vec4 t=texture(tTeak,vU/vec2(128.,32.)+uPar.xy); s.alb=t.rgb*t.rgb*uCol; s.alb*=mix(1.,1.22,edge*.8); s.alb*=mix(1.,.62,sat(crev*1.3)); s.rough=mix(.62,.40,t.a)+sm.r*.06; s.coat=.55*t.a; s.coatR=.26+sm.r*.12+(sm.a-.5)*.12; vec3 gx=vec3(dFdx(t.a),dFdy(t.a),0.); s.N=normalize(s.N);
#elif defined(ALU)
  vec4 b=texture(tBrush,vU/32.+uPar.xy); s.alb=vec3(.92,.925,.935)*uCol*(.93+.14*b.g); s.metal=1.; s.rough=.20+b.r*.10+sm.r*.16; s.an=.34; vec3 T=normalize(vec3(1.,0.,0.)-s.N*s.N.x+vec3(0.,0.,1e-4)); s.T=T; vec3 B=cross(s.N,T); s.N=normalize(s.N+B*(b.r-.5)*.16); s.alb*=mix(1.,.72,sat(crev*1.2)); s.alb=mix(s.alb,vec3(.95),edge*.4);
  #ifdef DECAL
  vec2 du=(vU-uDecalR.xy)/uDecalR.zw; if(du.x>0.&&du.y>0.&&du.x<1.&&du.y<1.){ vec4 d=texture(tDecal,vec2(du.x,1.-du.y)); float k=d.a; vec3 dc=d.rgb/max(k,.01); s.alb=mix(s.alb,dc*dc,k); s.metal=mix(1.,0.,k); s.rough=mix(s.rough,.42,k); s.an*=1.-k; }
  #endif
#elif defined(CHROME)
  s.alb=vec3(.80,.80,.81)*uCol; s.metal=1.; s.rough=.045+sm.r*.13+sm.b*.05+crev*.10; s.alb*=mix(1.,.55,sat(crev*1.15)); 
#elif defined(BLACK)
  s.alb=vec3(.016,.017,.020)*uCol; s.rough=.42+sm.r*.12; s.alb=mix(s.alb,vec3(.09),edge*.35);
#elif defined(PLY)
  vec4 t=texture(tTeak,vU/vec2(150.,40.)); s.alb=sqrt(t.rgb)*vec3(.62,.50,.36)*uCol; s.rough=.7;
#elif defined(PAINT)
  s.alb=uCol*mix(1.,.8,sat(crev*1.2)); s.rough=uPar.z+sm.r*.10; s.f0=mix(.04,.004,uPar.w); s.coat=uPar.w; s.coatR=.06+sm.r*.14;
  #ifdef GLAZE
  vec4 gz=texture(tGlaze,vL.xy/32.+uPar.xy); s.N=normalize(s.N+vec3(-(gz.rg-.5)*.2*.34,0.)); s.alb*=1.+(gz.b-.5)*.10; s.alb*=mix(.7,1.,gz.a); s.coatR=.05+uPar.z*.26;
  #elif !defined(SMOOTH)
  s.N=normalize(s.N+vec3(texture(tBrush,vU/9.).b-.5,texture(tBrush,vU.yx/9.).b-.5,0.)*.012);
  #endif
  #ifdef DECAL
  vec2 du=(vU-uDecalR.xy)/uDecalR.zw; if(du.x>0.&&du.y>0.&&du.x<1.&&du.y<1.){ vec4 d=texture(tDecal,vec2(du.x,1.-du.y)); s.alb=mix(s.alb,d.rgb/max(d.a,.01)*d.rgb/max(d.a,.01),d.a); s.coat*=1.-.75*d.a; s.f0*=1.-.85*d.a; }
  #endif
#elif defined(LENS)
  // moulded lens: a hot lamp behind a prism grid
  vec3 n0=s.N; vec2 g=vL.xy*1.9; vec2 pv=s.V.xy/max(s.V.z,.3)*.9; vec2 gg=(g-pv)*1.0; vec2 pc=abs(fract(gg)-.5); float pr=smoothstep(.5,.0,max(pc.x,pc.y)); vec2 lc=(vL.xy-uPar.xy-s.V.xy*1.2); float hot=exp(-dot(lc,lc)/(uPar.z*uPar.z)); float nv0=max(dot(n0,s.V),0.);
  s.alb=uCol*.42; s.rough=.10+sm.r*.12; s.f0=.045; float I=uPar.w; vec3 deep=uCol*uCol; s.em=I*(mix(deep,uCol,.42+.45*pr)*(.34+1.15*hot)*(.80+.34*pr)+(uCol*.6+vec3(.4,.37,.31))*hot*hot*.26)*(.55+.45*nv0)+uCol*shIrr(n0)*.10*(1.-I*.3); s.coat=1.; s.coatR=.05+sm.r*.12; s.ao=mix(s.ao,1.,.3);
  #ifdef DECAL
  vec2 du=(vU-uDecalR.xy)/uDecalR.zw+.5; if(du.x>0.&&du.y>0.&&du.x<1.&&du.y<1.){ float k=texture(tDecal,vec2(du.x,1.-du.y)).a; s.em*=1.-k*.97; s.alb*=1.-k*.93; }
  #endif
#elif defined(GLOBE)
  float nv0=max(dot(s.N,s.V),0.); float I=uPar.w; s.alb=uCol*.55+.04; s.rough=.14; s.coat=1.; s.coatR=.05+sm.r*.06; float core=pow(nv0,2.2), low=smoothstep(-1.,.6,-s.N.y); s.em=I*(uCol*uCol*.95*(.5+.5*nv0)+uCol*(.35+.85*core)+vec3(1.,.93,.80)*core*core*core*.55)*(.86+.22*low)+uCol*(shIrr(-s.N)*.10);
#elif defined(REEL)
  vec2 ru=vec2((uPar.x+vU.x/9.2+.5)/3.,-(vU.y+uPar.y)/68.8); vec4 t=vec4(0.); if(uPar.z>.05){ for(int i=0;i<14;i++) t+=texture(tMap,vec2(ru.x,ru.y+(float(i)/13.-.5)*uPar.z/68.8)); t/=14.; } else t=texture(tMap,ru);
  s.alb=t.rgb*t.rgb; s.rough=.36; float yy=vU.y; vec2 w=vec2(vL.x-uPar.w,vL.y-uDecalR.x); float edgeS=smoothstep(4.6,3.0,abs(w.x))*smoothstep(7.4,4.4,abs(w.y-.4)); float lamp=.42+.72*exp(-yy*yy/30.); s.em=s.alb*uEm*lamp*mix(.42,1.,edgeS); s.ao=.12; 
#elif defined(DRUM)
  // number drum: uPar = digit on top, half height of the window, blank, blur
  float vv=(uPar.x+.5)/10.-vU.y/42.411; vec3 dg=vec3(0.); if(uPar.w>.02){ for(int i=0;i<10;i++) dg+=texture(tMap,vec2(vU.x/6.36+.5,vv+(float(i)/9.-.5)*uPar.w*.1)).rgb; dg/=10.; } else dg=texture(tMap,vec2(vU.x/6.36+.5,vv)).rgb; vec3 pap=texture(tMap,vec2(.02,vv)).rgb; dg=mix(dg,pap,uPar.z*.93); s.alb=dg*dg*.92; s.rough=.34; s.coat=.5; s.coatR=.10; float yy=abs(vU.y); s.ao=mix(.10,1.,smoothstep(uPar.y+1.4,uPar.y-3.4,yy))*.92;
#elif defined(SCREEN)
  vec2 q=(vU-uDecalR.xy)/uDecalR.zw; vec3 d=texture(tMap,vec2(q.x,1.-q.y)).rgb; s.alb=vec3(.004); s.rough=.06; s.coat=1.; s.coatR=.03+sm.r*.12; float nv0=max(dot(s.N,s.V),0.); s.em=pow(d,vec3(2.2))*uEm*(.72+.28*nv0)+d*0.;
#elif defined(VFD)
  vec2 q=(vU-uDecalR.xy)/uDecalR.zw; vec3 d=texture(tMap,vec2(q.x,1.-q.y)).rgb; s.alb=vec3(.006,.012,.013); s.rough=.05+sm.r*.12; s.coat=1.; s.coatR=.03+sm.r*.10; s.em=d*uEm;
#elif defined(TILEPIC)
  // a glazed tile with two faces: vA.x tells the face, vA.y is 1 on the flat part
  float fr=step(vA.x,.5); vec2 q=vec2(fr>.5?vU.x:-vU.x,-vU.y)/vec2(19.36,12.0)+.5; vec3 pic=texture(tPics,vec3(clamp(q,.002,.998),fr>.5?vC.x:30.)).rgb; vec4 gz=texture(tGlaze,vU/32.+vC.yz); vec3 white=vec3(.80,.785,.74); s.alb=mix(white,pow(pic,vec3(2.2))*.93+.004,smoothstep(.55,.95,vA.y)); s.alb*=1.+(gz.b-.5)*.07; s.rough=.5; s.f0=.004; s.coat=.8; s.coatR=.15; s.N=normalize(s.N+(vec4(-(gz.rg-.5)*.2*.34,0.,0.)).xyz*abs(vNl.z)); s.ao=1.-.35*vC.w;
#elif defined(PAPER)
  vec2 q=(vU-uDecalR.xy)/uDecalR.zw; vec3 d=texture(tMap,vec2(q.x,1.-q.y)).rgb; if(!gl_FrontFacing) d=vec3(.93,.92,.89); s.alb=d*d*.90; s.rough=.62; float bl=max(dot(-s.N,uSunDir),0.); s.em=s.alb/PI*(uSunCol*bl*.22*sunMask(vP)+shIrr(-s.N)*.10); s.N=normalize(s.N+vec3(texture(tBrush,vU/7.).b-.5,texture(tBrush,vU.yx/7.).b-.5,0.)*.03);
#elif defined(CORD)
  // woven sleeve: two families of slanted threads
  vec2 w=vec2(vU.x*2.6,vU.y*8.); float a1=fract(w.x+w.y*.5),a2=fract(w.x-w.y*.5); float t1=sin(a1*PI),t2=sin(a2*PI); float up=step(.5,fract(floor(w.x+w.y*.5)*.5+floor(w.x-w.y*.5)*.5+.25)); float th=mix(t1,t2,up); s.alb=uCol*mix(.42,1.05,smoothstep(.0,.75,th)); s.alb=mix(s.alb,vec3(.02,.05,.20),step(.86,fract((w.x-w.y*.5)/8.))*up*.9); s.rough=.75; s.N=normalize(s.N+vec3((up>.5?1.:-1.)*cos((up>.5?a2:a1)*PI)*.30,0.,0.)); s.f0=.02; s.ao=mix(.55,1.,sat(vNl.z*.7+.5));
#elif defined(MAPPED)
  vec2 q=(vU-uDecalR.xy)/uDecalR.zw; vec4 d=texture(tMap,vec2(q.x,1.-q.y)); s.alb=d.rgb*d.rgb*uCol; s.rough=uPar.z; s.coat=uPar.w; s.coatR=.05+sm.r*.1;
#else
  s.alb=uCol; s.rough=uPar.z;
#endif
  vec3 c=lit(s); 
#if !defined(LENS)&&!defined(GLOBE)&&!defined(REEL)&&!defined(VFD)&&!defined(SCREEN)
  vec3 gl=glow(vL,normalize(vNl)); if(s.metal>.5) c+=gl*s.alb*.40*s.ao; else c+=gl*s.alb*.50*s.ao;
#endif
#ifdef BULBS
  c+=s.alb/PI*bulbL(vP,normalize(vN))*s.ao;
#endif
  o=pack(c,1.); }`,
hall:/* glsl */`
// the hall behind the wall through a wide lens: three light groups of one panorama, 150 x 110 degrees
uniform sampler2D tH0,tH1,tH2; uniform vec3 uHk; uniform vec3 uHr; uniform vec4 uLens; uniform vec4 uLook2; uniform float uAp;
vec3 grab(vec2 uv){ vec3 a=texture(tH0,uv).rgb,b=texture(tH1,uv).rgb,c=texture(tH2,uv).rgb; return a*a*a*uHr.x*uHk.x+b*b*b*uHr.y*uHk.y+c*c*c*uHr.z*uHk.z; }
vec2 dirUV(vec2 q,float k){ float r=length(q),t=r*uLens.w*k*(1.+.10*r*r); vec3 d=vec3(q/max(r,1e-4)*sin(t),-cos(t)); float cy=cos(uLook2.x),sy=sin(uLook2.x),cp=cos(uLook2.y),sp=sin(uLook2.y); d=vec3(d.x,d.y*cp-d.z*sp*-1.,d.z*cp+d.y*sp*-1.); d=vec3(d.x*cy-d.z*sy,d.y,d.z*cy+d.x*sy); float az=atan(d.x,-d.z),el=asin(clamp(d.y,-1.,1.)); return vec2(.5+az/2.61799,.5-el/1.91986); }
void main(){ vec2 q=(vP.xy-uLens.xy)/uLens.z; float r=length(q); vec3 c; c.r=grab(dirUV(q,1.006)).r; c.g=grab(dirUV(q,1.)).g; c.b=grab(dirUV(q,.994)).b; c*=uEm*(1.-.55*smoothstep(.55,1.02,r)); o=pack(c,1.); }`,
clear:/* glsl */`
// clean curved glass over something: only what it reflects
void main(){ vec3 V=normalize(uCam-vP),N=normalize(vN); if(dot(N,V)<0.) N=-N; vec4 at=texture(tSmudge,vL.xy/48.+uPar.xy); float nv=max(dot(N,V),.02),F=.043+.957*p5(1.-nv); vec3 R=reflect(-V,N); vec3 rf=envW(vP,vec3(R.xy,abs(R.z)),.44+at.r*.10)*smoothstep(-.02,.22,R.z)*F*.27+(shIrr(N)/PI)*(at.r*.030+at.g*.09); float nl=max(dot(N,uSunDir),0.); if(nl>0.){ float sm=sunMask(vP); vec3 H=normalize(uSunDir+V); rf+=uSunCol*sm*nl*ggx(max(dot(N,H),0.),.025)*smithV(nv,nl,.02)*.05; } for(int i=0;i<uNL;i++){ vec3 d=uPL[i].xyz-vP; float r2=dot(d,d); vec3 l=d/sqrt(r2); vec3 h=normalize(l+V); rf+=uPC[i]/(r2+uPL[i].w)*max(dot(N,l),0.)*ggx(max(dot(N,h),0.),.03)*.02; } o=pack(rf,1.); o.a=sat(F*1.1+at.r*.02+at.g*.05); }`,
plate:/* glsl */`
// a loose pane on the rail: transparent print, whatever is behind it shines through: the bulbs of the light box or the lit tiles
uniform sampler2D tArt; uniform vec4 uRect; uniform vec4 uBox; uniform vec4 uGrid; uniform float uLamp; uniform vec4 uTileB;
vec3 bulbs(vec2 p){ vec2 g=(p-uBox.xy)/uGrid.xy, c=floor(g+.5); vec3 e=vec3(0.); float s=0.,h=0.; for(int j=-1;j<=1;j++) for(int i=-1;i<=1;i++){ vec2 q=c+vec2(i,j); if(abs(q.x)>uGrid.z||abs(q.y)>uGrid.w) continue; vec2 d=(g-q)*uGrid.xy; float r2=dot(d,d); s+=1./((1.+r2/26.)*(1.+r2/26.)); h+=exp(-r2/5.2); } return vec3(1.,.80,.54)*(s*1.05+.18)+vec3(1.,.90,.72)*h*2.3; }
vec3 art(vec2 p,float lod,out float a){ vec2 u=(p-uRect.xy)/uRect.zw; if(u.x<=0.||u.y<=0.||u.x>=1.||u.y>=1.){a=0.;return vec3(1.);} vec4 t=lod<.01?texture(tArt,vec2(u.x,1.-u.y)):textureLod(tArt,vec2(u.x,1.-u.y),lod); a=t.a; return mix(vec3(.90,.955,.93),t.rgb*t.rgb*1.04+.004,t.a); }
void main(){ vec3 V=normalize(uCam-vP),N=normalize(vN); vec4 at=texture(tSmudge,vL.xy/48.+uPar.xy); vec3 rd=refract(-V,vec3(0.,0.,1.),1./1.52); float ink; vec2 pk=vL.xy+rd.xy/max(-rd.z,.2)*.7; vec3 T=art(pk,0.,ink); vec3 org=vP-vL; vec3 back=vec3(0.);
  // light box
  vec3 hb=vP-V*((vP.z-uBox.z)/max(V.z,.2)); vec2 bq=abs(hb.xy-uBox.xy); vec2 ha=uGrid.xy*(uGrid.zw+.5); float inB=smoothstep(.5,-.5,max(bq.x-ha.x,bq.y-ha.y)); vec3 hf=vP-V*((vP.z-7.0)/max(V.z,.2)); vec2 fq=abs(hf.xy-uBox.xy); float bw=mix(.12,1.15,ink); float inF=smoothstep(bw,-bw,max(fq.x-ha.x,fq.y-ha.y));
  if(inF>0.) back+=bulbs(hb.xy)*uLamp*inF*mix(.35,1.,inB);
  float frame=(1.-inF)*smoothstep(3.2+bw*.85,3.2-bw*.85,max(fq.x-ha.x,fq.y-ha.y)); back+=vec3(.16,.07,.03)*frame*shIrr(vec3(0.,0.,1.))*.5;
  float out_=(1.-inF)*(1.-frame); if(out_>0.){ vec3 hw=vP-V*(vP.z/max(V.z,.2)); float a2; float k=vP.z/max(uSunDir.z,.05); vec2 ps=hw.xy-org.xy+uSunDir.xy*k; vec3 Ts; if(ink>.5){ Ts=vec3(0.); for(int i=0;i<4;i++){ float a3; Ts+=art(ps+vec2(i<2?-1.1:1.1,(i&1)==0?-1.1:1.1),5.4,a3)*.25; } } else Ts=art(ps,3.2,a2); vec2 tg=abs(fract((hw.xy-uTileB.xy)/uTileB.zw)-.5)*uTileB.zw; float jd=min(uTileB.z*.5-tg.x,uTileB.w*.5-tg.y); float gr=mix(smoothstep(.10,.30,jd),1.-.13*exp(-jd*jd*.55),ink); vec3 wl=vec3(.79,.775,.73)*mix(.42,1.,gr); back+=out_*wl/PI*(shIrr(vec3(0.,0.,1.))*.62+uSunCol*uSunDir.z*sunMask(hw)*Ts); }
  float nl=max(dot(N,uSunDir),0.); float sm=nl>0.?sunMask(vP):0.; vec3 irr=shIrr(N);
  vec3 c=T*back+T*(irr*.5+uSunCol*sm*nl)*.045*ink; vec2 e=min(vL.xy-uRect.xy,uRect.xy+uRect.zw-vL.xy); float ed=min(e.x,e.y); c=mix(c*vec3(.55,.72,.66)+vec3(.02,.05,.045)*irr,c,smoothstep(.0,.34,ed)*.75+.25);
  float nv=max(dot(N,V),.02),F=.043+.957*p5(1.-nv); vec3 R=reflect(-V,N); c+=envW(vP,R,.012+at.r*.16)*F*1.0+(irr/PI+uSunCol*sm*nl*.3)*(at.r*.035+at.g*.12); vec3 H=normalize(uSunDir+V); c+=uSunCol*sm*nl*ggx(max(dot(N,H),0.),.02+at.r*.2)*smithV(nv,max(nl,.01),.02)*.04; o=pack(c,1.); }`,
glass:/* glsl */`
// printed glass: ink on the back of the pane, a lamp box behind every cell
uniform sampler2D tArt,tIds,tLamp; uniform vec4 uRect; uniform float uGI; uniform vec2 uArt; uniform vec3 uGlassT; uniform float uOn,uBk,uBkX;
void main(){ vec3 V=normalize(uCam-vP), N=normalize(vN); vec3 Vl=normalize(vVl); vec3 rd=refract(-Vl,vec3(0.,0.,1.),1./1.52); vec2 pk=vL.xy+rd.xy/max(-rd.z,.2)*.6; vec2 u=(pk-uRect.xy)/uRect.zw; vec2 ua=vec2(u.x,1.-u.y); 
  vec4 art=texture(tArt,ua); vec3 T=art.rgb*art.rgb; float ink=art.a; float id=floor(texture(tIds,ua).r*255.+.5); vec2 cm=ua*uArt; vec3 E=vec3(0.); float on=0.;
  if(id>.5){ vec4 L=texelFetch(tLamp,ivec2(int(id),0),0), K=texelFetch(tLamp,ivec2(int(id),1),0); vec2 d=(cm-L.xy)/max(L.zw,vec2(.3)); float m=max(L.z,L.w); vec2 dc=(cm-L.xy)/m; float r2=dot(dc,dc); float wall=(1.-smoothstep(.72,1.12,abs(d.x))*.42)*(1.-smoothstep(.72,1.12,abs(d.y))*.42); float hot=.46+1.15*exp(-r2*2.6); E=K.rgb*hot*wall; on=K.a; vec2 bp=cm-L.xy+vec2(rd.x,-rd.y)/max(-rd.z,.2)*3.2; E+=K.rgb*exp(-dot(bp,bp)*1.7)*.55; }
  else { float tb=0.; for(int i=0;i<3;i++){ float y=cm.y-uArt.y*(float(i)+.5)/3.; tb+=exp(-y*y/22.); } E=uEm*uGI*(.35+.75*tb)*(.75+.25*cos((ua.x-.5)*2.6)); }
  E*=uOn; vec4 at=texture(tSmudge,vL.xy/48.+.13); vec3 irr=shIrr(N)*.62; float nl=max(dot(N,uSunDir),0.); float sm=nl>0.?sunMask(vP)*shadow(vP,N):0.; 
  vec3 body=T*(E*1.0)+T*(irr+uSunCol*sm*nl)*.17; // light through the ink + daylight on the ink
  float nv=max(dot(N,V),.02), F=.043+.957*p5(1.-nv); vec3 R=reflect(-V,N); vec3 rf=envW(vP,R,.012+at.r*.16)*F; rf+=(irr/PI+uSunCol*sm*nl*.3)*(at.r*.050+at.g*.16); vec3 H=normalize(uSunDir+V); rf+=uSunCol*sm*nl*ggx(max(dot(N,H),0.),.02+at.r*.2)*smithV(nv,max(nl,.01),.02)*.04;
  if(uBk>.01){ vec3 hw=vP-V*(vP.z/max(V.z,.2)); vec3 w=shIrr(vec3(0.,0.,1.)); for(int i=0;i<uNL;i++){ vec3 d=uPL[i].xyz-vec3(hw.xy,0.); float r2=dot(d,d); if(r2>14000.) continue; float wn=sat(1.-r2*r2/1.96e8); w+=uPC[i]*wn*wn*max(d.z,0.)/sqrt(r2)/(r2+uPL[i].w); } body+=T*(T*.45+.55)*w*.25*uBk*mix(1.,.22,smoothstep(uBkX-1.,uBkX+1.,hw.x)); } // hung on the wall: the lit tiles shine through
  vec2 e=min(vL.xy-uRect.xy,uRect.xy+uRect.zw-vL.xy); float ed=min(e.x,e.y); body*=mix(.55,1.,smoothstep(.0,1.6,ed));
  vec3 c=body*ink+rf; float a=mix(sat(F+at.r*.02+at.g*.10),1.,ink); o=pack(c,1.); o=vec4(o.rgb,a); }`};
const DVS=/* glsl */`
#ifdef INST
in mat4 aI;
#endif
#ifdef PAPER
uniform vec4 uBd; uniform vec2 uBs;
vec3 pap(vec2 p){ float t=clamp(-p.y/uBs.y,0.,1.); return vec3(p.x,p.y+uBd.x*uBd.x*uBs.y*t*t*t*.16,uBd.x*uBs.y*t*t*.5+uBd.y*t*sin(t*5.2-uBd.z+p.x*.07)+uBd.w*t*t*p.x/uBs.x*6.); }
#endif
void main(){ vec3 q=position, n=normal;
#ifdef PAPER
 q=pap(position.xy);
#endif
#ifdef INST
 q=(aI*vec4(q,1.)).xyz;
#endif
#ifdef BEND
  BEND
#endif
 gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(q,1.); }`;
const depthM={};
export const depthMat=(key='',def={},u={})=>depthM[key]||(depthM[key]=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,defines:def,uniforms:u,side:THREE.DoubleSide,vertexShader:DVS,fragmentShader:'precision highp float; out vec4 o; void main(){ o=vec4(gl_FragCoord.z*510.,0.,0.,1.); }'}));
export function mat(name,{def={},u={},body='std',trans=false,side=THREE.FrontSide,inst=false}={}){
  const d={uCol:V3(1,1,1),uEm:V3(0,0,0),uPar:V4(0,0,.4,0),uGlowR:V4(0,0,1,1),uGlowK:V3(0,0,0),uDecalR:V4(0,0,1,1),tAO:T1.white,tGlow:T1.black,tDecal:T1.clear,tMap:T1.white,...u}; const uniforms={...U}; for(const k in d) uniforms[k]={value:d[k]};
  const m=new THREE.ShaderMaterial({name,glslVersion:THREE.GLSL3,defines:{...def,...(inst?{INST:1}:{})},uniforms,vertexShader:VS,fragmentShader:OBJ+BODY[body],side,transparent:trans});
  if(trans){m.blending=THREE.CustomBlending;m.blendSrc=THREE.OneFactor;m.blendDst=THREE.OneMinusSrcAlphaFactor;m.blendSrcAlpha=THREE.OneFactor;m.blendDstAlpha=THREE.OneMinusSrcAlphaFactor;m.depthWrite=false} m.u=uniforms; return m }
// a mesh with its twin for the sun's shadow map (layer 1)
export function mesh(geo,m,{cast=true,dm=null}={}){ const o=new THREE.Mesh(geo,m); if(cast){ const t=new THREE.Mesh(geo,dm||depthMat()); t.layers.set(1); o.add(t) } return o }
export const bodies=BODY;
