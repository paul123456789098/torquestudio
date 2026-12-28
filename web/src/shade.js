// one shading core for everything on the table: analytic softboxes, studio panorama, and a small ray tracer for the wheel reflecting itself
import { ShaderMaterial, GLSL3, Vector3, Vector2, Vector4, FrontSide } from 'three';
export const CORE = /* glsl */`
precision highp float; precision highp sampler2D;
#define PI 3.14159265359
#define TAU 6.28318530718
uniform vec3 uCam; uniform float uExp; uniform float uPow;
uniform vec3 uLP[3],uLU[3],uLV[3],uLN[3],uLC[3]; uniform float uLR[3],uLS[3];
uniform vec3 uSP[2],uSU[2],uSV[2],uSN[2],uSC[2]; uniform vec2 uSH[2];
uniform sampler2D tEnv,tEnvB; uniform float uEnvK;
uniform vec3 uW; uniform float uRot; uniform vec4 uBall;            // wheel centre, rotor angle, ball (xyz metres, w radius)
uniform sampler2D tTop,tStat,tTR,tGround; uniform vec4 uGround;     // rotor from above, light from above, turret radius, lit cloth from above
uniform float uGl,uGs; uniform vec3 uFloor; uniform float uFl;
float sat(float x){return clamp(x,0.,1.);} vec3 sat3(vec3 x){return clamp(x,0.,1.);}
float hash12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float bell(float x){return exp(-x*x);}
float hash11(float p){p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);}
uniform sampler2D tN;
float vnoise(vec2 x){return texture(tN,x*.03125).r;}
vec2 vnoise2(vec2 x){return texture(tN,x*.03125).rg;}
float fbm(vec2 p){return texture(tN,p*.125).b;}
// skins: slope in x and y, height, openness. Wear: slope of the scratches, grease, dust
uniform sampler2D tCl,tHide,tVen,tWarp,tFoil,tPow,tSue,tWear;
vec2 sl(vec4 t){return t.rg*2.-1.;}
// the photograph of the veneer: light in one picture, colour at half size in the other
uniform sampler2D tWood,tWoC; vec3 veneer(vec2 m){float y=texture(tWood,m).r;vec2 c=texture(tWoC,m).rg-128./255.;return pow(sat3(vec3(y+1.402*c.y,y-.344136*c.x-.714136*c.y,y+1.772*c.x)),vec3(2.2));}
// a row of waxed thread: s along the seam, y across it. coverage, slope along, slope across, light and dark of the plies
vec4 thread(float s,float y,float pitch,float len,float w){ float u=(fract(s/pitch)-.5)*pitch; vec2 q=vec2(sign(u)*max(abs(u)-len*.5+w,0.),y+u*.10)/w; float d=length(q),aa=fwidth(y)/w+.02; float ply=sin((u*.9+y*1.25)*TAU/(w*1.5)),k=smoothstep(1.9,.8,aa*3.); return vec4(smoothstep(1.+aa,1.-aa,d),q*.95+vec2(ply*.30,ply*.36)*k,(.72+.28*sqrt(max(0.,1.-min(1.,d*d))))*(1.-.20*k*(.5-.5*ply))); }
vec3 decEnv(vec3 c){return pow(c,vec3(2.6))*uEnvK;}
vec2 eqUV(vec3 d){return vec2(atan(d.x,d.y)/TAU+.5,asin(clamp(d.z,-1.,1.))/PI+.5);}
// studio seen in direction d from P; the panorama was shot at (0,0,.17)
vec3 studio(vec3 P,vec3 d,float rough){
  vec3 q=P-vec3(0.,0.,.17); float R=5.2; float b=dot(q,d),c=dot(q,q)-R*R; float t=-b+sqrt(max(b*b-c,0.)); vec3 e=normalize(q+d*t);
  vec2 uv=eqUV(e); float l=clamp(rough*9.,0.,5.);
  vec3 s=decEnv(textureLod(tEnv,uv,l).rgb); if(rough>.18){s=mix(s,decEnv(textureLod(tEnvB,uv,clamp((rough-.3)*6.,0.,4.)).rgb),smoothstep(.18,.34,rough));} float k=.02+rough*.8; return mix(s,uFloor,uFl*smoothstep(k*.6,-k-.04,d.z));
}
float sdOct(vec2 p,float r){const vec3 k=vec3(-.9238795325,.3826834323,.4142135623);p=abs(p);p-=2.*min(dot(vec2(k.x,k.y),p),0.)*vec2(k.x,k.y);p-=2.*min(dot(vec2(-k.x,k.y),p),0.)*vec2(-k.x,k.y);p-=vec2(clamp(p.x,-k.z*r,k.z*r),r);return length(p)*sign(p.y);}
vec3 lamps(vec3 P,vec3 d,float w){
  vec3 s=vec3(0.);
  for(int i=0;i<3;i++){float dn=dot(d,uLN[i]);if(dn<-.02){float t=dot(uLP[i]-P,uLN[i])/dn;if(t>0.){vec3 q=P+d*t-uLP[i];vec2 h=vec2(dot(q,uLU[i]),dot(q,uLV[i]));float R=uLR[i],e=(w*t)/max(-dn,.25)+.0008;float m=smoothstep(e,-e,sdOct(h,R));m*=min(1.,R*R/(e*e*.6+1e-6)+.0);float rr=min(length(h)/(R*1.0824),1.);rr=rr*rr*(3.-2.*rr);s+=uLC[i]*(uLS[i]*mix(1.55,.16,rr)*m);}}}
  for(int i=0;i<2;i++){float dn=dot(d,uSN[i]);if(dn<-.02){float t=dot(uSP[i]-P,uSN[i])/dn;if(t>0.){vec3 q=P+d*t-uSP[i];vec2 h=abs(vec2(dot(q,uSU[i]),dot(q,uSV[i])))-uSH[i];float e=(w*t)/max(-dn,.25)+.0008;float m=smoothstep(e,-e,h.x)*smoothstep(e,-e,h.y);m*=min(1.,uSH[i].x/(e*.75));s+=uSC[i]*(m*uGs);}}}
  return s*uPow;
}
// the long tail of a rough highlight: what makes metal glow next to a lamp and not only where it mirrors it
vec3 soft(vec3 P,vec3 N,vec3 V,float rough){ vec3 s=vec3(0.); float a=rough*rough,a2=a*a,nv=max(dot(N,V),.05); for(int i=0;i<3;i++){vec3 u=uLP[i]-P;float d2=dot(u,u);vec3 l=u*inversesqrt(d2);float nl=dot(N,l),cl=-dot(l,uLN[i]);if(nl<=0.||cl<=0.)continue;vec3 H=normalize(V+l);float nh=sat(dot(N,H)),D=a2/(PI*pow(nh*nh*(a2-1.)+1.,2.)),vis=.5/(nl*(nv*(1.-a)+a)+nv*(nl*(1.-a)+a)),A=3.3137*uLR[i]*uLR[i];s+=uLC[i]*(uLS[i]*.86*min(1.,A*cl/d2*D*vis*nl));} return s*uPow; }
vec3 ggx(vec3 P,vec3 N,vec3 V,float rough){
  vec3 R=reflect(-V,N),s=vec3(0.); float a=max(rough*rough,.002),a2=a*a,nv=max(dot(N,V),.05);
  for(int i=0;i<5;i++){ vec3 lp,ln,L; float A; vec3 q;
    if(i<3){lp=uLP[i];ln=uLN[i];float r=uLR[i];A=3.3137*r*r;L=uLC[i]*uLS[i]*.86;vec3 d=lp-P;vec3 c=dot(d,R)*R-d;q=d+c*min(1.,r/max(length(c),1e-4));}
    else{int k=i-3;lp=uSP[k];ln=uSN[k];A=4.*uSH[k].x*uSH[k].y;L=uSC[k];vec3 d=lp-P;float dn=dot(R,ln);float t=dn<-.02?dot(d,ln)/dn:length(d);vec3 h=R*max(t,0.)-d;q=d+uSU[k]*clamp(dot(h,uSU[k]),-uSH[k].x,uSH[k].x)+uSV[k]*clamp(dot(h,uSV[k]),-uSH[k].y,uSH[k].y);}
    // two looks at the lamp: its nearest edge and its middle
    vec3 m=lp-P; for(int j=0;j<2;j++){ vec3 u=j==0?q:m; float d2=dot(u,u);vec3 l=u*inversesqrt(d2);float nl=dot(N,l),cl=-dot(l,ln);if(nl<=0.||cl<=0.)continue;
    vec3 H=normalize(V+l);float nh=sat(dot(N,H)),D=a2/(PI*pow(nh*nh*(a2-1.)+1.,2.)),vis=.5/(nl*(nv*(1.-a)+a)+nv*(nl*(1.-a)+a));s+=L*min(1.,A*cl/d2*D*vis*nl)*(j==0?.22:.78);} }
  return s*uPow;
}
// diffuse light of the softboxes for things that move (value is radiance of a white surface)
vec3 lampDiffuse(vec3 P,vec3 N,float wrap){
  vec3 s=vec3(0.);
  for(int i=0;i<3;i++){vec3 q=uLP[i]-P;float d2=dot(q,q);q*=inversesqrt(d2);float A=3.3137*uLR[i]*uLR[i];float c=sat((dot(N,q)+wrap)/(1.+wrap));s+=uLC[i]*(uLS[i]*.86*A*c*sat(-dot(q,uLN[i]))/(PI*d2+A));}
  for(int i=0;i<2;i++){vec3 q=uSP[i]-P;float d2=dot(q,q);q*=inversesqrt(d2);float A=4.*uSH[i].x*uSH[i].y;float c=sat((dot(N,q)+wrap)/(1.+wrap));s+=uSC[i]*(A*c*sat(-dot(q,uSN[i]))/(PI*d2+A));}
  return s*uPow;
}
vec3 ambient(vec3 N){return mix(vec3(.055,.030,.030),vec3(.085,.075,.085),N.z*.5+.5)*uPow;}
// light and colour of the wheel seen from straight above, millimetres round the axis
vec3 topLight(vec2 p){return pow(textureLod(tStat,p/808.+.5,0.).rgb,vec3(2.2))*4.;}
vec3 rotorAlb(vec2 p,float lod){float c=cos(uRot),s=sin(uRot);vec2 q=vec2(c*p.x+s*p.y,-s*p.x+c*p.y);return pow(textureLod(tTop,q/550.+.5,lod).rgb,vec3(2.2));}
#ifdef TRACE
const vec3 GOLD=vec3(.905,.640,.285);
// surfaces of revolution z=m*r+c, r0<r<r1, millimetres round the wheel axis
float hitCone(vec3 o,vec3 d,float m,float c,float r0,float r1,float tb){
  float oz=o.z-c,m2=m*m,A=m2*dot(d.xy,d.xy)-d.z*d.z,B=m2*dot(o.xy,d.xy)-oz*d.z,C=m2*dot(o.xy,o.xy)-oz*oz,D=B*B-A*C; if(D<0.)return tb; D=sqrt(D);
  float t1=(-B-D)/A,t2=(-B+D)/A,a=min(t1,t2),b=max(t1,t2);
  for(int i=0;i<2;i++){float t=i==0?a:b;if(t>.35&&t<tb){vec3 p=o+d*t;float r=length(p.xy);if(r>r0&&r<r1&&(p.z-c)*m>0.)return t;}}
  return tb;
}
// what a reflected ray meets inside the wheel. returns alpha 1 when it hit
vec4 traceWheel(vec3 Pw,vec3 d,float rough,float foot){
  vec3 o=(Pw-uW)*1000.; float tb=1e9; int id=0; float t;
  if(o.z<175.||d.z<0.){
    t=hitCone(o,d,-.335,120.6,104.,174.,tb);if(t<tb){tb=t;id=1;}
    t=hitCone(o,d,-.137,99.98,47.,104.,tb);if(t<tb){tb=t;id=1;}
    if(d.z<0.){t=(58.-o.z)/d.z;if(t>.35&&t<tb){float r=length(o.xy+d.xy*t);if(r>174.&&r<221.){tb=t;id=1;}}}
    t=hitCone(o,d,.3648,-13.17,221.,272.4,tb);if(t<tb){tb=t;id=1;}
    t=hitCone(o,d,.4808,-43.7,272.4,328.,tb);if(t<tb){tb=t;id=2;}
    {float A=dot(d.xy,d.xy),B=dot(o.xy,d.xy),C=dot(o.xy,o.xy)-353.*353.,D=B*B-A*C;if(D>0.&&C<0.){t=(-B+sqrt(D))/A;float z=o.z+d.z*t;if(t>.35&&t<tb&&z>112.&&z<150.5){tb=t;id=3;}}}
    // turret: how close does the ray pass to the axis
    {float A=dot(d.xy,d.xy);if(A>1e-5){float ts=-dot(o.xy,d.xy)/A;vec3 p=o+d*ts;float ro=length(p.xy);if(ts>2.&&p.z>91.&&p.z<261.&&ro<53.){float R=texture(tTR,vec2((p.z-91.)/170.,.5)).r*60.;float e=max(foot*ts,.15);float a=smoothstep(R+e,R-e,ro);float tt=ts-sqrt(max(R*R-ro*ro,0.)/A);if(a>.02&&tt<tb&&tt>.5){vec3 h=o+d*tt;vec3 n=normalize(vec3(h.xy/max(R,1.),.12));vec3 r2=reflect(d,n);vec3 w=Pw+d*tt*.001;vec3 c=GOLD*(studio(w,r2,.22)+lamps(w,r2,.03)+(r2.z<0.?topLight(h.xy*3.)*.25:vec3(0.)));if(a>.98)return vec4(c,1.);
      if(id>0){vec3 q=o+d*tb;vec3 k=id==1?rotorAlb(q.xy,2.)*topLight(q.xy):topLight(q.xy);return vec4(mix(k,c,a),1.);} return vec4(c,a);}}}}
  }
  // the ball
  if(uBall.w>0.){vec3 oc=Pw-uBall.xyz;float b=dot(oc,d),c=dot(oc,oc)-uBall.w*uBall.w,D=b*b-c;if(D>0.){t=(-b-sqrt(D));if(t>0.0004&&t*1000.<tb){vec3 h=Pw+d*t,n=normalize(h-uBall.xyz);vec3 c0=vec3(.80,.755,.655)*(topLight((uBall.xy-uW.xy)*1000.)*(.45+.55*n.z)+ambient(n));return vec4(c0,1.);}}}
  if(id==0)return vec4(0.);
  vec3 q=o+d*tb; float lod=clamp(log2(max((foot+rough*rough*1.2)*tb*3.7,1.)),0.,6.);
  if(id==1)return vec4(rotorAlb(q.xy,lod)*topLight(q.xy),1.);
  if(id==2)return vec4(topLight(q.xy),1.);
  // black lacquer wall: mostly what it mirrors
  vec3 n=normalize(vec3(-q.xy,60.)); vec3 r2=reflect(d,n); float f=.04+.96*pow(1.-sat(-dot(d,n)),5.); vec3 w=Pw+d*tb*.001; return vec4(vec3(.004)+f*(studio(w,r2,.1)+lamps(w,r2,.02)),1.);
}
#endif
// everything a mirror-like surface sees
vec3 world(vec3 P,vec3 d,float rough){
#if defined(MODE) && MODE>0
  return vec3(0.);
#endif
  float foot=.0012; float w=1.35*rough*rough+foot;
#ifdef TRACE
  vec4 h=traceWheel(P,d,rough,foot); if(h.a>.985)return h.rgb;
#else
  vec4 h=vec4(0.);
#endif
  vec3 c;
  if(d.z<-.002&&P.z>-.01){float t=-P.z/d.z;vec2 g=P.xy+d.xy*t;vec2 uv=(g-uGround.xy)*uGround.zw;
    if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.){vec4 k=textureLod(tGround,uv,clamp(log2(max(w*t*1400.,1.)),0.,6.));c=pow(k.rgb,vec3(2.2))*4.;if(k.a<.99)c=mix(studio(P,d,rough),c,k.a);}else c=studio(P,d,rough);
  }else c=studio(P,d,rough)+lamps(P,d,w)*uGl;
  return mix(c,h.rgb,h.a);
}
float fresnel(float f0,float c){float k=1.-sat(c);float k2=k*k;return f0+(1.-f0)*k2*k2*k;}
vec3 AgX(vec3 c){
  const mat3 IN=mat3(vec3(.856627153315983,.137318972929847,.11189821299995),vec3(.0951212405381588,.761241990602591,.0767994186031903),vec3(.0482516061458583,.101439036467562,.811302368396859));
  const mat3 OUT=mat3(vec3(1.1271005818144368,-.1413297634984383,-.14132976349843826),vec3(-.11060664309660323,1.157823702216272,-.11060664309660294),vec3(-.016493938717834573,-.016493938717834257,1.2519364065950405));
  const mat3 S2R=mat3(vec3(.6274,.0691,.0164),vec3(.3293,.9195,.0880),vec3(.0433,.0113,.8956)); const mat3 R2S=mat3(vec3(1.6605,-.1246,-.0182),vec3(-.5876,1.1329,-.1006),vec3(-.0728,-.0083,1.1187));
  c=S2R*(c*uExp); c=IN*c; c=max(c,1e-10); c=clamp((log2(c)+12.47393)/(4.026069+12.47393),0.,1.);
  vec3 x2=c*c,x4=x2*x2; c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232;
  c=OUT*c; c=pow(max(vec3(0.),c),vec3(2.2)); c=R2S*c; return clamp(c,0.,1.);
}
// a little more bite than the plain curve: whites come up, shadows settle
vec3 grade(vec3 s){vec3 x=s/.90;vec3 y=mix(x,.86+.14*tanh((x-.86)/.14),step(.86,x));return pow(y,vec3(1.16));}
vec3 toS(vec3 c){return mix(c*12.92,1.055*pow(max(c,1e-6),vec3(1./2.4))-.055,step(.0031308,c));}
#ifndef MODE
#define MODE 0
#endif
#if MODE==0
#define OUTPUT(c,a,e) fragColor=vec4(grade(toS(AgX(c)))+(hash12(gl_FragCoord.xy)-.5)/255.,1.)
#elif MODE==1
#define OUTPUT(c,a,e) fragColor=vec4(pow(sat3(a),vec3(1./2.2)),1.)
#elif MODE==2
#define OUTPUT(c,a,e) fragColor=vec4(pow(sat3((e)/4.),vec3(1./2.2)),1.)
#else
#define OUTPUT(c,a,e) fragColor=vec4(pow(sat3((a)*(e)/4.),vec3(1./2.2)),1.)
#endif
`;
export const VERT = /* glsl */`
in float aS; 
#ifdef HAS_U
in float aU; out float vU;
#endif
#ifdef HAS_T
in vec2 aT; out vec3 vT;
#endif
out vec3 vP,vN,vL; out float vS;
void main(){ vL=position; vS=aS;
#ifdef HAS_U
vU=aU;
#endif
#ifdef HAS_T
vT=vec3(aT,0.);
#endif
vec4 w=modelMatrix*vec4(position,1.); vP=w.xyz; vN=mat3(modelMatrix)*normal; gl_Position=projectionMatrix*viewMatrix*w; }
`;
const HEAD = /* glsl */`
// solid things are drawn first: what lies flat behind them is not worked out at all
#ifdef COVER
uniform sampler2D tCov; uniform vec3 uCov;
#define COVERED if(uCov.z>0.){vec2 e=uCov.xy*.5,c=gl_FragCoord.xy*uCov.xy;if(min(min(textureLod(tCov,c+e,0.).a,textureLod(tCov,c-e,0.).a),min(textureLod(tCov,c+vec2(e.x,-e.y),0.).a,textureLod(tCov,c+vec2(-e.x,e.y),0.).a))>.9985)discard;}
#else
#define COVERED
#endif
in vec3 vP,vN,vL; in float vS; out vec4 fragColor;
uniform sampler2D tAux,tE; 
float ln(float d,float w){float a=fwidth(d);return clamp((w*.5-abs(d))/max(a,1e-5)+.5,0.,1.);}
vec3 bakedE(float s){float a=atan(vP.y-uW.y,vP.x-uW.x)/TAU;a=a<0.?a+1.:a;vec3 c=textureLod(tE,vec2(a,s),0.).rgb;return c*c*5.;}
// the ball takes light away around itself
float ballShade(vec3 P,vec3 N){ if(uBall.w<=0.)return 1.; vec3 q=uBall.xyz-P;float d=length(q);if(d>.16)return 1.;vec3 b=q/d;float ang=asin(min(uBall.w/d,.999));float s=0.;
  for(int i=0;i<2;i++){vec3 l=uLP[i]-P;float ld=length(l);l/=ld;float a=uLR[i]/ld;float c=acos(clamp(dot(l,b),-1.,1.));float v=smoothstep(abs(ang-a)*.9,ang+a,c);v=mix(1.-min(1.,ang*ang/(a*a)),1.,v);s+=v*(i==0?.40:.36);}
  float ao=1.-sat(dot(N,b)*.8+.2)*min(1.,uBall.w*uBall.w/(d*d))*.95; return s+.24*ao; }
`;
const METAL = /* glsl */`
vec3 metal(vec3 P,vec3 N,vec3 V,float rg,float open){ vec3 R=reflect(-V,N); float foot=.0012; vec4 h=vec4(0.);
#ifdef TRACE
  h=traceWheel(P,R,rg,foot);
#endif
  vec3 c; if(h.a>.985)c=h.rgb; else { if(R.z<-.002&&P.z>-.01){float t=-P.z/R.z;vec2 g=P.xy+R.xy*t;vec2 uv=(g-uGround.xy)*uGround.zw;if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.)c=pow(textureLod(tGround,uv,clamp(log2(max((1.35*rg*rg+foot)*t*1400.,1.)),0.,6.)).rgb,vec3(2.2))*4.;else c=studio(P,R,rg);}else c=studio(P,R,rg); c=mix(c,h.rgb,h.a);}
  vec3 m=rg<.2?lamps(P,R,1.35*rg*rg+foot)*(1.-h.a):vec3(0.); return c+max(m,ggx(P,N,V,rg)*open); }
`;
// ---------------------------------------------------------------- parts of the wheel
const WOOD = METAL + /* glsl */`
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); float NV=dot(N,V); vec2 p=vL.xy*1000.; float r=length(p),z=vL.z*1000.; float th=atan(p.y,p.x);
#if PART==0            // cone: grain runs to the centre, book-matched
  float q=(th+TAU/16.)/(TAU/8.),k=floor(q),a=(q-k-.5)*TAU/8.; k=mod(k,8.); float sg=mod(k,2.)<.5?1.:-1.,pr=floor(k*.5); vec2 m=vec2(r*cos(a)+40.+pr*83.,sg*r*sin(a)+60.+pr*71.); float bl=ln(r*sin(abs(a)-TAU/16.),1.9),br=0.; float ga=th-a+uRot;
#define PART_G vec3(cos(ga),sin(ga),0.)
#define WEAR_UV vL.xy*5.
#elif PART==1          // slope
  float q=th/(TAU/8.),k=floor(q),a=(q-k-.5)*TAU/8.; k=mod(k,8.); float sg=mod(k,2.)<.5?1.:-1.,pr=floor(k*.5); vec2 m=vec2(sg*r*sin(a)+150.+pr*67.,r*cos(a)-250.+pr*78.); float bl=ln(r*sin(abs(a)-TAU/16.),1.9),br=0.; float ga=th-a;
#define PART_G vec3(-sin(ga),cos(ga),0.)
#define WEAR_UV vL.xy*5.+.37
#else                  // rim, with two brass lines let into it
  float q=(th+TAU/16.)/(TAU/8.),k=floor(q),a=(q-k-.5)*TAU/8.; k=mod(k,8.); float sg=mod(k,2.)<.5?1.:-1.,pr=floor(k*.5); vec2 m=vec2(sg*a*380.+160.+pr*91.,vS*90.883+20.+pr*83.); float top=step(145.,z); float br=max(ln(r-391.,1.1),ln(r-366.,1.1))*top; float bl=ln(r*sin(abs(a)-TAU/16.),1.4)*(1.-br);
#define PART_G vec3(-sin(th),cos(th),0.)
#define WEAR_UV vec2(th*13./TAU,vS*.4545+.11)
#endif
  vec2 mm=m; m/=320.; vec3 alb=veneer(m);
  // the veneer up close: fibres and open vessels that follow the wandering grain
  vec4 ve=texture(tVen,vec2(mm.x,mm.y+texture(tWarp,m).r)/64.); alb*=.34+1.36*ve.b*ve.b+.30*ve.b; alb*=mix(.30,1.,ve.a);
  alb=mix(alb,vec3(.0042,.0036,.0040),bl);
  vec3 E=bakedE(vS)*ballShade(vP,N)*uPow; vec3 T=normalize(vec3(-vP.y+uW.y,vP.x-uW.x,0.)),B=cross(N,T);
  // figure: the fibres lean in and out of the sheet, so the light travels across the wood when it turns
  float lean=texture(tAux,m).r-.5; vec3 gw=PART_G; gw=normalize(gw-N*dot(gw,N)); float sheen=0.; for(int i=0;i<3;i++){ vec3 l=normalize(uLP[i]-vP),H=normalize(l+V); float h=dot(H,gw)-lean*.62; sheen+=uLS[i]*exp(-h*h*26.)*sat(dot(N,l)); }
  alb*=1.+lean*.40*dot(normalize(V.xy+1e-4),normalize(vec2(vP.xy-uW.xy))); vec3 c=alb*E*(.70+.0155*sheen*(.55+.9*ve.b)*(1.-bl));
  // lacquer over it: never quite flat, the vessels show through as shallow dents, hairlines and fingers show next to a lamp
  vec4 we=texture(tWear,WEAR_UV); vec2 o12=vnoise2(vP.xy*46.+vP.z*31.)-.5; vec2 ws=sl(we); vec3 Nc=normalize(N+(T*o12.x+B*o12.y)*.0075+(T*ws.x+B*ws.y)*.0020+B*(1.-ve.a)*.009*(1.-bl));
  vec3 R=reflect(-V,Nc); float F=fresnel(.0426,dot(Nc,V)); vec3 L=world(vP+N*.0002,R,.018);
  if(br>0.){vec3 g=vec3(.87,.60,.25);float hl=vnoise(vec2(r*22.,th*32./TAU*4.))-.5;c=mix(c,g*(metal(vP+N*.0002,normalize(N+B*hl*.06),V,.17+.10*we.b,1.)+E*.06)*(.90+.25*hl),br);alb=mix(alb,g*.45,br);}
  float grease=smoothstep(.02,.45,we.b)+.35*smoothstep(.45,.75,fbm(vP.xy*23.+3.1)); L*=1.-.26*min(1.,grease); vec3 Nh=normalize(N+(T*ws.x+B*ws.y)*.13); float hair=sat(length(ws)*2.6-.2);
  c+=(.014+.045*min(1.4,grease)+.0095*hair)*(studio(vP,R,.42)*.6+soft(vP,Nh,V,.31))*(1.-br);
  c=c*(1.-F)+L*F; c=mix(c,vec3(.30,.27,.25)*E,we.a*.42); OUTPUT(c,alb,E);
}`;
const LACQ = /* glsl */`
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); vec3 T=normalize(vec3(-vP.y+uW.y,vP.x-uW.x,0.)),B=cross(N,T); float th=atan(vL.y,vL.x);
  // wiped and polished round and round: hairlines run with the circle, dust and fingers lie across them
  vec4 we=texture(tWear,vec2(th*12./TAU,vS*.40+.2)); vec2 ws=sl(we),o12=vnoise2(vP.xy*40.+vP.z*31.)-.5; float a1=th*32./TAU; float h1=vnoise(vec2(a1*3.,vS*620.))-.5,h2=vnoise(vec2(a1*9.+5.,vS*260.+9.))-.5;
  vec3 Nc=normalize(N+(T*o12.x+B*o12.y)*.0055+B*(h1*.0020+h2*.0014)+(T*ws.x+B*ws.y)*.0020);
  vec3 R=reflect(-V,Nc); float F=fresnel(.043,dot(Nc,V)); vec3 L=world(vP+N*.0002,R,.020); float sh=ballShade(vP,N); float grease=smoothstep(.02,.45,we.b); L*=1.-.22*grease;
  float tr=0.;
#if PART==3   // the ball polishes a dull band into the track
  tr=smoothstep(.30,.36,vS)*smoothstep(.56,.48,vS)*(.75+.5*(h2+.5)); if(tr>.01)L=mix(L,world(vP+N*.0002,R,.19)*(.88+.24*(h1+.5)),min(1.,tr*.60));
#endif
  vec3 Nh=normalize(N+B*(h1*.135+h2*.10)+(T*ws.x+B*ws.y)*.09); float hair=sat(length(ws)*2.4-.2);
  vec3 c=vec3(.0048,.0042,.0054)*(1.4*uPow)*sh*(1.-F)+L*F+(.024+.022*tr+.05*grease+.018*hair+.20*pow(1.-sat(dot(N,V)),5.))*(studio(vP,R,.36)+soft(vP,Nh,V,.34)*.80); c=mix(c,vec3(.30,.27,.26)*1.2*uPow*sh,we.a*.40); OUTPUT(c,vec3(.0048,.0042,.0054),vec3(1.4));
}`;
const BRASS = METAL + /* glsl */`
uniform float uRough,uBrush;
#ifdef HAS_U
in float vU;
#endif
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); vec3 T=normalize(vec3(-vP.y+uW.y,vP.x-uW.x,0.)),B=cross(N,T); vec2 lp=vL.xy; float th=atan(lp.y,lp.x);
  float n1=fbm(lp*61.+vL.z*57.),n2=vnoise(lp*47.+vL.z*35.)-.5,n3=vnoise(lp.yx*47.+7.-vL.z*41.)-.5; vec3 col=vec3(.905,.640,.285);
  // handled metal: hairlines from the cloth it is wiped with, fingers, tarnish that stays where the cloth does not reach
#ifdef HAS_U
  vec4 we=mix(texture(tWear,vec2(th/TAU+.08,vL.z*5.)),texture(tWear,lp*5.+.3),smoothstep(.45,.80,abs(N.z))); float cav=sat(vU);
#else
  vec4 we=texture(tWear,lp*5.+vL.z*4.); float cav=0.;
#endif
  vec2 ws=sl(we); float hair=sat(length(ws)*2.6),grease=smoothstep(.015,.40,we.b); float tarn=sat(cav*1.15+.34*smoothstep(.50,.78,n1)); col=mix(col,vec3(.46,.235,.075),tarn*.78);
  float rg=uRough+.055*smoothstep(.40,.70,n1)+.075*grease+.16*tarn; vec3 c; float sh=ballShade(vP,N);
#ifdef BRUSH       // turned metal: the highlight is drawn out across the circles
  float R0=length(lp),br=vnoise(vec2(R0*5200.,3.))-.5,b2=vnoise(vec2(R0*1700.,9.))-.5,b3=vnoise(vec2(R0*9000.,17.+th*5.09296))-.5; vec3 s=vec3(0.); float ws0=0.; vec3 Nw=N+(T*ws.x+B*ws.y)*.035;
  for(int i=0;i<5;i++){float u=(float(i)-2.)*.5;float w=exp(-u*u*1.4);vec3 n=normalize(Nw+B*(u*uBrush+br*.085+b2*.045+b3*.05));s+=(studio(vP,reflect(-V,n),.2)+ggx(vP,n,V,.20+.05*grease))*w;ws0+=w;} s=s/ws0; vec4 h=vec4(0.);
#ifdef TRACE
  h=traceWheel(vP+N*.0002,reflect(-V,N),.2,.0012);
#endif
  c=col*(s*(1.-.6*h.a)+h.rgb*h.a*.6)*(.90+.26*br+.16*b3)*(1.-.10*grease);
#else
  // lathe marks, then the polish over them
  float lt=vnoise(vec2(vS*TURN,th*5.09296))-.5,l2=vnoise(vec2(vS*TURN*.31,4.))-.5; vec3 Nn=normalize(N+(T*n2+B*n3)*.0045+B*(lt*.0034+l2*.0028)+(T*ws.x+B*ws.y)*.013); vec3 R=reflect(-V,Nn); c=metal(vP+N*.0003,Nn,V,rg,1.);
#ifdef FRET        // inside a pocket the metal sees enamel below and the next separator beside it
  if(R.z<.75){ vec3 o=(vP-uW)*1000.; float r=length(o.xy); float a=atan(o.y,o.x); vec3 tg=vec3(-sin(a),cos(a),0.); float dt=dot(R,tg); float zf=mix(51.6,55.,(r-181.)/37.6); float gap=r*TAU/37.-1.8; float tw=gap/max(abs(dt),.04); float tz=R.z<0.?(o.z-zf)/max(-R.z,.02):1e6; float tt=min(tw,tz); vec3 h=o+R*tt; vec3 E0=topLight(h.xy);
    if(tz<tw){ c=rotorAlb(h.xy,1.5)*E0*1.05; } else { float up=smoothstep(52.,65.,h.z); vec3 k=vec3(.905,.640,.285)*(E0*mix(.7,1.9,up)+rotorAlb(h.xy,3.)*E0*.35); c=mix(k,c,smoothstep(63.5,67.,h.z)); } c+=(ggx(vP,Nn,V,.24)*.8+topLight(o.xy)*vec3(.17,.12,.06))*smoothstep(48.,62.,o.z); c*=.86+.28*fbm(lp*340.+vL.z*260.); }
#endif
  c=c*(1.-.10*grease)+(.05*grease+.085*hair)*soft(vP,normalize(N+(T*ws.x+B*ws.y)*.22),V,.30); float f=pow(1.-sat(dot(Nn,V)),5.); col=mix(col,vec3(1.,.93,.80),f*.7); c*=col;
#endif
  c*=mix(.55,1.,sh)*(1.-.30*tarn); OUTPUT(c,col*.5,vec3(1.6));
}`;
const NUM = METAL + /* glsl */`
uniform vec3 uRed,uBlack,uGreen;
#ifdef HAS_U
in float vU;
#endif
vec3 sector(float th){float j=floor(mod(th+PI/37.,TAU)/(TAU/37.));float i=mod(37.-j,37.);return i<.5?uGreen:(mod(i,2.)>.5?uRed:uBlack);}
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); float th=atan(vL.y,vL.x); vec3 E; vec3 T=normalize(vec3(-vP.y+uW.y,vP.x-uW.x,0.)),B=cross(N,T); vec4 we=texture(tWear,vL.xy*5.+.61); vec2 ws=sl(we);
#if PART==5          // enamel floors of the pockets: light is baked for every place on the circle, the rotor carries the pocket through it
  float w=atan(vP.y-uW.y,vP.x-uW.x)/TAU*37.+.5; float j=floor(w); float fr=fract(vU); // where on the circle this pocket stands
  float jl=floor(vU); float ph=mod(jl+uRot/TAU*37.,37.); float j0=floor(ph),f=ph-j0; float v=.03+.94*vS; vec3 a=textureLod(tE,vec2((j0+.05+.9*fr)/37.,v),0.).rgb,b=textureLod(tE,vec2((mod(j0+1.,37.)+.05+.9*fr)/37.,v),0.).rgb; E=mix(a*a,b*b,f)*5.*uPow*ballShade(vP,N);
  // sprayed enamel, scuffed where the ball lands, a little dust in the corners
  vec4 pw=texture(tPow,vL.xy/.024); vec2 ps=sl(pw); float sc=fbm(vL.xy*140.+jl*.37),edge=smoothstep(.10,.0,min(fr,1.-fr)); vec3 alb=sector(th)*.9*(.80+.40*pw.b)*(.90+.22*sc); alb=mix(alb,alb*.55+vec3(.022,.018,.017),edge*.55+we.a*.5+.10*smoothstep(.02,.4,we.b));
  vec3 c=alb*E; vec3 Np=normalize(N+(T*ps.x+B*ps.y)*.16+(T*ws.x+B*ws.y)*.06); vec3 R=reflect(-V,Np); float F=fresnel(.04,dot(N,V)); c+=F*world(vP+N*.0003,R,.26+.12*sc)*.9; c+=(.020+.030*sat(length(ws)*2.4))*soft(vP,Np,V,.36);
#else
  E=bakedE(sat((260.8-length(vL.xy)*1000.)/39.6))*uPow*ballShade(vP,N); float grease=smoothstep(.02,.45,we.b);
#ifdef LEAF         // gold leaf under the lacquer: laid by hand, creased, worn through here and there
  vec4 fo=texture(tFoil,vL.xy/.046); vec2 fs=sl(fo); vec3 g=mix(vec3(.80,.47,.13),vec3(1.,.76,.36),smoothstep(.25,.85,fo.b)),alb=g*.6; vec3 Nf=normalize(N+(T*fs.x+B*fs.y)*.20); vec3 c=g*(metal(vP+N*.0003,Nf,V,.32,1.)*.52+E*.30)*(.84+.24*fo.b);
#else
  vec4 pw=texture(tPow,vL.xy/.030); vec3 alb=sector(th)*(.84+.32*pw.b)*(.88+.24*fbm(vL.xy*85.)),c=alb*E;
#endif
  vec2 o12=vnoise2(vL.xy*60.)-.5; vec3 Nc=normalize(N+(T*o12.x+B*o12.y)*.0065+(T*ws.x+B*ws.y)*.0032); float F=fresnel(.043,dot(Nc,V)); vec3 R=reflect(-V,Nc); c=c*(1.-F)+world(vP+N*.0003,R,.022)*F*(1.-.24*grease);
  c+=(.010+.045*grease+.018*sat(length(ws)*2.6-.2))*soft(vP,normalize(N+(T*ws.x+B*ws.y)*.14),V,.31); c=mix(c,vec3(.30,.27,.25)*E,we.a*.40);
#endif
  OUTPUT(c,alb,E);
}`;
const BALL = /* glsl */`
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); vec3 o=(uBall.xyz-uW)*1000.; float inb=smoothstep(405.,350.,length(o.xy))*step(o.z,200.);
  vec3 up=mix(lampDiffuse(vP,vec3(0.,0.,1.),0.)+ambient(vec3(0.,0.,1.)),topLight(o.xy),inb);
  // turned from a solid rod: faint swirls inside, scuffs and hairlines outside, all of it rolls with the ball
  vec3 q=vL/.0105,wq=pow(abs(q),vec3(6.)); wq/=wq.x+wq.y+wq.z; vec4 we=texture(tWear,vL.yz*7.+.13)*wq.x+texture(tWear,vL.zx*7.+.41)*wq.y+texture(tWear,vL.xy*7.+.77)*wq.z; vec2 ws=sl(we);
  float g=fbm(vL.xy*900.+vL.z*700.),sw=fbm(vec2(vL.x*150.+vL.z*90.,vL.y*330.-vL.z*140.)+2.4*(vnoise2(vL.yz*260.)-.5)),scuff=smoothstep(.55,.80,fbm(vL.zy*430.+vL.x*390.+3.)); vec3 alb=vec3(.80,.755,.655)*(.95+.06*g); alb*=mix(vec3(1.),vec3(.935,.89,.80),smoothstep(.42,.72,sw)); alb*=1.-.10*scuff-.045*sat(length(ws)*1.6);
  // light from above, wrapped a little through the material; below it the wheel throws its own colour back
  vec3 dl=lampDiffuse(vP,N,.22)*mix(1.,.80,inb)+ambient(N)*mix(1.,.6,inb); vec3 under=inb>0.?mix(vec3(.05),rotorAlb(o.xy+N.xy*14.,5.),step(length(o.xy),272.))*up:pow(textureLod(tGround,(vP.xy-uGround.xy)*uGround.zw,5.).rgb,vec3(2.2))*4.;
  float ao=mix(1.,smoothstep(-1.05,.35,N.z),.75); vec3 c=alb*(dl*ao+under*sat(.42-.58*N.z)*.8); c+=vec3(.05,.022,.010)*up*sat(1.-abs(dot(N,V)))*.5;
  vec3 Nn=normalize(N+(vec3(vnoise(vL.xy*1500.),vnoise(vL.yz*1500.),vnoise(vL.zx*1500.))-.5)*.020+(vec3(ws,-ws.x)*.014)); vec3 R=reflect(-V,Nn); float F=fresnel(.04,dot(Nn,V)); float rb=.075+.10*smoothstep(.40,.7,g)+.16*scuff; c=c*(1.-F)+world(vP+N*.0006,R,rb)*F; c+=(.02+.028*sat(length(ws)*2.)+.03*scuff)*soft(vP,normalize(N+vec3(ws,-ws.y)*.35),V,.32); OUTPUT(c,alb,dl);
}`;
// ---------------------------------------------------------------- the cloth
const SHADE = /* glsl */`
#define NC 24
uniform vec4 uCA[NC],uCB[NC]; uniform int uCN;
#ifdef CELL
flat in uint vMask;
#define EACH for(uint mm=vMask;mm!=0u;mm&=mm-1u){int k=int(log2(float(mm&(~mm+1u)))+.5);
#define GATHER
#else
// which of them can be felt at this spot of the table: a small map made once a frame.
// The loop runs over all of them on purpose: with the same count for every pixel Apple chips read the list once for a whole group, hopping from bit to bit cost three times as much in the fan of cards
uniform highp usampler2D tGr; uniform vec4 uGr; uint gM=0u;
#define GATHER gM=texelFetch(tGr,clamp(ivec2(floor((vP.xy-uGr.xy)*uGr.zw)),ivec2(0),ivec2(31,47)),0).r;
#define EACH if(gM!=0u)for(int k=0;k<uCN;k++){if(((gM>>uint(k))&1u)==0u)continue;
#endif
   // things over the table: centre xy, height, corner or -radius | half sizes, cos, sin
float sdBox2(vec2 p,vec2 h,float r){vec2 q=abs(p)-h+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
// how much of lamp i reaches P past everything above it
float reach(vec3 P,int i,float self){ float s=1.; vec3 L=uLP[i];
  EACH if(float(k)==self)continue; vec4 a=uCA[k],b=uCB[k]; float z=a.z-P.z; if(z<=.0002)continue; float t=z/(L.z-P.z-z); vec2 c=a.xy+(a.xy-L.xy)*t; float pen=uLR[i]*t*.85+.0005; vec2 q=P.xy-c; float d;
    if(a.w<0.){ vec2 g=a.xy-c; float h=clamp(dot(q,g)/max(dot(g,g),1e-9),0.,1.); d=length(q-g*h)+a.w; pen*=mix(1.,.08,h); pen=max(pen,.0005); }
    else { q=vec2(b.z*q.x+b.w*q.y,-b.w*q.x+b.z*q.y); d=sdBox2(q,b.xy*(1.+t),a.w); }
    float m=smoothstep(pen,-pen,d); float sz=a.w<0.?-a.w:min(b.x,b.y); s*=1.-m*min(1.,sz*sz/(pen*pen)*1.1); }
  return s; }
float nearDark(vec2 p,float zr,float self){ float s=1.; EACH if(float(k)==self)continue; vec4 a=uCA[k],b=uCB[k]; float z=a.z-zr; if(z<=.0002)continue; vec2 q=p-a.xy; float d; if(a.w<0.)d=length(q)+a.w; else {q=vec2(b.z*q.x+b.w*q.y,-b.w*q.x+b.z*q.y);d=sdBox2(q,b.xy,a.w);} float h=a.w<0.?.010:z+.0008; s*=1.-.55*exp(-max(d,0.)/h)*exp(-z*(a.w<0.?0.:22.)); } return s; }
vec3 lampOne(int i,vec3 P,vec3 N,float wrap){vec3 q=uLP[i]-P;float d2=dot(q,q);q*=inversesqrt(d2);float A=3.3137*uLR[i]*uLR[i];return uLC[i]*(uLS[i]*.86*A*sat((dot(N,q)+wrap)/(1.+wrap))*sat(-dot(q,uLN[i]))/(PI*d2+A))*uPow;}
vec3 lit(vec3 P,vec3 N,float self){ vec3 e=lampOne(0,P,N,.04)*reach(P,0,self)+lampOne(1,P,N,.04)*reach(P,1,self)+lampOne(2,P,N,.1); return e; }
`;
const CLOTH = SHADE + /* glsl */`
uniform sampler2D tPrint,tEc,tSheet,tInk; uniform vec4 uPrint,uEcR,uSheet,uBL[3]; uniform vec3 uC0,uC1,uInk,uCream; uniform vec2 uOff; uniform float uSheetOn,uBaked,uOpen;
#ifdef SIM
in vec2 vR; uniform float uFlat;
#endif
#ifdef LEA
uniform vec2 uLea;
#endif
#ifdef MAT
uniform sampler2D tMat; uniform vec4 uMat; uniform vec3 uM0,uM1; uniform float uMT;
float matSd(vec2 q){ // straight side to the dealer, round side to the players
  float a=uMat.z,h=uMat.w; vec2 p=vec2(abs(q.x),q.y); float r=.016; float R=(a*a+h*h*1.0)/(2.*h)*1.02; float arc=length(vec2(p.x,p.y+(h-R)*1.-h*.5+0.))-R; vec2 b=vec2(p.x-a,-(p.y+h*.5)); float top=p.y-h*.5; vec2 e=vec2(max(arc,p.x-a),top)+r; return length(max(e,0.))+min(max(e.x,e.y),0.)-r; }
// length along the seam, so every stitch is as long as the next one
float seam(vec2 q){ float a=uMat.z,h=uMat.w,r=.016,R=(a*a+h*h)/(2.*h)*1.02; vec2 p=vec2(abs(q.x),q.y),c=vec2(0.,R-h*.5); vec2 k=p-vec2(a-r,h*.5-r); if(k.x>0.&&k.y>0.)return a-r+atan(k.x,k.y)*r; if(p.y-h*.5>p.x-a&&k.y>0.)return p.x; if(length(p-c)-R>p.x-a)return atan(p.x,c.y-p.y)*R; return h*.5-p.y; }
#endif
#define YARN 10.4
#define WEAVE .80
#define DEEP .52
void main(){ GATHER COVERED
  vec3 V=normalize(uCam-vP); vec2 p=vP.xy; vec3 N=vec3(0.,0.,1.),TX=vec3(1.,0.,0.),TY=vec3(0.,1.,0.);
#ifdef SIM
  vec2 t=vR; if(abs(t.x)>.6595||t.y>.6195)discard; vec2 cq=abs(vec2(t.x,t.y-.32))-vec2(.36,0.); if(cq.x>0.&&t.y>.32&&length(vec2(cq.x,t.y-.32))>.30)discard; if(uFlat>0.){fragColor=vec4(0.,0.,0.,uFlat);return;} N=normalize(vN); if(!gl_FrontFacing)N=-N; if(dot(N,V)<0.)N=-N; TX=normalize(vec3(1.,.0001,0.)-N*N.x); TY=cross(N,TX);
#else
  vec2 t=p+uOff;
#endif
  float NV=sat(dot(N,V));
#ifdef LEA
  if(t.y<uLea.x){ // padded arm rest: the table ends here. Full grain hide, two rows of waxed thread, words pressed in with foil
    float d=uLea.x-t.y,r=.017,e=clamp(1.-d/r,0.,1.); vec4 hi=texture(tHide,t*6.25); vec2 hs=sl(hi); float st=d-.0245,g0=exp(-st*st/.0000034); float pk=sin(t.x*TAU/.0052+1.3)*exp(-abs(st)/.0030); vec2 sag=vnoise2(vec2(t.x*9.,d*16.))-.5; float wear=fbm(t*5.3+1.7);
    vec4 s1=thread(t.x,st-.0042,.0052,.0040,.00046),s2=thread(t.x+.0011,st+.0042,.0052,.0040,.00046); float th=max(s1.x,s2.x); vec4 s0=s1.x>s2.x?s1:s2; float hole=bell((abs(st)-.0042)/.0011);
    vec2 fu=vec2((t.x-uSheet.x)*uSheet.z,(uSheet.y-t.y)*uSheet.w),fe=vec2(.00022)*uSheet.zw; float fo=0.,fc=0.; vec2 em=vec2(0.); if(uSheetOn>0.&&fu.y<1.){fo=texture(tSheet,fu).r;fc=step(.5,texture(tInk,fu).r); em=vec2(texture(tSheet,fu+vec2(fe.x,0.)).r-texture(tSheet,fu-vec2(fe.x,0.)).r,texture(tSheet,fu-vec2(0.,fe.y)).r-texture(tSheet,fu+vec2(0.,fe.y)).r);}
    vec3 Nl=normalize(vec3(hs*mix(.66,.30,fo)+sag*vec2(.10,.08)+em*.42+vec2(pk*.10,-st*g0*760.+e*e*2.4),1.)); vec3 a=vec3(.0118,.0056,.0150)*(.50+.95*hi.b)*mix(.42,1.,hi.a)*(.86+.28*wear);
    vec3 E=(lit(vec3(p,0.),normalize(vec3(Nl.xy,1.25)),-1.)+ambient(Nl)*1.2)*(1.-.62*g0)*mix(1.,.25,smoothstep(.0035,0.,d))*mix(.55,1.,hi.a)*(1.-.34*hole*(1.-th)); vec3 R=reflect(-V,Nl); float F=fresnel(.046,dot(Nl,V)); float rl=.37+.10*(1.-hi.b)+.06*wear;
    vec3 c=a*E+(F*studio(vP,R,.36)+(.040+.030*wear)*soft(vP,Nl,V,rl))*mix(.30,1.,hi.a)*(.45+.75*hi.b)*(1.-.5*g0); a=mix(a,vec3(.50,.33,.125),th); if(th>0.){vec3 Nt=normalize(vec3(s0.yz*.85,.75)); vec3 et=(lit(vec3(p,0.),Nt,-1.)+ambient(Nt)*1.1)*s0.w; c=mix(c,vec3(.50,.33,.125)*et+.035*soft(vP,Nt,V,.40),th);}
    if(fo>0.){ vec4 lf=texture(tFoil,t*30.); vec3 Nf=normalize(vec3(hs*.30+sl(lf)*.16+em*.55,1.)); vec3 g=uInk*1.05*(E*.82+(studio(vP,reflect(-V,Nf),.36)*.5+soft(vP,Nf,V,.38)*.55)); vec3 k=mix(g*(.80+.34*lf.b),uCream*.92*E*(.84+.22*hi.b),fc); c=mix(c,k,fo*mix(.72,1.,smoothstep(.12,.40,hi.b))); }
    OUTPUT(c,a,E); return; }
#endif
  // the cloth: two up, two down, every yarn round and hairy
  vec4 cl=texture(tCl,t*YARN); vec2 cs=sl(cl); float f=fbm(t*vec2(3.2,1.8)+3.7); vec3 col=mix(uC0,uC1,clamp((f-.28)/.47,0.,1.)*.57+.05); float nap=.66+.60*cl.b;
  vec2 pu=(t-uPrint.xy)*uPrint.zw; float ink=0.,cr=0.; if(uPrint.z>0.&&pu.x>0.&&pu.x<1.&&pu.y>0.&&pu.y<1.)ink=texture(tPrint,vec2(pu.x,1.-pu.y)).r;
  vec2 su=vec2((t.x-uSheet.x)*uSheet.z,(uSheet.y-t.y)*uSheet.w); if(uSheetOn>0.&&su.x>0.&&su.x<1.&&su.y>0.&&su.y<1.){float k=texture(tSheet,su).r;if(k>.003){cr=step(.5,texture(tInk,su).r);ink=max(ink,k);}}
  float mx=1.,th=0.; vec2 mN=vec2(0.); vec4 s0=vec4(0.);
#ifdef MAT
  { vec2 q=t-uMat.xy; float d=matSd(q); if(d<.012){ float aa=fwidth(d)+1e-5; float in_=smoothstep(aa,-aa,d); mx*=1.-.62*smoothstep(.010,0.,d)*(1.-in_);        // it casts a thin shadow
      vec4 c2=texture(tCl,vec2(q.x+q.y,q.y-q.x)*9.4+.31); vec2 c2s=sl(c2); c2s=vec2(c2s.x-c2s.y,c2s.x+c2s.y)*.7071; if(in_>0.){cl=mix(cl,c2,in_);cs=mix(cs,c2s,in_);} nap=.66+.60*cl.b;
      float rl=.0165-.007*uMT,fr=mix(-uMat.z-.03,uMat.z+.03,uMT); float w=(q.x-fr)/rl; vec3 mc=q.x<fr?uM1:uM0; if(uMT>=1.)mc=uM1; vec3 m2=mc*(.97+.12*f);
      vec2 gd=normalize(vec2(matSd(q+vec2(.0004,0.))-matSd(q-vec2(.0004,0.)),matSd(q+vec2(0.,.0004))-matSd(q-vec2(0.,.0004)))+1e-6); if(in_>0.){ s0=thread(seam(q),d+.0052,.0042,.0032,.00046); th=s0.x*in_; s0.yz=vec2(gd.y,-gd.x)*s0.y*(q.x<0.?-1.:1.)+gd*s0.z; float pl=(d+.0052)/.0013; mx*=1.-.40*exp(-pl*pl)*(1.-th)*in_; mN+=gd*(-pl*exp(-pl*pl)*.42+bell((d+.0010)/.0014)*.95)*in_; }
      vec2 mu=vec2(q.x/(2.*uMat.z)+.5,.5-q.y/uMat.w); float k=(uMT>=1.||q.x<fr)?texture(tMat,mu).r:0.; col=mix(col,m2,in_); ink=mix(ink,k*in_,in_); cr*=1.-in_;
      if(uMT>0.&&uMT<1.&&d<0.){ if(abs(w)<1.){ col=uM1*.62; ink=0.; th=0.; mN.x+=w*1.6; mx*=1.-.55*w*w*w*w; } else mx*=1.-.60*exp(-(abs(w)-1.)*(w>0.?2.6:5.)); } } }
#endif
  // light: baked round the wheel, from the travelling lamps everywhere else. The baked light has no direction, so the yarns get it from where those lamps hang
  vec3 N0=normalize(N+TX*mN.x+TY*mN.y); vec3 Nc=normalize(N0+(TX*cs.x+TY*cs.y)*WEAVE); float near=uBaked*smoothstep(1.02,.62,length(p*vec2(.86,1.)))*mix(1.,mix(1.,smoothstep(.62,.47,length(p)),smoothstep(-.12,.14,p.y)),uOpen); vec3 E=vec3(0.); float ao=nearDark(p,vP.z,-1.);
  if(near<1.)E+=(lit(vec3(p,vP.z),Nc,-1.)+ambient(Nc)*1.3)*ao*(1.-near);
  if(near>0.){float a1=0.,a0=0.; for(int i=0;i<3;i++){vec3 q=uBL[i].xyz-vP;float d2=dot(q,q);q*=inversesqrt(d2);float w=uBL[i].w/d2;a1+=w*sat(dot(Nc,q));a0+=w*q.z;} vec3 e=texture(tEc,(p-uEcR.xy)*uEcR.zw).rgb;E+=e*e*5.*uPow*near*mix(1.,reach(vec3(p,0.),0,-1.),.55)*mix(1.,a1/max(a0,1e-4),.88);}
#ifdef SIM
  { vec3 L=normalize(vec3(-.45,.55,.72)); float k=clamp(.30+.70*dot(N,L)/L.z,.12,1.7); E*=mix(k,1.,.12); E*=mix(.50,1.,smoothstep(.15,.9,N.z)); if(!gl_FrontFacing)col*=.72; }
#endif
  E*=mx; float deep=mix(DEEP,1.,cl.a),g=1.-NV; vec3 c=col*E*nap*deep*(1.-.16*g)*1.07; c+=(col*.35+vec3(.60,.46,.75))*E*(.045*g*g+.0125)*(.30+1.45*smoothstep(.40,.95,cl.b));          // loose hairs on top catch the light
  if(ink>0.){ // printed through a screen: it lies on the crowns of the yarns and thins out between them
    float lay=ink*mix(mix(.52,.86,cr),1.,smoothstep(.22,.50,cl.b)); vec3 Nk=normalize(N0+(TX*cs.x+TY*cs.y)*WEAVE*.72),R=reflect(-V,Nk); vec3 s=studio(vP,R,.45)+soft(vP,Nk,V,.42)*.62; vec3 k=mix(uInk*(E*.86+s*.35),uCream*E*1.02,cr)*mix(.62,1.,cl.a)*(.88+.22*cl.b); c=mix(c,k,lay); }
  if(th>0.){ vec3 Nt=normalize(N0*.75+(TX*s0.y+TY*s0.z)*.85); vec3 et=E*sat(.35+.65*dot(Nt,normalize(vec3(-.45,.50,.74)))/.74); c=mix(c,vec3(.78,.53,.18)*et*s0.w*1.25+.03*soft(vP,Nt,V,.40),th); }
  OUTPUT(c,mix(col,uInk,ink),E);
}`;
const LEATHER = /* glsl */`
in vec3 vT;
#ifdef HAS_U
in float vU;
#endif
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP),T=normalize(vT),B=cross(N,T); vec2 u=vec2(vS,vU); vec4 hi=texture(tHide,u*6.25+.17); vec2 hs=sl(hi),sag=vnoise2(vec2(vS*8.,vU*17.))-.5; float wear=fbm(u*5.1+2.3);
  // the cover is sewn along the inner shoulder: a groove, two rows of thread, small puckers between the stitches
  float st=vU-.0590,g0=exp(-st*st/.0000040),pk=sin(vS*TAU/.0052)*exp(-abs(st)/.0032); vec4 s1=thread(vS,st-.0046,.0052,.0040,.00050),s2=thread(vS+.0013,st+.0046,.0052,.0040,.00050); float th=max(s1.x,s2.x); vec4 s0=s1.x>s2.x?s1:s2;
  vec3 Nl=normalize(N+T*(hs.x*.68+sag.x*.12+pk*.10)+B*(hs.y*.68+sag.y*.14-st*g0*700.)); vec3 R=reflect(-V,Nl); float F=fresnel(.046,dot(Nl,V)); vec3 E=(lampDiffuse(vP,Nl,0.)+ambient(Nl))*mix(.55,1.,hi.a)*(1.-.6*g0);
  vec3 a=vec3(.0125,.0098,.0128)*(.50+.95*hi.b)*mix(.42,1.,hi.a)*(.85+.30*wear); vec3 L=world(vP+N*.001,R,.30); vec3 c=a*E*(1.-F)+(L*F*.85+(.034+.030*wear)*soft(vP,Nl,V,.37+.10*(1.-hi.b)))*mix(.35,1.,hi.a)*(.50+.70*hi.b);
  if(th>0.){vec3 Nt=normalize(N*.75+(T*s0.y+B*s0.z)*.85); c=mix(c,vec3(.50,.33,.125)*(lampDiffuse(vP,Nt,0.)+ambient(Nt))*s0.w+.035*soft(vP,Nt,V,.40),th);} OUTPUT(c,a,E);
}`;
const SKY = /* glsl */`
uniform sampler2D tBack; uniform vec3 uEye; uniform vec4 uTab; uniform float uDim,uTop; uniform int uBl;
void main(){ COVERED vec3 d=normalize(vP-uCam); if(d.z<-1e-4){ float t=-uCam.z/d.z; vec2 g=uCam.xy+d.xy*t,m=vec2(.003+t*.0015); if(all(greaterThan(g,uTab.xy+m))&&all(lessThan(g,uTab.zw-m)))discard; }   // the table is in front of it here
  vec3 q=uCam-uEye; float R=7.; float b=dot(q,d),c0=dot(q,q)-R*R; vec3 e=normalize(q+d*(-b+sqrt(max(b*b-c0,0.)))); float B=float(uBl); vec2 S=vec2(textureSize(tBack,uBl)),x=eqUV(e)*S+(vec2(hash12(gl_FragCoord.xy),hash12(gl_FragCoord.yx+7.))-.5)*(uBl>0?.10:.55)-.5,f=fract(x); x-=f; vec2 w0=(1.-f)*(1.-f)*(1.-f)/6.,w1=(4.-6.*f*f+3.*f*f*f)/6.,w3=f*f*f/6.,w2=1.-w0-w1-w3,g0=w0+w1,g1=w2+w3,h0=(x-.5+w1/g0)/S,h1=(x+1.5+w3/g1)/S; vec3 k=(textureLod(tBack,h0,B).rgb*g0.x+textureLod(tBack,vec2(h1.x,h0.y),B).rgb*g1.x)*g0.y+(textureLod(tBack,vec2(h0.x,h1.y),B).rgb*g0.x+textureLod(tBack,h1,B).rgb*g1.x)*g1.y; vec3 c=decEnv(k)*uDim*(1.-uTop*smoothstep(-.03,.075,e.z)); OUTPUT(c,c,vec3(1.)); }`;   // uTop: the tall picture looks higher, up there the softboxes stay out of it
export const PARTS = { WOOD, LACQ, BRASS, NUM, BALL, CLOTH, LEATHER, SKY, SHADE, METAL };
export function mat(U, frag, def = {}, uni = {}, opt = {}) {
  const uniforms = { ...U }; for (const k in uni) uniforms[k] = { value: uni[k] };
  return new ShaderMaterial({ glslVersion: GLSL3, uniforms, defines: def, vertexShader: VERT, fragmentShader: CORE + (opt.head === false ? '' : HEAD) + frag, side: opt.side ?? FrontSide, ...(opt.mat || {}) });
}
export { HEAD };
