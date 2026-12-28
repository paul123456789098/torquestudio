import {THROW} from './shaders.js';
// shared: what the lantern sees around itself, with its own light in it
export const ENV_F=`in vec2 v; out vec4 o; uniform sampler2D tPrac,tAmb,tWd,tWi; uniform vec2 dPrac,dAmb,dWd,dWi; uniform vec4 uK; uniform float uCamAz;
${THROW}
vec3 dec(vec3 c,vec2 d){ return (exp2(c*d.y)-1.)/d.x; }
void main(){ float az=(v.x-.5)*6.2831853,el=(.5-v.y)*3.14159265; vec3 q=vec3(sin(az)*cos(el),cos(az)*cos(el),sin(el)); float a; vec3 g=gate(q*9.,a)*uPic;
  vec3 c=dec(texture(tAmb,v).rgb,dAmb)*uK.x+dec(texture(tPrac,v).rgb,dPrac)*uK.y+uK.z*(dec(texture(tWd,v).rgb,dWd)*(g+uAvg*uLeak*.8)+dec(texture(tWi,v).rgb,dWi)*uAvg*(uPic*.09+uLeak*.7)); c*=1.+1.1*smoothstep(.40,.95,q.z); float la=dot(c,vec3(.2126,.7152,.0722)); c=mix(vec3(la),c,mix(.86,1.,smoothstep(.0,-.5,q.z)+smoothstep(.02,.2,la))); vec3 k1=normalize(vec3(sin(uCamAz-.75),cos(uCamAz-.75),.85)),k2=normalize(vec3(sin(uCamAz+.95),cos(uCamAz+.95),.35)); c+=uK.y*(vec3(1.,.72,.44)*.20*smoothstep(.80,.97,dot(q,k1))+vec3(1.,.70,.46)*.075*smoothstep(.62,.98,dot(q,k2))); o=vec4(min(c,vec3(60.)),1.); }`;
