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
float hash11(float p){p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);}
uniform sampler2D tN;
float vnoise(vec2 x){return texture(tN,x*.03125).r;}
vec2 vnoise2(vec2 x){return texture(tN,x*.03125).rg;}
float fbm(vec2 p){return texture(tN,p*.125).b;}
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
out vec3 vP,vN,vL; out float vS;
void main(){ vL=position; vS=aS;
#ifdef HAS_U
vU=aU;
#endif
vec4 w=modelMatrix*vec4(position,1.); vP=w.xyz; vN=mat3(modelMatrix)*normal; gl_Position=projectionMatrix*viewMatrix*w; }
`;
const HEAD = /* glsl */`
in vec3 vP,vN,vL; in float vS; out vec4 fragColor;
uniform sampler2D tWood,tAux,tE; 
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
  float q=(th+TAU/16.)/(TAU/8.),k=floor(q),a=(q-k-.5)*TAU/8.; k=mod(k,8.); float sg=mod(k,2.)<.5?1.:-1.,pr=floor(k*.5); vec2 m=vec2(r*cos(a)+40.+pr*83.,sg*r*sin(a)+60.+pr*71.); float bl=ln(r*sin(abs(a)-TAU/16.),1.9),br=0.; vec2 gd=vec2(cos(a),sin(a));
#elif PART==1          // slope
  float q=th/(TAU/8.),k=floor(q),a=(q-k-.5)*TAU/8.; k=mod(k,8.); float sg=mod(k,2.)<.5?1.:-1.,pr=floor(k*.5); vec2 m=vec2(sg*r*sin(a)+150.+pr*67.,r*cos(a)-250.+pr*78.); float bl=ln(r*sin(abs(a)-TAU/16.),1.9),br=0.; vec2 gd=vec2(sin(a),cos(a));
#else                  // rim, with two brass lines let into it
  float q=(th+TAU/16.)/(TAU/8.),k=floor(q),a=(q-k-.5)*TAU/8.; k=mod(k,8.); float sg=mod(k,2.)<.5?1.:-1.,pr=floor(k*.5); vec2 m=vec2(sg*a*380.+160.+pr*91.,vS*90.883+20.+pr*83.); float top=step(145.,z); float br=max(ln(r-391.,1.1),ln(r-366.,1.1))*top; float bl=ln(r*sin(abs(a)-TAU/16.),1.4)*(1.-br); vec2 gd=vec2(sin(a),cos(a));
#endif
  m/=320.; vec3 alb=pow(texture(tWood,m).rgb,vec3(2.2)); vec3 ax=texture(tAux,m).rgb;
  alb=mix(alb,vec3(.0042,.0036,.0040),bl);
  vec3 E=bakedE(vS)*ballShade(vP,N)*uPow;
  // figure: the fibres lean, so the light travels across the wood when it turns
  float lean=(ax.g-.5); alb*=1.+lean*.55*dot(normalize(V.xy+1e-4),normalize(vec2(vP.xy-uW.xy)));
  vec3 c=alb*E;
  // lacquer
  vec2 o12=vnoise2(vP.xy*46.+vP.z*31.)-.5; float o1=o12.x,o2=o12.y; vec3 T=normalize(vec3(-vP.y+uW.y,vP.x-uW.x,0.)),B=cross(N,T); vec3 Nc=normalize(N+(T*o1+B*o2)*.0060);
  vec3 R=reflect(-V,Nc); float F=fresnel(.0426,dot(Nc,V)); vec3 L=world(vP+N*.0002,R,.018);
  if(br>0.){vec3 g=vec3(.87,.60,.25);c=mix(c,g*(metal(vP+N*.0002,N,V,.17,1.)+E*.06),br);alb=mix(alb,g*.45,br);}
  // grease and fine dust only read inside the highlight
  float sm=fbm(vP.xy*23.+3.1); L*=1.-.10*smoothstep(.45,.75,sm);
  c+=.024*(studio(vP,R,.42)+soft(vP,N,V,.42))*(1.-br);
  c=c*(1.-F)+L*F; OUTPUT(c,alb,E);
}`;
const LACQ = /* glsl */`
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); vec3 T=normalize(vec3(-vP.y+uW.y,vP.x-uW.x,0.)),B=cross(N,T);
  vec2 o12=vnoise2(vP.xy*40.+vP.z*31.)-.5; float o1=o12.x,o2=o12.y; vec3 Nc=normalize(N+(T*o1+B*o2)*.0050);
  vec3 R=reflect(-V,Nc); float F=fresnel(.043,dot(Nc,V)); float sw=vnoise(vec2(atan(vP.y-uW.y,vP.x-uW.x)*260.,vS*90.)); 
  vec3 L=world(vP+N*.0002,R,.020); float sh=ballShade(vP,N);
