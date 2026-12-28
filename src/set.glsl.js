// the studio around the paper: seamless floor and wall, ring light, the closed book under the body, steel, ribbon
import {HEAD,TOOLS,TABLE,LIGHT} from './paper.glsl.js';
/** soft occlusion by rounded boxes that stand still in body space (the closed book, the rod) */
export const BOXES=/*glsl*/`
uniform vec4 uBxC[6],uBxH[6]; uniform int uBxN,uBxX;   // centre+rounding, half size; the extra ones only hide the sky
float sdBx(vec3 p,int from){float d=1e3; for(int i=from;i<uBxN;i++){vec3 q=abs(p-uBxC[i].xyz)-uBxH[i].xyz+uBxC[i].w; d=min(d,length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-uBxC[i].w);} return d;}
float bx(vec3 p,vec3 d,float ta,int N,int from){float r=1.,t=.05,b=.05,w=.05,s=.05; for(int i=0;i<N;i++){float h=sdBx(p+d*t,from),q=.5+.5*h/(ta*t+.01),n=max(h*.8,.03+t*ta*.45); if(q<r){r=q;b=t;w=max(s,n);} if(r<=0.)return 0.; s=n; t+=n; if(t>34.)break;}
  if(r<1.)for(int i=0;i<4;i++){ w*=.5; float u=max(b-w,.01),v=b+w,q=.5+.5*sdBx(p+d*u,from)/(ta*u+.01),k=.5+.5*sdBx(p+d*v,from)/(ta*v+.01); if(q<r&&q<=k){r=q;b=u;}else if(k<r){r=k;b=v;} }   // exact closest approach: no rings in the penumbra
  r=clamp(r,0.,1.); return r*r*(3.-2.*r);}
`;
export const PLIGHT=/*glsl*/`
float occ(vec3 p,vec3 d,float ta,float gr,int N,int from){float b=bx(p,d,ta,int(14.*uQ)+6,from); return b<.01?0.:b*cone(p,d,ta,-1,.12,gr,N);}
float gK=1.;
vec3 irrP(vec3 p,vec3 N,vec3 alb,int from,out float ao){ vec3 E=vec3(0.),L=uToL*uKeyD; float nl=dot(N,L); if(nl>0.)E+=uKeyC*nl*occ(p,L,uKeyT,1.6,int(10.*uQ),from)*gK;
  L=uToL*uFillD; nl=dot(N,L); if(nl>-.2)E+=uFillC*max((nl+.2)/1.2,0.)*occ(p,L,.40,2.,int(6.*uQ),from);
  if(uFrontC.x>.001){L=uToL*uFrontD; nl=dot(N,L); if(nl>0.)E+=uFrontC*nl*occ(p,L,.30,1.8,int(7.*uQ),from);}
  if(uRingC.x+uRingC.z>.001) for(int i=0;i<10;i++){float a=(float(i)+.5)*PI*.2; vec3 r=uToL*(uRingP+uRingR*(uRingU*cos(a)+uRingV*sin(a))-uPos); vec3 d=r-p; float D2=dot(d,d); d/=sqrt(D2); float k=dot(N,d); if(k>0.)E+=uRingC*k*uRingR*uRingR*1.6/D2/10.*occ(p,d,.22,2.2,int(5.*uQ),from);}
  vec3 T=normalize(abs(N.y)<.9?cross(N,vec3(0,1,0)):cross(N,vec3(1,0,0))),B=cross(N,T); mat3 bk=transpose(uToL); vec3 A=vec3(0.); ao=0.; {float v=occ(p,N,.7,2.3,int(5.*uQ),from); A+=dome(bk*N)*v*.28; ao+=v*.28;}
  for(int i=0;i<4;i++){float a=float(i)*PI*.5+PI*.25; vec3 d=normalize(N*.64+(T*cos(a)+B*sin(a))*.768); float v=occ(p,d,.56,2.3,int(5.*uQ),from); A+=dome(bk*d)*v*.18; ao+=v*.18;}
  vec3 ms=max(vec3(ao),((ao*(2.0404*alb-.3324)-4.7951*alb+.6417)*ao+2.7552*alb+.6903)*ao); return E+A*ms/max(ao,.03);}
/** what a shiny surface sees: two softboxes, ceiling, ring, coloured room */
vec3 env(vec3 p,vec3 d,float rg){ vec3 c=dome(d); float w=.10+rg*1.2; float k=dot(d,uKeyD); c+=uKeyC*10.*smoothstep(cos(.24+w),cos(max(.24-w,.02)),k)*(.23/(.23+w)); k=dot(d,uFillD); c+=uFillC*7.*smoothstep(cos(.30+w),cos(max(.30-w,.02)),k)*(.3/(.3+w));
  if(d.z<-.02&&uRingV.y>.5){float t=(uRingP.z-p.z)/d.z; vec3 q=p+d*t; float e=abs(length(q.xy-uRingP.xy)-uRingR); float s=.27+t*rg*.7; c+=uRingC*16.*(.27/s)*exp(-e*e/(s*s));} return c;}
`;
/** ground lit by lamps of real size: every ray to the lamp is tested, so the shadow of a pile is one soft shape */
const AREA=/*glsl*/`
uniform ivec3 uN;   // how finely the lamp is looked at: strips, points, steps
bool hitB(int i,vec3 p,vec3 d){ vec3 k=1./(d+vec3(1.1e-5,1.3e-5,.9e-5)),m=k*(p-uBxC[i].xyz),w=abs(k)*uBxH[i].xyz,a=-m-w,b=w-m; float n=max(max(a.x,a.y),a.z),f=min(min(b.x,b.y),b.z); return n<f&&f>0.; }
/** one straight strip of the lamp, directions D0+s*D1, s=-1..1: the hidden part is found exactly, box by box, then joined */
float strip(vec3 p,vec3 D0,vec3 D1,bool on[6]){ vec2 I[6]; int m=0; vec3 n=cross(D0,D1); float a=dot(D0,D0),b=dot(D0,D1),c=dot(D1,D1),q=1./(a*c-b*b);
  for(int i=0;i<uBxN;i++){ if(!on[i])continue; vec3 C=uBxC[i].xyz-p,h=uBxH[i].xyz; if(abs(dot(n,C))>dot(abs(n),h))continue; float lo=hitB(i,p,D0-D1)?-1.:2.,hi=hitB(i,p,D0+D1)?1.:-2.;
    for(int k=0;k<3;k++){ int u=(k+1)%3,v=(k+2)%3; for(int e=0;e<4;e++){ vec3 A=C; A[u]+=h[u]*((e&1)==0?-1.:1.); A[v]+=h[v]*(e<2?-1.:1.); A[k]-=h[k]; float f=dot(n,A),g=2.*h[k]*n[k]; if(f*(f+g)>=0.)continue; A[k]-=2.*h[k]*f/g; float x=dot(A,D0),y=dot(A,D1),t=(x*c-y*b)*q; if(t<=0.)continue; float s=(y*a-x*b)*q/t; if(abs(s)<1.){lo=min(lo,s);hi=max(hi,s);} } }
    if(hi>lo)I[m++]=vec2(max(lo,-1.),min(hi,1.)); }
  float r=0.,end=-1.; for(int j=0;j<m;j++){ int z=j; for(int k=j+1;k<m;k++)if(I[k].x<I[z].x)z=k; vec2 w=I[z]; I[z]=I[j]; r+=max(0.,w.y-max(w.x,end)); end=max(end,w.y); } return r*.5; }
/** round lamp in the direction L, half angle ta */
float lamp(vec3 p,vec3 L,float ta,int n){ bool on[6]; bool any=false; for(int i=0;i<uBxN;i++){ vec3 C=uBxC[i].xyz-p; float t=max(dot(C,L),0.),r=length(uBxH[i].xyz); on[i]=length(C-L*t)<r+ta*(t+r)&&dot(C,L)>-r; any=any||on[i]; } if(!any)return 1.;
  vec3 x=normalize(vec3(1,0,0)-L*L.x),z=normalize(vec3(0,0,1)-L*L.z),T=normalize(dot(x,z)<0.?x-z:x+z),B=cross(L,T); float v=0.,w=0.; for(int j=0;j<n;j++){ float y=(float(j)+.5)/float(n)*2.-1.,l=sqrt(1.-y*y); v+=l*strip(p,L+B*(ta*y),T*(ta*l),on); w+=l; } return 1.-v/w; }
/** share of the open sky, weighted by the slope, that one box hides */
float wall(vec3 p,vec3 N,int i){ vec3 C=uBxC[i].xyz-p,h=uBxH[i].xyz; if(abs(C.x)<h.x&&abs(C.z)<h.z&&C.y-h.y<.1)return 1.; float r=0.; for(int k=0;k<3;k++){ if(abs(C[k])<=h[k])continue; float s=C[k]>0.?-1.:1.; int u=(k+1)%3,v=(k+2)%3; vec3 V[4]; for(int e=0;e<4;e++){ vec3 A=C; A[k]+=s*h[k]; A[u]+=h[u]*(e==0||e==3?-1.:1.); A[v]+=h[v]*(e<2?-1.:1.); A.y=max(A.y,1e-3); V[e]=normalize(A); }
    float f=0.; for(int e=0;e<4;e++){ vec3 a=V[e],b=V[(e+1)%4],c=cross(a,b); float l=length(c); f+=l>1e-6?dot(N,c)/l*acos(clamp(dot(a,b),-1.,1.)):0.; } r+=abs(f); } return r/(2.*PI); }
/** lamp seen past the paper body: closest approach of the ray to its outlines, from the lowest sheet to the highest */
float bodyV(vec3 p,vec3 L,float ta,int n){ float a0=max((uYr.x-p.y)/L.y,0.),b0=(uYr.y-p.y)/L.y; if(b0<=.05)return 1.; vec2 u0=p.xz+L.xz*a0,w0=L.xz*(b0-a0); if(length(u0+w0*clamp(-dot(u0,w0)/max(dot(w0,w0),1e-5),0.,1.))>21.+ta*b0)return 1.;
  vec3 T=normalize(cross(L,vec3(.31,.9,.2))),B=cross(L,T); float s=0.,m=uNL-1.; for(int k=0;k<n;k++){ float r=ta*sqrt((float(k)+.25)/float(n)),g=float(k)*2.399963; vec3 d=L+r*(T*cos(g)+B*sin(g)); float v=1.,a=max((uYr.x-p.y)/d.y,.05),b=(uYr.y-p.y)/d.y,j=(float(k)+.5)/float(n); if(b<=.05){s+=1.;continue;} for(int i=0;i<uN.z;i++){ float t=mix(a,b,(float(i)+j)/float(uN.z)); vec3 q=p+d*t; float w=min(t*ta*.5+.05,uSR.y*.96); v=min(v,.5+sdL(int(min(levAt(q.y),m)),q.xz)/(2.*w)); } v=clamp(v,0.,1.); s+=v*v*(3.-2.*v); } return s/float(n); }
/** share of the light that is left on the ground */
float left(vec3 p,vec3 N){ const vec3 w=vec3(.3,.6,.1); bool pb=uYr.x<999.; /* a paper body above the boxes */ vec3 L=uToL*uKeyD; float e=dot(uKeyC,w)*max(dot(N,L),0.),v=lamp(p,L,uKeyT,uN.x),b=e; if(pb&&v>.01)v*=bodyV(p,L,uKeyT,uN.y); float a=e*v; L=uToL*uFillD; e=dot(uFillC,w)*max((dot(N,L)+.2)/1.2,0.); a+=e*lamp(p,L,.40,uN.x/3); b+=e;
  e=dot(uSkyC,w)*.62+dot(uHorC,w)*.38; float o=0.; for(int i=0;i<uBxN+uBxX;i++)o+=wall(p,N,i); a+=e*(1.-min(o,1.)); b+=e; return a/b; }
`;
export const BGF=HEAD+TABLE+TOOLS+LIGHT+BOXES+PLIGHT+AREA+/*glsl*/`
in vec2 vUv; out vec4 o; uniform mat4 uIPV; uniform vec3 uEyeW,uWall; uniform float uSweep,uFlat,uSplit,uFall,uArea; uniform vec3 uGroundC,uGround2;   // z where the floor starts to rise; flat: table of exactly this colour, only shadows
float irr0(vec3 N){ const vec3 w=vec3(.3,.6,.1); vec3 L=uToL*uKeyD; float e=dot(uKeyC,w)*max(dot(N,L),0.); L=uToL*uFillD; e+=dot(uFillC,w)*max((dot(N,L)+.2)/1.2,0.); L=uToL*uFrontD; e+=dot(uFrontC,w)*max(dot(N,L),0.); return e+dot(uSkyC,w)*.62+dot(uHorC,w)*.38; }
void main(){ vec4 a=uIPV*vec4(vUv*2.-1.,1.,1.); vec3 d=normalize(a.xyz/a.w-uEyeW),e=uEyeW; const float Rr=16.; vec3 p,N; float t=d.y<-1e-4?-e.y/d.y:1e6; p=e+d*t; N=vec3(0,1,0);
  if(t>9e5||p.z<uSweep){ vec2 c=vec2(uSweep,Rr),q=e.zy-c,w=d.zy; float A=dot(w,w),B=dot(q,w),C=dot(q,q)-Rr*Rr,D=B*B-A*C; t=D>0.?(-B+sqrt(D))/A:-1.; p=e+d*t; if(t>0.&&p.y<Rr&&p.z<uSweep){N=vec3(0.,normalize(vec2(uSweep-p.z,Rr-p.y)).yx); N=normalize(vec3(0.,(Rr-p.y)/Rr,(uSweep-p.z)/Rr));} else {t=(uSweep-Rr-e.z)/d.z; p=e+d*t; N=vec3(0,0,1);} }
  float ao; if(uFlat>.5){ float t2=d.y<-1e-4?-e.y/d.y:1e6; p=e+d*t2; if(uSplit>-900.&&(t2>9e5||p.z<uSplit)){o=vec4(uGround2,0.);return;} if(t2>9e5||p.z<-60.){o=vec4(uGroundC,0.);return;} vec3 q=uToL*(p-uPos),n=uToL*vec3(0,1,0); if(uArea>.5){ float s=1.-left(q+n*.02,n); s*=smoothstep(-.03,.24,s)*smoothstep(-58.,-26.,p.z); if(uArea<1.5)s*=smoothstep(0.,.15,vUv.y)*smoothstep(0.,.10,1.-vUv.y); /* nothing is cut at the border of the picture */ s=1.-.80*s; o=vec4(uGroundC*pow(vec3(s),vec3(1.10,1.,.86)),0.); return; } vec3 E=irrP(q+n*.03,n,vec3(.6),0,ao); float r=clamp(dot(E,vec3(.3,.6,.1))/irr0(n),0.,1.); r=mix(1.,smoothstep(-.12,.93,r),smoothstep(-58.,-26.,p.z)); o=vec4(uGroundC*pow(vec3(r),vec3(1.10,1.,.86)),0.); return; }
  vec3 q=uToL*(p-uPos),n=uToL*N; gK=bodyV(q+n*.03,uToL*uKeyD,uKeyT,uN.y); vec3 E=irrP(q+n*.03,n,uWall,0,ao); vec3 kp=uKeyD*64.; float ff=dot(kp,kp)/dot(p-kp,p-kp); E*=mix(1.,clamp(ff,.25,1.5),uFall); o=vec4(uWall*E,1.); }`;
