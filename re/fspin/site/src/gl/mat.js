import * as THREE from 'three'; import {LIB,OUT,GEOV} from './lib.js';
export const U={};                                   // uniforms every material shares by reference
export function material(vs,fs,uniforms={},defines={},opt={}){
  return new THREE.RawShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:'precision highp float;\n'+vs,fragmentShader:LIB+OUT+fs,uniforms:{...U,...uniforms},defines,...opt});
}
export function share(m,extra={}){return new THREE.RawShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:m.vertexShader,fragmentShader:m.fragmentShader,uniforms:{...m.uniforms,...extra},defines:m.defines,side:m.side})}
const VL=/* glsl */`
struct Rect{vec3 c;vec3 x;vec3 y;vec3 L;}; uniform Rect uK[6]; uniform vec4 uLamp[5]; uniform vec2 uLampN;
vec3 edgeV(vec3 a,vec3 b){float x=dot(a,b),y=abs(x),n=.8543985+(.4965155+.0145206*y)*y,d=3.4175940+(4.1616724+y)*y,v=n/d,t=x>0.?v:.5*inversesqrt(max(1.-x*x,1e-7))-v;return cross(a,b)*t;}
float quadI(vec3 N,vec3 P,vec3 c,vec3 x,vec3 y){c-=P;if(dot(cross(x,y),c)<0.)return 0.;vec3 a=normalize(c+x-y),b=normalize(c-x-y),d=normalize(c-x+y),e=normalize(c+x+y),f=edgeV(a,b)+edgeV(b,d)+edgeV(d,e)+edgeV(e,a);float l=length(f);return max((l*l+dot(f,N))/(l+1.),0.);}
// light that would arrive with nothing in the way: the baked map divided by it is the shadow
void open(vec3 P,vec3 N,out vec2 a,out vec4 b,out float c){
  float w=0.,r=0.;for(int i=0;i<4;i++)w+=quadI(N,P,uK[i].c,uK[i].x,uK[i].y)*uK[i].L.g;for(int i=4;i<6;i++)r+=quadI(N,P,uK[i].c,uK[i].x,uK[i].y)*uK[i].L.r;a=vec2(w,r);
  float l[5];for(int j=0;j<5;j++){vec3 q=uLamp[j].xyz;l[j]=quadI(N,P,q,vec3(.0997,0,0),vec3(0,uLampN.y,-uLampN.x)*.0997)*uLamp[j].w;}
  b=vec4(l[0],l[1],l[2],l[3]);c=l[4];}
`;
const SPEC=/* glsl */`
in vec2 vOa; in vec4 vOb; in float vOc;
uniform float uLit[5];
// reflections of the light rig; occ: white, red
vec3 rig(Ltc l,vec3 P,vec3 f,vec2 occ,vec4 ol,float o4){
  vec3 c=vec3(0.);
  for(int i=0;i<4;i++)c+=rect(l.m,P,uK[i])*uK[i].L*occ.x*uG.x;
#ifndef LOW
  for(int i=4;i<6;i++)c+=rect(l.m,P,uK[i])*uK[i].L*occ.y*uG.y;
#ifndef NOLAMP
  for(int j=0;j<5;j++){float k=uLit[j]*(j<4?ol[j]:o4);if(k<.002)continue;Rect r=Rect(uLamp[j].xyz,vec3(.0997,0,0),vec3(0,uLampN.y,-uLampN.x)*.0997,vec3(0));c+=rect(l.m,P,r)*uLamp[j].w*uLampC*k;}
#endif
#endif
  return c*f;}
`;
/* ---------------------------------------------------------------- rubber: a lathe, so it stays still in space and only its print turns */
export const RUBV=/* glsl */`${VL}
in vec3 position,normal; in vec2 aux; uniform mat4 modelMatrix,viewMatrix,projectionMatrix;
out vec3 vP,vN; out vec4 vT; out vec2 vOa; out vec4 vOb; out float vOc;
void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=mat3(modelMatrix)*normal;vT=vec4(position.x,aux.x,length(position.yz),aux.y);
#ifdef BAKED
 open(vP,vN,vOa,vOb,vOc);
#else
 vOa=vec2(0.);vOb=vec4(0.);vOc=0.;
#endif
#ifdef MIRROR
 w.z=-w.z;
#endif
 gl_Position=projectionMatrix*viewMatrix*w;}`;
