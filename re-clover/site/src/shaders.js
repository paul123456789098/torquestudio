import {GLASS} from './glass.glsl.js';
const NOISE=`
float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec2 h2(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.xx+q.yz)*q.zy);}
float vn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*f*(f*(f*6.-15.)+10.);float z0=i.z*37.,z1=z0+37.;
  return mix(mix(mix(h1(i.xy+z0),h1(i.xy+vec2(1,0)+z0),f.x),mix(h1(i.xy+vec2(0,1)+z0),h1(i.xy+1.+z0),f.x),f.y),mix(mix(h1(i.xy+z1),h1(i.xy+vec2(1,0)+z1),f.x),mix(h1(i.xy+vec2(0,1)+z1),h1(i.xy+1.+z1),f.x),f.y),f.z)*2.-1.;}
float fbm(vec3 p,int n){float a=.5,s=0.;for(int i=0;i<n;i++){s+=a*vn(p);p=p*2.03+vec3(3.1,7.7,1.3);a*=.5;}return s;}
vec2 cell(vec2 p){vec2 i=floor(p),f=fract(p);float d=9.,id=0.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y),r=g+h2(i+g)-f;float e=dot(r,r);if(e<d){d=e;id=h1(i+g+7.);}}return vec2(sqrt(d),id);}`;
// ---- light arriving on the scene: key with a studio flag (soft straight shade), ambient
export const LIT=`
uniform vec2 uKA;uniform vec4 uFlag; // key, ambient ; gel: edge a, edge b (px along dir), softness, -
uniform vec2 uFdir;uniform vec3 uL,uGk,uGa; // gel colour for key and for ambient
float gelV(vec2 P){float s=dot(P,uFdir);return smoothstep(-1.,1.,(s-uFlag.x)/uFlag.z)*(1.-smoothstep(-1.,1.,(s-uFlag.y)/uFlag.z));}
vec3 flagV(vec2 P){return mix(vec3(1.),uGk,gelV(P));}vec3 gelA(vec2 P){return mix(vec3(1.),uGa,gelV(P));}
float fall(vec2 P){return 1.03-.11*smoothstep(100.,1500.,length(P-vec2(-260.,-330.)));}`;
export const PHOTON=GLASS+`
uniform sampler2D uS,uTa,uTb;uniform vec3 uL;uniform float uGl;
uniform vec4 uTx;    // text centre xy, width, write amount
uniform vec4 uTy;    // map mix a->b, defocus, swim phase, swim amp
uniform vec2 uTz;    // write brightness , dispersion scale
uniform vec2 uPj;    // sub-cell offset, a new one for every averaged frame
layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;
vec2 rip(vec2 u,float t){vec2 a=vec2(sin(u.x*9.+t+2.*sin(u.y*7.-t*.6)),sin(u.y*11.-t*.8+2.*sin(u.x*6.+t*.5)));vec2 b=vec2(sin(u.y*23.+a.x*1.7+t*1.3),sin(u.x*19.-a.y*1.9-t));return a*.65+b*.35;}
void main(){
  ivec2 g0=ivec2(gl_FragCoord.xy);vec2 u=texelFetch(uS,g0,0).xy+uPj;int k0=u.x>=0.?(u.y>=0.?0:3):(u.y>=0.?1:2);
  float s=uTx.w;vec2 land=vec2(0.);float ok=0.;vec2 r2=vec2(0.),b2=vec2(0.);vec3 thr=vec3(0.);float fl=uGl;
  if(s<.999&&k0<uNI){float a0=.78539816+1.57079633*float(k0);vec2 cs=vec2(cos(a0),sin(a0));vec2 q=vec2(dot(u,cs),dot(u,vec2(-cs.y,cs.x)));
  float sc=uIc[k0].w;vec3 c0=uIc[k0].xyz+qr(uIq[k0],vec3(q,uShape.x*.5)*sc);fl=uGl*sc*sc*abs(dot(qr(uIq[k0],vec3(0.,0.,1.)),uL));
  vec3 W=uL,ro=c0-W*1600.,rd=W;float md=1e9;int id;vec3 n;land=c0.xy-W.xy*(c0.z-uFz)/W.z;
  float t=hitAll(ro,rd,-1,id,n,md);
  if(t>=0.){
  vec3 p=ro+rd*t;float ci=-dot(rd,n);float w=1.-fres(ci,1.,IOR.y);vec3 dR=refract(rd,n,1./IOR.x),dG=refract(rd,n,1./IOR.y),dB=refract(rd,n,1./IOR.z);thr=vec3(w);bool ins=true;
  for(int k=0;k<9;k++){
    if(ins){vec3 lp;float s=hitIn(id,p,dG,n,lp);p+=dG*s;thr*=exp(-uSig*s);float c=dot(dG,n),F=fres(c,IOR.y,1.);
      if(F>.6){dR=reflect(dR,n);dG=reflect(dG,n);dB=reflect(dB,n);p-=n*.02;}
      else{thr*=1.-F;vec3 a=refract(dR,-n,IOR.x),b=refract(dG,-n,IOR.y),e=refract(dB,-n,IOR.z);dG=b;dR=dot(a,a)>0.?a:b;dB=dot(e,e)>0.?e:b;ins=false;p+=n*.05;}}
    else{int j;vec3 m;md=1e9;t=hitAll(p,dG,id,j,m,md);float tz=dG.z<0.?-(p.z-uFz)/dG.z:1e9;
      if(t>=0.&&t<tz){p+=dG*t;id=j;n=m;ci=-dot(dG,n);thr*=1.-fres(ci,1.,IOR.y);vec3 a=refract(dR,n,1./IOR.x),e=refract(dB,n,1./IOR.z);dG=refract(dG,n,1./IOR.y);dR=dot(a,a)>0.?a:dG;dB=dot(e,e)>0.?e:dG;ins=true;}
      else{if(dG.z>-.04)break;vec2 g=p.xy+dG.xy*tz,r=dR.z<-.02?p.xy-dR.xy*(p.z-uFz)/dR.z:g,b=dB.z<-.02?p.xy-dB.xy*(p.z-uFz)/dB.z:g;
        r-=g;b-=g;float lr=length(r),lb=length(b);r2=r*min(1.,14./max(lr,.01));b2=b*min(1.,14./max(lb,.01));land=g;ok=1.;break;}}
  }}}
  float f=dot(thr,vec3(.3,.5,.2))*fl;
  if(s>0.){vec2 T=mix(texelFetch(uTa,g0,0).xy,texelFetch(uTb,g0,0).xy,uTy.x);float df=uTy.y;vec2 sw=rip(u*.9,uTy.z)*uTy.w;vec2 P=uTx.xy+T*uTx.z+sw*df*(1.2+length(T))+(T*uTx.z)*df*-.35;
    float e=s*s*(3.-2.*s);land=mix(land,P,e);vec2 ds=(T+.1*sw/uTx.z)*4.5*(.35+df*3.)*uTz.y;r2=mix(r2,-ds,e);b2=mix(b2,ds,e);f=mix(f,uTz.x*uTx.z*uTx.z*smoothstep(.498,.455,abs(T.x))*smoothstep(.206,.172,abs(T.y)),e);ok=max(ok,step(.02,s));}
  if(!(abs(land.x)+abs(land.y)<2e4&&f>=0.&&f<1e6)){ok=0.;land=vec2(0.);f=0.;r2=b2=vec2(0.);}
  o0=vec4(land,f,ok*float(k0+1));o1=vec4(r2,b2);
}`;
export const SPLAT_V=`
precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D uP,uD;uniform ivec2 uN;uniform vec4 uMap;uniform vec3 uCull; // max cell area (px), max edge (px), write
out vec2 vG;flat out int vC;out float vF;
void main(){int q=gl_VertexID/6,k=gl_VertexID-q*6,w=uN.x-1;ivec2 b=ivec2(q%w,q/w);ivec2 g0,g1,g2;if(k<3){g0=b;g1=b+ivec2(1,0);g2=b+ivec2(0,1);}else{g0=b+ivec2(1,0);g1=b+ivec2(1,1);g2=b+ivec2(0,1);}
  vec4 a0=texelFetch(uP,g0,0),a1=texelFetch(uP,g1,0),a2=texelFetch(uP,g2,0);vec2 e1=a1.xy-a0.xy,e2=a2.xy-a0.xy,e3=a2.xy-a1.xy;float ar=abs(e1.x*e2.y-e1.y*e2.x);
  bool bad=min(a0.w,min(a1.w,a2.w))<=0.||!(ar>1e-7)||ar>uCull.x||max(dot(e1,e1),max(dot(e2,e2),dot(e3,e3)))>uCull.y*uCull.y||(uCull.z<.5&&(a0.w!=a1.w||a0.w!=a2.w));
  if(bad){gl_Position=vec4(2.,2.,0.,1.);vG=vec2(0.);vC=0;vF=0.;return;}
  int kk=k%3;ivec2 g=kk==0?g0:kk==1?g1:g2;vec4 a=kk==0?a0:kk==1?a1:a2;vec4 d=texelFetch(uD,g,0);int c=gl_InstanceID;vec2 P=a.xy+(c==0?d.xy:c==2?d.zw:vec2(0.));vG=vec2(g);vC=c;vF=a.z;gl_Position=vec4(P*uMap.xy+uMap.zw,0.,1.);}`;