export const BLUR_F=`in vec2 v; out vec4 o; uniform sampler2D t0; uniform float uLod; uniform vec2 uPx; void main(){ vec3 s=vec3(0.); float w=0.; float el=(.5-v.y)*3.14159265; float sx=1./max(cos(el),.12); for(int y=-3;y<=3;y++) for(int x=-3;x<=3;x++){ float k=exp(-float(x*x+y*y)*.18); s+=textureLod(t0,v+vec2(float(x)*sx,float(y))*uPx,uLod).rgb*k; w+=k; } o=vec4(s/w,1.); }`;
export const LAN_V=`
layout(location=0) in vec3 aP; layout(location=1) in float aM; layout(location=2) in vec4 aN; layout(location=3) in vec4 aA;
uniform vec3 uLo,uHi; uniform mat4 uW2,uVP; uniform mat4 uToL; out vec3 vP,vN,vO,vL; flat out int vM; out vec2 vA; out float vE;
void main(){ vec3 p=uLo+aP*(uHi-uLo); vO=p; vM=int(aM+.5); vA=vec2(aA.x,aA.y*aA.y); vE=aA.z; vec4 w=uW2*vec4(p,1.); vP=w.xyz; vN=mat3(uW2)*aN.xyz; vL=(uToL*w).xyz; gl_Position=uVP*w; }`;
// the drums as light: a ray meets the lit cylinder
const DRUM=`
uniform vec3 uCam; uniform sampler2D tEnv; uniform float uEnvE,uReel,uSat; uniform mat3 uRotL;
const float AXZ=__AX__,RR=__RR__,DW=__DW__,DG=__DG__;
vec3 skin(vec3 p,float lod){                          // p in lantern space, on the drum
  float X=(p.x+1.5*DW+DG)/(DW+DG); int col=int(clamp(X,0.,2.99)); float fx=(X-float(col))*(DW+DG)/DW; if(fx<.045||fx>.955) return vec3(0.); fx=(fx-.045)/.91;
  float ph=atan(p.z-AXZ,-p.y); float y=.5-ph/1.5707963; float S=uS[col],v=uVel[col],b=floor(S); vec3 s=vec3(0.); int n=abs(v)>.004?9:1;
  for(int i=0;i<n;i++){ float w=y-S+(n>1?(float(i)+.5)/float(n)-.5:0.)*v; float k=-floor(w); float f=fract(w); int id=idAt(col,int(k-b)+1); if(id>=8) id=0; float yy=(f-.018)/.964; float e=smoothstep(0.,.004,yy)*smoothstep(1.,.996,yy); if(id>=0) s+=lin(textureLod(tArt,vec3((float(col)+fx)/3.,clamp(yy,0.,1.),float(id)),lod+(n>1?1.:0.)).rgb)*e; }
  s/=float(n); float l=dot(s,vec3(.2126,.7152,.0722)); s=max(mix(vec3(l),s,uSat),0.); return s*uReel*(.74+.42*pow(max(cos(ph),0.),1.5)); }
vec3 env(vec3 r,float rough){ return textureLod(tEnv,vec2(atan(r.x,r.y)*.15915494+.5,.5-asin(clamp(r.z,-1.,1.))*.31830989),rough).rgb*uEnvE; }
// what a mirror ray from the lantern itself meets: drums first
vec4 meet(vec3 p,vec3 d,float rough){ float A=d.y*d.y+d.z*d.z; vec2 o=vec2(p.y,p.z-AXZ); float B=dot(o,d.yz),C=dot(o,o)-RR*RR; float D=B*B-A*C; if(D<=0.||A<1e-6) return vec4(0.); float t=(-B-sqrt(D))/A; if(t<.004) return vec4(0.); vec3 h=p+d*t; float w=1.5*DW+DG; float e=smoothstep(w+.01+rough*t*.5,w-.004-rough*t*.5,abs(h.x)); return vec4(e<=0.?vec3(0.):skin(vec3(clamp(h.x,-w,w),h.y,h.z),clamp(log2(1.+rough*rough*t*2200.),0.,8.)),e); }
`;
export const LAN_F=`in vec3 vP,vN,vO,vL; flat in int vM; in vec2 vA; in float vE; out vec4 o; uniform sampler2D tIron,tRain,tStone; uniform float uWet,uInner,uAO,uOut,uGlow; uniform vec3 uInC; uniform mat3 uRotW;
${THROW}
${DRUM}
vec3 tri(sampler2D t,vec3 p,vec3 n,float s,out vec3 bump){ vec3 w=pow(abs(n),vec3(5.)); w/=w.x+w.y+w.z; vec3 a=texture(t,p.yz*s).xyz,b=texture(t,p.xz*s+.37).xyz,c=texture(t,p.xy*s+.71).xyz; bump=vec3(0.,a.xy*2.-1.)*w.x+vec3(b.x*2.-1.,0.,b.y*2.-1.)*w.y+vec3(c.xy*2.-1.,0.)*w.z; return vec3(a.z*w.x+b.z*w.y+c.z*w.z,0.,0.); }
vec3 nz(vec3 v){ float l=dot(v,v); return l>1e-10?v*inversesqrt(l):vec3(0.,0.,1.); }
void main(){ vec2 vAc=clamp(vA,0.,1.); float vEc=clamp(vE,0.,1.); /* at the rim of a triangle these run past their ends */ vec3 Ng=nz(vN)*(gl_FrontFacing?1.:-1.); vec3 V=normalize(uCam-vP); vec3 nO=normalize(uRotL*Ng); vec3 b1,b2,b3; float grain=tri(tIron,vO,nO,3.4,b1).x, slow=tri(tIron,vO.zxy,nO.zxy,.85,b3).x; b3=b3.yzx; float rn=tri(tRain,vO,nO,3.3,b2).x;
  vec3 base; float rough,metal=0.,f0=.045,ku=.0,ks=0.; float ao=mix(1.,vAc.x,uAO), inn=vAc.y*uInner; float wet=uWet; float edge=smoothstep(.40,.85,vEc+(grain-.5)*.6);
  if(vM==0){ base=mix(vec3(.0125,.0135,.0130)*mix(1.,1.8,slow),vec3(.16,.125,.095),edge*.75); rough=mix(mix(.17,.33,slow*.6+grain*.4),.42,edge); metal=edge*.6; ku=.045; ks=.085; }
  else if(vM==1){ float d=clamp(smoothstep(.62,.95,grain)*.18+(1.-ao)*.38,0.,1.)*(1.-.7*edge); base=mix(vec3(.90,.61,.25),vec3(.24,.115,.035),d); rough=mix(.13,.40,d)+.05*slow; metal=1.; ku=.018; ks=.03; wet*=.35; }
  else if(vM==2){ base=vec3(.62,.62,.64); rough=.13+.07*slow; metal=1.; ku=.010; ks=.02; wet*=.3; }
  else if(vM==3){ base=vec3(.33,.0035,.008); rough=.07; f0=.05; wet*=.12; }
  else if(vM==4){ // the stone foot: nine wedges with worn joints, wet in places
    float rr=length(vO.xy),an=atan(vO.y,vO.x),tw=smoothstep(.35,.75,nO.z); vec2 g1=vec2((vO.x*dFdx(vO.y)-vO.y*dFdx(vO.x))/(rr*rr)*.95493,dFdx(vO.z)*1.6464),g2=vec2((vO.x*dFdy(vO.y)-vO.y*dFdy(vO.x))/(rr*rr)*.95493,dFdy(vO.z)*1.6464);
    float wa=an*1.4323945+.35,wf=fract(wa),wi=floor(wa); wi=wi>4.?wi-9.:wi; float dj=min(wf,1.-wf)/1.4323945*rr; vec2 sh=vec2(fract(wi*.37),fract(wi*.71));
    vec3 st=mix(textureGrad(tStone,vec2(an*.95493,vO.z*1.6464)+sh,g1,g2).rgb,texture(tStone,vO.xy*1.65+sh).rgb,tw); float sg=dot(lin(st),vec3(.33)), lo_=texture(tIron,vO.xy*.62+sh*.5).z, fine=texture(tStone,vO.xy*5.1).g;
    float jt=1.-smoothstep(.0022,.0060,dj), damp=smoothstep(.40,.62,lo_)*tw; base=vec3(.37,.335,.30)*(.02+pow(max(sg,.0),1.6)*3.3)*(.80+.40*fract(wi*.618+.2))*(.82+.36*fine); base*=mix(1.,.46,damp); base=mix(base,vec3(.030,.026,.022),jt*.92); float ft=smoothstep(.43,.265,rr)*tw; base=mix(base,vec3(.050,.026,.014),ft*.72); base*=1.+.55*smoothstep(.505,.548,rr)*smoothstep(-.05,-.012,vO.z)*(1.-damp);
    rough=mix(.62,.20,damp)*(1.-.25*ft); f0=mix(.035,.028,damp); ku=mix(.30,.07,damp); wet*=.10+.25*damp; ao=mix(smoothstep(-.34,-.10,vO.z),mix(.22,1.,smoothstep(.262,.41,rr)),tw)*(1.-.55*jt); vec2 tg=vec2(-sin(an),cos(an))*(wf<.5?-1.:1.); nO=normalize(nO+vec3(tg,0.)*(1.-smoothstep(.003,.0125,dj))*.75); }
  else if(vM==5){ base=vec3(.24,.19,.14); rough=.5; wet=0.; }
  else { float gv=clamp(dot(Ng,V),0.,1.); o=vec4(mix(vec3(1.,.42,.10),vec3(1.,.72,.38),gv)*uReel*uGlow*(.35+.65*gv*gv),1.); o.rgb/=1.+max(o.r,max(o.g,o.b)); o.a=1.; return; }
  float up=smoothstep(-.05,.45,nO.z); wet*=up*smoothstep(.25,.6,ao); vec3 Nb=normalize(nO+b1*ku+b3*ks); float bead=smoothstep(.42,.62,rn)*wet; Nb=normalize(mix(Nb,normalize(nO+b2*1.7),bead)); rough=mix(rough,.035,bead); if(metal<.5) f0=mix(f0,.05,bead);
  vec3 N=normalize(uRotW*Nb); vec3 R=reflect(-V,N); float nv=clamp(dot(N,V),.02,1.); vec3 F0=mix(vec3(f0),base,metal); vec3 F=F0+(max(vec3(1.-rough),F0)-F0)*pow(1.-nv,5.);
  float occ=clamp(pow(nv+ao,exp2(-12.*rough-1.))-1.+ao,0.,1.); vec3 sp=env(R,rough*6.2)*occ*(1.-uOut);
  vec4 m=meet(vL,normalize(uRotL*R),rough); sp=mix(sp,m.rgb,m.a*smoothstep(0.,.12,max(inn*4.,.0)+step(vM==3?0.:1.,0.)));
  vec3 avg=uInC*uReel*1.1; vec3 di=env(N,7.)*ao*(1.-uOut)+avg*inn*3.2; vec3 c=max(base*(1.-metal)*di*(1.-F)+sp*F+avg*inn*F*mix(rough*3.,1.9,metal),0.);
  float k=max(c.r,max(c.g,c.b)); o=vec4(c/(1.+k),1.); }`;