export const RUBF=/* glsl */`${SPEC}
in vec3 vP,vN; in vec4 vT;
uniform sampler2D tRub,tSide,tE0,tE1; uniform sampler2DArray tTiles; uniform float uTurn,uBlur,uIdx,uPrint,uAmb; uniform int uTile[6]; uniform vec4 uEm; uniform vec3 uEm2; uniform mat3 uLoc; uniform float uFree,uDim;
float gPh=0.;
vec4 tileAt(float u,float x,vec2 dx,vec2 dy){float k=mod(floor(u*6.),6.);vec2 q=vec2(x/.2953+.5,(fract(u*6.)-.5)*1.0638+.5);
  if(q.x<0.||q.x>1.||q.y<0.||q.y>1.)return vec4(0.);float l=float(uTile[int(k)]);if(l<0.)return vec4(0.);vec4 c=textureGrad(tTiles,vec3(q.x,1.-q.y,l),dx,dy);if(l>=9.&&l<26.5){gPh=1.;vec2 e=abs(q-.5)*vec2(.2953,.3544)-(vec2(.14765,.1772)-.020);float d=length(max(e,0.))-.020+min(max(e.x,e.y),0.);c.a=1.-ss(-.0006,.0006,d);c.rgb=pow(c.rgb,vec3(1.12))*1.12;}return c;}
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP); float x=vT.x,rad=vT.z,turn=vT.y+uTurn; float side=ss(.176,.181,abs(x)),sg=x<0.?-1.:1.;
#ifdef PLAIN
  side=0.;
#endif
  // print
  float u=turn+1./3.; vec2 g=vec2(x/.2953,vT.y*6.*1.0638),dx=dFdx(g),dy=dFdy(g); if(abs(dx.y)>.5||abs(dy.y)>.5){dx.y=0.;dy.y=0.;} dx.y=-dx.y;dy.y=-dy.y;
  vec4 t=vec4(0.);
  if(uBlur<.0012)t=tileAt(u,x,dx,dy);
  else{float j=h12(gl_FragCoord.xy)-.5;vec2 e=vec2(0,uBlur*6./9.);for(int i=0;i<10;i++){vec4 c=tileAt(u+uBlur*((float(i)+.5+j)/10.-.5),x,vec2(dx.x,0.),vec2(0.,max(abs(dy.y),e.y)));t+=vec4(c.rgb*c.a,c.a);}t/=10.;t.rgb/=max(t.a,1e-3);}
  t.a*=(1.-side)*uPrint;
  // tread and side share one 256 mm tile of worn rubber
  vec2 tu=vec2(mix(x,rad,side)/.256,turn*9.),tx=dFdx(tu),ty=dFdy(tu); if(abs(tx.y)>1.||abs(ty.y)>1.){tx.y=.004;ty.y=.004;}
  ty.y+=uBlur*9.; vec4 R=textureGrad(tRub,tu,tx,ty); float H=R.b,D=R.a,B=texture(tNoise,vec2(x/.8,turn*3.)).r;
  vec2 su=vec2(turn*sg,(.358-rad)/.118),sx=dFdx(su),sy=dFdy(su); if(abs(sx.x)>.3||abs(sy.x)>.3){sx.x=.0005;sy.x=.0005;}
  vec4 S=side>0.?textureGrad(tSide,su,sx,sy+vec2(uBlur,0.)):vec4(0.); float SP=S.a*side;
  float wa=mix(1.,.30,gPh),use=H*.85+D*.45+B*.40+.07,keep=1.-ss(.93,1.10,use)*wa,p=t.a*mix(.10,1.,keep);
  float band=ss(.3245,.3250,rad)*(1.-ss(.3345,.3350,rad))*side, dust=ss(.35,.95,D)*mix(.35+.65*ss(.45,.75,B),.35,side);
  vec3 base=mix(vec3(.0075,.0073,.0072),vec3(.036,.0343,.0328),dust), pc=mix(t.rgb,vec3(.09,.085,.08),ss(.45,1.,D)*.30*wa);
  vec3 col=mix(base,pc,p); col=mix(col,mix(vec3(.70,.010,.010),vec3(.16,.03,.03),dust*.6),band*.96); col=mix(col,mix(vec3(.78,.77,.74),vec3(.30,.29,.28),dust*.8),SP);
  float G=.5+(B-.5)*.9-(D-.5)*.35, r=.66-.42*(G-.5); r=mix(r,.40-.22*(G-.5),p); r=mix(r,.45,max(band,SP)); r=clamp(r,.2,.95);
  // micro relief, slopes in metres per metre
  float ang=vT.y*2.*PI; vec3 Tx=vec3(1,0,0),Tr=vec3(0,sin(ang),cos(ang)),Ta=vec3(0,cos(ang),-sin(ang));
  vec2 sl=R.rg*mix(.62,.16,side); vec3 grad=mix(Tx,Tr,side)*sl.x+Ta*sl.y+side*(Ta*S.r*sg-Tr*S.g); grad=uLoc*grad; vec3 n=normalize(N-grad); if(dot(n,V)<.02)n=normalize(n+V*(.02-dot(n,V)));
  float nv=sat(dot(n,V));
#ifdef BAKED
  vec2 eu=vec2((uIdx+(vT.w*254.+1.)/256.)/3.,vT.y+.5); vec4 e0=texture(tE0,eu); vec3 e1=texture(tE1,eu).rgb; e0*=e0*uEm; e1*=e1*uEm2.y;
  float key=max(dot(n,normalize(vec3(.12,-1.,1.15))),0.)/max(dot(N,normalize(vec3(.12,-1.,1.15))),.2); key=mix(1.,min(key,2.2),.8);
  vec3 E=e0.x*key*uG.x*vec3(.925,1.,1.075)+e0.y*uG.y*vec3(1.,.03,.016)+(e0.z*uLit[0]+e0.w*uLit[1]+e1.x*uLit[2]+e1.y*uLit[3]+e1.z*uLit[4])*uLampC;
  vec2 occ=sat(vec2(e0.x,e0.y)*1.02/max(vOa,1e-4)); vec4 ol=sat(vec4(e0.zw,e1.xy)/max(vOb,1e-4)); float o4=sat(e1.z/max(vOc,1e-4)); float ao=occ.x;
#ifdef FREE
  if(uFree>.001){mat3 I=basis(n,V);vec3 F=vec3(0.);for(int i=0;i<4;i++)F+=rect(I,vP,uK[i])*uK[i].L*uG.x;E=mix(E,F*.92,uFree);occ=mix(occ,vec2(1.,.0),uFree);ol*=1.-uFree;o4*=1.-uFree;ao=mix(ao,1.,uFree);}
#endif
#else
  mat3 I=basis(n,V); vec3 E=vec3(0.); float ao=uAmb; for(int i=0;i<4;i++)E+=rect(I,vP,uK[i])*uK[i].L*uG.x; for(int i=4;i<6;i++)E+=rect(I,vP,uK[i])*uK[i].L*uG.y; vec2 occ=vec2(ao); vec4 ol=vec4(ao);float o4=ao;
#endif
  vec3 c=col*E*.96;
#ifndef LOW
  Ltc l=ltc(basis(n,V),nv,r); vec3 f0=vec3(.04); c+=rig(l,vP,fres(l,f0),occ,ol,o4);
  vec2 ab=dfg(nv,r); c+=env(reflect(-V,n),r)*(f0*ab.x+ab.y)*mix(.35,1.,ao);
#endif
  put(c*uDim);}`;
