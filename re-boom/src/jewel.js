// One material for every object: enamel over guilloche, gold, gunmetal, covers. Light = analytic softboxes + small room cube + spark.
import * as THREE from 'three';
export const NR=6;
export const U={ // shared uniforms
  uRC:{value:Array.from({length:NR},()=>new THREE.Vector3())},uRU:{value:Array.from({length:NR},()=>new THREE.Vector4(1,0,0,1))},uRV:{value:Array.from({length:NR},()=>new THREE.Vector4(0,1,0,1))},
  uRE:{value:Array.from({length:NR},()=>new THREE.Vector3())},uRN:{value:Array.from({length:NR},()=>new THREE.Vector4())},uNR:{value:0},
  uEnv:{value:null},uEnvI:{value:1},uEnvTex:{value:new THREE.Vector3(1/768,1/1024,8)},
  uSparkP:{value:new THREE.Vector3(0,99,0)},uSparkE:{value:new THREE.Vector3()},
  uMicro:{value:null},uDust:{value:null},uTime:{value:0},
  uShM:{value:new THREE.Matrix4()},uShT:{value:null},uShOn:{value:0},uShR:{value:.004},uShI:{value:new THREE.Vector2(0,-1)},
  uJit:{value:new THREE.Vector2()},uCore:{value:new THREE.Vector4(0,-99,0,0)},uCoreC:{value:new THREE.Vector3()},uFloor:{value:new THREE.Vector4(0,0,0,0)},uGold:{value:.0},uLo:{value:0}
};
export const LIGHT=/*glsl*/`
#define NR ${NR}
uniform vec3 uRC[NR],uRE[NR];uniform vec4 uRN[NR],uRU[NR],uRV[NR];uniform float uLo;uniform int uNR;
uniform samplerCube uEnv;uniform float uEnvI;uniform vec3 uEnvTex;
uniform vec3 uSparkP,uSparkE;
uniform sampler2D uMicro,uDust;uniform float uTime;
uniform mat4 uShM;uniform sampler2D uShT;uniform float uShOn,uShR;uniform vec2 uShI,uJit;uniform vec4 uCore;uniform vec3 uCoreC;uniform vec4 uFloor;uniform float uGold;
#define PI 3.14159265
float sat(float x){return clamp(x,0.,1.);} vec3 sat3(vec3 x){return clamp(x,0.,1.);}
float hash12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
// a rectangle -1..1 blurred by a gaussian: cubic fit of erf, all four edges at once; k = .47/sigma
float boxG(vec2 q,vec2 k){vec4 e=clamp(vec4(1.-q.x,1.+q.x,1.-q.y,1.+q.y)*k.xxyy,-1.,1.);e*=1.5-.5*e*e;return .25*(e.x+e.y)*(e.z+e.w);}
vec3 room(vec3 R,float rough){float r=clamp(rough,0.,1.);return textureLod(uEnv,R,uEnvTex.z*r*(2.-r)).rgb*uEnvI;}
// key light visibility from the shadow map (light 0)
float keyVis(vec3 P,vec3 N){
  if(uShOn<.5)return 1.;
  vec4 q=uShM*vec4(P+N*.012,1.);vec3 s=q.xyz/q.w*.5+.5;if(s.x<.002||s.y<.002||s.x>.998||s.y>.998||s.z>1.)return 1.;
  float a=hash12(gl_FragCoord.xy+uJit*97.)*6.283,v=0.;vec2 e=vec2(cos(a),sin(a));const mat2 G=mat2(-.737369,.675490,-.675490,-.737369);
  int nt=uLo>.5?5:10;float fn=float(nt);
  for(int i=0;i<nt;i++){float r=sqrt((float(i)+.5)/fn)*uShR;float d=texture(uShT,s.xy+e*r).r;v+=step(s.z-.0012,d);e=G*e;}
  return v/fn;
}
// a rectangular softbox seen in a surface of given roughness: GGX lobe = three gaussians, each integrated over the rectangle
vec3 rectSpecW(vec3 P,vec3 R,float rough,bool wide){
  vec3 sum=vec3(0.);float a=max(rough*rough,.0008),s3=min(367.*a*a,1.3);
  for(int i=0;i<NR;i++){if(i>=uNR)break;
    vec3 c=uRC[i]-P,n=uRN[i].xyz;float cn=dot(c,n);if(cn>=0.)continue;   // behind the lamp
    float dn=dot(R,n);if(dn>.0&&!wide)continue;dn=min(dn,-.02);
    float t=cn/dn;vec3 h=R*t-c;float x=dot(h,uRU[i].xyz),y=dot(h,uRV[i].xyz),ds=length(c);t=min(t,ds*6.);float sl=2.*a*t/max(-dn,.25);
    float iu=uRU[i].w,iv=uRV[i].w,cv=0.,far=max((abs(x)-1.)*iv,(abs(y)-1.)*iu); // both scaled by iu*iv
    if(far<(6.2*sl+.3*max(1./iu,1./iv))*iu*iv){                    // far lamps never pay for the integral
      float f=mix(1.12,.5,smoothstep(.0,1.45,length(vec2(x,y))));
      vec2 q=vec2(x,y),si=sl*vec2(iu,iv);cv=.764*f*boxG(q,.47/max(.713*si,.13));
      if(wide)cv+=.218*boxG(q,.47/max(2.34*si,2e-4));else cv*=1.26;}
    if(wide)cv+=.018*min(uRN[i].w*-cn/(ds*ds*ds)/(6.283*s3),1.)*exp((dot(R,c)/ds-1.)/s3);
    sum+=uRE[i]*cv;
  }
  return sum;
}
vec3 rectSpec(vec3 P,vec3 R,float rough,float kv){return rectSpecW(P,R,rough,rough>.0775);}
// diffuse light of the softboxes
vec3 softDiff(vec3 P,vec3 N,float kv){vec3 sum=vec3(0.);for(int i=0;i<NR;i++){if(i>=uNR)break;vec3 c=uRC[i]-P;float d2=dot(c,c),id=inversesqrt(d2),A=uRN[i].w,cl=max(-dot(c,uRN[i].xyz)*id,0.);sum+=uRE[i]*(A*cl*max(dot(c,N)*id*.90+.10,0.)/(d2+.32*A))*(i==0?kv:1.);}return sum;}
// what a mirror sees when it looks down: the lit floor and the lamps reflected in it
vec3 below(vec3 P,vec3 R,float rough){
  if(uFloor.w<.5||R.y>-.004)return vec3(0.);
  float t=max(P.y,0.)/-R.y;vec3 h=P+R*t;float F=.04+.96*pow(max(1.+R.y,0.),5.);vec2 q=h.xz*vec2(.24,.24);
  return ((uLo>.5?vec3(0.):rectSpec(h,vec3(R.x,-R.y,R.z),sqrt(sqrt(rough*rough*rough*rough+.0004)),1.)*F)+uFloor.rgb/pow(1.+dot(q,q),2.))*smoothstep(-.004,-.05,R.y);
}
// highlight antialiasing: a curved edge inside one pixel acts as a rougher surface
float edgeR(float r,vec3 n){vec3 a=dFdx(n),b=dFdy(n);float k=min(.55*(dot(a,a)+dot(b,b)),.22);return sqrt(sqrt(r*r*r*r+k));}
float ggxPoint(vec3 N,vec3 V,vec3 L,float rough){float a=max(rough*rough,.012),a2=a*a;vec3 H=normalize(L+V);float nh=sat(dot(N,H)),nl=sat(dot(N,L)),nv=sat(dot(N,V))+1e-3;float d=nh*nh*(a2-1.)+1.;float D=a2/(PI*d*d);float k=a*.5;float G=1./(4.*mix(nl,1.,k)*mix(nv,1.,k));return D*G*nl;}
vec2 dfg(float rough,float nv){const vec4 c0=vec4(-1.,-.0275,-.572,.022),c1=vec4(1.,.0425,1.04,-.04);vec4 r=rough*c0+c1;float a=min(r.x*r.x,exp2(-9.28*nv))*r.x+r.y;return vec2(-1.04,1.04)*a+r.zw;}
float specOcc(float nv,float ao,float rough){return sat(pow(nv+ao,exp2(-16.*rough-1.))-1.+ao);}
`;
export const vert=/*glsl*/`
in float aAO;in float aS;in float aM;
#ifdef INST
in vec4 iA;in vec4 iB;flat out vec4 vIA;flat out vec4 vIB;
#endif
out vec3 vW,vN,vO,vON;out float vAO,vS,vA;flat out int vM;
void main(){
  vec4 p=vec4(position,1.);vec3 n=normal;vO=position;vON=normal;
  mat4 m=modelMatrix;
  #ifdef INST
    m=m*instanceMatrix;vIA=iA;vIB=iB;
  #endif
  vec4 w=m*p;vW=w.xyz;vN=mat3(m)*n;vAO=aAO;vS=aS;vM=int(aM+.02);vA=fract(aM+.0001);
  gl_Position=projectionMatrix*viewMatrix*w;
}`;
export const frag=/*glsl*/`
precision highp float;precision highp int;
${LIGHT}
uniform vec3 uCam;
uniform vec3 uTint;        // enamel colour (transmission of the poured layer)
uniform vec3 uMetal;       // body metal F0
uniform int uPat;          // guilloche: 0 none, 1 rays from a point in the plane, 2 rays around +Z on a sphere, 3 waves (plaque), 4 plate rose
uniform vec4 uPatP;        // origin xy, ray count, wave
uniform sampler2D uMap;uniform float uMapOn;uniform vec4 uMapR; // cover atlas rect
uniform float uMicroS,uGlow,uCool,uAOk;uniform vec3 uGlowC,uLed;
uniform float uFade,uCoat,uAniso;uniform vec3 uDim;uniform vec4 uRope;
#ifdef TRAY
uniform vec3 uLedA[9];
#endif
in vec3 vW,vN,vO,vON;in float vAO,vS,vA;flat in int vM;
#ifdef INST
flat in vec4 vIA;flat in vec4 vIB;
#endif
out vec4 o;
mat3 basis(vec3 n){vec3 a=abs(n.y)<.99?vec3(0,1,0):vec3(1,0,0);vec3 t=normalize(cross(a,n));return mat3(t,cross(n,t),n);}
// returns slope direction * strength in object space, w = groove height 0..1; aniso = variance lost to filtering
vec3 gE;
vec4 guilloche(vec3 p,vec3 n,out float lost){
  lost=0.;gE=vec3(0.);vec3 e1,e2;float ph,amp=.34;
  if(uPat==1||uPat==3){
    vec2 q=p.xy-uPatP.xy;float r=length(q)+1e-4,t=atan(q.y,q.x);vec2 er=q/r,et=vec2(-er.y,er.x);
    float K=uPatP.z,F=uPatP.w,A=K*.011;
    ph=t*K+A*sin(r*F);vec2 g=et*(K/r)+er*(A*F*cos(r*F));float l=length(g);e1=vec3(g/l,0.);
    float w=fwidth(ph);w=min(w,6.);if(abs(dFdx(t))+abs(dFdy(t))>1.)w=length(vec2(dFdx(p.x),dFdy(p.y)))*l;
    float k=1.-smoothstep(1.1,2.9,w);k*=smoothstep(.0,.12,r-.02);
    float s=sin(ph),c=cos(ph);lost=(1.-k)*amp;gE=e1;return vec4(e1*c*amp*k,.5+.5*s*k);
  }
  if(uPat==2){
    float psi=acos(clamp(p.z/length(p),-1.,1.)),t=atan(p.y,p.x);float sp=max(sin(psi),1e-3);vec3 d=normalize(p);
    vec3 epsi=normalize(vec3(p.x*p.z,p.y*p.z,-(p.x*p.x+p.y*p.y))+1e-6),et=normalize(vec3(-p.y,p.x,0.)+1e-6);
    float K=uPatP.z,F=uPatP.w,A=K*.018;
    ph=t*K+A*sin(psi*F);vec3 g=et*(K/sp)+epsi*(A*F*cos(psi*F));float l=length(g);e1=g/l;
    float w=length(fwidth(p))*l*.7;
    float k=1.-smoothstep(1.1,2.9,w);
    float s=sin(ph),c=cos(ph);lost=(1.-k)*amp;gE=e1;return vec4(e1*c*amp*k,.5+.5*s*k);
  }
  if(uPat==4){ // gold field: fine sunburst
    float r=length(p.xy)+1e-4,t=atan(p.y,p.x);vec2 er=p.xy/r,et=vec2(-er.y,er.x);float K=uPatP.z,F=uPatP.w,A=K*.02;
    ph=t*K+A*sin(r*F);vec2 g=et*(K/r)+er*(A*F*cos(r*F));float l=length(g);
    float w=length(fwidth(p.xy))*l*.7;float k=1.-smoothstep(1.1,2.9,w);k*=smoothstep(.02,.12,r);amp=.30;
    lost=(1.-k)*amp;gE=vec3(g/l,0.);return vec4(vec3(g/l,0.)*cos(ph)*amp*k,.5+.5*sin(ph)*k);
  }
  return vec4(0.,0.,0.,.6);
}
uniform mat3 uNM;
vec3 qrot(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
void main(){
  vec3 V=normalize(uCam-vW),Ng=normalize(vN);if(!gl_FrontFacing)Ng=-Ng;
  int mt=vM;vec3 col=vec3(0.);
  // light of the fuse, of the second fuse and of the blast core
  vec3 Lp=uSparkP-vW;float d2=dot(Lp,Lp);vec3 Ls=Lp/sqrt(d2);vec3 Es=uSparkE/(d2+.02);
  vec3 Lp2=uCore.xyz-vW;float d22=dot(Lp2,Lp2);vec3 Ls2=Lp2/sqrt(d22);vec3 Es2=uCoreC/(d22+uCore.w);
  float kv=keyVis(vW,Ng);
  #ifdef ROPE
  { // cotton cord, three twisted strands
    float d=(vS-uRope.x)*uRope.y,R=uRope.w;float a=vA*2.04082;
    vec4 mk=texture(uMicro,vec2(a*.5,vS*1.9));float nz=mk.b-.46;
    float e=d+nz*R*1.6;if(e<0.)discard;
    float yu=a*9.+vS/R*.60,yi=mod(floor(yu),9.),yf=fract(yu)*2.-1.,yh=hash12(vec2(yi,3.7));vec3 px=dFdx(vW),py=dFdy(vW),r1=cross(py,Ng),r2=cross(Ng,px);float ux=dFdx(yu),uy=dFdy(yu);vec3 gu=(r1*ux+r2*uy)*sign(dot(px,r1));gu/=length(gu)+1e-9;
    float yw=length(vec2(ux,uy)),ky=1.-smoothstep(.28,.75,yw),fu=a*63.-vS/R*3.4+yh*7.,fib=sin(fu*6.28318+nz*2.)*(1.-smoothstep(.22,.5,length(vec2(dFdx(fu),dFdy(fu)))));
    float gap=mix(1.,smoothstep(1.,.62,abs(yf)),ky*.55);
    vec3 alb=mix(vec3(.66,.56,.42),vec3(.88,.80,.67),.35+.5*yh+.15*(1.-yf*yf))*(.93+.13*fib)*(1.+nz*.35)*gap;
    float ch=smoothstep(R*7.,R*.6,e);alb=mix(alb,alb*vec3(.42,.24,.13),smoothstep(R*15.,R*4.,e)*.75);alb=mix(alb,vec3(.012,.010,.010),ch);
    vec3 N=normalize(Ng+gu*(yf*.62*ky+fib*.16));
    vec3 irr=softDiff(vW,N,kv)+room(N,1.)*PI;
    col=alb*(irr*vAO*vAO+(Es*sat(dot(N,Ls)*.8+.2)+Es2*sat(dot(N,Ls2)*.8+.2))*vAO)*.3183;
    float rim=pow(1.-sat(dot(N,V)),3.);col+=alb*rim*irr*.12*vAO;
    float em=exp(-e/(R*.55))*(.55+.9*sat(nz*3.+.5));col+=vec3(1.,.20,.028)*em*uRope.z*14.+vec3(1.,.5,.16)*exp(-e/(R*.22))*uRope.z*22.;
    o=vec4(max(col,0.)*uFade,abs(vW.y));return;
  }
  #endif
  vec3 On=normalize(vON);
  // micro surface, triplanar by the dominant axis of the object normal
  vec3 an=abs(On);bool zz=an.z>=an.x&&an.z>=an.y,yy=!zz&&an.y>=an.x;
  vec2 uv=zz?vO.xy:(yy?vO.xz:vO.zy);uv*=uMicroS;
  vec4 mic=texture(uMicro,uv);float dust=texture(uDust,uv*1.7+.31).r;
  vec2 ms=(mic.rg-.5)*2.;vec3 ox=zz||yy?vec3(1,0,0):vec3(0,0,1),oy=yy?vec3(0,0,1):vec3(0,1,0);
  #ifdef INST
    ox=qrot(vIB,ox);oy=qrot(vIB,oy);
  #endif
  vec3 Wx=uNM*ox,Wy=uNM*oy;
  float smudge=mic.b,ao=mix(1.,vAO,uAOk);
  bool enamel=mt==1||mt==5||mt==4;
  if(!enamel){
    vec3 F0;float r;
    if(mt==0||mt==10){F0=uMetal;r=.19;}
    else if(mt==2){F0=vec3(1.,.76,.33);r=.13;}
    else if(mt==3){F0=vec3(1.,.735,.285);r=.16;}
    else if(mt==6){F0=vec3(.02);r=.3;}
    else if(mt==7){F0=vec3(.04);r=.42;}
    else {F0=vec3(1.,.77,.37);r=.28;}
    bool au=mt==2||mt==3||mt==8;
    vec3 tilt=vec3(0.),sp2=vec3(0.);float lost=0.;
    if(mt==3){vec4 g=guilloche(vO,On,lost);
      #ifdef INST
        g.xyz=qrot(vIB,g.xyz);gE=qrot(vIB,gE);
      #endif
      tilt=uNM*g.xyz;sp2=uNM*gE*lost*.72*uAniso;}
    #ifdef COIN
      {float rr=length(vO.xy),th=atan(vO.y,vO.x);vec2 er=vO.xy/max(rr,1e-4),et=vec2(-er.y,er.x);vec3 dt=vec3(0.);
       if(mt==3&&rr>.78&&rr<.85){vec2 q=vec2(rr-.815,(fract(th*11.459156)-.5)*.0711)/.0265;float dd=dot(q,q),fw=length(vec2(dFdx(rr),dFdy(rr)))/.0265;if(dd<1.){dt=vec3(er*q.x+et*q.y,0.)*(1.-smoothstep(.35,1.3,fw))*1.05;}else ao*=mix(.72,1.,smoothstep(1.,1.7,dd));}
       if(mt==2&&abs(vS-.990)<.002){float f=th*132.,fw=length(vec2(dFdx(vO.z)+dFdx(rr*th),dFdy(vO.z)+dFdy(rr*th)))*134.;dt=vec3(et*cos(f)*.62*(1.-smoothstep(1.2,3.2,min(fw,9.))),0.);r+=.05;}
       #ifdef INST
         dt=qrot(vIB,dt);
       #endif
       tilt-=uNM*dt;}
    #endif
    #ifdef KNURL
      if(mt==10){float th=atan(-vO.z,vO.x),u=th*16.552114,v=(vO.y-1.014)*40.816;float a1=fract(u+v),a2=fract(u-v),h1=1.-abs(a1*2.-1.),h2=1.-abs(a2*2.-1.);bool f1=h1<h2;float hh=min(h1,h2)*1.55,sg=f1?(a1<.5?1.:-1.):(a2<.5?1.:-1.);
        float w=length(vec2(length(dFdx(vO)),length(dFdy(vO))))*50.;float k=(1.-smoothstep(.45,1.3,w))*step(hh,.92)*step(1.015,vO.y)*step(vO.y,1.111);vec3 er=normalize(vec3(vO.x,0.,vO.z)),et=vec3(-er.z*0.-0.,0.,0.);et=normalize(vec3(-sin(th),0.,-cos(th)));
        tilt+=uNM*(et*(sg*.048*16.552114/.33)+vec3(0.,1.,0.)*((f1?1.:-1.)*sg*.048*40.816))*k*.62;ao*=mix(1.,.45+.55*smoothstep(.0,.9,hh),1.-smoothstep(.45,1.3,w));r+=.06*smoothstep(.45,1.3,w);}
    #endif
    vec3 mm=(Wx*ms.x+Wy*ms.y)*(au?.020:.016);
    r=sqrt(sqrt(r*r*r*r+lost*lost*mix(.75,.25,uAniso)));r=clamp(r+(smudge-.46)*(au?.10:.09),.06,.8);
    r=edgeR(mix(r,.5,(1.-dust)*(au?.2:.4)),Ng);
    vec3 N=normalize(Ng-tilt-mm-sp2);float nv=sat(dot(N,V))+1e-3;vec3 R=reflect(-V,N);float so=specOcc(nv,ao,r);
    vec2 ab=dfg(r,nv);vec3 sp=F0*ab.x+ab.y;float ms1=1.-(ab.x+ab.y);vec3 comp=1.+F0*ms1/(ab.x+ab.y);
    vec3 rad=(room(R,r)+below(vW,R,r))*so+rectSpec(vW,R,r,kv)*mix(so,1.,.35*smoothstep(.0,.5,ao))*(.35+.65*kv);
    if(lost>.02&&uAniso>.5){vec3 Nq=normalize(Ng-tilt-mm+sp2),Rq=reflect(-V,Nq);rad=rad*.5+.5*(room(Rq,r)*so+rectSpec(vW,Rq,r,kv)*mix(so,1.,.35)*(.35+.65*kv));}
    if(au)rad+=vec3(.95,.86,.80)*uGold*so*(.25+.75*smoothstep(-.75,.9,R.y+.35*V.y+.25*(smudge-.46)));
    col=rad*sp*comp;
    col+=(Es*ggxPoint(N,V,Ls,r)+Es2*ggxPoint(N,V,Ls2,max(r,.2)))*F0*ao;
    if(au)col+=F0*F0*(Es2*sat(dot(Ng,Ls2))*.10+Es*sat(dot(Ng,Ls))*.05)*ao;
    if(mt==7){vec3 alb=vec3(.2);
      #ifdef INST
        alb=vIA.rgb;float a=atan(vO.y,vO.x)/6.28318*8.;float sg=abs(fract(a)-.5);float rr=length(vO.xy);if(sg>.33&&rr>.80)alb=vec3(.82,.79,.76);if(sg>.44&&rr>.80)alb=vIA.rgb;
      #endif
      vec3 irr=softDiff(vW,Ng,kv)+room(Ng,1.)*ao*3.14;col=alb*(irr*ao*.3183+(Es*sat(dot(Ng,Ls))+Es2*sat(dot(Ng,Ls2)))*.3183)*(1.-.04)+rad*(.04*ab.x+ab.y);}
    #ifdef INST
      if(mt==8&&vIA.w>.5){vec3 irr=softDiff(vW,Ng,kv)+room(Ng,1.)*ao*3.14;col=vec3(.80,.77,.76)*irr*ao*.3183+rad*(.04*ab.x+ab.y)*.7+vec3(.8,.77,.76)*(Es2*sat(dot(Ng,Ls2)))*.3183;}
    #endif
    if(mt==6)col+=uLed;
    #ifdef TRAY
      {vec2 g=vO.xy/1.20+1.5;ivec2 c=clamp(ivec2(floor(g)),ivec2(0),ivec2(2));vec3 le=uLedA[c.y*3+c.x];vec2 pc=(vec2(c)-1.)*1.20;float rr=length(vO.xy-pc);if(mt==6)col+=le;else col+=le*exp(-abs(rr-.48)*22.)*F0*(mt==3?.35:.22);}
    #endif
    if(!au)col=mix(col,col*vec3(.6,.55,.55)+.003,(1.-dust)*.3);
  }else{
    float lost=0.;vec4 g=vec4(0.,0.,0.,.6);
    if(mt==1){g=guilloche(vO,On,lost);
      #ifdef INST
        g.xyz=qrot(vIB,g.xyz);gE=qrot(vIB,gE);
      #endif
    }
    vec3 tilt=uNM*g.xyz;
    vec3 Nc=normalize(Ng-(Wx*ms.x+Wy*ms.y)*.013);
    float nv=sat(dot(Nc,V))+1e-3;float cr=clamp(max(.040,uCoat)+(smudge-.46)*(.07+uCoat*.2)+(1.-dust)*.22,.022,.6);cr=edgeR(cr,Ng);
    vec3 Rc=reflect(-V,Nc);vec2 ac=dfg(cr,nv);float Fc=.04*ac.x+ac.y;float so=specOcc(nv,ao,cr);
    vec3 coat=(room(Rc,cr)*so+rectSpecW(vW,Rc,cr,uLo<.5&&cr>.0775)*mix(so,1.,.35)*(.3+.7*kv))*Fc;
    coat+=(Es*ggxPoint(Nc,V,Ls,max(cr,.09))+Es2*ggxPoint(Nc,V,Ls2,max(cr,.12)))*.045*ao;
    vec3 base=vec3(0.);float ct=sqrt(1.-(1.-nv*nv)/2.25);           // refracted cosine
    if(mt==1){
      vec3 sp2=uNM*gE*lost*1.04*uAniso;vec3 N=normalize(Ng-tilt*1.45-sp2);vec3 R=reflect(-V,N);float r=sqrt(sqrt(.0045+lost*lost*mix(1.5,.5,uAniso)));
      float thin=smoothstep(.0,.05,vS-.0255);                          // enamel gets thinner at the rim
      float depth=mix(.38,1.,thin)*(1.18-.36*g.w);
      vec3 tr=pow(uTint,vec3(depth*(.55/ct+.55)));
      vec3 F0=vec3(.95,.92,.92);
      vec3 rad=(room(R,r)+below(vW,R,r))*ao+rectSpec(vW,R,r,kv)*mix(ao,1.,.3)*(.25+.75*kv);
      if(lost>.02&&uAniso>.5){vec3 Nq=normalize(Ng-tilt*1.45+sp2),Rq=reflect(-V,Nq);rad=rad*.5+.5*(room(Rq,r)*ao+rectSpec(vW,Rq,r,kv)*mix(ao,1.,.3)*(.25+.75*kv));}
      vec3 irr=(softDiff(vW,Ng,kv)+room(Ng,1.)*PI*ao)*.3183;
      base=rad*F0*tr*.92+irr*pow(uTint,vec3(.8))*.045*ao;
      base+=(Es*(ggxPoint(N,V,Ls,max(r,.26))*F0+.05*sat(dot(Ng,Ls)))+Es2*(ggxPoint(N,V,Ls2,max(r,.26))*F0+.05*sat(dot(Ng,Ls2))))*tr*ao;
    }else{
      vec3 alb=vec3(.93,.92,.92);
      if(mt==5&&uMapOn>.5){vec2 q=vO.xy/vec2(1.5,1.)+.5;vec4 rc=uMapR;
        #ifdef INST
          rc=vIA;
        #endif
        alb=pow(texture(uMap,rc.xy+q*rc.zw).rgb,vec3(1.27))*1.9;} // keeps the artwork as rich as the original after the tone curve
      vec3 irr=(softDiff(vW,Ng,kv)+room(Ng,1.)*PI*ao)*.3183;
      base=alb*(irr*ao+(Es*sat(dot(Ng,Ls))+Es2*sat(dot(Ng,Ls2)))*.3183*ao);
      if(mt==5)base+=alb*uCool;else{base+=alb*.46*ao;base=mix(vec3(.085,.006,.016),base,smoothstep(.05,.24,nv));}
    }
    #ifdef TRAY
      {vec2 g=vO.xy/1.20+1.5;ivec2 c=clamp(ivec2(floor(g)),ivec2(0),ivec2(2));vec3 le=uLedA[c.y*3+c.x];float rr=length(vO.xy-(vec2(c)-1.)*1.20);base+=le*exp(-max(rr-.49,0.)*13.)*uTint*.20;}
    #endif
    base*=(1.-Fc)*(1.-Fc);
    col=base+coat;
    col*=1.-(1.-dust)*.10;
  }
  // light escaping from the inside through the seams
  if(uGlow>0.){float k=(mt==0||mt==2)?exp(-vS*60.)*smoothstep(1.02,.90,length(vO)):0.;col+=uGlowC*uGlow*k;}
  if(uDim.z<1.)col*=mix(1.,uDim.z,smoothstep(uDim.x,uDim.y,-vW.z));
  o=vec4(max(col,0.)*uFade,abs(vW.y));
}`;
export function jewel(opts={}){
  const m=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:vert,fragmentShader:frag,defines:{...(opts.inst?{INST:1}:{}),...(opts.leds?{TRAY:1}:{}),...(opts.coin?{COIN:1}:{}),...(opts.knurl?{KNURL:1}:{}),...(opts.rope?{ROPE:1}:{})},uniforms:{...U,uLedA:{value:Array.from({length:9},()=>new THREE.Vector3())},
    uCam:{value:new THREE.Vector3()},uTint:{value:new THREE.Vector3(...(opts.tint||[.94,.030,.066]))},uMetal:{value:new THREE.Vector3(...(opts.metal||[.23,.21,.30]))},
    uPat:{value:opts.pat||0},uPatP:{value:new THREE.Vector4(...(opts.patP||[0,0,300,40]))},uMap:{value:opts.map||null},uMapOn:{value:opts.map?1:0},uMapR:{value:new THREE.Vector4(0,0,1,1)},
    uMicroS:{value:opts.micro||1},uGlow:{value:0},uGlowC:{value:new THREE.Vector3(1,.45,.12)},uCool:{value:0},uAOk:{value:1},uLed:{value:new THREE.Vector3()},uFade:{value:1},uCoat:{value:opts.coat||0},uAniso:{value:opts.iso?0:1},uDim:{value:new THREE.Vector3(0,1,1)},uRope:{value:new THREE.Vector4(1e9,-1,0,.035)},uNM:{value:new THREE.Matrix3()}}});
  m.side=opts.side??THREE.FrontSide;return m;
}
const _m=new THREE.Matrix4();
export function bindFrame(mesh,cam){ // per draw: camera and rotation of the object
  const u=mesh.material.uniforms;u.uCam.value.setFromMatrixPosition(cam.matrixWorld);
  _m.extractRotation(mesh.matrixWorld);u.uNM.value.setFromMatrix4(_m);
  mesh.material.uniformsNeedUpdate=true;
}