#if PART==3   // the ball polishes a dull band into the track
  float tr=smoothstep(.30,.36,vS)*smoothstep(.56,.48,vS); if(tr>.01)L=mix(L,world(vP+N*.0002,R,.19)*(.92+.16*sw),tr*.55);
#endif
  vec3 c=vec3(.0048,.0042,.0054)*(1.4*uPow)*sh*(1.-F)+L*F+(.040+.25*pow(1.-sat(dot(N,V)),5.))*(studio(vP,R,.36)+soft(vP,N,V,.35)); OUTPUT(c,vec3(.0048,.0042,.0054),vec3(1.4));
}`;
const BRASS = METAL + /* glsl */`
uniform float uRough,uBrush;
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); vec3 T=normalize(vec3(-vP.y+uW.y,vP.x-uW.x,0.)),B=cross(N,T); vec2 lp=vL.xy;
  float n1=fbm(lp*61.+vL.z*57.),n2=vnoise(lp*47.+vL.z*35.)-.5,n3=vnoise(lp.yx*47.+7.-vL.z*41.)-.5; vec3 col=vec3(.905,.640,.285);
  float rg=uRough+.055*smoothstep(.40,.70,n1); vec3 c;
  float sh=ballShade(vP,N);
#ifdef BRUSH       // turned metal: the highlight is drawn out across the circles
  float br=vnoise(vec2(length(lp)*5200.,3.))-.5; float b2=vnoise(vec2(length(lp)*1700.,9.))-.5; vec3 s=vec3(0.); float ws=0.;
  for(int i=0;i<5;i++){float u=(float(i)-2.)*.5;float w=exp(-u*u*1.4);vec3 n=normalize(N+B*(u*uBrush+br*.05+b2*.03));s+=(studio(vP,reflect(-V,n),.2)+ggx(vP,n,V,.20))*w;ws+=w;} s=s/ws; vec4 h=vec4(0.);
#ifdef TRACE
  h=traceWheel(vP+N*.0002,reflect(-V,N),.2,.0012);
#endif
  c=col*(s*(1.-.6*h.a)+h.rgb*h.a*.6)*(.93+.18*br);
#else
  vec3 Nn=normalize(N+(T*n2+B*n3)*.0045); vec3 R=reflect(-V,Nn); c=metal(vP+N*.0003,Nn,V,rg,1.);
#ifdef FRET        // inside a pocket the metal sees enamel below and the next separator beside it
  if(R.z<.75){ vec3 o=(vP-uW)*1000.; float r=length(o.xy); float a=atan(o.y,o.x); vec3 tg=vec3(-sin(a),cos(a),0.); float dt=dot(R,tg); float zf=mix(51.6,55.,(r-181.)/37.6); float gap=r*TAU/37.-1.8; float tw=gap/max(abs(dt),.04); float tz=R.z<0.?(o.z-zf)/max(-R.z,.02):1e6; float tt=min(tw,tz); vec3 h=o+R*tt; vec3 E0=topLight(h.xy);
    if(tz<tw){ c=rotorAlb(h.xy,1.5)*E0*1.05; } else { float up=smoothstep(52.,65.,h.z); vec3 k=vec3(.905,.640,.285)*(E0*mix(.7,1.9,up)+rotorAlb(h.xy,3.)*E0*.35); c=mix(k,c,smoothstep(63.5,67.,h.z)); } c+=(ggx(vP,Nn,V,.24)*.8+topLight(o.xy)*vec3(.17,.12,.06))*smoothstep(48.,62.,o.z); }
