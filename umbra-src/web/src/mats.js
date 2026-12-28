import {COMMON,DEFORM,SHADOW,LIGHT} from './glsl.js';
export const VERT=/*glsl*/`
${COMMON}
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
  float X=p.x+uLet.x, f=sat(p.z/uLet.z); vec4 d=texture(uDent,vec2((X-uDR.x)*uDR.y,.5));
  float h=d.x; k=h/uLet.z; float g=mix(f,f*f*(3.-2.*f),.35)*mix(.72,1.,f);
  p.z-=h*g; float b=sin(PI*pow(f,1.25))*k*.46; p.x+=(p.x-uLet.y*.5)*b*.55+d.y*g*.0; p.y+=p.y*b; k=k*pow(f,1.6);
  return p;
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
  if(uStep.x+abs(uStep.w)>.001){ vec3 t=normalize(cross(n,abs(n.z)<.9?vec3(0.,0.,1.):vec3(1.,0.,0.))),b=cross(n,t); vec3 a=deform(p+t*.7)-q,c=deform(p+b*.7)-q; n=normalize(cross(a,c)); }
#endif
  vec4 w=modelMatrix*vec4(q*.01,1.); vW=w.xyz; vN=mat3(modelMatrix)*n; gl_Position=projectionMatrix*viewMatrix*w;
}`;
export const FRAG=/*glsl*/`
${COMMON}
uniform vec3 cameraPosition; 
in vec3 vP,vON,vN,vW; in vec4 vA; in vec2 vUV,vUV2; in float vK; layout(location=0) out vec4 oC;
uniform sampler2D tFoam,tCell,tRub,tCarb,tMesh,tKnit,tLace,tZone,tPrint;
uniform mat4 modelMatrix; uniform float uApart, uHot, uGlassZ; uniform vec4 uClip; uniform vec3 uLampK; uniform float uSheet;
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
void main(){
#ifdef CLIP
  if(dot(vec4(vW,1.),uClip)<0.) discard;
#endif
  vec3 V=normalize(cameraPosition-vW), N=normalize(vN); if(!gl_FrontFacing) N=-N; mat3 M=mat3(modelMatrix); vec3 on=normalize(vON);
  Surf s; s.gn=N; s.n=N; s.ccn=N; s.cc=0.; s.ccr=.1; s.sheen=vec3(0.); s.shr=0.; s.sss=vec3(0.); s.thin=vA.z; s.em=vec3(0.); s.an=0.; s.at=vec3(1.,0.,0.); s.f0=vec3(.04); s.cav=1.; s.rough=.6; s.alb=vec3(.5);
  s.ao=mix(vA.x,vA.y,uApart); s.ao=mix(s.ao,1.,.04); float c=1.;
#if defined(FOAM)
  
#ifdef LETTER
  const float fk=.42;
#else
  const float fk=.95;
#endif
  vec3 q=tri(tFoam,vP,on,26.,fk,c); float c2; vec3 q2=tri(tFoam,vP.yzx*1.0+31.,on,8.5,.42,c2); q=normalize(q+(q2-on)*.8); s.n=normalize(M*q); s.cav=mix(.72,1.,c); s.alb=vec3(.835,.782,.690)*mix(.90,1.02,c); s.rough=mix(.62,.50,c); s.f0=vec3(.042); s.sss=vec3(1.,.70,.46)*.62;
  if(vK>.003){ float c3; vec3 w=tri(tFoam,vec3(vP.xy*.55,vP.z*1.9)+7.,on,34.,2.6,c3)-on; float kk=smoothstep(.02,.22,vK); s.n=normalize(s.n+M*w*kk*.9); s.cav*=mix(1.,c3*1.05,kk*.8); }
#elif defined(RUBBER)
  vec3 q=tri(tRub,vP,on,9.,.55,c); s.n=normalize(M*q); s.cav=c; float top=smoothstep(.45,.05,vA.w); s.alb=mix(vec3(.017,.0175,.019),vec3(.030,.030,.031),top*.8); s.rough=mix(.60,.50,top); s.f0=vec3(.046);
#elif defined(TRIM)
  { vec2 u=vec2(vP.x+vP.z,vP.x-vP.z)*.7071; vec3 t=texture(tCarb,u/8.).xyz; vec3 X=normalize(M*vec3(1.,0.,0.)-N*dot(M*vec3(1.,0.,0.),N)),Z=cross(N,X); vec2 w=(t.z>.5)?vec2(.7071,-.7071):vec2(.7071,.7071); s.at=normalize(X*w.x+Z*w.y); vec2 nn=(t.xy*2.-1.)*.8; s.n=normalize(N+X*(nn.x+nn.y)*.7071+Z*(nn.x-nn.y)*.7071); s.alb=vec3(.010); s.f0=vec3(.12); s.rough=.38; s.an=.7; s.cc=1.; s.ccr=.07; s.ao=mix(s.ao,1.,.45); }
#elif defined(CARBON)
  float ca=.7071; vec2 u=mat2(ca,-ca,ca,ca)*vUV; vec3 t=texture(tCarb,u/8.).xyz; mat3 B=tbn(N,vUV); vec2 w=(t.z>.5)?vec2(0.,1.):vec2(1.,0.); vec2 d=mat2(ca,ca,-ca,ca)*w; s.at=normalize(B[0]*d.x+B[1]*d.y); vec2 nn=mat2(ca,ca,-ca,ca)*((t.xy*2.-1.)*1.05); s.n=normalize(B*vec3(nn,sqrt(max(.05,1.-dot(nn,nn))))); s.at=normalize(s.at-s.n*dot(s.at,s.n)); s.alb=vec3(.010,.0102,.011); s.f0=vec3(.135,.137,.142); s.rough=.36; s.an=.78; s.cc=1.; s.ccr=.045; s.ccn=N;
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
  #ifdef LITE
  float sh=pcss(uSD,uSM,uSP,vW,s.gn,2,3);
#else
  float sh=pcss(uSD,uSM,uSP,vW,s.gn,5,9);
#endif
  vec3 o=direct(s,V,uKeyDir,uKeyCol,sh,uKeySize)+ambient(s,V)+s.em;
  o+=direct(s,V,uRimDir,uRimCol,sat(s.ao*1.6-.25)*smoothstep(-.1,.4,dot(s.gn,uRimDir)),.18);
#ifdef RUBBER
  float gl=smoothstep(.055,.0,vW.z-uGlassZ); o=mix(o,o*.6+uHot*vec3(1.55,.27,.055)*(.35+.65*c),gl*step(.001,uHot));
#endif
  oC=vec4(o,1.);
}`;
export const DEPTHV=/*glsl*/`
${COMMON}
in vec4 aP; uniform mat4 modelMatrix, viewMatrix, projectionMatrix; uniform vec4 uQ; ${DEFORM}
void main(){ vec3 p=deform(aP.xyz*uQ.w+uQ.xyz); gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(p*.01,1.); }`;
export const DEPTHL=VERT.slice(0,VERT.indexOf('void main(){'))+`void main(){ vec3 p=aP.xyz*uQ.w+uQ.xyz; float k; vec3 q=press(p,k); q.x+=uLet.x; vP=vON=vN=vW=vec3(0.); vA=aA; vUV=vUV2=aN; vK=0.; gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(q*.01,1.); }`;
export const DEPTHF=/*glsl*/`precision highp float; out vec4 o; void main(){o=vec4(1.);}`;