/* ---------------------------------------------------------------- machined and anodised metal */
export const METV=VL.replace('uniform Rect uK[6]; uniform vec4 uLamp[5]; uniform vec2 uLampN;','')+GEOV;
export const METF=/* glsl */`
in vec3 vP,vN,vO,vOn; in vec4 vA; uniform sampler2D tMet; uniform vec3 uCol,uEdge; uniform vec4 uM;    // roughness, tile, dirt, coat
uniform float uEx,uDim; uniform float uLit[5]; uniform vec3 uSelf; uniform float uSelfOn;
void main(){
  vec3 N=normalize(vN),V=normalize(uCam-vP),q=vO/uM.y,b=pow(abs(vOn),vec3(6.)); b/=b.x+b.y+b.z; vec2 m=texture(tMet,q.yz).rg*b.x+texture(tMet,q.xz).rg*b.y+texture(tMet,q.xy).rg*b.z;
  float k=vA.x,e=ss(.56,.74,k),cav=1.-ss(.30,.47,k),ao=pow(mix(vA.z,vA.y,uEx),.72); vec3 f0=mix(uCol,uEdge,e*.85); f0=mix(f0,vec3(.012,.011,.010),cav*uM.z);
  float r=clamp(uM.x+(m.x-.5)*.25+cav*.22+m.y*.12,.09,.9); if(dot(N,V)<.02)N=normalize(N+V*(.02-dot(N,V))); float nv=sat(dot(N,V));
  float so=sat(pow(nv+ao,exp2(-16.*r-1.))-1.+ao); so*=mix(ao,1.,.6);
  mat3 B=basis(N,V); Ltc l=ltc(B,nv,r); vec3 s=vec3(0.);
  for(int i=0;i<4;i++)s+=rect(l.m,vP,uK[i])*uK[i].L*uG.x;
#ifndef LOW
  for(int i=4;i<6;i++)s+=rect(l.m,vP,uK[i])*uK[i].L*uG.y;
#endif
#ifdef LAMPS
  for(int j=0;j<5;j++){if(uLit[j]<.002)continue;s+=rect(l.m,vP,Rect(uLamp[j].xyz,vec3(.0997,0,0),vec3(0,uLampN.y,-uLampN.x)*.0997,vec3(0)))*uLamp[j].w*uLampC*uLit[j];}
#endif
  vec3 c=s*fres(l,f0)*so;
#ifdef SELF
  c+=rect(l.m,vP,Rect(uSelf,vec3(.1,0,0),vec3(0,0,-.1),vec3(0)))*uSelfOn*vec3(1.,.012,.005)*1.7*fres(l,f0)*mix(so,1.,.8);
#endif
  vec3 R=reflect(-V,N); vec2 ab=dfg(nv,r); c+=env(R,r)*(f0*ab.x+ab.y)*so;
#ifdef COAT
  Ltc l2=ltc(B,nv,.12+(m.x-.5)*.1); vec3 s2=vec3(0.); for(int i=0;i<4;i++)s2+=rect(l2.m,vP,uK[i])*uK[i].L*uG.x; c=c*(1.-.05*uM.w)+(s2*fres(l2,vec3(.04))+env(R,.12)*(.04+.96*pow(1.-nv,5.)))*so*uM.w;
#endif
  put(c*uDim);}`;