export const PVERT=HEAD+/*glsl*/`
layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec2 aU; layout(location=3) in vec2 aM; uniform mat4 uPV,uM; uniform mat4 uObj; uniform sampler2D uPL; out vec3 vL,vN; out vec2 vU; flat out int vM; out vec4 vE;
void main(){ vE=texelFetch(uPL,ivec2(gl_VertexID%512,gl_VertexID/512),0); vec4 q=uObj*vec4(aP,1.); vL=q.xyz; mat3 q3=mat3(uObj); vN=normalize(q3*(aN/vec3(dot(q3[0],q3[0]),dot(q3[1],q3[1]),dot(q3[2],q3[2])))); vU=aU; vM=int(aM.x+.5); gl_Position=uPV*(uM*q); }`;
/** one texel per vertex */
export const PLF=HEAD+TABLE+LIGHT+BOXES+PLIGHT+/*glsl*/`uniform sampler2D uPts; uniform mat4 uObj; uniform int uSelf; uniform ivec2 uPh; out vec4 o; void main(){ ivec2 t=ivec2(gl_FragCoord.xy); if(uPh.x>1&&(t.y+uPh.y)%uPh.x!=0)discard; int h=textureSize(uPts,0).y/2; vec4 a=texelFetch(uPts,t,0); if(a.w<.5){o=vec4(0.);return;} vec3 n=texelFetch(uPts,t+ivec2(0,h),0).xyz; mat3 q=mat3(uObj); n=normalize(q*(n/vec3(dot(q[0],q[0]),dot(q[1],q[1]),dot(q[2],q[2])))); vec3 p=(uObj*vec4(a.xyz,1.)).xyz; float ao; vec3 E=irrP(p+n*.035,n,vec3(.5),uSelf,ao); o=vec4(E,ao); }`;
const ENV=PLIGHT.slice(PLIGHT.indexOf('/** what a shiny'));
const DOME=LIGHT.slice(LIGHT.indexOf('vec3 dome('),LIGHT.indexOf('/** irradiance'));
const LU=LIGHT.slice(0,LIGHT.indexOf('float sdL('));
export const PFRAG=HEAD+TOOLS+LU+DOME+ENV+/*glsl*/`
/** glossy plastic of the highlighter: a long lamp along the barrel, a thin low one from the other side */
vec3 envS(vec3 d,float rg){ vec3 c=dome(d),A=vec3(.878,0.,.479),K=uKeyD; float s=.012+rg*.34; for(int i=0;i<2;i++){ vec3 U=normalize(A-K*dot(A,K)),V=cross(K,U); float k=dot(d,K); if(k>.05){ float a=abs(dot(d,U)/k),b=abs(dot(d,V)/k),w=i==0?.17:.06; c+=(i==0?uKeyC*9.:vec3(3.2,3.6,4.))*(1.-smoothstep(1.1-s,1.1+s,a))*(1.-smoothstep(w-s,w+s,b))*(w/(w+s*.5)); } K=normalize(vec3(.38,.62,.60)); } return c; }
in vec3 vL,vN; in vec2 vU; flat in int vM; in vec4 vE; out vec4 o; uniform vec3 uEye,uCloth1,uFoilC; uniform sampler2D uCloth,uFoil; uniform float uExp; uniform vec4 uFoilM; uniform vec2 uClK; uniform int uSelf,uHide;
void main(){ if(uHide>0&&(vM==uHide||vM==uHide+2))discard; vec3 N=normalize(vN),V=normalize(uEye-vL),alb=vec3(.5); float sp=.0,rg=.6,foil=0.; vec3 dx=dFdx(vL),dy=dFdy(vL); vec2 ux=dFdx(vU),uy=dFdy(vU); float det=ux.x*uy.y-ux.y*uy.x; vec3 T=normalize((dx*uy.y-dy*ux.y)*sign(det)+1e-6),B=normalize((dy*ux.x-dx*uy.x)*sign(det)+1e-6);
  if(vM==0){ vec4 w=texture(uCloth,vU*.25*(uClK.y>0.?uClK:vec2(1.))); vec4 f=texture(uFoil,vU*uFoilM.xy+uFoilM.zw); foil=f.r; vec2 n=(w.rg-.5)*(1.-.65*foil); N=normalize(N+(T*n.x+B*n.y)*1.05); alb=uCloth1*(.42+.95*w.a)+vec3(.030,.032,.034)*(.5+w.b); alb*=.93+.14*n2(vU*.8); sp=.0; rg=.55; }
  else if(vM==1){ float u=vU.x,v=vU.y; float s=n2(vec2(u*.22,v*34.))*.45+n2(vec2(u*.5+7.,v*92.))*.33+n2(vec2(u*1.3+3.,v*210.))*.22; float c=smoothstep(.16,.5,s); alb=mix(vec3(.60,.52,.39),vec3(.86,.80,.68),c)*(.93+.12*n2(vec2(u*.7,v*3.))); N=normalize(N+B*(s-.5)*.5); }
  else if(vM==2){ alb=vec3(0.); sp=.62; rg=.10; }
  else if(vM==3){ alb=mix(vec3(.80,.76,.66),vec3(.04,.36,.62),step(.5,fract(vU.y*7.))); }
  else if(vM==4){ float r=sin(vU.x*62.); alb=vec3(.03,.50,.86)*(.95+.05*r); N=normalize(N+T*r*.035); sp=.05; rg=.35; }
  else if(vM==6){ alb=vec3(.70,.69,.665); sp=.045; rg=.13; float an=atan(vL.x,-vL.z); vec2 q=vec2((vL.y-uFoilM.z)/uFoilM.x,.5-an*.70/uFoilM.y); if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.)alb=mix(alb,vec3(.007,.017,.052),texture(uFoil,q).r); }
  else if(vM==7){ alb=vec3(1.,.555,.030); sp=.045; rg=.17; }
  else if(vM==8){ alb=vec3(.010,.016,.032); sp=.045; rg=.20; }
  else if(vM==9){ alb=vec3(1.,.60,.035); N=normalize(N+(vec3(h21(vU*90.),h21(vU*90.+7.),h21(vU*90.+3.))-.5)*.25); }
  else if(vM==10){ alb=vec3(.02,.42,.84); sp=.045; rg=.15; }
  else if(vM==11){ alb=lin(texture(uFoil,vU).rgb)*(vU.x<.3334?.60:.86); sp=.03; rg=.34; }
  else if(vM==5){ vec4 f=texture(uFoil,vU); alb=pow(lin(f.rgb),vec3(1.25))*1.2; }
  else if(vM==12){ alb=lin(texture(uFoil,vU).rgb)*(.985+.03*n2(vL.xz*7.)); }
  alb=mix(alb,uFoilC*.42,foil); float ao=vE.a; vec3 E=vE.rgb*clamp(1.+1.15*dot(N-normalize(vN),uToL*uKeyD),.3,1.8); vec3 c=alb*E; mat3 bk=transpose(uToL); vec3 R=reflect(-V,N); float fr=pow(1.-clamp(dot(N,V),0.,1.),5.); float vis=clamp(ao*1.5,0.,1.);
  if(vM==12){ o=vec4(srgb(1.-exp(-c*1.62*uExp)),1.); return; }
  if(vM>5&&vM<11){ c+=(sp+(1.-sp)*fr*.55)*step(.001,sp)*envS(bk*R,rg)*vis; o=vec4(srgb(1.-exp(-c*1.55*uExp)),1.); return; }
  vec3 F=vec3(sp+(1.-sp)*fr*(vM==2?.6:.10)); if(foil>.0){F=mix(F,uFoilC*(.75+.25*fr),foil); rg=mix(rg,.22,foil);} if(sp>.001||foil>.01)c+=F*env(bk*vL+uPos,bk*R,rg)*vis; else c+=E*(.012+.05*fr); if(vM==11||vM==4){float l=dot(c,vec3(.27,.67,.06));c=max(mix(vec3(l),c,vM==4?1.45:1.22),0.)*(vM==4?1.12:1.);} o=vec4(srgb(agx(c*uExp)),1.); }`;
