// one lighting model for every paper body: soft cones traced through the stack of sheets
export const HEAD=/*glsl*/`precision highp float;precision highp int;precision highp sampler2D;precision highp sampler2DArray;
#define PI 3.14159265
`;
export const TOOLS=/*glsl*/`
float h11(float p){p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);}
float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h11(i),h11(i+1.),f);}
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){return .5*n2(p)+.27*n2(p*2.03+7.1)+.15*n2(p*4.1+3.3)+.08*n2(p*8.3+1.7);}
vec3 agx(vec3 c){const mat3 S=mat3(.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956),T=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187);
  const mat3 A=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859),B=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);
  c=A*(S*c);c=clamp((log2(max(c,1e-10))+12.47393)/16.500009,0.,1.);vec3 x2=c*c,x4=x2*x2;c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232;return clamp(T*pow(max(vec3(0.),B*c),vec3(2.2)),0.,1.);}
vec3 srgb(vec3 c){return mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));}
vec3 lin(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));}
`;
export const TABLE=/*glsl*/`
uniform sampler2D uTab;   // per level. 0: y,dx,dz,present  1: angle,tint,layer,mark  2: thickness,board,book,hash  3: glow,open,-,-
uniform sampler2D uInv;   // height -> level
uniform vec2 uYr; uniform float uNL;
`;
export const LIGHT=/*glsl*/`
uniform sampler2DArray uSdf; uniform vec2 uSR; uniform mat3 uToL; uniform vec3 uPos;   // field half size + range; world -> body
uniform vec3 uKeyD,uKeyC,uFillD,uFillC,uFrontD,uFrontC,uRingC,uSkyC,uHorC,uFloorC,uRingP; uniform float uRingR,uKeyT,uQ; uniform vec3 uRingU,uRingV; uniform vec4 uGnd; // uGnd: height of the table under the body, its light
float sdL(int l,vec2 q){ if(l<0||l>=int(uNL))return uSR.y; vec4 a=texelFetch(uTab,ivec2(l,0),0); if(a.w<.5)return uSR.y; vec4 b=texelFetch(uTab,ivec2(l,1),0); q-=a.yz; float c=cos(b.x),s=sin(b.x); q=vec2(q.x*c-q.y*s,q.x*s+q.y*c);
  vec2 o=max(abs(q)-uSR.x,0.); return texture(uSdf,vec3(q/(2.*uSR.x)+.5,b.z)).r+length(o);}
float levAt(float y){return texture(uInv,vec2((y-uYr.x)/(uYr.y-uYr.x),.5)).r;}
// how much of a soft cone (tangent of half angle ta) leaving p along d gets through
float cone(vec3 p,vec3 d,float ta,int lev,float t0,float gr,int N){float v=1.,t=t0,pt=0.; int NL=int(uNL);
  for(int i=0;i<N;i++){ if(t>90.)break; vec3 q=p+d*t; float w=t*ta+.028;
    if(q.y>uYr.y+w&&d.y>0.||q.y<uYr.x-w&&d.y<0.)break;
    if(q.y<uYr.x-w||q.y>uYr.y+w){pt=t;t*=gr;continue;}
    int l=int(floor(levAt(clamp(q.y,uYr.x,uYr.y)))); int k=l-lev;
    float sp=max(texelFetch(uTab,ivec2(min(l+1,NL-1),0),0).x-texelFetch(uTab,ivec2(l,0),0).x,.02),th=texelFetch(uTab,ivec2(l,2),0).x;
    if(lev>=0&&abs(d.y)>.16&&sp>.10&&abs(k)<5){ int kk=d.y>0.?max(k,1):min(k,-1); l=lev+kk; if(l<0||l>=NL){pt=t;t*=gr;continue;}
      float yy=texelFetch(uTab,ivec2(l,0),0).x+(d.y>0.?0.:texelFetch(uTab,ivec2(l,2),0).x); float tt=(yy-p.y)/d.y; if(tt>0.){ q=p+d*tt; w=tt*ta+.028; v*=1.-clamp(.5-sdL(l,q.xz)/(2.*w),0.,1.); t=max(t,tt);} pt=t; t*=gr; if(v<.01)return 0.; continue;}
    if(l==lev&&abs(d.y)>.25)l=lev+(d.y>0.?1:-1);
    float c=clamp(.5-sdL(l,q.xz)/(2.*w),0.,1.); float m=abs(d.y)*(t-pt)/sp; v*=pow(1.-c*.999,min(m,8.))*(1.-c*clamp(th/sp,0.,1.)); pt=t; t*=gr; if(v<.01)return 0.; }
  return v;}
vec3 dome(vec3 d){vec3 h=uHorC*(.75+.25*smoothstep(-.6,.6,-d.z)); return d.y>0.?mix(h,uSkyC,smoothstep(.12,.72,d.y)):mix(h,uFloorC,smoothstep(.05,.6,-d.y));}
/** irradiance / PI at p (body space); lev = sheet the point belongs to */
vec3 irr(vec3 p,vec3 N,int lev,vec3 alb,float thin,float t0,out float ao){
  vec3 E=vec3(0.); vec3 L=uToL*uKeyD; float nl=dot(N,L); if(nl>-.10)E+=uKeyC*max((nl+.06)/1.06,0.)*cone(p,L,uKeyT,lev,t0,1.55,int(12.*uQ));
  L=uToL*uFillD; nl=dot(N,L); if(nl>-.25)E+=uFillC*max((nl+.2)/1.2,0.)*cone(p,L,.40,lev,t0,2.,int(7.*uQ));
  if(uFrontC.x>.001){L=uToL*uFrontD; nl=dot(N,L); if(nl>-.1)E+=uFrontC*max((nl+.1)/1.1,0.)*cone(p,L,.30,lev,t0,1.8,int(9.*uQ));}
  if(uRingC.x+uRingC.z>.001) for(int i=0;i<8;i++){float a=(float(i)+.5)*PI*.25; vec3 r=uToL*(uRingP+uRingR*(uRingU*cos(a)+uRingV*sin(a))-uPos); vec3 d=r-p; float D2=dot(d,d); d/=sqrt(D2); float k=dot(N,d); float g=uRingR*uRingR*1.6/D2/8.;
    if(k>-.06)E+=uRingC*max(k+.05,0.)*g*cone(p,d,.28,lev,t0,2.1,int(6.*uQ)); else if(thin>0.){float s=lev<0?-9.:sdL(lev,p.xz+d.xz*.5/max(length(d.xz),.2)); E+=uRingC*g*thin*smoothstep(-.12,.30,s)*vec3(1.,.93,.84);}}
  vec3 T=normalize(abs(N.y)<.9?cross(N,vec3(0,1,0)):cross(N,vec3(1,0,0))),B=cross(N,T); mat3 bk=transpose(uToL); vec3 A=vec3(0.); ao=0.;
  {float v=cone(p,N,.70,lev,t0*1.1,2.3,int(6.*uQ)); A+=dome(bk*N)*v*.28; ao+=v*.28;}
  for(int i=0;i<4;i++){float a=float(i)*PI*.5+PI*.25; vec3 d=normalize(N*.64+(T*cos(a)+B*sin(a))*.768); float v=cone(p,d,.56,lev,t0*1.1,2.3,int(6.*uQ)); A+=dome(bk*d)*v*.18; ao+=v*.18;}
  vec3 ms=max(vec3(ao),((ao*(2.0404*alb-.3324)-4.7951*alb+.6417)*ao+2.7552*alb+.6903)*ao); return E+A*ms/max(ao,.03);}
`;
/** light pass: one texel per outline point */
export const LFRAG=HEAD+TABLE+LIGHT+/*glsl*/`
uniform sampler2D uPts; uniform vec3 uPA; uniform ivec2 uPh; layout(location=0) out vec4 o0; layout(location=1) out vec4 o1; layout(location=2) out vec4 o2;
void main(){ if(uPh.x>1&&(int(gl_FragCoord.y)+uPh.y)%uPh.x!=0)discard; vec4 s=texelFetch(uPts,ivec2(gl_FragCoord.xy),0); o0=vec4(0.);o1=vec4(0.);o2=vec4(0.); if(s.w<0.)return; int lev=int(s.w+.5);
  vec4 a=texelFetch(uTab,ivec2(lev,0),0),b=texelFetch(uTab,ivec2(lev,1),0),c=texelFetch(uTab,ivec2(lev,2),0); if(a.w<.002)return; float cs=cos(b.x),sn=sin(b.x); vec2 q=vec2(s.x*cs+s.y*sn,-s.x*sn+s.y*cs)+a.yz; float an=s.z-b.x;
  vec3 N=vec3(cos(an),0.,sin(an)),P=vec3(q.x,a.x+c.x*.5,q.y); float ao; vec3 alb=c.y>.5?vec3(.05):uPA; vec3 E=irr(P+N*.075,N,lev,alb,c.y>.5?0.:1.,.07,ao);
  float ao2; vec3 Et=irr(vec3(q.x,a.x+c.x,q.y)+N*.05+vec3(0.,.07,0.),normalize(vec3(N.x*.35,1.,N.z*.35)),lev,alb,0.,.07,ao2); o2=vec4(Et,ao2);
  E+=alb*(uKeyC*.045+uSkyC*.05)*(1.-ao);
  float yu=lev+1<int(uNL)?texelFetch(uTab,ivec2(lev+1,0),0).x-a.x-c.x:9.,yd=lev>0?a.x-texelFetch(uTab,ivec2(lev-1,0),0).x-texelFetch(uTab,ivec2(lev-1,2),0).x:9.;
  float su=sdL(lev+1,q),sd=sdL(lev-1,q); o0=vec4(E,ao); o1=vec4(clamp(-su/.07,-1.,1.)*exp(-max(yu,0.)*14.),clamp(-sd/.07,-1.,1.)*exp(-max(yd,0.)*14.),exp(-max(yu,0.)*30.),exp(-max(yd,0.)*30.)); }`;