export const SPLAT_F=`
precision highp float;precision highp int;in vec2 vG;flat in int vC;in float vF;uniform float uMax,uK,uW;out vec4 o;
void main(){vec2 a=dFdx(vG),b=dFdy(vG);float q=abs(a.x*b.y-a.y*b.x);if(!(q<1e7))discard;float I=min(q*uK*vF,uMax);I*=mix(1.,smoothstep(.20,.95,I),uW);o=vec4(vC==0?I:0.,vC==1?I:0.,vC==2?I:0.,1.);}`;
export const BLUR=`
precision highp float;precision highp sampler2D;uniform sampler2D uT;uniform vec2 uS;out vec4 o;
void main(){vec2 r=1./vec2(textureSize(uT,0)),u=gl_FragCoord.xy*r;vec2 s=uS*r;vec3 c=texture(uT,u).rgb*.2270;c+=(texture(uT,u+s*1.3846).rgb+texture(uT,u-s*1.3846).rgb)*.3162;c+=(texture(uT,u+s*3.2308).rgb+texture(uT,u-s*3.2308).rgb)*.0703;o=vec4(c,1.);}`;
// glass shadow as geometry: eight slices of every leaf projected along the light, penumbra grows with height
export const SHADOW_V=`precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D uOl;uniform vec4 uIc[5];uniform vec4 uIq[5];uniform vec3 uL;uniform vec2 uPg;uniform float uFz;uniform int uM; // 0 key, 1 occlusion, 2 stem
out float vV;flat out float vD;
vec3 qr(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
const float SZ[8]=float[8](0.,.05,.10,.155,.21,.26,.30,.37);const float SI[8]=float[8](.02,0.,0.,0.,0.,0.,.035,.12);
vec2 prj(vec3 p){float h=max(p.z-uFz,0.);return uM==1?p.xy:p.xy-uL.xy*h/uL.z;}
void main(){vec2 P;float val=0.;vD=0.;
  if(uM==2){int q=gl_VertexID/6,k=gl_VertexID%6,seg=q/3,st=q%3;int a=seg+((k==1||k==2||k==4)?1:0),b=st+((k==2||k==4||k==5)?1:0);float R=uIc[4].w;
    float ph=max(float(a-11),0.)/5.*1.5708,p0=max(float(3-a),0.)/3.*1.5708,cf=max(cos(ph)*cos(p0),0.);float s=a<3?.03-.0125*sin(p0):a<=11?mix(.03,.70,float(a-3)/8.):.70+.0271*sin(ph);vec2 u=vec2(sin(s),-cos(s));vec2 c=u*1.92+vec2(0.,1.92);float rad=mix(.020,.052,smoothstep(0.,1.,s/.70))*cf;vec3 w=uIc[4].xyz+qr(uIq[4],vec3(c,.075))*R;vec3 tw=qr(uIq[4],vec3(cos(s),sin(s),0.));
    vec2 t2=normalize(tw.xy-uL.xy*tw.z/uL.z),n2=vec2(-t2.y,t2.x);float f=1.+.035*max(w.z-uFz,0.)/abs(uL.z);float rr=rad*R*1.12;float o=b==0?-rr-f*.66:b==1?-max(rr-f*.34,0.):b==2?max(rr-f*.34,0.):rr+f*.66;val=(b==0||b==3||a==0||a==16)?1.:0.;P=prj(w)+n2*o+t2*(a==0?-f*.66:a==16?f*.66:0.);}
  else{const int N=56;int tri=gl_VertexID/3,c=gl_VertexID%3,seg=tri%N,part=tri/N;int lf=uM==1?gl_InstanceID:gl_InstanceID/8,sl=uM==1?1:gl_InstanceID%8;float R=uIc[lf].w;
    int k=part==0?(c==0?-1:seg+c-1):part==1?(c==1?seg+1:seg):(c==0?seg:seg+1);bool outer=part==1?c==2:part==2?c==2||c==0:false;if(part==2)k=c==0?seg:seg+1;
    vec4 e=k<0?vec4(.55,0.,0.,0.):texelFetch(uOl,ivec2(k%N,0),0);vec2 l=e.xy-e.zw*SI[sl];vec3 w=uIc[lf].xyz+qr(uIq[lf],vec3(l,SZ[sl]))*R;P=prj(w);
    if(k>=0){vec3 nw=qr(uIq[lf],vec3(e.zw,0.)),tw=qr(uIq[lf],vec3(-e.w,e.z,0.));vec2 t2=uM==1?tw.xy:tw.xy-uL.xy*tw.z/uL.z,np=uM==1?nw.xy:nw.xy-uL.xy*nw.z/uL.z;t2=normalize(t2+1e-5);vec2 n2=vec2(-t2.y,t2.x);if(dot(n2,np)<0.)n2=-n2;float h=max(w.z-uFz,0.);float f=uM==1?.12*R+.8*h:1.+.035*h/abs(uL.z);P+=n2*(outer?f*.66:-min(f*.34,.2*R));}
    val=outer?1.:0.;if(uM==1)vD=.34*exp(-max(uIc[lf].z-uFz,0.)/(.45*R));}
  vV=val;gl_Position=vec4(P/uPg*2.,0.,1.);}`;
