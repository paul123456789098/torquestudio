import * as THREE from 'three'; import {U,material,share,RUBV,RUBF} from './mat.js'; import {lathe} from './tyre.js';
const V3=(...a)=>new THREE.Vector3(...a),V4=(...a)=>new THREE.Vector4(...a),RED=[1,.03,.016],WH=[.86,.93,1];
export const TR=.36;
// lights ride with the window: a long box from the upper left, a raking strip from the right, red from below
function lamp(c,t,w,h,W,col){const C=V3(...c),d=V3(...t).sub(C).normalize(),z=d.negate(),x=V3(0,0,1).cross(z).normalize(),y=z.clone().cross(x),L=W/(Math.PI*w*h);return{c:C,x:x.multiplyScalar(w/2),y:y.multiplyScalar(h/2),L:V3(...col).multiplyScalar(L)}}
export const TOPRIG=()=>[lamp([-1.30,.20,1.20],[0,0,.25],1.9,.24,50,WH),lamp([1.42,.10,.80],[0,0,.34],1.7,.15,30,WH),lamp([0,1.75,.85],[0,0,.05],2.7,.18,24,WH),lamp([.2,-1.7,2.0],[0,0,0],1.6,.5,5,WH),lamp([1.7,-1.5,.55],[.3,-.2,.1],1.2,.16,9,RED),lamp([-1.8,1.9,.35],[0,.3,.1],1.2,.14,6,RED)];
export const GRF=/* glsl */`
in vec3 vP; uniform sampler2D tAs,tAsC,tRows; uniform vec4 uRow[3]; uniform vec4 uTy; uniform vec4 uGd; uniform float uSeed; uniform vec2 uTa; uniform vec4 uCard[3];   // uRow: centre y, direction, printed to x; uTy: x,y,on; uGd: promo y, top y, half width, bottom y
vec2 rt2(vec2 p){return vec2(p.x*uTa.x+p.y*uTa.y,p.y*uTa.x-p.x*uTa.y);}
float cyl(vec3 o,vec3 d){if(uTy.z<.5)return 1.;float k=uTy.w,R=.36*k;o.xy=rt2(o.xy-uTy.xy);d.xy=rt2(d.xy);vec2 q=vec2(o.x,o.z-R),e=d.xz;float a=dot(e,e),b=dot(q,e),c=dot(q,q)-R*R*.995,D=b*b-a*c;if(D<0.)return 1.;float t=(-b+sqrt(D))/a;if(t<0.)return 1.;float t0=max((-b-sqrt(D))/a,0.),y0=o.y+d.y*t0,y1=o.y+d.y*t;return (min(abs(y0),abs(y1))<.2*k||y0*y1<0.)?0.:1.;}
float shade(vec3 P,Rect r,float j){float s=0.;for(int i=0;i<6;i++){vec2 q=vec2(fract(j+float(i)*.7548777),fract(j*1.37+float(i)*.5698403))*2.-1.;s+=cyl(P+vec3(0,0,.0015),normalize(r.c+r.x*q.x+r.y*q.y-P));}return s/6.;}
void main(){
  vec3 V=normalize(uCam-vP),P=vP; vec2 uv=P.xy*2.; float a;vec4 A=slab(tAs,tAsC,uv,a);a=pow(a,2.2);float h=A.b;
  float n1=texture(tNoise,P.xy*.31).r,n2=texture(tNoise,P.xy*1.9+.3).r,n3=texture(tNoise,P.yx*.11+.37).r,n4=texture(tNoise,P.xy*vec2(.9,.06)+.7).r;
  vec3 col=vec3(1.012,1.,.99)*a*a*4.6*mix(.70,1.2,n3); float r=mix(.46,.66,h),paint=0.,fresh=0.;
  float worn=ss(.86,1.04,h*.52+n1*.42+n2*.40);
  // old skid marks
  float sk=0.;for(int i=0;i<3;i++){float k=float(i),c=P.y+.8+k*1.35+(P.x*(.10-.05*k)+P.x*P.x*(.035-.03*k)),w=.085+.03*k;sk+=ss(w,w*.72,abs(c))*(.35+.65*ss(.35,.75,texture(tNoise,vec2(P.x*.12+k*.3,c*5.)).r))*(.7-.2*k);} col*=1.-.55*sat(sk)*(1.-h*.35);
  // lines printed by the tyre
  for(int i=0;i<3;i++){vec4 R=uRow[i];float v=(P.y-R.x)/.405+.5;if(v<0.||v>1.)continue;float on=R.y>0.?step(P.x,R.z):step(R.z,P.x);if(on<.5)continue;vec2 q=vec2(P.x/(2.*uGd.z)+.5,(float(i)+1.-v)/3.);vec2 pt=textureLod(tRows,q,0.).rg;paint=pt.r;worn=mix(worn,ss(1.0,1.2,h*.52+n1*.42+n2*.40),pt.g);fresh=exp(-abs(P.x-R.z)*2.2)*uTy.z*step(abs(uTy.y-R.x),.01);
    float tr=ss(.2025,.19,abs(P.y-R.x))*(.5+.5*ss(.3,.7,n4));col*=1.-.16*tr*(1.-paint);}
  float p=paint*(1.-worn*.9); vec3 pc=vec3(.76,.75,.72)*(1.-.18*n2);
  // the run-off: red paint with a white edge
  float ln=ss(.0315,.030,abs(P.y-uGd.x)),rd=ss(uGd.x+.0006,uGd.x-.0006,P.y),top=ss(.0215,.020,abs(P.y-uGd.y)),bt=ss(.0215,.020,abs(P.y-uGd.w-.19)),wr=ss(.94,1.10,h*.55+n1*.40+n2*.40);
  vec3 rc=vec3(.35,.0030,.0032)*(.70+.60*n2)*(1.-.35*sat(sk)); float q=rd*(1.-wr*.93); col=mix(col,rc,q); r=mix(r,.60+.12*n2,q);
  float l=max(max(ln,top),bt)*(1.-ss(.80,.98,h*.52+n1*.42+n2*.40)); col=mix(col,vec3(.72,.71,.68),l); col=mix(col,pc,p); r=mix(r,.42,max(p,l)); r=mix(r,.12,fresh*p);
  float kb=P.y-uGd.w; if(kb<.17){float fx=fract(P.x/.52+.13),wx=fwidth(P.x/.52),st=ss(.5-wx,.5+wx,fx)*(1.-ss(1.-wx,1.,fx));vec3 kc=mix(vec3(.70,.69,.66),vec3(.42,.004,.004),st);float ww=ss(.74,.92,n1*.40+n2*.35+h*.34);kc=mix(kc,vec3(.09,.085,.08),ww)*(.72+.5*n2);float rb=sin(kb*2.*PI/.034);col=kc*(.80+.20*rb);A.rg*=.45;A.g+=rb*.22*ss(0.,.01,kb)*ss(.17,.16,kb);q=1.;r=.55;col*=mix(.26,1.,ss(.0135,.0155,kb))*(1.+.55*ss(.0150,.0165,kb)*ss(.021,.0175,kb));}
  float wet=ss(-.30,.26,ss(.40,.80,n3*.8+n1*.2)*.95-.22-h)*(1.-.75*rd)*(1.-p*.6); col=mix(col,vec3(.006),wet*.40); r=mix(r,.13,wet);
  vec3 n=normalize(vec3(-A.rg*(1.-wet*.92)*mix(1.,.46,max(p,q)),1.)); A.a=mix(A.a,1.,max(p,q)*.42); float nv=sat(dot(n,V));
  float j=h12(gl_FragCoord.xy+uSeed*17.),k=uTy.w,R0=.36*k; vec2 tq=rt2(P.xy-uTy.xy); float dx=abs(tq.x),near=step(dx,1.9*k+.1)*step(abs(tq.y),1.6*k+.1)*step(.5,uTy.z); vec2 q2=vec2(max(dx,.004*k),max(abs(tq.y)-.17*k,0.)); float ao=A.a*(1.-uTy.z*.92*(R0*R0/(R0*R0+q2.x*q2.x*1.5))*exp(-q2.y*q2.y*60./(k*k))*ss(1.4*k,.2*k,dx));
  for(int i=0;i<3;i++){vec4 C=uCard[i];if(C.w<=0.)continue;vec2 e=P.xy-C.xy;float cs=cos(C.z),sn=sin(C.z);e=abs(vec2(e.x*cs+e.y*sn,e.y*cs-e.x*sn))-vec2(.15,.2075)+.012;float d=length(max(e,0.))+min(max(e.x,e.y),0.)-.012;ao*=1.-.80*exp(-max(d,0.)*(150./C.w));vec2 f=P.xy-C.xy+vec2(-.010,.012)*C.w;f=abs(vec2(f.x*cs+f.y*sn,f.y*cs-f.x*sn))-vec2(.15,.2075)+.012;float d2=length(max(f,0.))+min(max(f.x,f.y),0.)-.012;ao*=mix(.45,1.,ss(-.004,.012*C.w,d2));}
  mat3 I=basis(n,V); Ltc lt=ltc(I,nv,r); vec3 E=vec3(0.),S=vec3(0.);
  for(int i=0;i<6;i++){Rect R=uK[i];float s=near>.5&&(i<3||i==4)?shade(P,R,fract(j+float(i)*.31)):1.;if(s<=0.)continue;E+=rect(I,P,R)*R.L*s;if(i<3)S+=rect(lt.m,P,R)*R.L*s;}
  vec3 c=col*(E+vec3(.020,.0205,.0225))*ao*.96+S*fres(lt,vec3(mix(.04,.022,q)))*ao*mix(1.,.55,q); put(c);}`;