/** last pass: studio, ring, object, light spilling over edges, dither */
export const COMP=HEAD+TOOLS+/*glsl*/`
in vec2 vUv; out vec4 o; uniform sampler2D uBg,uObjT; uniform vec4 uRect; uniform mat4 uIPV; uniform vec3 uEyeW,uRingP,uRingC; uniform float uRingR,uExp,uRingOn,uRaw; uniform vec2 uRes,uObjK;
vec3 bicubic(sampler2D s,vec2 uv){ vec2 r=vec2(textureSize(s,0)); uv=uv*r-.5; vec2 f=fract(uv); uv-=f; vec2 w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f); vec2 w12=w1+w2,t0=(uv-.5)/r,t3=(uv+2.5)/r,t12=(uv+.5+w2/w12)/r; vec3 c=texture(s,vec2(t12.x,t0.y)).rgb*w12.x*w0.y+texture(s,vec2(t0.x,t12.y)).rgb*w0.x*w12.y+texture(s,t12).rgb*w12.x*w12.y+texture(s,vec2(t3.x,t12.y)).rgb*w3.x*w12.y+texture(s,vec2(t12.x,t3.y)).rgb*w12.x*w3.y; return max(c/(w12.x*w0.y+w0.x*w12.y+w12.x*w12.y+w3.x*w12.y+w12.x*w3.y),0.);}
void main(){ vec3 bg=bicubic(uBg,vUv); float fg=uRaw>.5?texture(uBg,vUv).a:0.; vec4 a=uIPV*vec4(vUv*2.-1.,1.,1.); vec3 d=normalize(a.xyz/a.w-uEyeW); float gl=0.,tube=0.,gw=0.; if(uRingOn>.001){ float t=(uRingP.z-uEyeW.z)/d.z; vec3 p=uEyeW+d*t; float r=length(p.xy-uRingP.xy),e=abs(r-uRingR),aa=fwidth(r)*.75; tube=smoothstep(.24+aa,.24-aa,e)*uRingOn; gl=(exp(-e*1.9)*.62+exp(-e*.5)*.20+exp(-e*.15)*.08)*uRingOn; gw=(exp(-e*.7)*.045+exp(-e*.2)*.03)*uRingOn; }
  vec3 c=uRaw>.5?srgb(min(bg,vec3(1.))):srgb(agx((bg+uRingC*gl*.75)*uExp)); vec3 core=vec3(.945,.995,1.); c=mix(c,core,tube);
  vec2 q=(vUv-uRect.xy)/(uRect.zw-uRect.xy); vec4 ob=vec4(0.); if(q.x>0.&&q.y>0.&&q.x<1.&&q.y<1.){vec2 hk=.5/vec2(textureSize(uObjT,0));ob=texture(uObjT,clamp(q*uObjK,hk,uObjK-hk));} c=c*(1.-ob.a)+ob.rgb; c+=ob.a*(uRingC*gw+vec3(.10,.55,.85)*fg*.9);
  float n=h21(gl_FragCoord.xy)+h21(gl_FragCoord.xy+71.3)-1.; if(uRaw>1.5){ float s=clamp(1.-bg.r,0.,1.)*.62; o=vec4(vec3(.16,.12,.05)*s*(1.-ob.a)+ob.rgb,ob.a+s*(1.-ob.a)); return; } o=vec4(c+n/255.,1.); }`;