export const VERT=HEAD+TABLE+/*glsl*/`
layout(location=0) in vec4 aP; layout(location=1) in uint aI; uniform mat4 uPV,uM; uniform sampler2D uL0,uL1,uL2;
out vec3 vL,vN,vE; out vec2 vS; out float vU,vV,vA; out vec4 vK; flat out ivec2 vI; flat out vec4 vT1,vT2; flat out float vG;
void main(){int code=int(aP.w+.5),lev=code>>3,part=code&7; vec4 a=texelFetch(uTab,ivec2(lev,0),0),b=texelFetch(uTab,ivec2(lev,1),0),c=texelFetch(uTab,ivec2(lev,2),0);
 float cs=cos(b.x),sn=sin(b.x); vec2 q=vec2(aP.x*cs+aP.y*sn,-aP.x*sn+aP.y*cs)+a.yz; float hi=(part==0||part==3)?1.:0.; vec3 P=vec3(q.x,a.x+hi*c.x,q.y);
 vN=part==0?vec3(0,1,0):vec3(0,-1,0); vE=vec3(0.); vA=1.; vK=vec4(0.);
 ivec2 t=ivec2(int(aI)%512,int(aI)/512); vec4 e=texelFetch(uL0,t,0); vE=e.rgb; vA=e.a; vK=texelFetch(uL1,t,0);
#ifndef SIDE
 if(part==0){e=texelFetch(uL2,t,0); vE=e.rgb;} else vE*=.62;
#endif
 vL=P; vS=aP.xy; vU=aP.z; vV=hi; vI=ivec2(lev,part); vT1=b; vT2=c; vG=texelFetch(uTab,ivec2(lev,3),0).x; gl_Position=a.w<.002?vec4(2.,2.,2.,1.):uPV*(uM*vec4(P,1.));}`;