export const SHADOW_F=`precision highp float;precision highp int;in float vV;flat in float vD;uniform int uM;out vec4 o;void main(){float v=smoothstep(0.,1.,vV);o=uM==1?vec4(1.,1.-vD*(1.-v),1.,1.):vec4(v,1.,1.,1.);}`;
// ---- height-field objects lying on the table
export const HF=`
uniform sampler2D uA,uN,uH;uniform vec4 uR; // centre xy, px per unit, ground offset (units, object z of the table)
uniform vec4 uRr;                          // cos, sin, width in units, top z
uniform vec2 uHr;uniform float uLod;
vec2 lc(vec2 v){return vec2(v.x*uRr.x+v.y*uRr.y,-v.x*uRr.y+v.y*uRr.x);}
vec2 wc(vec2 v){return vec2(v.x*uRr.x-v.y*uRr.y,v.x*uRr.y+v.y*uRr.x);}
float Hf(vec2 p){vec2 u=p/uRr.z+.5;if(min(u.x,u.y)<0.||max(u.x,u.y)>1.)return uR.w;vec4 h=textureLod(uH,u,uLod);return mix(uR.w,uHr.x+uHr.y*h.r,smoothstep(.45,.55,h.g));}`;
export const HSHADOW=`precision highp float;precision highp int;precision highp sampler2D;
uniform vec2 uPg,uRes;uniform vec3 uL;uniform float uTop;out vec4 o;`+HF+`
void main(){vec2 P=(gl_FragCoord.xy/uRes-.5)*uPg;vec2 p=lc(P-uR.xy)/uR.z;vec3 L=vec3(lc(-uL.xy),-uL.z);float top=min(uRr.w,uTop)-uR.w;float v=1.,ao=0.;
  float jt=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));float tm=top/L.z;float r=1.;
  for(int i=0;i<22;i++){float s=.022+tm*pow((float(i)+jt)/22.,1.3);float h=min(Hf(p+L.xy*s),uTop)-uR.w-L.z*s;r=min(r,.5-h/(.018+.085*s));if(r<=0.)break;}
  v=smoothstep(0.,1.,clamp(r,0.,1.));
  for(int i=0;i<11;i++){float a=float(i)*2.39996+jt*6.283,d=.022*float(i+1)*(1.+.10*float(i));float h=min(Hf(p+vec2(cos(a),sin(a))*d),uTop)-uR.w;ao+=max(h,0.)/length(vec2(h,d))/11.;}
  o=vec4(1.,1.,v,1.-clamp(ao*1.05,0.,.80));}`;