#endif
  float f=pow(1.-sat(dot(Nn,V)),5.); col=mix(col,vec3(1.,.93,.80),f*.7); c*=col;
#endif
  c*=mix(.55,1.,sh); OUTPUT(c,col*.5,vec3(1.6));
}`;
const NUM = METAL + /* glsl */`
uniform vec3 uRed,uBlack,uGreen;
#ifdef HAS_U
in float vU;
#endif
vec3 sector(float th){float j=floor(mod(th+PI/37.,TAU)/(TAU/37.));float i=mod(37.-j,37.);return i<.5?uGreen:(mod(i,2.)>.5?uRed:uBlack);}
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); float th=atan(vL.y,vL.x); vec3 E;
#if PART==5          // enamel floors of the pockets: light is baked for every place on the circle, the rotor carries the pocket through it
  float w=atan(vP.y-uW.y,vP.x-uW.x)/TAU*37.+.5; float j=floor(w); float fr=fract(vU); // where on the circle this pocket stands
  float jl=floor(vU); float ph=mod(jl+uRot/TAU*37.,37.); float j0=floor(ph),f=ph-j0; float v=.03+.94*vS; vec3 a=textureLod(tE,vec2((j0+.05+.9*fr)/37.,v),0.).rgb,b=textureLod(tE,vec2((mod(j0+1.,37.)+.05+.9*fr)/37.,v),0.).rgb; E=mix(a*a,b*b,f)*5.*uPow*ballShade(vP,N);
  vec3 alb=sector(th)*.9; float g=vnoise(vL.xy*2600.); vec3 c=alb*E*(.94+.12*g); vec3 R=reflect(-V,normalize(N+vec3(g-.5,vnoise(vL.yx*2600.)-.5,0.)*.05)); float F=fresnel(.04,dot(N,V)); c+=F*world(vP+N*.0003,R,.30)*.8;
#else
  E=bakedE(sat((260.8-length(vL.xy)*1000.)/39.6))*uPow*ballShade(vP,N); 
#ifdef LEAF         // gold leaf under the lacquer
  vec3 g=vec3(.93,.66,.27),alb=g*.6; vec3 R0=reflect(-V,N); vec3 c=g*(metal(vP+N*.0003,N,V,.34,1.)*.72+E*.05);
#else
  vec3 alb=sector(th),c=alb*E;
#endif
  vec2 o12=vnoise2(vL.xy*60.)-.5; float o1=o12.x,o2=o12.y; vec3 Nc=normalize(N+vec3(o1,o2,0.)*.005); float F=fresnel(.043,dot(Nc,V)); c=c*(1.-F)+world(vP+N*.0003,reflect(-V,Nc),.022)*F;