// one thing in three levels: dense (still picture), light (moving), small (shadows, reflections, crowds)
export const lods=(G,k,lv='dls',f)=>[...lv].map(c=>{const g=G[k+(c==='d'?'':'_'+c)];if(!g)throw new Error('mesh '+k+c);if(!f)return g;const q=g.clone();f(q);q.computeBoundingSphere();return q;});
// what is seen through the seams: a dark core that heats up before the blast
export const coreBall=()=>{const g=new THREE.SphereGeometry(.905,72,44),n=g.attributes.position.count;for(const[k,v]of[['aAO',.16],['aS',0],['aM',0]])g.setAttribute(k,new THREE.BufferAttribute(new Float32Array(n).fill(v),1));return g;};
// relief on both faces of a coin
export const bothFaces=(gs,s=1,dz=0)=>gs.map(g=>{const a=g.clone();a.scale(s,s,s);a.translate(0,0,dz);const b=a.clone();b.rotateX(Math.PI);const o=new THREE.BufferGeometry(),n=a.attributes.position.count;for(const k of['position','normal','aAO','aS','aM']){const p=a.attributes[k],q=b.attributes[k],d=new Float32Array(p.array.length*2);d.set(p.array);d.set(q.array,p.array.length);o.setAttribute(k,new THREE.BufferAttribute(d,p.itemSize));}const i=a.index.array,I=new Uint32Array(i.length*2);I.set(i);for(let k=0;k<i.length;k++)I[i.length+k]=i[k]+n;o.setIndex(new THREE.BufferAttribute(I,1));o.computeBoundingSphere();return o;});
export function thing(sc,objs,geo,o={},inst=0){const m=jewel(inst?{...o,inst:1}:o),gs=Array.isArray(geo)?geo:[geo];let q,g=gs;
  if(inst){const A=new THREE.InstancedBufferAttribute(new Float32Array(inst*4),4),B=new THREE.InstancedBufferAttribute(new Float32Array(inst*4),4);A.setUsage(THREE.DynamicDrawUsage);B.setUsage(THREE.DynamicDrawUsage);g=gs.map((x,i)=>{const j=gs.indexOf(x);return j<i?null:(()=>{const c=x.clone();c.setAttribute('iA',A);c.setAttribute('iB',B);return c;})();});g=g.map((x,i)=>x||g[gs.indexOf(gs[i])]);q=new THREE.InstancedMesh(g[0],m,inst);q.instanceMatrix.setUsage(THREE.DynamicDrawUsage);q.frustumCulled=false;q.userData.A=A;q.userData.B=B;}
  else q=new THREE.Mesh(g[0],m);
  if(g.length>1)q.userData.g=g;q.matrixAutoUpdate=false;q.userData.u=m.uniforms;sc.add(q);objs.push(q);return q;}