export const RELIEF=`precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D uSh,uCa,uG,uEnv;uniform vec2 uVp;uniform vec4 uPage;uniform vec3 uCam;uniform vec2 uJ;uniform float uEG;uniform vec2 uTv;out vec4 o;`+LIT+HF+`
vec3 env(vec3 d,float l){float a=atan(d.x,-d.y);vec3 c=textureLod(uEnv,vec2(a*.15915494+.5,acos(clamp(d.z,-1.,1.))*.31830989),l).rgb*uEG;return c+vec3(.17,.23,.33)*exp(-c*5.);}
void main(){vec2 F=(gl_FragCoord.xy+uJ)/uVp;vec3 T=vec3((F-.5)*uPage.xy+vec2(.0131,.0177),0.);float U=uR.z;vec3 rd=normalize(T-uCam);vec3 ro=vec3(lc(uCam.xy-uR.xy)/U,uCam.z/U+uR.w);vec3 d=vec3(lc(rd.xy),rd.z);
  float top=uRr.w;vec3 p=ro+d*((ro.z-top)/-d.z);
  if(max(abs(p.x),abs(p.y))>uRr.z*.5+.1){discard;}
  float dz=(top-uR.w)/16.;vec3 st=d*(dz/-d.z);float ph=Hf(p.xy)-p.z;bool hit=ph>=0.;
  if(!hit)for(int i=0;i<18;i++){vec3 q=p+st;float e=Hf(q.xy)-q.z;if(e>0.){float k=ph/(ph-e);p=mix(p,q,clamp(k,0.,1.));for(int j=0;j<3;j++){st*=.5;float f=Hf(p.xy)-p.z;p+=st*(f>0.?-.5:.5);}hit=true;break;}ph=e;p=q;if(p.z<uR.w)break;}
  vec2 u=p.xy/uRr.z+.5;vec4 hh=textureLod(uH,u,uLod);float cov=smoothstep(.35,.65,hh.g);if(!hit||cov<=0.)discard;
  vec3 a=textureLod(uA,u,uLod).rgb,n4=textureLod(uN,u,uLod).rgb;vec3 n=vec3(n4.xy*2.-1.,0.);n.y=-n.y;n.z=sqrt(max(1.-dot(n.xy,n.xy),.02));n=vec3(wc(n.xy),n.z);
  vec3 L=-uL,Ll=vec3(lc(L.xy),L.z);float s2=1.;for(int i=1;i<=14;i++){float s=float(i)*.018*(1.+float(i)*.06);vec3 q=p+Ll*s;if(q.z>top)break;s2=min(s2,1.-smoothstep(0.,.005+s*.06,Hf(q.xy)-q.z-.003));if(s2<.02)break;}
  float zpx=(p.z-uR.w)*U;vec2 P=wc(p.xy)*U+uR.xy;vec2 Pg=P-L.xy/L.z*zpx;vec2 us=Pg/uPage.xy+.5;vec4 sh=texture(uSh,us);vec3 ca=texture(uCa,us).rgb;
  vec3 fv=flagV(Pg)*fall(P);float nl=max(dot(n,L),0.)/L.z;vec3 E=uKA.x*nl*s2*(sh.r*fv*vec3(1.01,1.,.985)+ca)+uKA.y*n4.b*sh.g*(.62+.38*n.z)*vec3(.97,.99,1.02)*gelA(P);
  vec3 V=-rd,hv=normalize(L+V);float gl=hh.b;vec3 col;
  if(gl>.62){vec3 R=reflect(rd,normalize(n*vec3(1.6,1.6,1.)));vec3 e1=env(R,2.6+(1.-gl)*5.);float w=smoothstep(-.25,.9,dot(R,L));vec3 e2=mix(vec3(.24,.27,.33),vec3(1.15,1.12,1.06),w*w);col=a*(e1*.62+e2*.74*(uKA.x*s2+uKA.y))*(.35+.65*n4.b)+mix(a,vec3(1.),.4)*pow(max(dot(n,hv),0.),90.)*1.5*s2*fv*sh.r;}
  else{float sp=pow(max(dot(n,hv),0.),mix(18.,140.,gl))*mix(.05,.55,gl)*s2*fv.g*sh.r*uKA.x*2.;col=a*E+sp+(gl>.02?env(reflect(rd,n),4.)*.045*gl*1.6:vec3(0.));}
  o=vec4(col*uTv.x,cov);}`;
