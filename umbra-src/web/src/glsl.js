// shared shader code: one lighting model for everything on the page. World unit = 100 mm.
export const COMMON=/*glsl*/`
precision highp float; precision highp int; precision highp sampler2D; precision highp samplerCube;
#define PI 3.14159265359
#define sat(x) clamp(x,0.,1.)
float sq(float x){return x*x;}
float ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
vec2 vogel(int i,float n,float phi){float r=sqrt((float(i)+.5)/n),t=float(i)*2.399963229728653+phi;return vec2(cos(t),sin(t))*r;}
vec3 oct(vec2 e){vec3 v=vec3(e,1.-abs(e.x)-abs(e.y));if(v.z<0.)v.xy=(1.-abs(v.yx))*vec2(v.x>=0.?1.:-1.,v.y>=0.?1.:-1.);return normalize(v);}
`;
// ---- the step: how the shoe gives under load. p in mm, z up, road at 0
export const DEFORM=/*glsl*/`
uniform vec4 uStep;   // mm of give, centre of pressure x, width, toe bend
uniform vec4 uSole;   // flatten 0..1, spare
#ifdef BEND
uniform vec4 uBend; uniform vec2 uSpan; // amplitude of the first three shapes, where the plate starts, 1/length
#endif
float soleB(float x){ // underside on the centre line
  float h=max(0.,(62.-x))/62., t=max(0.,x-206.)/99.;
  return 40.*pow(h,2.55)+57.*pow(t,2.05)+3.0*exp(-sq((x-136.)/20.));
}
float footH(float x){ return mix(41.,34.,smoothstep(40.,190.,x))+max(0.,x-200.)*.19; }
vec3 deform(vec3 p){
#ifdef BEND
  float X=(p.x-uSpan.x)*uSpan.y*PI; p.z+=uBend.x*sin(X)+uBend.y*sin(2.*X)+uBend.z*sin(3.*X); return p;
#else
  float g=uStep.x*exp(-sq((p.x-uStep.y)/uStep.z));
  float b=soleB(p.x), top=footH(p.x), f=sat((p.z-b)/(top-b));
  float s=f*(1.+.35*(1.-f));                              // lower layers give a little more
  float dz=g*min(s,1.);
  float fl=uSole.x*exp(-sq((p.x-uStep.y)/(uStep.z*1.1)))*min(b,9.)*(1.-f);
  float bl=g*.30*4.*f*(1.-f)*step(p.z,top+20.);
  p.y+=sign(p.y)*bl*smoothstep(4.,40.,abs(p.y));
  p.z-=dz+fl;
  float t=max(0.,p.x-196.); float a=uStep.w*t*.01; p.z+=a*t*.5; p.x-=a*(p.z-14.)*.55*sat(t*.05);
  return p;
#endif
}
`;
export const SHADOW=/*glsl*/`
uniform sampler2D uSD; uniform mat4 uSM; uniform vec4 uSP; // 1/size, light radius in uv per unit depth, bias, strength
uniform vec4 uJit; // frame jitter: phase, taps scale
uniform sampler2D uTD; uniform mat4 uTM; uniform vec4 uTP;
float pcss(sampler2D D,mat4 M,vec4 P,vec3 W,vec3 N,int nb,int np){
  if(P.w<.001) return 1.; if(uJit.z<.5){ nb=min(nb,3); np=min(np,6); }
  vec3 c=(M*vec4(W+N*P.z,1.)).xyz*.5+.5;
  if(any(lessThan(c.xy,vec2(.002)))||any(greaterThan(c.xy,vec2(.998)))||c.z>1.) return 1.;
  float phi=(ign(gl_FragCoord.xy)+uJit.x)*6.2831853, sb=0., nbk=0., R=P.y*.42;
  for(int i=0;i<nb;i++){ float d=textureLod(D,c.xy+vogel(i,float(nb),phi)*R,0.).r; if(d<c.z-.0009){sb+=d;nbk+=1.;} }
  if(nbk<.5) return 1.;
  float pen=max((c.z-sb/nbk)*P.y,P.x*1.2), s=0.;
  for(int i=0;i<np;i++){ float d=textureLod(D,c.xy+vogel(i,float(np),phi+1.7)*pen,0.).r; s+=step(c.z-.0009-pen*.05,d); }
  return mix(1.,s/float(np),P.w);
}
`;
// ---- lighting: one soft key with a real shadow, everything else comes from the studio cube
export const LIGHT=/*glsl*/`
uniform samplerCube uEnv, uEnvB; uniform float uEnvMix, uEnvI; uniform mat3 uEnvR;
uniform vec3 uKeyDir, uKeyCol; uniform float uKeySize;
uniform vec3 uRimDir, uRimCol; uniform vec3 uLampPos, uLampCol; // small lamp (section with the light inside)
#define LODMAX 5.
float r2lod(float r){ return r<.4? r*5. : 2.+ (r-.4)*5.; }
vec3 envS(vec3 d,float r){ d=uEnvR*d; float l=clamp(R2MIP(r),0.,ELOD); return mix(textureLod(uEnv,d,l).rgb,textureLod(uEnvB,d,l).rgb,uEnvMix)*uEnvI; }
vec3 envD(vec3 n){ n=uEnvR*n; return mix(textureLod(uEnv,n,ELOD).rgb,textureLod(uEnvB,n,ELOD).rgb,uEnvMix)*uEnvI; }
struct Surf{ vec3 alb; vec3 f0; float rough; vec3 n; vec3 gn; float ao; float cc; float ccr; vec3 ccn; vec3 sheen; float shr; vec3 sss; float thin; vec3 em; float an; vec3 at; float cav; };
vec2 dfg(float nv,float r){ vec4 c0=vec4(-1.,-.0275,-.572,.022),c1=vec4(1.,.0425,1.04,-.04); vec4 k=r*c0+c1; float a=min(k.x*k.x,exp2(-9.28*nv))*k.x+k.y; return vec2(-1.04,1.04)*a+k.zw; }
float dGGX(float nh,float a){ float a2=a*a,d=(nh*a2-nh)*nh+1.; return a2/(PI*d*d+1e-7); }
float vSm(float nl,float nv,float a){ float a2=a*a; return .5/(nl*sqrt(nv*nv*(1.-a2)+a2)+nv*sqrt(nl*nl*(1.-a2)+a2)+1e-5); }
float so(float nv,float ao,float r){ return sat(pow(nv+ao,exp2(-16.*r-1.))-1.+ao); }
vec3 mb(float ao,vec3 a){ return max(vec3(ao),((ao*(2.0404*a-.3324)+(-4.7951*a+.6417))*ao+(2.7552*a+.6903))*ao); }
vec3 direct(Surf s,vec3 V,vec3 L,vec3 col,float sh,float size){
  vec3 N=s.n,H=normalize(L+V); float nl=dot(N,L),nv=max(dot(N,V),1e-3),nh=sat(dot(N,H)),vh=sat(dot(V,H)),c=sat(nl);
  float a=sat(s.rough*s.rough+size*.45); vec3 F=s.f0+(1.-s.f0)*pow(1.-vh,5.); vec3 o=vec3(0.);
  float spec;
  if(s.an>0.){ vec3 T=s.at,B=cross(N,T); float at=max(a*(1.+s.an*2.6),.002),ab=max(a*(1.-s.an*.9),.01),th=dot(T,H),bh=dot(B,H); float d=sq(th/at)+sq(bh/ab)+nh*nh; spec=1./(PI*at*ab*d*d)*vSm(c,nv,a)*sq(s.rough*s.rough/a); }
  else spec=dGGX(nh,a)*vSm(c,nv,a)*sq(s.rough*s.rough/a+.0)*1.;
  // light that enters and comes back out next to where it went in: softer terminator, warm edge
  vec3 w=s.sss*.55; vec3 wrap=sat((nl+w)/(sq3(1.+w))); vec3 dif=mix(vec3(c),wrap,step(.001,s.sss.r));
  float back=pow(sat(dot(V,-normalize(L+N*.45))),3.)*(1.-s.thin); vec3 shs=mix(vec3(sh),vec3(sqrt(sh)),s.sss*.6);
  o+=s.alb/PI*(1.-F)*dif*shs+F*spec*c*sh;
  o+=s.alb*s.sss*back*.32*mix(.35,1.,sh);
  if(s.shr>0.){ float ia=1./s.shr; float d=(2.+ia)*pow(1.-nh*nh,ia*.5)/(2.*PI); o+=s.sheen*d/(4.*(c+nv-c*nv)+1e-4)*c*sh; }
  o*=col;
  if(s.cc>0.){ float cn=sat(dot(s.ccn,L)),ch=sat(dot(s.ccn,H)),cv=max(dot(s.ccn,V),1e-3),ca=sat(s.ccr*s.ccr+size*.5); float f=(.04+.96*pow(1.-vh,5.))*s.cc; o=o*(1.-f)+col*f*dGGX(ch,ca)*vSm(cn,cv,ca)*cn*sh*sq(s.ccr*s.ccr/ca+.12); }
  return o;
}
vec3 ambient(Surf s,vec3 V){
  float nv=max(dot(s.n,V),1e-3); vec2 ab=dfg(nv,s.rough); vec3 n=s.n;
  if(s.an>0.){ vec3 B=cross(s.n,s.at); vec3 t=cross(B,V); vec3 bn=normalize(cross(t,B)); n=normalize(mix(s.n,bn,s.an*(1.-s.rough)*.9)); }
  vec3 R=reflect(-V,n); R=normalize(mix(R,s.n,s.rough*s.rough*s.rough*s.rough)); float hz=sat(1.+1.3*dot(R,s.gn)); hz*=hz;
  float oc=s.ao*s.cav; vec3 E=envD(s.n); vec3 Es=envS(R,s.rough);
  vec3 d=E*s.alb*(1.-(s.f0*ab.x+ab.y))*mb(oc,s.alb);
  d+=s.sss.r*s.alb*envD(-V*.6-s.n*.4)*(1.-s.thin)*.38*s.ao;
  vec3 o=d+Es*(s.f0*ab.x+ab.y)*so(nv,oc,s.rough)*hz;
  if(s.shr>0.) o+=s.sheen*E*.32*pow(1.-nv,2.5)*oc;
  if(s.cc>0.){ float cv=max(dot(s.ccn,V),1e-3); float f=(.04+.96*pow(1.-cv,5.))*s.cc; vec3 cr=reflect(-V,s.ccn); float h2=sat(1.+1.3*dot(cr,s.gn)); o=o*(1.-f)+envS(cr,s.ccr)*f*so(cv,s.ao,s.ccr)*h2*h2; }
  return o;
}
`.replace('sq3(1.+w)','(1.+w)*(1.+w)*.5+.5*(1.+w)');