// a brake that has worked: colour runs from dull red to orange with heat
export const HEAT=METF.replace('uniform float uEx,uDim;','uniform float uEx,uDim,uHeat,uPick,uMute; uniform vec3 uRing;').replace('put(c*uDim);}',`float rr=length(vO.yz),w=ss(uRing.x-.012,uRing.x+.010,rr)*(1.-ss(uRing.y-.006,uRing.y+.004,rr)),ang=atan(vO.y,vO.z),nn=texture(tNoise,vec2(ang*1.6,rr*9.)).r,T=uHeat*w*mix(.70,1.10,nn)*(.80+.34*ss(.112,.140,rr))+uHeat*w*(1.-ao)*.75; T=clamp(T,0.,1.45);
  vec3 em=vec3(1.,.105+.30*T*T,.006+.05*T*T*T)*pow(T,2.9)*5.4; c=c*(1.-.80*min(T*1.2,1.))+em; if(uRing.x<.15){float hl=ss(.42,.80,1.-ao)*w;c=c*(1.-.66*uMute)+vec3(1.,.30,.10)*uPick*hl*5.;}else c+=vec3(1.,.26,.075)*uPick*uRing.z*(.25+.75*nv*nv)*(.45+.55*ao); put(c*uDim);}`);
/* ---------------------------------------------------------------- wet asphalt */
export const FLOV=/* glsl */`${VL}
in vec3 position; uniform mat4 modelMatrix,viewMatrix,projectionMatrix; out vec3 vP; out vec2 vOa; out vec4 vOb; out float vOc;
void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;open(vP,vec3(0,0,1),vOa,vOb,vOc);gl_Position=projectionMatrix*viewMatrix*w;}`;
export const FLOF=/* glsl */`
#define NOLAMP
${SPEC}
in vec3 vP; uniform sampler2D tAs,tAsC,tWord,tF0,tF1,tRef; uniform vec4 uFm; uniform vec3 uFm2; uniform vec4 uWord; uniform vec4 uWordS; uniform vec4 uBox; uniform vec2 uRes; uniform float uRefl; uniform vec4 uFa,uSeg; uniform vec2 uWt;
void main(){
  vec3 V=normalize(uCam-vP); vec2 uv=vP.xy*2.; float a;vec4 A=slab(tAs,tAsC,uv,a); a=pow(a,2.2); vec3 c0=vec3(1.012,1.,.99)*a; float h=A.b,rg=mix(.46,.66,h);
  vec2 d=vP.xy-uWord.xy; float yc=cos(uWord.w),ys=sin(uWord.w); vec2 w=vec2((d.x*yc+d.y*ys-uWordS.x)/uWordS.y,(d.y*yc-d.x*ys)/uWordS.z); float wd=texture(tWord,vec2(w.x,1.-w.y)).r*step(0.,w.x)*step(w.x,1.)*step(0.,w.y)*step(w.y,uWordS.w);
  float n1=texture(tNoise,vP.xy*.31).r,n2=texture(tNoise,vP.xy*1.9+.3).r,n3=texture(tNoise,vP.yx*.085+uWt).r;
  float worn=ss(.80,1.02,h*.55+n1*.55+n2*.45),p=wd*(1.-worn),lvl=ss(.30,.72,n3*.86+n1*.14)*1.05-.20,wet=ss(-.34,.30,lvl-h)*(1.-.55*p);
  vec3 col=mix(c0,vec3(.74,.73,.70),p); col=mix(col,vec3(.006),wet*.45); float r=mix(mix(rg,.42,p),.10,wet);
  vec3 n=normalize(vec3(-A.rg*(1.-wet)*mix(1.,.55,p),1.)); if(dot(n,V)<.02)n=normalize(n+V*(.02-dot(n,V))); float nv=sat(dot(n,V));
  vec2 eu=(vP.xy-uBox.xz)/(uBox.yw-uBox.xz); vec4 e0=texture(tF0,eu); vec3 e1=texture(tF1,eu).rgb; e0*=e0*uFm; e1*=e1*uFm2.x;
  vec3 E=e0.x*uG.x*vec3(.925,1.,1.075)+e0.y*uG.y*vec3(1.,.03,.016)+(e0.z*uLit[0]+e0.w*uLit[1]+e1.x*uLit[2]+e1.y*uLit[3]+e1.z*uLit[4])*uLampC;
  vec3 k=normalize(vec3(.3,-.5,1.)); float key=sat(dot(n,k))/k.z; vec3 c=col*E*mix(1.,key,.8)*.96*A.a;
  float fall=mix(1.,uFa.w,ss(uFa.z,uFa.z+1.5,distance(vP.xy,uFa.xy))); if(dot(uSeg,uSeg)>0.){vec2 e=uSeg.zw-uSeg.xy,g=vP.xy-uSeg.xy;float q=length(g-e*sat(dot(g,e)/dot(e,e)));fall*=1.-.86*exp(-q*q*60.)-.12*exp(-q*3.);} c*=fall; vec2 occ=sat(vec2(e0.x,e0.y)*1.02/max(vOa,1e-4))*fall;
  Ltc l=ltc(basis(n,V),nv,r); vec3 f0=vec3(.04); c+=rig(l,vP,fres(l,f0),occ,vec4(1.),1.)*A.a;
  vec2 ab=dfg(nv,r); vec2 sc=gl_FragCoord.xy/uRes; float dist=length(uCam-vP); vec2 off=n.xy*vec2(.10,.16)/dist; float lod=mix(3.8,1.6,wet);
  vec3 rf=textureLod(tRef,sc+off,lod).rgb*.4+textureLod(tRef,sc+off*1.6+vec2(0.,.014),lod).rgb*.3+textureLod(tRef,sc+off*1.6-vec2(0.,.014),lod+.6).rgb*.3; c+=rf*(f0*ab.x+ab.y)*mix(.55,1.,wet)*A.a*uRefl*mix(1.,ss(uFa.z+.95,uFa.z+.25,distance(vP.xy,uFa.xy)),step(uFa.w,.99));
  put(c);}`;