// ---- raw stone, lapped down layer by layer ; the face is solid agate grown around the glass clover
export const STONE=`precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D uSh,uCa,uG,uEnv,uLA,uAg;uniform vec2 uVp;uniform vec4 uPage;uniform vec3 uCam;uniform vec2 uJ;uniform float uEG;uniform vec4 uShape,uSf;
uniform vec4 uCut; // cut height, clover radius (units), clover bottom z, polish
out vec4 o;`+LIT+HF+NOISE+`
const vec4 LB=vec4(-.04,1.08,-.62,.62);
vec3 env(vec3 d,float l){float a=atan(d.x,-d.y);vec3 c=textureLod(uEnv,vec2(a*.15915494+.5,acos(clamp(d.z,-1.,1.))*.31830989),l).rgb*uEG;return c+vec3(.17,.23,.33)*exp(-c*5.);}
vec3 sheen(vec3 R){vec2 r=R.xy/max(R.z,.25)-uSf.xy;r=vec2(r.x*.951+r.y*.309,-r.x*.309+r.y*.951);vec2 e=smoothstep(uSf.zw+vec2(.030,.012),uSf.zw-vec2(.010,.004),abs(r));return vec3(.078,.086,.098)*e.x*e.y;}
float stem(vec3 p){const vec3 ST=vec3(1.92,.70,0.);vec2 q=p.xy-vec2(0.,ST.x);float an=atan(q.x,-q.y);float s=clamp(an,.03,ST.y);vec2 c=vec2(sin(s),-cos(s))*ST.x;float rad=mix(.020,.052,smoothstep(0.,1.,s/ST.y));return length(vec3(q-c,p.z-.075))-rad;}
float sd3(vec3 p){vec2 q0=p.xy/uCut.y;const vec2 cs=vec2(.0998334,.9950042);vec2 q1=vec2(q0.x*cs.x+q0.y*cs.y,-q0.x*cs.y+q0.y*cs.x)-vec2(.02,0.);float st=(q1.x<-.12||q1.x>1.45||q1.y<-.2||q1.y>.75)?9.:stem(vec3(q1,(p.z-uCut.z)/uCut.y));vec2 q=p.xy/uCut.y;float z=(p.z-uCut.z)/uCut.y;vec2 a=abs(q);q=vec2(a.x+a.y,a.x-a.y)*.70710678;vec2 uv=vec2((q.x-LB.x)/(LB.y-LB.x),(q.y-LB.z)/(LB.w-LB.z)),cu=clamp(uv,.002,.998);vec4 t=textureLod(uLA,cu,0.);
  float d=t.x+length((uv-cu)*vec2(1.12,1.24)),b=z-(uShape.x+uShape.y*t.w),c=-z;float m=max(b,c);float s=length(max(vec2(d,m),0.))+min(max(d,m),0.);s=max(s,(d+b+uShape.z)*.70711*step(d,0.)+min(s,0.)*step(0.,d));return min(s,st)*uCut.y;}
vec3 agate(vec3 P,out float t,out vec3 nn){vec2 p=P.xy;float z=P.z;float s=sd3(P);float far=smoothstep(.0,.22,s);
  float w=fbm(vec3(p*2.1,z*1.6),3)*.120*far+fbm(vec3(p*7.,z*4.+9.),3)*.020*far;vec2 c=cell(p*7.5+vec2(z*1.2,-z*.8)+w*6.);w+=(c.x-.45)*.036*smoothstep(.10,.45,s);
  t=s+w;float n=fbm(vec3(p*3.4,z*2.+4.),3);float tl=t*(1.+.10*n*far);float yy=clamp(.5+.62*fbm(vec3(p*1.5+3.7,z*.8),2)+.30*n,.07,.93);vec4 col=texture(uAg,vec2(clamp(tl/1.35,.0005,.9995),yy));
  vec3 C=col.rgb;C*=1.+.26*fbm(vec3(p*vec2(13.,11.),z*7.),4);C*=1.+.10*vn(vec3(p*60.,z*20.));
  float s2=sd3(P+vec3(.006,.004,-.035))+w;vec3 D=texture(uAg,vec2(clamp(s2*(1.+.10*n*far)/1.35,.0005,.9995),yy)).rgb;C=mix(C,D,.45*(1.-col.a)+.08);
  nn=vec3(0.,0.,1.);float dz=smoothstep(.010,.018,t)*(1.-smoothstep(.058+.02*n,.076+.02*n,t));
  if(dz>0.){vec2 q=cell(p*46.+w*20.),q2=cell(p*88.+3.);vec2 m=(h2(vec2(q.y*91.,q.y*17.))-.5);nn=normalize(vec3(m*1.15*dz,1.));vec3 Q=mix(vec3(.50,.60,.78),vec3(.93,.96,1.),q.y)*(.62+.55*q2.y)*(1.-.45*smoothstep(.42,.62,q.x));C=mix(C,Q,dz*.92);}
  return C;}
void main(){vec2 F=(gl_FragCoord.xy+uJ)/uVp;vec3 T=vec3((F-.5)*uPage.xy+vec2(.0131,.0177),0.);float U=uR.z;vec3 rd=normalize(T-uCam);vec3 ro=vec3(lc(uCam.xy-uR.xy)/U,uCam.z/U+uR.w),d=vec3(lc(rd.xy),rd.z);
  float c=uCut.x,top=min(uRr.w,c);vec3 p=ro+d*((ro.z-top)/-d.z);if(max(abs(p.x),abs(p.y))>uRr.z*.5+.1)discard;vec2 u4=p.xy/uRr.z+.5;if(textureLod(uH,u4,6.).g<=.0015)discard;vec4 h4=textureLod(uH,u4,4.);float hl=mix(uR.w,uHr.x+uHr.y*h4.r,smoothstep(.30,.70,h4.g));
  vec3 L=-uL,Ll=vec3(lc(L.xy),L.z),V=-rd;float hh=mix(Hf(p.xy),hl,.80);
  vec2 P0=wc(p.xy)*U+uR.xy;vec3 fv=fall(P0)*flagV(P0);
  if(hh>=c-.0005&&c<uRr.w){
    float s=sd3(vec3(p.xy,c));vec4 sh=texture(uSh,P0/uPage.xy+.5);vec3 ca=texture(uCa,P0/uPage.xy+.5).rgb;
    if(s<0.){ // empty mould left by the glass
      vec3 q=p;for(int i=0;i<13;i++){float e=-sd3(q);if(e<.0012)break;q+=d*max(e*1.08,.004);}
      const vec2 e0=vec2(1.,-1.)*.0045;vec3 n=-normalize(e0.xyy*sd3(q+e0.xyy)+e0.yyx*sd3(q+e0.yyx)+e0.yxy*sd3(q+e0.yxy)+e0.xxx*sd3(q+e0.xxx));
      float r=1.;vec3 g=q+n*.008;for(int i=0;i<9;i++){float e=-sd3(g);if(g.z>c)break;if(e<.001){r=0.;break;}g+=Ll*max(e*1.1,.008);}
      vec2 cb=n.z>.6?q.xy:vec2(q.x+q.y,q.z*1.3);vec2 k1=cell(cb*46.),k2=cell(cb*90.+3.);vec3 nn=vec3((h2(vec2(k1.y*91.,k1.y*17.))-.5)*1.3,1.);vec3 C=mix(vec3(.60,.69,.85),vec3(.97,.98,1.),k1.y)*(.66+.42*k2.y)*(1.-.35*smoothstep(.42,.62,k1.x));n=normalize(n+vec3(nn.xy*.55,0.));float dp=(c-q.z)/uCut.y;float ao=mix(1.,.40,smoothstep(0.,.35,dp))*(.55+.45*n.z);
      vec3 col=C*(uKA.x*max(dot(n,Ll),0.)/L.z*r*((.42*sh.r+.58)*fv+ca)+uKA.y*ao*(.4*sh.g+.6))+pow(max(dot(n,normalize(Ll+vec3(0.,0.,1.))),0.),40.)*.25*r;o=vec4(col,1.);return;}
    vec3 nn;float t;vec3 C=agate(vec3(p.xy,c),t,nn);float edge=smoothstep(-.0005,.010,hh-c);
    vec3 N=vec3(wc(nn.xy),nn.z);vec3 lit=C*(uKA.y*sh.g+uKA.x*max(dot(N,L),0.)/L.z*(sh.r*fv+ca));
    vec3 R=reflect(rd,N);float Fr=.045+.955*pow(1.-max(dot(V,N),0.),5.);vec3 spec=env(normalize(R+vec3(fbm(vec3(p.xy*5.,1.),2)*.004)),0.)*Fr*uCut.w;
    float q9=hl-c+.016*fbm(vec3(p.xy*24.,3.),4)+.007*vn(vec3(p.xy*95.,5.));if(q9<.075){float gr=fbm(vec3(p.xy*70.,7.),3),g2=vn(vec3(p.xy*230.,2.));vec3 crust=mix(vec3(.27,.245,.22),vec3(.56,.525,.48),smoothstep(-.45,.45,gr+.25*g2))*(.80+3.2*clamp(q9,0.,.06));vec3 lt=uKA.x*(sh.r*fv+ca)+uKA.y*sh.g;float in9=smoothstep(.0405,.0455,q9);lit=mix(crust*lt,lit*(1.-.55*exp(-pow((q9-.0475)/.0038,2.))),in9);spec*=.35+.65*in9;}
    spec+=sheen(R)*uCut.w*smoothstep(.03,.08,q9);vec3 rim=textureLod(uA,p.xy/uRr.z+.5,uLod).rgb*(uKA.x*(sh.r*fv+ca)+uKA.y*sh.g);o=vec4(mix(rim,lit+spec,edge),1.);return;}
  float dz=(top-uR.w)/24.;vec3 st=d*(dz/-d.z);float ph=Hf(p.xy)-p.z;bool hit=ph>=0.;
  if(!hit)for(int i=0;i<26;i++){vec3 q=p+st;float e=Hf(q.xy)-q.z;if(e>0.){float k=ph/(ph-e);p=mix(p,q,clamp(k,0.,1.));for(int j=0;j<4;j++){st*=.5;float f=Hf(p.xy)-p.z;p+=st*(f>0.?-.5:.5);}hit=true;break;}ph=e;p=q;if(p.z<uR.w)break;}
  if(!hit||p.z<uR.w+.004){discard;}
  vec2 u=p.xy/uRr.z+.5;vec3 a=textureLod(uA,u,uLod).rgb,n4=textureLod(uN,u,uLod).rgb;float cov=smoothstep(.35,.65,textureLod(uH,u,uLod).g);if(cov<=0.)discard;vec3 n=vec3(n4.xy*2.-1.,0.);n.y=-n.y;n.z=sqrt(max(1.-dot(n.xy,n.xy),.02));n=vec3(wc(n.xy),n.z);
  // steep sides: the top-down map would smear, so they get a solid rock pattern instead
  float wl=1.-smoothstep(.20,.58,n.z);if(wl>.01){float q1=fbm(vec3(p*8.),4),q2=fbm(vec3(p*31.+4.),3),q3=abs(fbm(vec3(p*4.6+9.),3));vec3 rk=mix(vec3(.33,.315,.285),vec3(.64,.615,.57),smoothstep(-.42,.42,q1+.55*q2))*(1.-.62*(1.-smoothstep(.0,.05,q3)))*(1.-.35*smoothstep(.05,.40,-q2));a=mix(a,rk,wl);n=normalize(n+vec3(q2,vn(p*37.),.35*q1)*.55*wl);}
  float s1=1.;for(int i=1;i<=15;i++){float s=float(i)*.030*(1.+float(i)*.045);vec3 q=p+Ll*s;if(q.z>min(c,uRr.w))break;s1=min(s1,1.-smoothstep(0.,.006+s*.05,Hf(q.xy)-q.z-.004));if(s1<.02)break;}
  float zpx=(p.z-uR.w)*U;vec2 P=wc(p.xy)*U+uR.xy,Pg=P-L.xy/L.z*zpx;vec4 sh=texture(uSh,Pg/uPage.xy+.5);vec3 ca=texture(uCa,Pg/uPage.xy+.5).rgb;
  float nl=max(dot(n,L),0.)/L.z;vec3 E=uKA.x*nl*s1*(sh.r*fv*vec3(1.01,1.,.985)+ca)+uKA.y*n4.b*sh.g*(.62+.38*n.z)*vec3(.97,.99,1.02);
  float sp=pow(max(dot(n,normalize(L+V)),0.),26.)*.07*s1*sh.r;o=vec4(a*E+sp,cov);}`;