export const SKIN_V=`layout(location=0) in vec2 aP; uniform mat4 uW2,uVP; uniform float uCol,uOpen; uniform vec3 uOff; out vec3 vP,vN,vQ; const float AXZ=__AX__,RR=__RR__,DW=__DW__,DG=__DG__;
void main(){ float a=aP.y*6.2831853; vec3 n=vec3(0.,-cos(a),sin(a)); vec3 p=vec3((uCol-1.)*(DW+DG)+(aP.x-.5)*mix(DW-.017,DW+DG-.0016,uOpen),n.y*RR,AXZ+n.z*RR); vQ=p; vec4 w=uW2*vec4(p+uOff,1.); vP=w.xyz; vN=mat3(uW2)*n; gl_Position=uVP*w; }`;
export const SKIN_F=`in vec3 vP,vN,vQ; out vec4 o; uniform float uOut;
${THROW}
${DRUM}
void main(){ vec3 V=normalize(uCam-vP); bool fr=gl_FrontFacing; vec3 N=normalize(vN)*(fr?1.:-1.); vec2 px=fwidth(vQ.xz); float lod=clamp(log2(max(length(fwidth(vQ))*960./.594,.01)),0.,5.); vec3 c=skin(vQ,max(0.,lod-.35)); if(!fr) c=c*.55+uAvg*.10; c*=1.-uOut; vec3 R=reflect(-V,N); float nv=clamp(dot(N,V),0.,1.); float F=.04+.96*pow(1.-nv,5.); if(fr) c=c*(1.-F)+env(R,.9)*F*.8; float k=max(c.r,max(c.g,c.b)); o=vec4(c/(1.+k),1.); }`;
export const GLASS_V=`layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec2 aT; uniform mat4 uW2,uVP; out vec3 vP,vN,vL; out vec2 vT; void main(){ vL=aP; vec4 w=uW2*vec4(aP,1.); vP=w.xyz; vN=mat3(uW2)*aN; vT=aT; gl_Position=uVP*w; }`;
export const GLASS_F=`in vec3 vP,vN,vL; in vec2 vT; out vec4 o; uniform sampler2D tRain; uniform float uOut; uniform mat3 uRotW;
${THROW}
${DRUM}
void main(){ vec3 V=normalize(uCam-vP); vec3 N=normalize(vN); float s=dot(N,V)<0.?-1.:1.; N*=s; vec3 up=vec3(0.,0.,1.),tx=normalize(cross(up,N)); vec3 rn=texture(tRain,vT*2.7).xyz; float ph=vT.y/.745, kp=max(smoothstep(.70,.98,ph),smoothstep(.20,.02,ph)); float th=mix(.90,.52,kp); float bead=smoothstep(th,th+.08,rn.z); vec3 Nb=normalize(N+(tx*(rn.x*2.-1.)-up*(rn.y*2.-1.))*1.5*bead);
  vec3 R=reflect(-V,Nb); float nv=clamp(dot(Nb,V),0.,1.); float F=.045+.955*pow(1.-nv,5.); vec3 c=env(R,bead>.1?.3:.55)*F*(1.-uOut); float a=F;
  if(bead>.02){ vec3 T=refract(-V,Nb,.75); vec4 m=meet(vL,normalize(uRotL*T),.02); vec3 t=mix(env(T,1.2),m.rgb*1.25,m.a); c+=t*bead*.42*(1.-F); a=mix(a,1.,bead*.60); }
  float k=max(c.r,max(c.g,c.b)); o=vec4(c/(1.+k),a); }`;