#endif
  OUTPUT(c,alb,E);
}`;
const BALL = /* glsl */`
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); vec3 o=(uBall.xyz-uW)*1000.; float inb=smoothstep(405.,350.,length(o.xy))*step(o.z,200.);
  vec3 up=mix(lampDiffuse(vP,vec3(0.,0.,1.),0.)+ambient(vec3(0.,0.,1.)),topLight(o.xy),inb);
  float g=fbm(vL.xy*900.+vL.z*700.); vec3 alb=vec3(.80,.755,.655)*(.96+.06*g);
  // light from above, wrapped a little through the material; below it the wheel throws its own colour back
  vec3 dl=lampDiffuse(vP,N,.22)*mix(1.,.80,inb)+ambient(N)*mix(1.,.6,inb); vec3 under=inb>0.?mix(vec3(.05),rotorAlb(o.xy+N.xy*14.,5.),step(length(o.xy),272.))*up:pow(textureLod(tGround,(vP.xy-uGround.xy)*uGround.zw,5.).rgb,vec3(2.2))*4.;
  float ao=mix(1.,smoothstep(-1.05,.35,N.z),.75); vec3 c=alb*(dl*ao+under*sat(.42-.58*N.z)*.8); c+=vec3(.05,.022,.010)*up*sat(1.-abs(dot(N,V)))*.5;
  vec3 Nn=normalize(N+(vec3(vnoise(vL.xy*1500.),vnoise(vL.yz*1500.),vnoise(vL.zx*1500.))-.5)*.012); vec3 R=reflect(-V,Nn); float F=fresnel(.04,dot(Nn,V)); c=c*(1.-F)+world(vP+N*.0006,R,.10+.12*smoothstep(.45,.7,g))*F; OUTPUT(c,alb,dl);
}`;
// ---------------------------------------------------------------- the cloth
const SHADE = /* glsl */`
#define NC 24
uniform vec4 uCA[NC],uCB[NC]; uniform int uCN;
#ifdef CELL
flat in uint vMask;
#define EACH for(uint mm=vMask;mm!=0u;mm&=mm-1u){int k=int(log2(float(mm&(~mm+1u)))+.5);
#else
#define EACH for(int k=0;k<uCN;k++){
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
uniform sampler2D tPrint,tEc,tWeave,tSheet,tInk; uniform vec4 uPrint,uEcR,uSheet; uniform vec3 uC0,uC1,uInk,uCream; uniform vec2 uOff; uniform float uSheetOn,uBaked,uOpen;
#ifdef SIM
in vec2 vR; uniform float uFlat;
#endif
#ifdef LEA
uniform sampler2D tLea; uniform vec2 uLea;
#endif
#ifdef MAT
uniform sampler2D tMat; uniform vec4 uMat; uniform vec3 uM0,uM1; uniform float uMT;
float matSd(vec2 q){ // straight side to the dealer, round side to the players
  float a=uMat.z,h=uMat.w; vec2 p=vec2(abs(q.x),q.y); float r=.016; float R=(a*a+h*h*1.0)/(2.*h)*1.02; float arc=length(vec2(p.x,p.y+(h-R)*1.-h*.5+0.))-R; vec2 b=vec2(p.x-a,-(p.y+h*.5)); float top=p.y-h*.5; vec2 e=vec2(max(arc,p.x-a),top)+r; return length(max(e,0.))+min(max(e.x,e.y),0.)-r; }