const COMMON=/*glsl*/`
in vec3 vL,vN,vE; in vec2 vS; in float vU,vV,vA; in vec4 vK; flat in ivec2 vI; flat in vec4 vT1,vT2; flat in float vG; out vec4 o;
uniform vec3 uEye; uniform sampler2D uPrint,uCloth; uniform sampler2DArray uInk; uniform float uExp,uInkK; uniform vec3 uOpen; uniform vec3 uBook[5],uPage[5],uMark[5];
`;
export const SIDE=HEAD+TABLE+TOOLS+COMMON+/*glsl*/`
void main(){ float hs=vT2.w; int bk=int(vT2.z+.5); float r=vV*2.-1.,fw=fwidth(vV),px=clamp(1.15-fw*1.1,0.,1.); vec3 alb,E=vE; float crev;
  if(vT2.y>.5){ vec4 w=texture(uCloth,vec2(vU,vV*vT2.x+hs*9.)*.25); alb=uBook[bk]*(.42+.95*w.a)+vec3(.058,.060,.063)*(.6+.8*w.b); float e=abs(r); float wr=smoothstep(.62,1.02,e+.34*n1(vU*6.+hs*40.)+.2*n1(vU*21.)-.22); alb=mix(alb,alb*.7+vec3(.115,.11,.105),wr*.5); crev=mix(1.,.62,smoothstep(.6,1.,e))*(1.+.55*(w.g-.5)+.35*(w.r-.5)); }
  else { float y=vV*4.+hs*13.+.4*n1(vU*.6+hs*50.)+.15*n1(vU*5.); float lf=abs(fract(y)-.5)*2.; float ln=smoothstep(.45,1.,lf)*(.3+.7*h11(floor(y)+hs*77.))*(1.-smoothstep(.25,.9,fw*4.));
    float mt=n1(vU*1.7+hs*91.)*.45+n1(vU*9.+hs*17.)*.35+n1(vU*31.+hs*5.)*.2; alb=uPage[bk]*mix(.86,1.05,vT1.y)*(.88+.17*mt)*(1.-.34*ln);
    float up=max(vK.x,0.)*smoothstep(.15,1.,vV)+max(vK.y,0.)*smoothstep(.85,0.,vV); float ct=.5*(vK.z*smoothstep(.5,1.,vV)+vK.w*smoothstep(.5,0.,vV)); crev=1.-.30*up-.34*ct*px; crev*=1.+.10*(max(-vK.x,0.)*smoothstep(.6,1.,vV)); }
  int mk=int(vT1.w+.5); if(mk>0&&vT2.y<.5){ vec3 mc=uMark[mk-1]; alb=mix(alb,mc*(.8+.2*crev),.94); }
  vec3 c=alb*E*crev; c+=vG*alb*vec3(.35,.85,1.05);
  o=vec4(srgb(agx(c*uExp)),1.); }`;