// ---- table, paper roll, ink
export const GROUND=`
precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D uSh,uS2,uCa,uInk,uGw;uniform vec2 uVp;uniform vec4 uPage;uniform vec3 uCam;uniform vec4 uInkR; // ink tile: y0 (device px, from viewport top), on, -, -
uniform vec3 uBase,uI0,uI1,uI2,uBlue,uJ0,uJ1,uJ2;uniform vec4 uCaG; // caustic gain, squared white, additive
uniform vec4 uRoll; // contact y, radius, sheet top y, half width
uniform vec4 uDev;  // developing band: y, width, top y, bottom y
uniform vec4 uRod;uniform vec2 uRodL;uniform sampler2D uRodC; // rod: centre xy, half length, radius ; caustic lut (start y, length)
out vec4 o;`+LIT+`
void main(){vec2 F=gl_FragCoord.xy/uVp;vec2 P=(F-.5)*uPage.xy;vec4 sh=vec4(texture(uSh,F).rg,texture(uS2,F).ba);vec3 ca=texture(uCa,F).rgb;vec3 N=vec3(0.,0.,1.);float key=1.,ao=1.;vec3 base=uBase;float zone=0.;vec2 PP=P;bool roll=false;float shn=0.;
  if(uRoll.y>0.){float r=uRoll.y,yc=uRoll.x,hw=uRoll.w;vec3 rd=normalize(vec3(P,0.)-uCam);
    // visible cylinder
    vec2 oc=vec2(uCam.y-yc,uCam.z-r),dd=rd.yz;float A=dot(dd,dd),B=dot(oc,dd),C=dot(oc,oc)-r*r,D=B*B-A*C;
    if(D>0.){float t=(-B-sqrt(D))/A;vec3 q=uCam+rd*t;if(abs(q.x)<hw){roll=true;N=vec3(0.,(q.y-yc)/r,(q.z-r)/r);PP=q.xy;zone=1.;ao=(.42+.58*clamp(q.z/(2.*r),0.,1.))*mix(.40,1.14,smoothstep(-.95,.80,N.z*.80-N.y*.60));key=1.;shn=pow(max(dot(N,normalize(-uL+vec3(0.,0.,1.))),0.),28.)*.16+pow(max(dot(N,normalize(vec3(.1,-.62,.78))),0.),60.)*.10;}}
    if(!roll){float y=P.y;bool on=y<yc&&y>uRoll.z&&abs(P.x)<hw;zone=on?1.:0.;
      float dx=max(abs(P.x)-hw,0.);float dst=abs(y-yc);float oc2=dst*dst/(dst*dst+r*r);ao=mix(1.,oc2,smoothstep(40.+r,0.,dx));
      // roll shadow: closest approach of the light ray to the axis
      vec2 l=normalize(vec2(-uL.y,-uL.z));vec2 q=vec2(y-yc,-r);float tt=max(-dot(q,l),0.);float ds=length(q+l*tt)-r;float xs=P.x-uL.x/uL.z*-0.-(tt*(-uL.x)/length(uL.yz))*-1.*0.;float xr=P.x+(-uL.x)/length(uL.yz)*tt;float ex=smoothstep(8.,-8.,abs(xr)-hw);
      key=1.-ex*(1.-smoothstep(-.02*tt-1.,.10*tt+2.,ds))*step(.01,tt);
      if(!on){float ed=max(max(abs(P.x-3.)-hw,uRoll.z-y+3.),y-yc);float k=smoothstep(9.,0.,ed);key*=1.-.42*k*step(y,yc+4.);ao*=1.-.20*k;}
    }
    base=mix(uBase,uBlue,zone);}
  vec3 ink=vec3(0.);if(uInkR.y>0.&&!roll){float yd=(P.y+uPage.y*.5)*uVp.y/uPage.y-uInkR.x;ivec2 tx=ivec2(int(gl_FragCoord.x),int(floor(yd)));ivec2 sz=textureSize(uInk,0);if(uInkR.w>1.001){vec2 q=vec2(gl_FragCoord.x,yd)*uInkR.w,z=vec2(sz),e=vec2(.25,-.25)*uInkR.w;if(yd>=0.&&q.y<z.y)ink=(texture(uInk,(q+e.xx)/z).rgb+texture(uInk,(q+e.xy)/z).rgb+texture(uInk,(q+e.yx)/z).rgb+texture(uInk,(q+e.yy)/z).rgb)*.25;}else if(tx.y>=0&&tx.y<sz.y&&tx.x<sz.x)ink=texelFetch(uInk,tx,0).rgb;else if(uInkR.z>0.)discard;}
  vec3 i0=uI0;if(uDev.w>uDev.z&&P.y>uDev.z&&P.y<uDev.w){float t=clamp((P.y-uDev.x)/uDev.y+.5,0.,1.);i0=mix(uI0,mix(vec3(.10,.24,.90),vec3(.46,.53,.66),smoothstep(.35,1.,t)),smoothstep(.0,.42,t));}
  vec3 alb=base;alb=mix(alb,mix(i0,uJ0,zone),ink.r);alb=mix(alb,mix(uI1,uJ1,zone),ink.g);alb=mix(alb,mix(uI2,uJ2,zone),ink.b);
  if(uRod.w>0.){vec2 q=P-uRod.xy;float ex=smoothstep(2.,-2.,abs(q.x-uRodL.y*.0)-uRod.z);float yy=(q.y-uRodL.x)/uRodL.y;if(yy>0.&&yy<1.)ca+=texture(uRodC,vec2(yy,.5)).rgb*ex;float ins=smoothstep(1.,-1.,abs(q.y)-uRod.w)*ex;float dy=max(abs(q.y)-uRod.w,0.),dx2=max(abs(q.x)-uRod.z,0.);ao*=1.-.45*exp(-(dy*dy+dx2*dx2)/60.)*(1.-ins);
    float sy=q.y/(uRod.w*2.3)*step(0.,q.y);float shd=smoothstep(0.,.05,q.y/uRod.w-.9)*(1.-smoothstep(.75,1.02,sy))*smoothstep(3.,-3.,abs(q.x-q.y*.9)-uRod.z);key*=1.-.62*shd;}
  vec3 fv=flagV(P)*fall(P);vec3 L=-uL;float nl=max(dot(N,L),0.)/L.z;
  float occ=ao*sh.g*sh.a;vec3 A=uKA.y*occ*vec3(.975,.99,1.015)*gelA(P)*mix(vec3(.62,.84,1.10),vec3(1.),smoothstep(.55,1.,sh.g)),K=uKA.x*nl*(key*sh.r*sh.b*fv*vec3(1.01,1.,.985)+ca*uCaG.x);
  vec3 gw=texture(uGw,F).rgb;o=vec4(alb*(A+K)+shn*vec3(.75,.86,1.)+uKA.x*ca*uCaG.y+ca*uCaG.z+gw*uCaG.w*(.35+.65*alb),1.);}`;
