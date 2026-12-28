import {COMMON,TONE} from './glsl.js';
// the glazed wall and the last pass in one: tiles, inlaid headings, printed text, sun, lamps, then objects over it and the tone curve
// the sun on the bare wall: window cross, leaves, shadows of the things, colour of the printed glass
export const sunFrag=`precision highp float; precision highp sampler2DShadow; precision highp sampler2DArray; precision highp int;
`+COMMON+/* glsl */`
in vec2 vP; layout(location=0) out vec4 o;
uniform sampler2DShadow tShadow; uniform sampler2D tShD; uniform mat4 uShM; uniform vec3 uShP; uniform float uShK;
uniform sampler2DArray tPlate; uniform vec4 uPlR[6],uPlP[6]; uniform int uNP;
float shadowW(vec3 P){ vec4 s=uShM*vec4(P,1.); vec3 c=s.xyz*.5+.5; if(c.x<=0.||c.y<=0.||c.x>=1.||c.y>=1.) return 1.;
  float R0=11.*uShP.x, sum=0., n=0.; for(int i=0;i<8;i++){ float a=float(i)*2.39996,r=sqrt((float(i)+.5)/8.); float d=texelFetch(tShD,ivec2((c.xy+vec2(cos(a),sin(a))*r*R0)/uShP.x),0).r; float me=c.z*510.; if(d>0.&&me-d>.5){sum+=me-d;n+=1.;} }
  if(n<.5) return 1.; float pen=clamp(sum/n*.030,.10,1.15), R=pen/.095*uShP.x*uShK; float a=0.; for(int i=0;i<14;i++){ float t=float(i)*2.39996+.7,r=sqrt((float(i)+.5)/14.); a+=texture(tShadow,vec3(c.xy+vec2(cos(t),sin(t))*r*R,c.z-.0012)); } return a/14.; }
vec3 plates(vec3 P){ vec3 t=vec3(1.); for(int i=0;i<uNP;i++){ vec4 q=uPlP[i]; float k=(q.x-P.z)/max(uSunDir.z,.05); vec2 h=P.xy+uSunDir.xy*k; vec2 u=(h-uPlR[i].xy)/uPlR[i].zw; vec2 e=min(u,1.-u)*uPlR[i].zw; float in_=smoothstep(-.12,.28,min(e.x,e.y)); if(in_>0.){ vec4 a=textureLod(tPlate,vec3(clamp(u.x,.002,.998),1.-clamp(u.y,.002,.998),q.y),clamp(log2(max(k,1.)*.16),0.,5.)); vec3 T=a.rgb*a.rgb; t*=mix(vec3(1.),mix(vec3(.93),T*1.15+.015,a.a)*q.z,in_); } } return t; }
void main(){ vec3 P=vec3(vP,0.); float sm=sunMask(P); o=vec4(sm>.002?sm*shadowW(P)*plates(P):vec3(0.),1.); }`;
export const wallFrag=/* glsl */`precision highp float; precision highp sampler2DShadow; precision highp sampler2DArray; precision highp int;
`+COMMON+TONE+/* glsl */`
in vec2 vP; in vec2 vS; layout(location=0) out vec4 o;
uniform float uPx,uAccA,uGrout; uniform vec3 uLook,uGroutC,uFade;
uniform sampler2D tMapT,tGlaze,tInk0,tInk1,tInk2,tWAO,tObj,tBloom; uniform vec4 uObjR,uObjS; uniform float uBloomK; uniform sampler2D tSunW; uniform vec4 uSunT;
uniform sampler2DArray tHead; uniform vec4 uHeadR[3],uHeadC[3]; uniform vec3 uHeadL[3]; uniform vec4 uBand[5],uBandT[5]; uniform int uNB;
uniform vec4 uInkR[3],uInkC[3]; uniform vec4 uPlq[5]; uniform vec4 uPlqC[5];
uniform int uNL; uniform vec4 uPL[NLMAX]; uniform vec3 uPC[NLMAX];
const float TAU=6.2831853;
vec4 ink(int i,vec2 p){ vec4 r=uInkR[i]; if(r.z<=0.) return vec4(0.); vec2 u=vec2(p.x-r.x,r.y-p.y)/r.zw; if(u.x<=0.||u.y<=0.||u.x>=1.||u.y>=1.) return vec4(0.); float c=i==0?textureLod(tInk0,u,0.).r:i==1?textureLod(tInk1,u,0.).r:textureLod(tInk2,u,0.).r; return vec4(uInkC[i].rgb,c); }
vec3 wall(vec2 p){
  float px=uPx, Y=-p.y; vec4 B=uBand[0],Bt=uBandT[0]; for(int i=1;i<uNB;i++) if(Y>=uBand[i].x&&Y<uBand[i].y){B=uBand[i];Bt=uBandT[i];}
  vec2 T=B.zw; vec2 g=vec2(p.x/T.x+Bt.y,(Y-Bt.w)/T.y); vec2 id=floor(g); vec2 f=(g-id-.5)*T; f.y=-f.y; float small=clamp(T.x/10.,.22,1.); float gr=Bt.z;
  vec4 m=texelFetch(tMapT,ivec2(int(id.x)+128,int(id.y+Bt.x)),0); vec3 tc=m.rgb*m.rgb; vec2 hid=id+vec2(3.,Bt.x); vec3 h=hash32(hid+7.3),h2=hash32(hid*1.7+91.);
  for(int i=0;i<5;i++){ vec4 k=uPlq[i]; if(k.z>0.&&p.x>k.x&&p.x<k.x+k.z&&Y>k.y&&Y<k.y+k.w){ T=k.zw; f=vec2(p.x-k.x-T.x*.5,k.y+T.y*.5-Y); hid=k.xy+17.; h=hash32(hid); h2=hash32(hid*1.7+5.); if(uPlqC[i].w>1.5){ vec2 e=min(p-vec2(k.x,-k.y-k.w),vec2(k.x+k.z,-k.y)-p); float q=min(e.x,e.y); return uPlqC[i].rgb*(shIrr(vec3(0.,0.,1.))*.6+.05)*smoothstep(-1.,9.,q); } if(uPlqC[i].w>0.) tc=uPlqC[i].rgb; small=1.; } }
  float rr=.28*mix(.55,1.,small); vec2 c=f,q=abs(c)-(T*.5-gr*.5-rr); float sd=length(max(q,0.))+min(max(q.x,q.y),0.)-rr; vec2 gd=normalize(max(q,0.)+vec2(1e-4)+step(vec2(max(q.x,q.y)),q)*step(max(q.x,q.y),0.)*.5)*sign(c); float inT=1.-smoothstep(-px*.7,px*.7,sd);
  vec2 gu=(p+h.xy*31.)/32.; vec4 gz=textureLod(tGlaze,gu,max(0.,log2(px*32.))); vec2 sl=(gz.rg-.5)*.2; float ew=.44*mix(.6,1.,small); float edge=smoothstep(-ew+.02,.02,sd);
  vec2 n=-sl*.34+(h2.xy-.5)*vec2(.030,.026)*mix(2.2,1.,small)+gd*edge*edge*.95+c/T*vec2(.020,.030); vec3 N=normalize(vec3(n,1.));
  float dens=gz.b-.5; vec3 base=tc*(1.+(h.z-.5)*.075+dens*.05); float dark=1.-sat(dot(tc,vec3(.4,.4,.2))*1.6); base=mix(base,pow(max(base,1e-4),vec3(1.-.34*edge+dens*.16+(h.x-.5)*.26)),dark); base*=mix(vec3(1.),vec3(.93,.90,.84),edge*.55*(1.-dark)); base*=mix(.62,1.,gz.a);
  float inkm=0.; vec3 ab=vec3(0.),op=vec3(0.); float isop=0.;
  for(int i=0;i<3;i++){ vec4 r=uHeadR[i]; if(r.z<=0.) continue; vec2 u=vec2(p.x-r.x,r.y-p.y)/r.zw; if(u.x<0.||u.y<0.||u.x>1.||u.y>1.) continue; float s=(textureLod(tHead,vec3(u*uHeadL[i].xy,uHeadL[i].z),0.).r-.5)*2.8; s+=dens*.05; float k=smoothstep(-px*.6,px*.6+.012,s); if(k>inkm){ inkm=k; float th=1.02+dens*.42+(h.x-.5)*.30+.38*exp(-s*s*38.)-.22*edge; isop=step(1.5,uHeadC[i].w); ab=uHeadC[i].rgb*max(th,.25); op=uHeadC[i].rgb*(1.+dens*.10-.10*exp(-s*s*60.)); } }
  base=mix(base,mix(base*exp(-ab)*1.02,op,isop),inkm);
  vec3 alb=mix(uGroutC*(.86+.15*hash12(floor(p*9.))),base,inT);
  for(int i=0;i<3;i++){ vec4 k=ink(i,p); alb=mix(alb,k.rgb*(1.+dens*.25),k.a); } float rough=mix(.95,mix(.055,.12,h2.z)+abs(dens)*.05,inT); N=normalize(mix(vec3(0.,0.,1.),N,inT)); float wao=texture(tWAO,vS).r; float ao=mix(.62,1.-.18*edge,inT);
  vec3 P=vec3(p,0.),V=normalize(uCam-P); float nv=max(dot(N,V),1e-3); vec3 R=reflect(-V,N); vec3 L=uSunDir; float nl=max(dot(N,L),0.); vec3 S=nl>0.&&uSunT.z>.5?uSunCol*nl*textureLod(tSunW,vS*uSunT.xy,0.).rgb:vec3(0.); vec3 H=normalize(L+V);
  vec3 col=alb/PI*(shIrr(N)*ao*wao+S); vec3 F=fresnelR(vec3(.045),nv,rough); vec3 es=envSpec(R,max(rough,mix(.20,.11,dark*(1.-inkm)))); es=mix(es,vec3(dot(es,vec3(.33))),.45); col+=F*es*mix(.25,1.,inT)*ao*mix(.35,1.,wao); col+=S*ggx(max(dot(N,H),0.),max(rough*rough,.006))*smithV(nv,nl,rough*rough)*fresnel(vec3(.045),max(dot(V,H),0.))*inT;
  for(int i=0;i<uNL;i++){ vec3 d=uPL[i].xyz-P; float r2=dot(d,d); if(r2>16000.) continue; float wn=sat(1.-r2*r2/2.56e8); wn*=wn; float r1=sqrt(r2); vec3 l=d/r1; float nL=max(dot(N,l),0.),nG=max(l.z,0.); float at=wn/(r2+uPL[i].w); vec3 E=uPC[i]*at; col+=alb/PI*E*mix(nG,nL,.6)*ao*mix(.6,1.,wao); if(inT>.01){ vec3 hh=normalize(l+V); float a=max(rough*rough,.005),a2=clamp(a+sqrt(uPL[i].w)/(r1*2.2),0.,1.); col+=E*nL*ggx(max(dot(N,hh),0.),a2)*smithV(nv,nL,a)*(.045+.955*pow(1.-max(dot(V,hh),0.),5.))*inT*(a*a)/(a2*a2)*6.; } }
  return col; }
void main(){
  vec4 ob=vec4(0.); vec2 fc=gl_FragCoord.xy; if(fc.x>uObjR.x&&fc.y>uObjR.y&&fc.x<uObjR.z&&fc.y<uObjR.w){ ob=textureLod(tObj,(fc-uObjR.xy)*uObjS.xy,0.); }
  vec3 c=ob.a<.996?wall(vP):vec3(0.); if(ob.a>.002){ vec3 q=ob.rgb/ob.a; q=q/max(1.-max(q.r,max(q.g,q.b)),.015); c=mix(c,q,sat(ob.a)); }
  if(uBloomK>0.){ vec3 b=textureLod(tBloom,vS,0.).rgb; c+=b*uBloomK*.055; }
  c*=uFade; o=vec4(toSRGB(agx(c,uLook)),uAccA);
}`;