export const CAP=HEAD+TABLE+TOOLS+COMMON+/*glsl*/`
uniform sampler2DArray uSdf; uniform vec2 uSR; uniform sampler2D uAt; uniform float uRows; uniform vec3 uFloorC,uHorC,uKeyD; uniform mat3 uToL;
void main(){ int lev=vI.x; bool top=vI.y==0; bool board=vT2.y>.5; float hs=vT2.w; int bk=int(vT2.z+.5); vec3 N=vN,alb; float e=texture(uSdf,vec3(vS/(2.*uSR.x)+.5,vT1.z)).r;
  vec3 cream=uPage[bk]*mix(.90,1.05,vT1.y);
  if(board){ vec4 w=texture(uCloth,(vS+hs*7.)*.25); alb=uBook[bk]*(.42+.95*w.a)+vec3(.036,.037,.038)*(.6+.8*w.b); N=normalize(N+vec3((w.r-.5)*1.1,0,(w.g-.5)*1.1)); float wr=smoothstep(-.10,.0,e+.05*n2(vS*7.)); alb=mix(alb,alb*.7+vec3(.115,.11,.105),wr*.5); }
  else { vec2 q=top?vS:vec2(-vS.x,vS.y); vec2 pu=(vec2(q.x,q.y)+vec2(h11(hs*7.1)-.5,h11(hs*3.7)-.5)*6.)/20.+.5; float ink=mix(1.,texture(uPrint,pu).r,smoothstep(-.07,-.17,e)); alb=cream*(.955+.07*fbm(vS*6.+hs*30.));
    if(uInkK>0.){ float di=texture(uInk,vec3(vS/(2.*uSR.x)+.5,vT1.z)).r; float aw=fwidth(di)+.004; float f=smoothstep(aw,-aw,di)*uInkK,ht=smoothstep(-.35,.35,sin((vS.x+vS.y)*40.)),ln=(1.-smoothstep(.018,.018+aw*1.5,abs(di)))*uInkK;
      alb*=mix(.12,1.,mix(ink,1.,smoothstep(.07,-.02,di)*uInkK)); alb=mix(alb,cream*mix(vec3(.03,.42,.80),vec3(.34,.71,.95),ht),f*.9); alb*=mix(1.,.14,ln); } else alb*=mix(.12,1.,ink);
    vec2 b=vS*.55+hs*60.; float k0=n2(b),k1=n2(b+vec2(.35,0.)),k2=n2(b+vec2(0.,.35)); N=normalize(N+vec3(k0-k1,0.,k0-k2)*.16); }
  int mk=int(vT1.w+.5); if(mk>0&&!board){ vec3 mc=uMark[mk-1]; float t=smoothstep(-.42,-.36,e); alb=mix(alb,mc,t*.94); }
  int NL=int(uNL),n=clamp(lev+(top?1:-1),0,NL-1); float y0=texelFetch(uTab,ivec2(lev,0),0).x,y1=texelFetch(uTab,ivec2(n,0),0).x,gap=n==lev?9.:abs(y1-y0)-(top?vT2.x:texelFetch(uTab,ivec2(n,2),0).x); vec3 E=vE; float ao=vA,op=smoothstep(.03,.5,gap);
  if(top){ if(texelFetch(uTab,ivec2(lev,3),0).y>.5){ vec2 t=clamp((vS/uSR.x*.5+.5)*32.,.5,31.5)/32.; vec4 q=texture(uAt,(vec2(float(lev%32),float(lev/32))+t)/vec2(32.,uRows)); float nw=smoothstep(-.34,-.10,e)*mix(1.,.45,op); E=mix(q.rgb,vE,nw); ao=mix(q.a,1.,nw); } if(!board)E+=uOpen*op*(.34+.66*exp(e*.42))*(.55+.45*ao); }
  else { E=vE*.42+(uFloorC*.85+uHorC*.3)*(.18+.82*smoothstep(.1,2.4,gap)); if(!board)E+=uOpen*op*.42*(.34+.66*exp(e*.42)); }
  E*=clamp(1.+1.15*dot(N-vN,uToL*uKeyD),.35,1.7);
  vec3 V=normalize(uEye-vL); vec3 c=alb*E; float fr=pow(1.-clamp(abs(dot(N,V)),0.,1.),4.); c+=fr*.05*E*(board?1.:.5); c+=vG*alb*vec3(.35,.85,1.05);
  o=vec4(srgb(agx(c*uExp)),1.); }`;
