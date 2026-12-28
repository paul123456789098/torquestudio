import {COMMON,DEFORM,SHADOW,LIGHT} from './glsl.js';
export const VERT=/*glsl*/`
#ifdef CLIPD
#extension GL_ANGLE_clip_cull_distance : require
#endif
${COMMON}
#ifdef CLIPD
uniform vec4 uClip; out highp float gl_ClipDistance[1];
#endif
in vec4 aP; in vec2 aN; in vec4 aA;
#ifdef UV1
in vec2 aUV;
#endif
#ifdef UV2
in vec2 aW;
#endif
uniform mat4 modelMatrix, viewMatrix, projectionMatrix; uniform vec4 uQ; // lo.xyz, 1/scale
${DEFORM}
out vec3 vP,vON,vN,vW; out vec4 vA; out vec2 vUV,vUV2; out float vK;
#ifdef LETTER
uniform sampler2D uDent; uniform vec4 uLet; uniform vec4 uDR; // letter: x in the strip, width, height, seed ; dent map: x0, 1/len
vec3 press(vec3 p,out float k){
#ifdef FACE
  vec2 q=(vec2(p.x+uLet.x,p.z)-uDR.xy)*uDR.zw; float h=texture(uDent,q).r, f=sat((54.-p.y)/108.); k=h/108.; p.y+=h*f*f*(1.4-.4*f); vec2 e=vec2(8.*uDR.z,8.*uDR.w); vec2 g=vec2(texture(uDent,q+vec2(e.x,0.)).r-texture(uDent,q-vec2(e.x,0.)).r,texture(uDent,q+vec2(0.,e.y)).r-texture(uDent,q-vec2(0.,e.y)).r)/16.; p.xz+=g*4.*f*(1.-f)*4.; k=k*f; return p;
#else
  float X=p.x+uLet.x, f=sat(p.z/uLet.z); vec4 d=texture(uDent,vec2((X-uDR.x)*uDR.y,.5));
  float h=d.x; k=h/uLet.z; float g=mix(f,f*f*(3.-2.*f),.35)*mix(.72,1.,f);
  p.z-=h*g; float b=sin(PI*pow(f,1.25))*k*.46; p.x+=(p.x-uLet.y*.5)*b*.55+d.y*g*.0; p.y+=p.y*b; k=k*pow(f,1.6);
  return p;
#endif
}
#endif
void main(){
  vec3 p=aP.xyz*uQ.w+uQ.xyz, n=oct(aN); vP=p; vON=n; vA=aA; vK=0.;
#ifdef UV1
  vUV=aUV*.02;
#else
  vUV=p.xy;
#endif
#ifdef UV2
  vUV2=aW/16384.;
#else
  vUV2=vec2(0.);
#endif
#ifdef LETTER
  float k,k2; vec3 q=press(p,k); vK=k; vP=p+vec3(uLet.w*37.3,uLet.w*11.7,uLet.w*5.1);
  { vec3 t=normalize(cross(n,abs(n.z)<.9?vec3(0.,0.,1.):vec3(1.,0.,0.))),b=cross(n,t); vec3 a=press(p+t*1.2,k2)-q,c=press(p+b*1.2,k2)-q; n=normalize(cross(a,c)); }
  q.x+=uLet.x;
#else
  vec3 q=deform(p);
#ifdef BEND
  {
#else
  if(uStep.x+abs(uStep.w)>.001){
#endif
  vec3 t=normalize(cross(n,abs(n.z)<.9?vec3(0.,0.,1.):vec3(1.,0.,0.))),b=cross(n,t); vec3 a=deform(p+t*.7)-q,c=deform(p+b*.7)-q; n=normalize(cross(a,c)); }
#endif
  vec4 w=modelMatrix*vec4(q*.01,1.); vW=w.xyz; vN=mat3(modelMatrix)*n;
#ifdef CLIPD
  gl_ClipDistance[0]=dot(w,uClip);
#endif
  gl_Position=projectionMatrix*viewMatrix*w;
}`;
export const VERTP=/*glsl*/`
#ifdef CLIPD
#extension GL_ANGLE_clip_cull_distance : require
#endif
${COMMON}
#ifdef CLIPD
uniform vec4 uClip; out highp float gl_ClipDistance[1];
#endif
in vec3 position, normal;
#ifdef INST
in mat4 instanceMatrix; in float aSeed;
#endif
#ifdef UVP
in vec2 uv;
#endif
uniform mat4 modelMatrix, viewMatrix, projectionMatrix;
out vec3 vP,vON,vN,vW; out vec4 vA; out vec2 vUV,vUV2; out float vK; out mat3 vM;
void main(){ mat4 m=modelMatrix; float sd=0.;
#ifdef INST
  m=m*instanceMatrix; sd=aSeed;
#endif
  vec3 p=position,n=normal; vK=0.; vA=vec4(1.,1.,1.,0.);
  vec4 w=m*vec4(p,1.); vP=position*100.+sd*vec3(371.,117.,53.); vON=normal; vM=mat3(m); vN=vM*n; vW=w.xyz; vUV2=vec2(sd,0.);
#ifdef UVP
  vUV=uv;
#else
  vUV=position.xy*100.;
#endif
#ifdef CLIPD
  gl_ClipDistance[0]=dot(w,uClip);
#endif
  gl_Position=projectionMatrix*viewMatrix*w; }`;