// ---- glass
export const VIEW=GLASS+`
uniform sampler2D uG;uniform vec2 uVp;uniform vec4 uPage;uniform vec3 uCam;uniform vec2 uJ;uniform vec3 uFrost;uniform vec4 uSet; // stone xy, -, embedded
uniform vec3 uL;uniform vec2 uKA;out vec4 o;
vec3 tableAt(vec2 P){vec2 Q=uCam.xy+(P-uCam.xy)*uCam.z/(uCam.z-uFz);return textureLod(uG,Q/uPage.xy+.5,0.).rgb;}
vec3 look(vec3 p,vec3 d){if(d.z<-.001){float t=max(-(p.z-uFz)/d.z,0.);vec2 g=p.xy+d.xy*t;vec2 a=abs(g)-uPage.xy*.5;float off=max(a.x,a.y);if(off<0.)return tableAt(g);float k=clamp(off/900.,0.,1.);return mix(tableAt(clamp(g,-uPage.xy*.5+1.,uPage.xy*.5-1.)),env(d,1.),k);}return env(d,0.);}
`+NOISE+`
vec3 wall(vec3 p,vec3 n,int id){vec3 l=refract(uL,vec3(0.,0.,1.),1./1.52);vec3 m,lp;float s=hitIn(id,p-n*.4,-l,m,lp);float ez=p.z-l.z*s;float lit=smoothstep(uFz-4.,uFz+4.,ez)*(.35+max(dot(n,l),0.))*1.5+.10;vec2 b=(p.xy-uSet.xy)/uSet.z;b=abs(n.z)>.6?b:vec2(b.x+b.y,p.z/uSet.z);vec2 q=cell(b*44.),q2=cell(b*90.+3.);vec3 m2=normalize(vec3((h2(vec2(q.y*91.,q.y*17.))-.5)*1.9,1.)),m3=normalize(vec3((h2(vec2(q2.y*51.,q2.y*37.))-.5)*1.4,1.));vec3 hl=normalize(vec3(.57,.51,1.35));float f=max(dot(m2,hl),0.),g=max(dot(m3,hl),0.);vec3 C=mix(vec3(.62,.71,.86),vec3(1.),f*f)*(.42+.62*f*f+.22*g*g)*(1.-.22*smoothstep(.46,.62,q.x))+vec3(1.)*pow(f,46.)*.7*lit;
  return C*(uKA.x*lit*1.12+uKA.y*.50)*exp(-uSig*s*.45);}
void main(){vec2 F=(gl_FragCoord.xy+uJ)/uVp;vec3 T=vec3((F-.5)*uPage.xy+vec2(.0131,.0177),0.);vec3 ro=uCam,rd=normalize(T-uCam);
  float md=1e9;int id;vec3 n;float t=hitAll(ro,rd,-1,id,n,md);if(t<0.)discard;
  vec3 p=ro+rd*t;if(uSet.w>0.&&p.z<uFz-.5)discard;
  float ci=-dot(rd,n),R0=fres(ci,1.,IOR.y);vec3 rr=reflect(rd,n);vec3 col=R0*look(p,rr);
  vec3 thr=vec3(1.-R0);vec3 dR=refract(rd,n,1./IOR.x),dG=refract(rd,n,1./IOR.y),dB=refract(rd,n,1./IOR.z);bool ins=true;
  vec3 qp,qR,qG,qB,qt=vec3(0.);int qi_=0;bool pend=false;
  for(int pass=0;pass<2;pass++){
   int mx=pass==0?9:4;
   for(int k=0;k<mx;k++){
    if(ins){vec3 lp;float s=hitIn(id,p,dG,n,lp);p+=dG*s;thr*=exp(-uSig*s);
      if(uSet.w>0.&&p.z<uFz){col+=thr*uSet.w*wall(p,n,id);thr*=1.-uSet.w;if(thr.g<.008)break;}
      if(id<4&&lp.z<.004){vec2 fr=textureLod(uLC,clamp(luv(lp.xy),0.,1.),0.).rg;float m=clamp(fr.x*.36+fr.y*.07,0.,1.);col+=thr*m*uFrost;thr*=1.-m;}
      float c=dot(dG,n),Fr=fres(c,IOR.y,1.);
      if(Fr>.995){dR=reflect(dR,n);dG=reflect(dG,n);dB=reflect(dB,n);p-=n*.02;}
      else{if(pass==0&&!pend&&Fr*thr.g>.03){pend=true;qp=p-n*.02;qR=reflect(dR,n);qG=reflect(dG,n);qB=reflect(dB,n);qt=thr*Fr;qi_=id;}
        thr*=1.-Fr;vec3 a=refract(dR,-n,IOR.x),b=refract(dG,-n,IOR.y),e=refract(dB,-n,IOR.z);dG=b;dR=dot(a,a)>0.?a:b;dB=dot(e,e)>0.?e:b;ins=false;p+=n*.05;}}
    else{int j;vec3 m;float q=1e9;float tt=hitAll(p,dG,id,j,m,q);float tz=dG.z<0.?-(p.z-uFz)/dG.z:1e9;
      if(tt>=0.&&tt<tz){p+=dG*tt;id=j;n=m;float c=-dot(dG,n);thr*=1.-fres(c,1.,IOR.y);vec3 a=refract(dR,n,1./IOR.x),e=refract(dB,n,1./IOR.z);dG=refract(dG,n,1./IOR.y);dR=dot(a,a)>0.?a:dG;dB=dot(e,e)>0.?e:dG;ins=true;}
      else{col+=thr*vec3(look(p,dR).r,look(p,dG).g,look(p,dB).b);thr=vec3(0.);break;}}
    if(max(thr.r,max(thr.g,thr.b))<.015)break;
   }
   if(thr.g>0.)col+=thr*vec3(.16,.22,.34);
   if(!pend)break;p=qp;dR=qR;dG=qG;dB=qB;thr=qt;id=qi_;ins=true;
  }
  o=vec4(min(col,vec3(40.)),1.);}`;