/* ---------------------------------------------------------------- still scenery with its light already in the map */
export const BAKV=/* glsl */`in vec3 position; in vec2 uv; uniform mat4 modelMatrix,viewMatrix,projectionMatrix; out vec3 vP; out vec2 vU;
void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vU=uv;
#ifdef MIRROR
 w.z=-w.z;
#endif
 gl_Position=projectionMatrix*viewMatrix*w;}`;
export const BAKF=/* glsl */`in vec3 vP; in vec2 vU; uniform sampler2D tMap; uniform vec4 uR0,uR1,uR2; uniform vec3 uMx; uniform vec2 uFz;
void main(){vec3 a=texture(tMap,uR0.xy+vU*uR0.zw).rgb,b=texture(tMap,uR1.xy+vU*uR1.zw).rgb,d=texture(tMap,uR2.xy+vU*uR2.zw).rgb;put((a*a*uMx.x*uG.x+b*b*uMx.y*uG.y+d*d*uMx.z*uG.z)*(1.-ss(uFz.x,uFz.y,vP.z)));}`;
export const LEDV=/* glsl */`in vec3 position; uniform mat4 modelMatrix,viewMatrix,projectionMatrix; out vec3 vO,vP; void main(){vO=position;vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;
#ifdef MIRROR
 w.z=-w.z;
#endif
 gl_Position=projectionMatrix*viewMatrix*w;}`;