export const FRAG=/*glsl*/`
${COMMON}
uniform vec3 cameraPosition; 
in vec3 vP,vON,vN,vW; in vec4 vA; in vec2 vUV,vUV2; in float vK;
#ifdef PV
in mat3 vM;
#endif
#ifdef SLAB
uniform sampler2D tDeb,tDent; uniform vec4 uDeb,uDent,uDbx,uFace,uEgg[45]; uniform int uEn; uniform float uDeep,uDmax; uniform mat4 projectionMatrix,viewMatrix;
#endif
layout(location=0) out vec4 oC;
uniform sampler2D tFoam,tCell,tRub,tCarb,tMesh,tKnit,tLace,tZone,tPrint,tDec;
uniform mat4 modelMatrix; uniform float uApart, uHot, uGlassZ; uniform vec4 uClip; uniform vec3 uLampK; uniform float uSheet;
#ifdef LETTER
const float uLetH=104.19;
#endif
#ifdef CAP
uniform float uCx;
#endif
${SHADOW}
${LIGHT}
// normal from a tile laid on three planes (mm)
vec3 tri(sampler2D t,vec3 p,vec3 n,float mm,float k,out float c){
  vec3 w=pow(abs(n),vec3(5.)); w/=w.x+w.y+w.z; vec3 a=texture(t,p.yz/mm).xyz,b=texture(t,p.xz/mm+.37).xyz,d=texture(t,p.xy/mm+.71).xyz; c=dot(vec3(a.z,b.z,d.z),w);
  vec2 A=(a.xy*2.-1.)*k,B=(b.xy*2.-1.)*k,D=(d.xy*2.-1.)*k;
  return normalize(n+vec3(0.,A)*w.x+vec3(B.x,0.,B.y)*w.y+vec3(D,0.)*w.z);
}
mat3 tbn(vec3 N,vec2 uv){ vec3 a=dFdx(vW),b=dFdy(vW); vec2 c=dFdx(uv),d=dFdy(uv); vec3 p2=cross(b,N),p1=cross(N,a),T=p2*c.x+p1*d.x,B=p2*c.y+p1*d.y; float i=inversesqrt(max(max(dot(T,T),dot(B,B)),1e-20)); return mat3(T*i,B*i,N); }
vec3 nm(vec3 t,float k){ vec2 a=(t.xy*2.-1.)*k; return vec3(a,sqrt(max(.04,1.-dot(a,a)))); }
vec3 bump(vec3 N,float h){ vec3 a=dFdx(vW),b=dFdy(vW),r1=cross(b,N),r2=cross(N,a); float d=dot(a,r1); vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2); return normalize(abs(d)*N-g); }
#ifdef SLAB
// what is pressed into the sheet: the ray walks down into the relief, so rims stay sharp at any distance
vec3 hP,hW,hN,hO; vec4 hA; float hK,hS; bool hF; const float YE=-12.4;
float debD(vec2 p){ vec2 q=(p-uDeb.xy)*uDeb.zw; return (q.x>0.&&q.y>0.&&q.x<1.&&q.y<1.)?texture(tDeb,q).r:1.; }
float debH(vec2 p){ float x=sat((-debD(p)+.030)/.088); return uDeep*x*x*(3.-2.*x); }
float denH(vec2 p){ return texture(tDent,(p-uDent.xy)*uDent.zw).r*.01; }
// every egg darkens the sheet by itself: a round thing in front of a small flash, and the sky it hides
vec2 eggs(vec3 P,vec3 N){ float s=1.,a=1.; for(int i=0;i<uEn;i++){ vec4 e=uEgg[i]; if(e.w<=0.) continue; vec3 v=e.xyz-P; float h=dot(v,uKeyDir); if(h>0.){ float p=length(v-uKeyDir*h), w=h*.026+.004; if(p<e.w+w) s*=1.-min(1.,sq(e.w/w))*smoothstep(e.w+w,abs(e.w-w),p); } float q=dot(v,v); a*=1.-.72*sat(dot(v,N)/sqrt(q))*min(1.,e.w*e.w/q); } return vec2(s,a); }
void relief(){ vec3 V=normalize(vW-cameraPosition), P=vW; hF=vON.y<-.5; hA=vec4(1.,1.,1.,0.); hK=0.; hS=1.; hN=hO=hF?vec3(0.,-1.,0.):vec3(0.,0.,1.);
  float M=uDeep+uDmax, T=(M+P.z)/max(-V.z,.02); vec2 a=P.xy,b=P.xy+V.xy*T, lo=min(a,b), hi=max(a,b), e=uDeb.xy+1./uDeb.zw; bool L=lo.x<e.x&&hi.x>uDeb.x&&lo.y<e.y&&hi.y>uDeb.y, D=uDmax>.0008&&lo.x<uDbx.z&&hi.x>uDbx.x&&lo.y<uDbx.w&&hi.y>uDbx.y;
  if(L||D){ float h0=(L?debH(P.xy):0.)+(D?denH(P.xy):0.); if(-P.z<h0-1e-5){ // the distance to the rim says how far the ray may go without missing a wall
      float vx=length(V.xy), t=0., u=0.; for(int i=0;i<48;i++){ vec3 q=P+V*t; float in_=L?-debD(q.xy):-1., x=sat((in_+.030)/.088), g=uDeep*x*x*(3.-2.*x)+(D?denH(q.xy):0.)+q.z; if(g<=0.) break; u=t; float fr=(in_-.058)/vx, k=D?1.3:0.; t+=max(.0065+.0005*float(i),(fr>0.?min(g/(-V.z+vx*k),fr+.003):g/(-V.z+vx*(3.7+k)))); }
      float w=t; for(int i=0;i<6;i++){ float c=.5*(u+w); vec3 q=P+V*c; if(-q.z>=(L?debH(q.xy):0.)+(D?denH(q.xy):0.)) w=c; else u=c; } P+=V*w; hF=false; }
    if(!hF){ const float k=.010; vec2 x=vec2(k,0.),y=vec2(0.,k); vec2 gl=vec2(0.),gd=vec2(0.); float dl=0.,dd=0.; if(L){ dl=debH(P.xy); gl=vec2(debH(P.xy+x)-debH(P.xy-x),debH(P.xy+y)-debH(P.xy-y))/(2.*k); } if(D){ const float K=.06; vec2 X=vec2(K,0.),Y=vec2(0.,K); dd=denH(P.xy); gd=vec2(denH(P.xy+X)-denH(P.xy-X),denH(P.xy+Y)-denH(P.xy-Y))/(2.*K); }
      hN=hO=normalize(vec3(gl+gd,1.)); hK=clamp(length(gd)*.30,0.,.2); float in_=-debD(P.xy); float wall=L?uDeep*(1.-.0)/sqrt(uDeep*uDeep+sq(max(in_-.05,0.)*1.15)):0.; hA.x=hA.y=(1.-.35*smoothstep(0.,.22,dd))*(1.-.50*wall*smoothstep(.0,uDeep*.9,dl)*mix(.72,1.,smoothstep(.0,.9,hN.z)));
      float dep=-P.z; if(dep>.002){ vec3 l=uKeyDir; float tt=dep/l.z*1.02; const int S=16; float jt=uJit.z>.5?fract(uJit.y+ign(gl_FragCoord.xy+17.)):.5; vec3 o=P+hN*.004; for(int i=0;i<S;i++){ float t=tt*(float(i)+jt)/float(S)+.004; vec3 q=o+l*t; float c=q.z+(L?debH(q.xy):0.)+(D?denH(q.xy):0.); hS=min(hS,sat(.5+.5*c/(t*.10+.002))); } hS=hS*hS*(3.-2.*hS); } } }
  if(!hF){ vec2 eg=eggs(P,hN); hS*=eg.x; hA.xy*=eg.y; }
  hW=P; hP=P*100.; vec4 c=projectionMatrix*viewMatrix*vec4(P,1.); gl_FragDepth=c.z/c.w*.5+.5; }
#define vP hP
#define vW hW
#define vN hN
#define vON hO
#define vA hA
#define vK hK
#endif
void main(){
#ifdef SLAB
  relief();
#endif
#ifdef CLIP
  if(dot(vec4(vW,1.),uClip)<0.) discard;
#endif
  vec3 V=normalize(cameraPosition-vW), N=normalize(vN);
#ifndef SLAB
  if(!gl_FrontFacing) N=-N;
#endif
#ifdef PV
  mat3 M=vM;
#else
  mat3 M=mat3(modelMatrix);
#endif
  vec3 on=normalize(vON);
  Surf s; s.gn=N; s.n=N; s.ccn=N; s.cc=0.; s.ccr=.1; s.sheen=vec3(0.); s.shr=0.; s.sss=vec3(0.); s.thin=vA.z; s.em=vec3(0.); s.an=0.; s.at=vec3(1.,0.,0.); s.f0=vec3(.04); s.cav=1.; s.rough=.6; s.alb=vec3(.5);
  s.ao=mix(vA.x,vA.y,uApart); s.ao=mix(s.ao,1.,.04); float c=1.;
#if defined(FOAM)
  
#ifdef LETTER
  const float fk=.30, fj=.10;
#else
  const float fk=.66, fj=.22;
#endif
  vec3 q=tri(tFoam,vP,on,26.,fk,c); float c2; vec3 q2=tri(tFoam,vP.yzx*1.0+31.,on,8.5,fj,c2); q=normalize(q+(q2-on)); s.n=normalize(M*q); s.cav=mix(.72,1.,c); s.alb=vec3(.815,.770,.690)*mix(.88,1.02,c); s.rough=mix(.62,.50,c); s.f0=vec3(.042); s.sss=vec3(1.,.86,.72)*.36;
#ifdef LETTER
  s.sss=vec3(1.,.84,.66)*.16;
#ifndef FACE
  // light that goes in through the lit top and comes out just under the edge
  { float dz=max(0.,uLetH-vP.z); float g=exp(-dz/7.)*.62+exp(-dz/22.)*.20; s.em+=s.alb*uKeyCol/PI*max(uKeyDir.z,0.)*g*vec3(1.,.86,.62)*.42*(1.-abs(N.z))*pcss(uSD,uSM,uSP,vec3(vW.x,vW.y+.12,max(vW.z,uLetH*.01+.01)),vec3(0.,0.,1.),2,4); }
#endif
#endif
  if(vK>.003){ float c3; vec3 w=tri(tFoam,vec3(vP.xy*.55,vP.z*1.9)+7.,on,34.,2.6,c3)-on; float kk=smoothstep(.02,.22,vK); s.n=normalize(s.n+M*w*kk*.9); s.cav*=mix(1.,c3*1.05,kk*.8); }
#ifdef DECAL
  // the name printed on both walls: one row of the sheet for each side, never mirrored
  if(abs(on.y)>.35&&on.y*vP.y>0.){ float sd=on.y<0.?1.:-1.; vec2 d=vec2((vP.x-64.)/62.,(vP.z-47.+(vP.x-60.)*.052)/7.75); if(abs(d.x)<.5&&d.y>0.&&d.y<1.){ float hand=determinant(mat3(modelMatrix))<0.?-1.:1.; float k=texture(tDec,vec2(.5+d.x*sd*hand,(d.y+(sd>0.?1.:0.))*.5)).r; s.alb=mix(s.alb,vec3(.40,.050,.012),k*.95); s.rough=mix(s.rough,.42,k); s.sss*=1.-k*.6; } }
#endif
#ifdef SLAB
  if(hF){ // sawn face: open cells, thin walls that let light through
    vec2 fu=vec2(vP.x,vP.z); vec3 t=texture(tCell,fu/46.).xyz, t2=texture(tCell,fu/17.+.3).xyz; vec2 nn=(t.xy*2.-1.)*1.55+(t2.xy*2.-1.)*.45; float wl=smoothstep(.35,1.,t.z); s.n=normalize(N+vec3(nn.x,0.,nn.y)); s.cav=mix(.24,1.,pow(t.z,1.35)*mix(.75,1.,t2.z)); s.alb=mix(vec3(.60,.545,.465),vec3(.850,.810,.735),wl); s.rough=.66; s.sss=vec3(1.,.86,.70)*mix(.10,.34,wl); float ln=abs(vP.z-uFace.x)-uFace.y; float fw=fwidth(vP.z); float b=smoothstep(fw*.5,-fw*.5,ln); s.alb=mix(s.alb,vec3(.006),b); s.sss*=1.-b; s.cav=mix(s.cav,1.,b); s.n=normalize(mix(s.n,N,b)); s.rough=mix(s.rough,.3,b); s.ao*=mix(1.,.62,smoothstep(3.,0.,ln)*(1.-b))*mix(1.,1.18,smoothstep(-3.,0.,vP.z)); }
  else { float ed=smoothstep(.030,.0,vW.y-YE); s.n=normalize(s.n+vec3(0.,-.55,0.)*ed); }
#endif
#elif defined(EGG)
  { vec3 q=tri(tFoam,vP*1.0,on,9.,.10,c); s.n=normalize(M*q); vec3 g=vP; float n1=texture(tFoam,g.xy/61.+g.z/83.).z, n2=texture(tFoam,g.yz/47.+.4+g.x/71.).z; float sp=smoothstep(.62,.80,texture(tCell,g.xz/52.+g.y/90.).x*.5+texture(tCell,g.yx/44.+.2).y*.5+.22*(n1-.6)); vec3 a=mix(vec3(.44,.205,.092),vec3(.56,.305,.155),sat(n1*.7+n2*.5-.2)); s.alb=mix(a,vec3(.20,.070,.028),sp*.55); s.rough=.40+.1*(1.-c); s.f0=vec3(.038); s.sss=vec3(1.,.55,.30)*.45; s.thin=.5; float hgt=vW.z; s.ao*=1.-.42*sat(.5-.5*s.gn.z)*exp(-max(hgt,0.)*3.2); }
#elif defined(CAP)
  { vec2 q=vP.yz; N=normalize(vN); s.gn=s.ccn=N; vec3 t1=texture(tCell,q/21.).xyz, t2=texture(tCell,q/9.+.37).xyz; vec3 X=vec3(0.,1.,0.),Z=vec3(0.,0.,1.); vec2 nn=vec2(0.); s.sss=vec3(0.); s.rough=.62;
#if CAP==0
    nn=(t1.xy*2.-1.)*1.25+(t2.xy*2.-1.)*.45; c=t1.z*mix(.75,1.,t2.z); float wl=smoothstep(.35,1.,t1.z); s.alb=mix(vec3(.62,.565,.485),vec3(.870,.830,.755),wl); s.cav=mix(.26,1.,pow(c,1.2)); s.rough=.62; s.sss=vec3(1.,.80,.62)*mix(.10,.32,wl); s.thin=.8;
#elif CAP==1
    vec3 tt=texture(tFoam,q/7.).xyz; nn=(tt.xy*2.-1.)*.35; s.alb=vec3(.017,.017,.018)*mix(.8,1.2,tt.z); s.rough=.5;
#elif CAP==2
    s.alb=vec3(.012); s.rough=.30; s.f0=vec3(.09); nn=vec2(0.,sin(vP.z*42.)*.25);
#elif CAP==3
    vec3 tt=texture(tCell,q/4.6).xyz; nn=(tt.xy*2.-1.)*.9; s.alb=vec3(.060,.068,.095)*mix(.45,1.2,tt.z); s.cav=mix(.4,1.,tt.z); s.rough=.85;
#elif CAP==4
    vec3 tt=texture(tKnit,q.yx/3.1).xyz; nn=(tt.xy*2.-1.)*.8; float nv_=smoothstep(118.,104.,uCx+q.y*.12); s.alb=mix(vec3(.60,.595,.59),vec3(.035,.041,.060),nv_)*mix(.5,1.1,tt.z); s.cav=mix(.45,1.,tt.z); s.rough=.85;
#elif CAP==5
    vec3 tt=texture(tCell,q/6.).xyz; nn=(tt.xy*2.-1.)*.7; s.alb=vec3(.66,.65,.635)*mix(.6,1.05,tt.z); s.cav=mix(.5,1.,tt.z); s.rough=.75;
#elif CAP==6
    s.alb=vec3(.46,.062,.015); s.rough=.35; s.sss=vec3(1.,.3,.12)*.3; s.thin=.6;
#elif CAP==7
    vec3 tt=texture(tCell,q/2.4).xyz; nn=(tt.xy*2.-1.); s.alb=vec3(.68,.665,.63)*mix(.5,1.05,tt.z); s.cav=mix(.5,1.,tt.z); s.rough=.8;
#endif
    s.n=normalize(N+X*nn.x+Z*nn.y); s.ao=1.; }
#elif defined(BOARD)
  { vec3 q=tri(tFoam,vP,on,17.,.22,c); s.n=normalize(M*q); vec2 pp=abs(on.z)>.5?vP.xy:vec2(vP.x,vP.z*1.0+40.); vec2 uvp=(pp+vec2(200.,70.))/vec2(430.,188.); float g=texture(tPrint,fract(uvp)).r*step(.5,max(abs(on.z),abs(on.y))); s.alb=vec3(.50,.066,.0105)*mix(.9,1.04,c); s.rough=mix(.74,.16,g); s.f0=vec3(.04); s.cc=g*.85; s.ccr=.12; s.ccn=N; s.alb*=mix(1.,.80,g); s.ao*=mix(.30,1.,smoothstep(.0,.42,vW.z)); }
#elif defined(LABEL)
  { vec3 q=tri(tFoam,vP,on,11.,.10,c); s.n=normalize(M*q); s.alb=vec3(.80,.765,.69); s.rough=.55; s.ao*=mix(.55,1.,smoothstep(.0,.42,vW.z)); }
#elif defined(RUBBER)
  vec3 q=tri(tRub,vP,on,9.,.55,c); s.n=normalize(M*q); s.cav=c; float top=smoothstep(.45,.05,vA.w); s.alb=mix(vec3(.017,.0175,.019),vec3(.030,.030,.031),top*.8); s.rough=mix(.60,.50,top); s.f0=vec3(.046);
#elif defined(TRIM)
  { vec2 u=vec2(vP.x+vP.z,vP.x-vP.z)*.7071; vec3 t=texture(tCarb,u/8.).xyz; vec3 X=normalize(M*vec3(1.,0.,0.)-N*dot(M*vec3(1.,0.,0.),N)),Z=cross(N,X); vec2 w=(t.z>.5)?vec2(.7071,-.7071):vec2(.7071,.7071); s.at=normalize(X*w.x+Z*w.y); vec2 nn=(t.xy*2.-1.)*.8; s.n=normalize(N+X*(nn.x+nn.y)*.7071+Z*(nn.x-nn.y)*.7071); s.alb=vec3(.010); s.f0=vec3(.12); s.rough=.38; s.an=.7; s.cc=1.; s.ccr=.07; s.ao=mix(s.ao,1.,.45); }
#elif defined(CARBON)
  // tows of fibre under lacquer: every tow mirrors across itself, so warp and weft never catch the same light
  float ca=.7071; vec2 u=mat2(ca,-ca,ca,ca)*vUV; vec3 t=texture(tCarb,u/8.).xyz; mat3 B=tbn(N,vUV); vec2 w=(t.z>.5)?vec2(1.,0.):vec2(0.,1.); vec2 d=mat2(ca,ca,-ca,ca)*w; s.at=normalize(B[0]*d.x+B[1]*d.y); vec2 nn=mat2(ca,ca,-ca,ca)*((t.xy*2.-1.)*.80); s.n=normalize(B*vec3(nn,sqrt(max(.05,1.-dot(nn,nn))))); s.at=normalize(s.at-s.n*dot(s.at,s.n)); s.alb=vec3(.0065,.0067,.0072); s.f0=vec3(.105,.106,.110); s.rough=.30; s.an=.86; s.cc=1.; s.ccr=.035; s.ccn=N; s.ao=mix(s.ao,1.,.5);
#elif defined(TPU)
  vec3 q=tri(tFoam,vP*1.0+9.,on,7.5,.16,c); s.n=normalize(M*q); s.alb=vec3(.43,.056,.014); s.rough=.43; s.f0=vec3(.045); s.sss=vec3(1.,.28,.12)*.12; s.thin=.7; s.cav=mix(.9,1.,c);
#elif defined(LACE)
  vec3 t=texture(tLace,vec2(vUV.x,vUV.y+2.6)/5.2).xyz; mat3 B=tbn(N,vUV); s.n=normalize(B*nm(t,.95)); c=smoothstep(.0,.75,t.z); s.cav=mix(.35,1.,c); s.alb=vec3(.700,.680,.640)*mix(.75,1.,c); s.rough=.78; s.sheen=vec3(.10); s.shr=.55; s.sss=vec3(1.,.8,.6)*.25; s.thin=.7;
#elif defined(TAB)
  vec3 t=texture(tLace,vec2(vUV.x,vUV.y+2.6)/5.2).xyz; mat3 B=tbn(N,vUV); s.n=normalize(B*nm(t,.9)); c=smoothstep(.0,.75,t.z); s.cav=mix(.4,1.,c); s.alb=vec3(.42,.055,.014)*mix(.7,1.,c); s.rough=.74; s.sheen=vec3(.10,.03,.01); s.shr=.5;
#elif defined(TONGUE)
  mat3 B=tbn(N,vUV); vec3 q=tri(tFoam,vP+3.,on,13.,.62,c); s.n=normalize(M*q); s.alb=vec3(.585,.578,.566)*mix(.88,1.02,c); s.rough=.63; s.cav=mix(.75,1.,c); s.sheen=vec3(.04); s.shr=.6; s.sss=vec3(1.,.85,.7)*.2;
#elif defined(INSOLE)
  vec3 t=texture(tKnit,vP.xy/5.).xyz; mat3 B=tbn(N,vP.xy); float pr=texture(tPrint,vec2((vP.x-20.)/110.,(vP.y+22.)/44.)).r; s.n=normalize(B*nm(t,.7*(1.-pr*.6))); c=t.z; s.cav=mix(.5,1.,c); s.alb=mix(vec3(.020,.023,.033),vec3(.58,.56,.52),pr); s.rough=.86; s.sheen=vec3(.03,.035,.05); s.shr=.5;
#elif defined(SHELL)
  mat3 B=tbn(N,vUV); bool inn=vA.w>.5;
  if(inn){ vec3 t=texture(tKnit,vUV/5.).xyz; s.n=normalize(B*nm(t,.8)); s.cav=mix(.45,1.,t.z); s.alb=vec3(.019,.022,.032); s.rough=.88; s.sheen=vec3(.035,.04,.055); s.shr=.5; }
  else {
    vec4 z=texture(tZone,vUV2); float film=(z.r-.5)*16., navy=(z.g-.5)*16., pad=z.b; float fw=max(fwidth(film),.02), nw=max(fwidth(navy),.02);
    float wn=smoothstep(-nw,nw,navy), wf=smoothstep(-.10-fw*.5,.10+fw*.5,film);
    vec3 a=texture(tMesh,vUV/vec2(4.96,5.04)).xyz, k=texture(tKnit,vUV/5.).xyz;
    float hole=smoothstep(.16,.05,a.z); float yarn=smoothstep(.15,.95,a.z);
    // open mesh
    vec3 nM=B*nm(a,.95*(1.-hole)); vec3 aM=mix(vec3(.520,.518,.522)*mix(.62,1.05,yarn),vec3(.050,.049,.050),hole); float cM=mix(mix(.55,1.,yarn),.55,hole);
    // welded film over the same mesh: the weave still reads through it
    vec3 nF=B*nm(a,.30*(1.-hole)); vec3 aF=vec3(.640,.637,.636)*mix(.90,1.0,yarn)*(1.-.16*hole); 
    vec3 nK=B*nm(k,mix(.95,.62,pad)); vec3 aK=mix(vec3(.0135,.0165,.0265),vec3(.017,.0195,.029),pad)*mix(.6,1.15,k.z);
    s.n=normalize(mix(mix(nM,nF,wf),nK,wn)); s.alb=mix(mix(aM,aF,wf),aK,wn); s.cav=mix(mix(cM,1.,wf),mix(.5,1.,k.z),wn); s.rough=mix(mix(.80,.47,wf),.84,wn);
    float h=(smoothstep(-.42,.30,film)*.0032)*(1.-wn)+smoothstep(-.55,.45,navy)*.0045; s.n=bump(s.n,h); 
    s.f0=vec3(mix(mix(.035*(1.-hole),.045,wf),.035,wn)); s.sheen=mix(vec3(.05),vec3(.035,.042,.06),wn)*(1.-wf*(1.-wn)); s.shr=.5; s.sss=vec3(1.,.86,.72)*mix(.30,.0,wn)*(1.-hole); s.thin=mix(.45,1.,wn);
    s.em+=uLampK*(1.-wn)*mix(mix(vec3(.20,.12,.075),vec3(1.),hole),vec3(.30,.19,.125)*mix(.8,1.2,yarn),wf);
  }
#elif defined(PLAIN)
  s.alb=vec3(.5);
#endif
    { vec3 nx=dFdx(N),ny=dFdy(N); float k=min(.18,.9*(dot(nx,nx)+dot(ny,ny))); s.rough=sqrt(sqrt(sq(sq(s.rough))+k)); s.ccr=sqrt(sqrt(sq(sq(s.ccr))+k)); }
#ifdef EGG
  float sh=1.;
#elif defined(LITE)
  float sh=pcss(uSD,uSM,uSP,vW,s.gn,2,3);
#else
  float sh=pcss(uSD,uSM,uSP,vW,s.gn,5,9);
#endif
#ifdef SLAB
  sh*=hS; vec3 rd=hF?normalize(vec3(-.34,-.60,.72)):uRimDir, rc=hF?vec3(5.6,5.45,5.2):uRimCol;
#else
  vec3 rd=uRimDir, rc=uRimCol;
#endif
  vec3 o=direct(s,V,uKeyDir,uKeyCol,sh,uKeySize)+ambient(s,V)+s.em;
  o+=direct(s,V,rd,rc,sat(s.ao*1.6-.25)*smoothstep(-.1,.4,dot(s.gn,rd)),.18);
#ifdef RUBBER
  float gl=smoothstep(.055,.0,vW.z-uGlassZ); o=mix(o,o*.6+uHot*vec3(1.55,.27,.055)*(.35+.65*c),gl*step(.001,uHot));
#endif
#ifdef SLAB
  o*=mix(.50,1.12,exp(-sq(length((vW.xy-vec2(-2.6,-8.))/vec2(8.5,10.)))));
#endif
  oC=vec4(o,1.);
}`;
export const DEPTHV=/*glsl*/`
${COMMON}
in vec4 aP; uniform mat4 modelMatrix, viewMatrix, projectionMatrix; uniform vec4 uQ; ${DEFORM}
void main(){ vec3 p=deform(aP.xyz*uQ.w+uQ.xyz); gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(p*.01,1.); }`;
export const DEPTHCV=/*glsl*/`
#ifdef CLIPD
#extension GL_ANGLE_clip_cull_distance : require
#endif
${COMMON}
#ifdef CLIPD
out highp float gl_ClipDistance[1];
#endif
in vec4 aP; uniform mat4 modelMatrix, viewMatrix, projectionMatrix; uniform vec4 uQ,uClip; out vec3 vW; ${DEFORM}
void main(){ vec3 p=deform(aP.xyz*uQ.w+uQ.xyz); vec4 w=modelMatrix*vec4(p*.01,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w;
#ifdef CLIPD
  gl_ClipDistance[0]=dot(w,uClip);
#endif
}`;
export const DEPTHCF=`precision highp float; in vec3 vW; uniform vec4 uClip; out vec4 o; void main(){
#ifndef CLIPD
 if(dot(vec4(vW,1.),uClip)<0.) discard;
#endif
 o=vec4(1.); }`;
export const DEPTHL=VERT.slice(0,VERT.indexOf('void main(){'))+`void main(){ vec3 p=aP.xyz*uQ.w+uQ.xyz; float k; vec3 q=press(p,k); q.x+=uLet.x; vP=vON=vN=vW=vec3(0.); vA=aA; vUV=vUV2=aN; vK=0.; gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(q*.01,1.); }`;
export const DEPTHF=/*glsl*/`precision highp float; out vec4 o; void main(){o=vec4(1.);}`;