export const COPY=`precision highp float;uniform sampler2D uT;out vec4 o;void main(){o=texelFetch(uT,ivec2(gl_FragCoord.xy),0);}`;
export const TONE=`
vec3 tone(vec3 c){const float s=.8-.04,d=.15;float x=min(c.r,min(c.g,c.b));float of=x<.08?x-6.25*x*x:.04;c-=of;float pk=max(c.r,max(c.g,c.b));if(pk<s)return c;float dd=1.-s,np=1.-dd*dd/(pk+dd-s);c*=np/pk;float g=1.-1./(d*(pk-np)+1.);return mix(c,vec3(np),g);}
vec3 srgb(vec3 c){c=clamp(c,0.,1.);return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));}`;
export const PRESENT=`
precision highp float;precision highp sampler2D;uniform sampler2D uT;uniform float uN1;out vec4 o;${TONE}
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){ivec2 s=textureSize(uT,0);ivec2 g=ivec2(gl_FragCoord.xy);vec4 c=texelFetch(uT,ivec2(g.x,s.y-1-g.y),0);o=vec4(srgb(tone(c.rgb*uN1))+(h(gl_FragCoord.xy)-.5)/255.,1.);}`;

export const DOWN=`precision highp float;precision highp sampler2D;uniform sampler2D uT;out vec4 o;void main(){vec2 u=gl_FragCoord.xy/vec2(textureSize(uT,0))*6.;vec2 r=1./vec2(textureSize(uT,0));vec3 c=vec3(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++)c+=clamp(texture(uT,u+vec2(x,y)*2.*r).rgb,0.,6.);o=vec4(c/9.,1.);}`;
// a smaller frame shown at full size, edges tightened without ringing
export const PRESENTL=`
precision highp float;precision highp sampler2D;uniform sampler2D uT;uniform vec2 uRes;out vec4 o;${TONE}
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 g(vec2 u){return srgb(tone(texture(uT,u).rgb));}
void main(){vec2 u=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y)/uRes,p=.8/vec2(textureSize(uT,0));vec3 c=g(u),a=g(u+vec2(p.x,0.)),b=g(u-vec2(p.x,0.)),d=g(u+vec2(0.,p.y)),e=g(u-vec2(0.,p.y));vec3 lo=min(c,min(min(a,b),min(d,e))),hi=max(c,max(max(a,b),max(d,e)));
  o=vec4(clamp(c+(c-(a+b+d+e)*.25)*1.1,lo,hi)+(h(gl_FragCoord.xy)-.5)/255.,1.);}`;