export const LEDF=/* glsl */`in vec3 vO,vP; uniform float uOn;
void main(){vec2 q=vO.xz*92.; float d=length(q-floor(q+.5)),w=fwidth(q.x)*.7,k=ss(.36+w,.16-w,d); k=mix(k,.33,sat(w*2.2-.4)); vec3 c=vec3(1.,.010,.004)*2.6*(k+.10)*uOn;
 vec3 V=normalize(uCam-vP); c+=vec3(.010,.0012,.001)*(k*.8+.3)+env(reflect(-V,vec3(0,-uLampN.x,-uLampN.y)),.25)*.05; put(c);}`;

/* kerb: painted concrete, light from the map, paint worked out here */
export const KERF=/* glsl */`in vec3 vP; in vec2 vU; uniform sampler2D tMap,tAs; uniform vec4 uR0,uR1,uR2; uniform vec3 uMx;
void main(){vec3 a=texture(tMap,uR0.xy+vU*uR0.zw).rgb,b=texture(tMap,uR1.xy+vU*uR1.zw).rgb,d=texture(tMap,uR2.xy+vU*uR2.zw).rgb; vec3 E=a*a*uMx.x*uG.x+b*b*uMx.y*uG.y+d*d*uMx.z*uG.z;
  vec2 q=vP.xy; float n=texture(tNoise,q*.62).r,n2=texture(tNoise,q*3.1+.4).r,n3=texture(tNoise,q*.17+.2).r; vec4 A=texture(tAs,q*2.); float h=A.b;
  float f=fract(q.x/1.4),w=fwidth(q.x/1.4),st=ss(.5-w,.5+w,f)*(1.-ss(1.-w,1.,f)); vec3 c=mix(vec3(.66,.65,.62),vec3(.58,.012,.012),st);
  float wear=ss(.66,.84,n*.40+n2*.35+h*.34); c=mix(c,vec3(.10,.095,.09),wear); c=mix(c,vec3(.03),ss(.52,.72,n3)*.85); c*=.75+.5*n2;
  vec3 N=normalize(cross(dFdx(vP),dFdy(vP)));if(N.z<0.)N=-N;vec3 m=normalize(N-vec3(A.rg*.6,0.));E*=sat(1.+dot(m-N,vec3(.4,-1.3,.6)));
  vec3 V=normalize(uCam-vP);float nv=sat(dot(m,V));vec2 ab=dfg(nv,.5);put(c*E+E*.10*(.04*ab.x+ab.y));}`;