/** plain ground of one colour with the glow of a ring that passes in front of and behind the object */
export const FLATF=HEAD+/*glsl*/`
in vec2 vUv; out vec4 o; uniform mat4 uIPV; uniform vec3 uEyeW,uGround,uRingP,uRingU,uRingV; uniform float uRingR,uGlow; uniform vec4 uPool;
void main(){ vec4 a=uIPV*vec4(vUv*2.-1.,1.,1.); vec3 d=normalize(a.xyz/a.w-uEyeW); vec3 vd=normalize(uRingP-uEyeW); float f=0.,b=0.; if(uGlow>.001)for(int i=0;i<64;i++){ float t=(float(i)+.5)*PI/32.; vec3 q=uRingU*cos(t)+uRingV*sin(t),w=uRingP+uRingR*q-uEyeW; float s=dot(w,d); vec3 e=w-d*s; float D=dot(e,e); float g=.30/(D+.10)+.09/(D*.25+1.)+.05/(D*.03+1.); if(dot(q,vd)<0.)f+=g; else b+=g; }
  vec3 c=uGround; vec3 k=vec3(.10,.62,1.)*uGlow/64.*1.9; float pl=exp(-dot((vUv-uPool.xy)*vec2(1.8,1.),(vUv-uPool.xy)*vec2(1.8,1.))*uPool.z)*uPool.w; c+=c*pl; o=vec4(c+k*(f+b),f*uGlow/64.); }`;
export const EMV=HEAD+/*glsl*/`layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; uniform mat4 uPV,uM; uniform vec3 uEyeW; out float vF; void main(){vec4 p=uM*vec4(aP,1.); vec3 n=normalize(mat3(uM)*aN); vF=abs(dot(n,normalize(uEyeW-p.xyz))); gl_Position=uPV*p;}`;
export const EMF=HEAD+/*glsl*/`in float vF; out vec4 o; uniform float uOn; void main(){o=vec4(mix(vec3(.16,.20,.27),mix(vec3(.42,.86,1.),vec3(.96,1.,1.),smoothstep(.15,.62,vF)),uOn),1.);}`;