/** light on the open sheets: 32x32 samples per sheet, tiles in one atlas */
export const AVERT=HEAD+/*glsl*/`uniform sampler2D uList; uniform float uRows; flat out int vLv; out vec2 vQ; void main(){ int i=gl_VertexID; vec2 c=vec2((i==1||i==2||i==4)?1.:0.,(i==2||i==4||i==5)?1.:0.); int l=int(texelFetch(uList,ivec2(gl_InstanceID,0),0).r+.5); vLv=l; vQ=c; vec2 t=(vec2(float(l%32),float(l/32))+c)/vec2(32.,uRows); gl_Position=vec4(t*2.-1.,0.,1.); }`;
export const AFRAG=HEAD+TABLE+LIGHT+/*glsl*/`flat in int vLv; in vec2 vQ; out vec4 o; void main(){ vec4 a=texelFetch(uTab,ivec2(vLv,0),0),b=texelFetch(uTab,ivec2(vLv,1),0),c=texelFetch(uTab,ivec2(vLv,2),0); vec2 s=(vQ*2.-1.)*uSR.x; float cs=cos(b.x),sn=sin(b.x); vec2 q=vec2(s.x*cs+s.y*sn,-s.x*sn+s.y*cs)+a.yz; float ao; vec3 E=irr(vec3(q.x,a.x+c.x+.05,q.y),vec3(0.,1.,0.),vLv,c.y>.5?vec3(.05):vec3(.8,.72,.6),.25,.07,ao); o=vec4(E,ao); }`;