/* plain solids: one colour, one roughness, lit by the rig; instanced when INST is set */
export const SOLV=/* glsl */`in vec3 position,normal;
#ifdef INST
in mat4 instanceMatrix;
#endif
uniform mat4 modelMatrix,viewMatrix,projectionMatrix; out vec3 vP,vN,vO,vOn; void main(){vec4 p=vec4(position,1.);vec3 n=normal;vO=position;vOn=normal;
#ifdef INST
 p=instanceMatrix*p;n=mat3(instanceMatrix)*n;
#endif
 vec4 w=modelMatrix*p;vP=w.xyz;vN=mat3(modelMatrix)*n;gl_Position=projectionMatrix*viewMatrix*w;}`;
export const SOLF=/* glsl */`in vec3 vP,vN,vO,vOn; uniform vec3 uCol; uniform vec4 uM; uniform sampler2D tMet; uniform mat3 uEnv;
void main(){vec3 N=normalize(vN),V=normalize(uCam-vP);vec2 m=texture(tMet,(vP.xz+vP.yy*.7)*6.).rg;float r=clamp(uM.x+(m.x-.5)*.3+m.y*.1,.1,.9);if(dot(N,V)<.02)N=normalize(N+V*(.02-dot(N,V)));float nv=sat(dot(N,V));mat3 I=basis(N,V);Ltc l=ltc(I,nv,r);vec3 f0=mix(vec3(.04),uCol,uM.y),S=vec3(0.),E=vec3(0.);
 for(int i=0;i<6;i++){S+=rect(l.m,vP,uK[i])*uK[i].L;if(uM.y<.5)E+=rect(I,vP,uK[i])*uK[i].L;}vec2 ab=dfg(nv,r);put(S*fres(l,f0)+E*uCol*(1.-uM.y)+env(uEnv*reflect(-V,N),r)*(f0*ab.x+ab.y));}`;