#endif
#ifdef MAT
// length along the seam, so every stitch is as long as the next one
float seam(vec2 q){ float a=uMat.z,h=uMat.w,r=.016,R=(a*a+h*h)/(2.*h)*1.02; vec2 p=vec2(abs(q.x),q.y),c=vec2(0.,R-h*.5); vec2 k=p-vec2(a-r,h*.5-r); if(k.x>0.&&k.y>0.)return a-r+atan(k.x,k.y)*r; if(p.y-h*.5>p.x-a&&k.y>0.)return p.x; if(length(p-c)-R>p.x-a)return atan(p.x,c.y-p.y)*R; return h*.5-p.y; }
#endif
void main(){
  vec3 V=normalize(uCam-vP); vec2 p=vP.xy; vec3 N=vec3(0.,0.,1.);
#ifdef SIM
  vec2 t=vR; if(abs(t.x)>.6595||t.y>.6195)discard; vec2 cq=abs(vec2(t.x,t.y-.32))-vec2(.36,0.); if(cq.x>0.&&t.y>.32&&length(vec2(cq.x,t.y-.32))>.30)discard; if(uFlat>0.){fragColor=vec4(0.,0.,0.,uFlat);return;} N=normalize(vN); if(!gl_FrontFacing)N=-N; if(dot(N,V)<0.)N=-N;
#else
  vec2 t=p+uOff;
#endif
  float NV=sat(dot(N,V));
#ifdef LEA
  if(t.y<uLea.x){ // padded arm rest: the table ends here
    float d=uLea.x-t.y; float r=.017; float e=clamp(1.-d/r,0.,1.); vec2 l=texture(tLea,t*12.5).rg*2.-1.; float hgt=texture(tLea,t*12.5).b; float sag=vnoise(vec2(t.x*9.,d*16.))-.5; vec3 Nl=normalize(vec3(l*.42+vec2(sag*.05,sag*.03),1.)); float st=d-.0245; float gr=exp(-st*st/(.0000032)); Nl=normalize(Nl+vec3(0.,e*e*2.4-st*gr*900.*.35,0.)); 
    float th=smoothstep(.00062,.00040,abs(st))*smoothstep(.36,.44,abs(fract(t.x/.0052)-.5)*-1.+.86); vec3 a=vec3(.0095,.0050,.0125)*(.7+.6*hgt); vec2 fu=vec2((t.x-uSheet.x)*uSheet.z,(uSheet.y-t.y)*uSheet.w); float fo=0.,fc=0.; if(uSheetOn>0.&&fu.y<1.){fo=texture(tSheet,fu).r;fc=step(.5,texture(tInk,fu).r);} vec3 E=(lit(vec3(p,0.),normalize(vec3(Nl.xy,1.4)),-1.)+ambient(Nl)*1.2)*(1.-.6*gr)*mix(1.,.25,smoothstep(.0035,0.,d)); a=mix(a,vec3(.46,.30,.11),th); vec3 R=reflect(-V,Nl); float F=fresnel(.05,dot(Nl,V)); vec3 c=a*E+F*(studio(vP,R,.36)+soft(vP,Nl,V,.40)*.52)*(.45+.6*hgt)*(1.-th); c=mix(c,mix(uInk*1.05,uCream*.92,fc)*E*(.80+.25*hgt),fo); OUTPUT(c,a,E); return; }
#endif
  float f=fbm(t*vec2(3.2,1.8)+3.7); vec3 col=mix(uC0,uC1,clamp((f-.28)/.47,0.,1.)*.57+.05);
  vec4 wv=texture(tWeave,t*25.); col*=.78+.44*wv.r;
  vec2 pu=(t-uPrint.xy)*uPrint.zw; float ink=0.,cr=0.; if(uPrint.z>0.&&pu.x>0.&&pu.x<1.&&pu.y>0.&&pu.y<1.)ink=texture(tPrint,vec2(pu.x,1.-pu.y)).r;
  vec2 su=vec2((t.x-uSheet.x)*uSheet.z,(uSheet.y-t.y)*uSheet.w); if(uSheetOn>0.&&su.x>0.&&su.x<1.&&su.y>0.&&su.y<1.){float k=texture(tSheet,su).r;if(k>.003){cr=step(.5,texture(tInk,su).r);ink=max(ink,k);}}
  float mx=1.; vec3 mN=vec3(0.);
#ifdef MAT
  { vec2 q=t-uMat.xy; float d=matSd(q); if(d<.012){ float aa=fwidth(d)+1e-5; float in_=smoothstep(aa,-aa,d); mx*=1.-.55*smoothstep(.010,0.,d+.001*0.)*(1.-in_);        // it casts a thin shadow
      float rl=.0165-.007*uMT,fr=mix(-uMat.z-.03,uMat.z+.03,uMT); float w=(q.x-fr)/rl; vec3 mc=q.x<fr?uM1:uM0; if(uMT>=1.)mc=uM1; vec3 m2=mc*(.80+.40*wv.r); float st=smoothstep(.0007,.0003,abs(abs(d+.0052)-.0000))*step(.35,fract(seam(q)/.0042+.675)); m2=mix(m2,vec3(.75,.50,.16),st*.9);
      vec2 mu=vec2(q.x/(2.*uMat.z)+.5,.5-q.y/uMat.w); float k=(uMT>=1.||q.x<fr)?texture(tMat,mu).r:0.; col=mix(col,m2,in_); ink=mix(ink,k*in_,in_); cr*=1.-in_; float edge=smoothstep(0.,-.0016,d)*1.; mN.xy+=-normalize(q+1e-5)*(1.-edge)*in_*.5;
      if(uMT>0.&&uMT<1.&&d<0.){ if(abs(w)<1.){ col=uM1*.62*(.80+.40*wv.r); ink=0.; mN.x+=w*1.6; mx*=1.-.55*w*w*w*w; } else mx*=1.-.60*exp(-(abs(w)-1.)*(w>0.?2.6:5.)); } } }
#endif
  ink*=mix(mix(.70,1.,smoothstep(.22,.5,wv.g)),1.,cr*.6);
  // light: baked round the wheel, from the travelling lamps everywhere else
  N=normalize(N+mN); float near=uBaked*smoothstep(1.02,.62,length(p*vec2(.86,1.)))*mix(1.,mix(1.,smoothstep(.62,.47,length(p)),smoothstep(-.12,.14,p.y)),uOpen); vec3 E=vec3(0.); float ao=nearDark(p,vP.z,-1.);
  if(near<1.)E+=(lit(vec3(p,vP.z),N,-1.)+ambient(N)*1.3)*ao*(1.-near);
  if(near>0.){vec3 e=texture(tEc,(p-uEcR.xy)*uEcR.zw).rgb;E+=e*e*5.*uPow*near*mix(1.,reach(vec3(p,0.),0,-1.),.55);}
#ifdef SIM
  { vec3 L=normalize(vec3(-.45,.55,.72)); float k=clamp(.30+.70*dot(N,L)/L.z,.12,1.7); E*=mix(k,1.,smoothstep(.0,1.,near)*.0+.12); E*=mix(.50,1.,smoothstep(.15,.9,N.z)); if(!gl_FrontFacing)col*=.72; }
#endif
  E*=mx; float g=1.-NV; vec3 c=col*E*(1.-.16*g); c+=vec3(.62,.47,.78)*E*(.040*g*g+.010)*(.7+.6*wv.b);          // nap catches light at a slant
  if(ink>0.){vec3 R=reflect(-V,normalize(vec3((wv.rb-.5)*.22,1.))); vec3 s=studio(vP,R,.45)+soft(vP,N,V,.45)*.6; vec3 k=mix(uInk*(E*.86+s*.35),uCream*E,cr); c=mix(c,k,ink);}
  OUTPUT(c,mix(col,uInk,ink),E);
}`;
const LEATHER = /* glsl */`
uniform sampler2D tLea;
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); vec3 R=reflect(-V,N); float F=fresnel(.045,dot(N,V)); vec3 E=lampDiffuse(vP,N,0.)+ambient(N);
  vec3 L=world(vP+N*.001,R,.30); vec3 c=vec3(.010,.0085,.011)*E*(1.-F)+L*F*.9; OUTPUT(c,vec3(.010),E);
}`;
const SKY = /* glsl */`
uniform sampler2D tBack; uniform vec3 uEye; uniform float uDim; uniform int uBl;
void main(){ vec3 d=normalize(vP-uCam); vec3 q=uCam-uEye; float R=7.; float b=dot(q,d),c0=dot(q,q)-R*R; vec3 e=normalize(q+d*(-b+sqrt(max(b*b-c0,0.)))); float B=float(uBl); vec2 S=vec2(textureSize(tBack,uBl)),x=eqUV(e)*S+(vec2(hash12(gl_FragCoord.xy),hash12(gl_FragCoord.yx+7.))-.5)*(uBl>0?.10:.55)-.5,f=fract(x); x-=f; vec2 w0=(1.-f)*(1.-f)*(1.-f)/6.,w1=(4.-6.*f*f+3.*f*f*f)/6.,w3=f*f*f/6.,w2=1.-w0-w1-w3,g0=w0+w1,g1=w2+w3,h0=(x-.5+w1/g0)/S,h1=(x+1.5+w3/g1)/S; vec3 k=(textureLod(tBack,h0,B).rgb*g0.x+textureLod(tBack,vec2(h1.x,h0.y),B).rgb*g1.x)*g0.y+(textureLod(tBack,vec2(h0.x,h1.y),B).rgb*g0.x+textureLod(tBack,h1,B).rgb*g1.x)*g1.y; vec3 c=decEnv(k)*uDim; OUTPUT(c,c,vec3(1.)); }`;
export const PARTS = { WOOD, LACQ, BRASS, NUM, BALL, CLOTH, LEATHER, SKY, SHADE, METAL };
export function mat(U, frag, def = {}, uni = {}, opt = {}) {
  const uniforms = { ...U }; for (const k in uni) uniforms[k] = { value: uni[k] };
  return new ShaderMaterial({ glslVersion: GLSL3, uniforms, defines: def, vertexShader: VERT, fragmentShader: CORE + (opt.head === false ? '' : HEAD) + frag, side: opt.side ?? FrontSide, ...(opt.mat || {}) });
}
export { HEAD };