export const GRV=/* glsl */`in vec3 position; uniform mat4 modelMatrix,viewMatrix,projectionMatrix; out vec3 vP; void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
/* scratch card: paper with a printed face, foil over the picture, a mask that remembers where the tyre has been */
const CDV=/* glsl */`in vec3 position,normal; uniform mat4 modelMatrix,viewMatrix,projectionMatrix; out vec3 vP,vN,vO; void main(){vO=position;vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*w;}`;
const CDF=/* glsl */`in vec3 vP,vN,vO; uniform sampler2D tFace,tBase,tFest,tMask,tMet; uniform float uDone,uAng;
void main(){vec3 N=normalize(vN),V=normalize(uCam-vP); vec2 u=vO.xy/vec2(.30,.415)+.5,a=(vO.xy-vec2(0.,.0235))/vec2(.27,.324)+.5; vec3 col=pow(texture(tFace,vec2(u.x,1.-u.y)).rgb,vec3(2.2)); float r=.42,m=0.; vec3 f0=vec3(.04),n=N;
  if(vO.z>.0019&&a.x>0.&&a.x<1.&&a.y>0.&&a.y<1.){vec2 t=vec2(a.x,1.-a.y); float k=texture(tMask,t).r,ns=texture(tNoise,vO.xy*7.).r,n2=texture(tNoise,vO.xy*31.).r; k=max(k,uDone*1.6-ns*.8+ .0); float th=.42+(n2-.5)*.55, cut=ss(th-.05,th+.05,k); vec2 e=vec2(.0032,.0027); vec2 g=vec2(texture(tMask,t+vec2(e.x,0.)).r-texture(tMask,t-vec2(e.x,0.)).r,texture(tMask,t-vec2(0.,e.y)).r-texture(tMask,t+vec2(0.,e.y)).r);
    vec3 fe=pow(texture(tFest,t).rgb,vec3(2.2)),ba=pow(texture(tBase,t).rgb,vec3(2.2)); float L=lum(ba); vec2 mt=texture(tMet,vO.xy*5.).rg;
    // foil: the everyday picture printed on brushed silver
    L=pow(L,.62); vec3 fo=mix(vec3(.045,.045,.050),vec3(.66,.66,.69),L); fo=mix(fo,ba,.20); fo*=.90+.14*ss(.35,.65,abs(fract((vO.x+vO.y)*330.)-.5)*2.); float rf=.40+(mt.x-.5)*.30; float s1=texture(tNoise,vec2(vO.x*1.3+vO.y*.2,vO.y*46.)).r-.5; vec3 nf=normalize(N+vec3(s1*.006,s1*.035,0.)+vec3(-g*.30,0.));
    vec3 rv=fe; float dust=ss(.70,.92,ns*.6+n2*.5)*ss(.35,.9,k)*(1.-uDone); rv=mix(rv,vec3(.42,.42,.43),dust*.75);
    col=mix(fo*.62,rv,cut); f0=mix(fo*.55+.05,vec3(.045),cut); r=mix(rf,.22+.10*n2,cut); n=normalize(mix(nf,N,cut)); m=1.-cut;}
  float nv=max(dot(n,V),.02); mat3 I=basis(n,V); Ltc lt=ltc(I,nv,clamp(r,.1,.9)); vec3 E=vec3(.03),S=vec3(0.); for(int i=0;i<6;i++){E+=rect(I,vP,uK[i])*uK[i].L;S+=rect(lt.m,vP,uK[i])*uK[i].L;}
  vec2 ab=dfg(nv,r); vec3 R=reflect(-V,n); put(col*E*.96+S*fres(lt,f0)+env(vec3(R.x,R.z,R.y),r)*(f0*ab.x+ab.y)*1.6);}`;
export function ground(A){
  const{T,J}=A,bg=new THREE.Scene(),fg=new THREE.Scene(),u={tAs:{value:T.as},tAsC:{value:T.asc},tRows:{value:null},uRow:{value:[V4(),V4(),V4()]},uTy:{value:V4()},uGd:{value:V4()},uSeed:{value:0},uTa:{value:new THREE.Vector2(1,0)},uCard:{value:[V4(),V4(),V4()]}};
  const f=new THREE.Mesh(new THREE.PlaneGeometry(1,1),material(GRV,GRF,u));f.frustumCulled=false;bg.add(f);
  // the printing tyre: same rubber, the line of type wrapped round the tread, mirrored as on a press
  const fs=RUBF.replace('void main(){','uniform sampler2D tRows;uniform vec4 uRw,uTy;uniform vec4 uGd;\nvoid main(){').replace(/ vec4 t=vec4\(0\.\);[\s\S]*?  t\.a\*=\(1\.-side\)\*uPrint;/,` vec4 t=vec4(0.);
  {float al=atan((vP.x-uTy.x)*uRw.y,.36-vP.z),xf=uTy.x+uRw.y*.36*al,v=(vP.y-uTy.y)/.405+.5;vec2 q=vec2(xf/(2.*uGd.z)+.5,(uRw.x+1.-v)/3.);vec2 ga=dFdx(q),gb=dFdy(q);if(abs(ga.x)>.2||abs(gb.x)>.2){ga.x=.0003;gb.x=.0003;}if(q.x>0.&&q.x<1.&&v>0.&&v<1.){float m=textureGrad(tRows,q,ga+vec2(uBlur*1.6,0.),gb).r;t=vec4(vec3(.76,.75,.72),m*(1.-side));}}`);
  const tu={tRub:{value:T.rub},tSide:{value:T.side},tE0:{value:null},tE1:{value:null},tTiles:{value:T.tiles},uLit:{value:[0,0,0,0,0]},uEm:{value:V4()},uEm2:{value:V3(1,1,1)},uTurn:{value:0},uBlur:{value:0},uIdx:{value:0},uPrint:{value:1},uAmb:{value:.92},uDim:{value:1},uFree:{value:0},uTile:{value:new Int32Array(6)},uLoc:{value:new THREE.Matrix3()},tRows:u.tRows,uTy:u.uTy,uGd:u.uGd,uRw:{value:V4()}};
  const ty=new THREE.Mesh(lathe(J.ov,384),material(RUBV,fs,tu,{NOLAMP:1}));ty.rotation.z=Math.PI/2;ty.frustumCulled=false;fg.add(ty);tu.uLoc.value.setFromMatrix4(new THREE.Matrix4().makeRotationZ(Math.PI/2));
  const li=new THREE.Mesh(lathe(J.iv,128,true),material(RUBV,RUBF,{...tu,uAmb:{value:.25},uPrint:{value:0}},{NOLAMP:1,PLAIN:1}));ty.add(li);li.frustumCulled=false;
  // cards
  const sh=new THREE.Shape(),w=.15,h=.2075,q=.012;sh.moveTo(-w+q,-h);sh.lineTo(w-q,-h);sh.absarc(w-q,-h+q,q,-Math.PI/2,0);sh.lineTo(w,h-q);sh.absarc(w-q,h-q,q,0,Math.PI/2);sh.lineTo(-w+q,h);sh.absarc(-w+q,h-q,q,Math.PI/2,Math.PI);sh.lineTo(-w,-h+q);sh.absarc(-w+q,-h+q,q,Math.PI,Math.PI*1.5);
  const cg=new THREE.ExtrudeGeometry(sh,{depth:.0014,bevelEnabled:true,bevelThickness:.0004,bevelSize:.0004,bevelSegments:2,curveSegments:10}).translate(0,0,.0004),cards=[0,1,2].map(i=>{const cu={tFace:{value:null},tBase:{value:null},tFest:{value:null},tMask:{value:null},tMet:{value:T.met},uDone:{value:0},uAng:{value:0}},o=new THREE.Mesh(cg,material(CDV,CDF,cu));o.frustumCulled=false;fg.add(o);return{o,u:cu}});
  // the small slick that scratches
  const mu={...tu,uRw:{value:V4()},uTurn:{value:0},uBlur:{value:0},uPrint:{value:0},uLoc:{value:new THREE.Matrix3()}},mt=new THREE.Mesh(lathe(J.ov,160),material(RUBV,RUBF,mu,{NOLAMP:1})),ml=new THREE.Mesh(lathe(J.iv,96,true),material(RUBV,RUBF,{...mu,uAmb:{value:.25}},{NOLAMP:1,PLAIN:1}));mt.add(ml);mt.frustumCulled=ml.frustumCulled=false;fg.add(mt);
  return{bg,fg,f,u,ty,tu,cards,mt,mu}}
