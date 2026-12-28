// Shared GLSL. World: x right, y up (page y goes down), z toward the viewer. Units are design px (1512 wide).
export const HEAD=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;precision highp usampler2D;
`;
export const COMMON=`
#define NSH 40
uniform vec3 uEye;uniform vec3 uSun;uniform vec3 uSunC;uniform float uPen;
uniform vec4 uRect;uniform sampler2D uSdf;uniform sampler2D uIdt;
uniform vec4 uShA[NSH];uniform vec4 uShC[NSH];
uniform vec4 uKeyR[8];uniform vec4 uKeyP[8];uniform int uKeyN;
uniform float uHmax;uniform float uPinH;
uniform vec4 uPlate;uniform vec4 uPlate2; // this plate and the one above the joint
uniform sampler2D uEnv;uniform vec3 uSH[9];uniform float uEnvK;uniform float uAmb;
uniform usampler2D uGrid;uniform usampler2D uGridS;uniform sampler2D uBalls;uniform vec3 uGridR;uniform ivec2 uGridN;uniform float uR;
uniform vec4 uBig[14];uniform vec4 uBigC[14];uniform int uBigN;
uniform vec2 uOrg;uniform vec4 uBar;uniform vec3 uTintA[6];uniform vec4 uView; // cx,cy,w,h of the viewport on the plate
uniform float uTime;uniform float uLight;uniform float uLb;
float mirLod(float px,float R,float nv){return max(log2(652.*px/(R*max(nv,.3)))+uLb,0.);}
const float PI=3.14159265;
float sat(float x){return clamp(x,0.,1.);}
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec4 ballAt(int i){vec4 b=texelFetch(uBalls,ivec2(i&63,i>>6),0);b.w=mod(b.w,64.);return b;}
vec3 tintAt(int i){return uTintA[int(texelFetch(uBalls,ivec2(i&63,i>>6),0).w/64.)];}
float rbox(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return min(max(q.x,q.y),0.)+length(max(q,0.))-r;}
vec3 plt(vec2 p){return p.y>uRect.y?uPlate2.rgb:uPlate.rgb;}
vec2 suv(vec2 p){return vec2(p.x-uRect.x,uRect.y-p.y)/uRect.zw;}
float map2(vec2 p,out int id,out float g){vec2 uv=suv(p);if(uv.x<0.||uv.x>1.||uv.y<0.||uv.y>1.){id=0;g=90.;return 90.;}vec2 t=texture(uSdf,uv).rg;id=int(texture(uIdt,uv).r*255.+.5);g=t.g;float s=t.r;if(uShA[id].x<-.5){s=max(s,30.);id=0;}
 for(int i=0;i<uKeyN;i++){float d=rbox(p-uKeyR[i].xy,uKeyR[i].zw,uKeyP[i].x);if(d<s||(d<0.&&uKeyP[i].y>uShA[id].x)){s=d;id=NSH-8+i;}}return s;}
float map1(vec2 p){int a;float b;return map2(p,a,b);}
vec2 grad2(vec2 p){const vec2 e=vec2(1.,0.);vec2 g=vec2(map1(p+e.xy)-map1(p-e.xy),map1(p+e.yx)-map1(p-e.yx));return g/(length(g)+1e-5);}
float ext(float s,float dz){vec2 w=vec2(s,dz);return min(max(w.x,w.y),0.)+length(max(w,0.));}
float soft(float r){r=clamp(r,-1.,1.);return .25*(1.+r)*(1.+r)*(2.-r);}
float barSh(vec3 X){if(uBar.y<=0.)return 1.;float d=uBar.x-X.y;float z=X.z+d*uSun.z/uSun.y;return d<0.?1.:smoothstep(-1.5-d*.03,1.5+d*.03,z-uBar.y);}
float sunReliefN(vec3 X,float t0,int n){if(uSunC.r<.001||X.z>uHmax)return barSh(X);vec2 l=uSun.xy/uSun.z;float res=1.,t=t0;
 for(int i=0;i<n;i++){float z=X.z+t;if(z>uHmax+.5)break;int id;float g;float s=map2(X.xy+l*t,id,g);
  float d=min(ext(s,z-uShA[id].x),ext(g,z-uPinH));res=min(res,d*uSun.z/(t*uPen));if(res<-1.)break;t+=clamp(d*uSun.z,.45,16.);}
 return soft(res)*barSh(X);}
float sunRelief(vec3 X,float t0){return sunReliefN(X,t0,30);}
// buttons and other moving slabs: distance to the slab swept towards the light, convex along the sweep
float swept(vec2 p,vec2 d,vec2 b,float r){float a=0.,c=1.;for(int i=0;i<7;i++){float m1=mix(a,c,.382),m2=mix(a,c,.618);if(rbox(p+d*m1,b,r)<rbox(p+d*m2,b,r))c=m2;else a=m1;}return rbox(p+d*.5*(a+c),b,r);}
float keySun(vec2 P,float z){float r=1.;vec2 l=uSun.xy/uSun.z;for(int i=0;i<uKeyN;i++){float h=uKeyP[i].y-z;if(h<.5)continue;vec2 q=P-uKeyR[i].xy,c=q+l*h*.5;if(any(greaterThan(abs(c),uKeyR[i].zw+abs(l)*h*.5+5.)))continue;float d=swept(q,l*h,uKeyR[i].zw,uKeyP[i].x);r=min(r,smoothstep(-1.1,1.4,d));}return r;}
float keyAo(vec2 P,float z){float a=1.;for(int i=0;i<uKeyN;i++){float h=uKeyP[i].y-z;if(h<.5)continue;float s=max(rbox(P-uKeyR[i].xy,uKeyR[i].zw,uKeyP[i].x),0.);if(s>52.)continue;for(int k=1;k<5;k++){float hz=float(k*k)*3.2;float d=ext(s,hz-h);a-=max(hz-d,0.)/hz*(.30/float(k));}}return max(a,.12);}
ivec2 cellOf(vec2 p){return ivec2(floor(vec2(p.x-uGridR.x,uGridR.y-p.y)/uGridR.z));}
#define EACH3(P,BODY) EACHG(uGrid,P,BODY)
#define EACHG(GT,P,BODY) {ivec2 c0_=clamp(cellOf(P),ivec2(0),uGridN-1);if((texelFetch(GT,c0_,0).w&0x8000u)!=0u)for(int j_=-1;j_<2;j_++)for(int i_=-1;i_<2;i_++){ivec2 c_=c0_+ivec2(i_,j_);if(c_.x<0||c_.y<0||c_.x>=uGridN.x||c_.y>=uGridN.y)continue;uvec4 g_=texelFetch(GT,c_,0);for(int k_=0;k_<4;k_++){uint q_=g_[k_]&0x7fffu;if(q_==0u)break;int bi=int(q_)-1;vec4 b=ballAt(bi);BODY}}}
float sunBalls(vec3 X,int self){float res=1.;{vec2 q=X.xy-uSun.xy/uSun.z*X.z;EACHG(uGridS,q,if(bi!=self){vec3 oc=b.xyz-X;float tc=dot(oc,uSun);if(tc>0.){float d=sqrt(max(dot(oc,oc)-tc*tc,0.))-b.w;res=min(res,d/(tc*uPen+.35));}})}
 for(int i=0;i<uBigN;i++){if(-2-i==self)continue;vec3 oc=uBig[i].xyz-X;float tc=dot(oc,uSun);if(tc>0.){float d=sqrt(max(dot(oc,oc)-tc*tc,0.))-uBig[i].w;res=min(res,d/(tc*uPen+.35));}}
 return soft(res);}
float aoBalls(vec3 X,vec3 N,int self){float a=1.;
 if(X.z<uR*3.)EACH3(X.xy,if(bi!=self){vec3 oc=b.xyz-X;float d2=dot(oc,oc);float k=max(dot(N,oc)*inversesqrt(d2)+.12,0.)*b.w*b.w/d2;a*=1.-sat(k*(1.-smoothstep(19.,26.,sqrt(d2)))*.95);})
 for(int i=0;i<uBigN;i++){if(-2-i==self)continue;vec3 oc=uBig[i].xyz-X;float d2=dot(oc,oc);float k=max(dot(N,oc)*inversesqrt(d2)+.08,0.)*uBig[i].w*uBig[i].w/d2;a*=1.-sat(k*.95);}
 return a;}
vec3 env(vec3 d,float lod){vec2 uv=vec2(atan(d.x,d.z)/(2.*PI)+.5,acos(clamp(d.y,-1.,1.))/PI);return textureLod(uEnv,uv,lod).rgb*uEnvK;}
vec3 irr(vec3 n){return max(uSH[0]+uSH[1]*n.y+uSH[2]*n.z+uSH[3]*n.x+uSH[4]*(n.x*n.y)+uSH[5]*(n.y*n.z)+uSH[6]*(3.*n.z*n.z-1.)+uSH[7]*(n.x*n.z)+uSH[8]*(n.x*n.x-n.y*n.y),0.)*uAmb;}
// window light: soft panes fixed to the viewport, the machine slides through them
float pane(float x,float a,float b,float s){return smoothstep(a-s,a+s,x)-smoothstep(b-s,b+s,x);}
float gobo(vec2 p){vec2 q=(p-uView.xy)/uView.w;q+=vec2(.012*sin(uTime*.11),.01*sin(uTime*.083));
 float a=-.42;q=mat2(cos(a),-sin(a),sin(a),cos(a))*q;q.x+=q.y*.18;
 float w=pane(q.x,-1.5,-.665,.012)+pane(q.x,-.635,.665,.012)+pane(q.x,.695,1.5,.012);
 float h=pane(q.y,-.86,.40,.012)+pane(q.y,.43,1.2,.012);
 return mix(.20,1.,sat(w)*sat(h))*uLight;}
float ggx(float nh,float a){float a2=a*a;float d=nh*nh*(a2-1.)+1.;return a2/(PI*d*d);}
vec3 spec(vec3 N,vec3 V,vec3 L,float rough,vec3 F0){vec3 H=normalize(V+L);float nh=sat(dot(N,H)),nl=sat(dot(N,L)),nv=sat(dot(N,V))+1e-3,vh=sat(dot(V,H));float a=rough*rough;float k=a*.5;
 float vis=.25/((nl*(1.-k)+k)*(nv*(1.-k)+k));vec3 F=F0+(1.-F0)*pow(1.-vh,5.);return F*ggx(nh,a)*vis*nl;}
`;
export const RELIEF_VS=HEAD+`
uniform vec4 uRect;uniform vec3 uEye;uniform mat3 uInv;uniform vec4 uExt;
out vec3 vP;
const vec2 Q[4]=vec2[4](vec2(0,0),vec2(1,0),vec2(0,1),vec2(1,1));
void main(){vec2 q=Q[gl_VertexID];vec3 P=vec3(mix(uRect.x-uExt.x,uRect.x+uRect.z+uExt.y,q.x),mix(uRect.y+uExt.z,uRect.y-uRect.w-uExt.w,q.y),0.);vP=P;vec3 a=uInv*(P-uEye);gl_Position=vec4(2.*a.x-a.z,2.*a.y-a.z,0.,a.z);}`;
export const RELIEF_FS=HEAD+COMMON+`
in vec3 vP;layout(location=0) out vec4 o;layout(location=1) out vec4 oT;
uniform sampler2D uMat;uniform float uPx;uniform int uSteps;uniform int uPk;uniform sampler2D uPT0;uniform sampler2D uPT1;uniform vec4 uPTr;uniform vec4 uPTk;uniform sampler2D uBake;uniform float uBk;
float vn(vec2 p){vec2 i=floor(p),f=p-i;f*=f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
vec3 micro(vec2 p,float k){p+=uOrg;vec3 a=texture(uMat,p/420.).xyz*2.-1.;vec3 b=texture(uMat,p.yx/173.+.37).xyz*2.-1.;return normalize(vec3((a.xy+b.xy*.6)*k,1.));}
vec3 plateRad(vec2 p){return uPlate.rgb*(uSunC*uSun.z*gobo(p)*.8+irr(vec3(0,0,1))*.9);}
vec3 envP(vec3 R,float lod,vec2 p){float k=smoothstep(-.12,.12,R.z);vec3 e=vec3(0.);if(k>0.)e=env(normalize(vec3(R.xy,max(R.z,.02))),lod)*k;if(k<1.)e+=plateRad(p)*(1.-k);return e;}
vec3 lit(vec3 X,vec3 N,vec3 Ns,vec3 alb,float rough,float metal,float sv,float ao,vec3 V,vec3 bounce){
 float g=gobo(X.xy-uSun.xy/uSun.z*X.z*0.);vec3 S=uSunC*g*sv;
 vec3 F0=mix(vec3(.04),alb,metal);float nl=sat(dot(N,uSun));
 vec3 dif=alb*(1.-metal)*(S*nl+irr(N)*ao+bounce);
 vec3 R=reflect(-V,Ns);float lod=2.+rough*6.5;vec3 F=F0+(max(vec3(1.-rough),F0)-F0)*pow(1.-sat(dot(N,V)),5.);
 vec3 sp=envP(R,lod,X.xy)*F*mix(1.,ao,.8)*mix(.8,1.,metal)+spec(Ns,V,uSun,rough,F0)*S*PI*.32;
 return dif+sp;}
void main(){
 vec3 V=normalize(uEye-vP);vec2 k=V.xy/V.z;vec2 P=vP.xy;
 int id0,id1;float g0,g1;float s0=map2(P,id0,g0);float px=uPx;float cT,cW,zw=0.,H,s1;int idw=id0;vec2 q1;
 if(uSteps<=4){ // the eye is almost above the plate: walls are thin, solve them directly
  vec2 q=P+k*uHmax;int idt;float gg;map2(q,idt,gg);H=uShA[idt].x;q1=P+k*H;s1=map2(q1,id1,g1);bool side=false;
  if(id1!=idt){float h1=uShA[id1].x;if(s1<0.&&h1>H+.5&&H>.5){side=true;float a=H,b=min(h1,uHmax);for(int i=0;i<6;i++){float m=.5*(a+b);int im;float gm;float sm=map2(P+k*m,im,gm);if(im==id1&&sm<0.)a=m;else b=m;}zw=a;idw=id1;}else{H=h1;q1=P+k*H;s1=map2(q1,id1,g1);if(uShA[id1].x<H-.5)s1=1e3;}}
  cT=side?0.:sat(.5-s1/px);cW=side?1.:0.;float kl=length(k)+1e-5;
  if(!side&&cT<1.&&s0<uHmax*kl+px){ // the eye meets the side of a shape: walk down the ray, never past an outline
   float z=uHmax,zo=uHmax;bool hw=false;for(int i=0;i<8;i++){int id;float g;float s=map2(P+k*z,id,g);float h=uShA[id].x;if(z>h+.02){if(s<=.25){if(h<.5)break;z=h;}else{float t=z-s/kl;zo=z;z=t;}}else if(s<=.25){hw=true;idw=id;break;}else{zo=z;z-=max(s/kl,.3);}if(z<=0.)break;}
   if(hw)zw=z;else if(s0<0.&&uShA[id0].x>.5){float a=0.,b=min(zo,uShA[id0].x);for(int i=0;i<6;i++){float m=.5*(a+b);int id;float g;if(map2(P+k*m,id,g)<0.)a=m;else b=m;}zw=a;hw=true;idw=id0;}
   cW=hw&&s0>0.?1.:uShA[id0].x>.5?sat(.5-s0/px):0.;if(!hw)zw=.3;}
 }else{ // walking along the plate: trace the relief
  cT=0.;cW=0.;id1=0;s1=0.;q1=P;H=0.;float kl=length(k);float sl=inversesqrt(1.+kl*kl);float z=uHmax,zp=uHmax+1.;
  for(int i=0;i<uSteps;i++){int id;float g;float s=map2(P+k*z,id,g);float h=uShA[id].x;
   if(s<=0.&&z<=h+.02){if(zp>h){float za=h;int ia;float ga;vec2 pa=P+k*za;float sa=map2(pa,ia,ga);if(sa<=0.){cT=1.;H=za;id1=ia;q1=pa;s1=sa;break;}}
    float lo=z,hi=zp;for(int j=0;j<7;j++){float m=.5*(lo+hi);int im;float gm;float sm=map2(P+k*m,im,gm);if(sm<=0.&&m<=uShA[im].x+.02)lo=m;else hi=m;}cW=1.;zw=lo;idw=id;break;}
   zp=z;float up=z-h;if(up>9.)z-=min(max(abs(s),3.)/max(kl,.35),up);else if(s<=0.)z-=max(up,.02);else z-=max(s,.5)/max(kl,.35);if(z<=0.)break;}
  if(cT<.5&&cW<.5&&s0<0.){if(uShA[id0].x<1.){cT=1.;H=0.;id1=id0;q1=P;s1=s0;}else{cW=1.;zw=.5;idw=id0;}}
 }
 vec3 c=vec3(0.);float zOut=0.;
 // plate
 if(cW<.999&&cT<.999){vec3 X=vec3(P,0.);vec3 N=vec3(0,0,1);vec3 mn=micro(P,.017);
  float Hw=uShA[id0].x;float s=max(s0,0.);float sv=1.,ao=1.;vec2 bu=suv(P);
  if(uBk>.5){if(bu.x>0.&&bu.y>0.&&bu.x<1.&&bu.y<1.){vec2 bk=texture(uBake,bu).rg;sv=bk.r;ao=bk.g;}sv*=barSh(X);if(uKeyN>0){sv*=keySun(P,0.);ao*=keyAo(P,0.);}}
  else{sv=sunRelief(X,.4);for(int i=1;i<5;i++){float hz=float(i*i)*3.2;float d=min(ext(s,hz-Hw),ext(max(g0,0.),hz-uPinH));ao-=max(hz-d,0.)/hz*(.30/float(i));}ao=max(ao,.12);}
  sv*=sunBalls(X,-1);ao*=aoBalls(X,N,-1);
  vec3 alb=uPlate.rgb;float dirt=texture(uMat,(P+uOrg)/760.).a;alb*=mix(.93,1.05,dirt);
  vec3 bounce=uShC[id0].rgb*uSunC*.05*gobo(P)*exp(-s/ (Hw*.6+1.))*step(.5,Hw);
  if(uPk==0)c=lit(X,normalize(vec3(mn.xy*.55,1.)),normalize(vec3(mn.xy*.62,1.)),alb,uPlate.a*mix(.9,1.15,dirt),0.,sv,ao,V,bounce);
  else{vec2 u=vec2(P.x-uPTr.x,uPTr.y-P.y)/uPTr.zw;
   if(uPk==1){vec3 a=texture(uPT0,u).rgb;float lu=dot(a,vec3(.3,.6,.1));vec2 e=vec2(1.2)/vec2(textureSize(uPT0,0));vec2 gd=vec2(dot(texture(uPT0,u+vec2(e.x,0.)).rgb,vec3(.33))-dot(texture(uPT0,u-vec2(e.x,0.)).rgb,vec3(.33)),dot(texture(uPT0,u-vec2(0.,e.y)).rgb,vec3(.33))-dot(texture(uPT0,u+vec2(0.,e.y)).rgb,vec3(.33)));
    vec4 pt=texture(uPT1,u);pt.a*=step(0.,u.x)*step(u.x,1.)*step(uPTk.w,u.y);a=mix(a,pt.rgb,pt.a*.93);vec2 cell=floor(vec2((P.x+uOrg.x)/390.+h21(vec2(floor((P.y+uOrg.y)/25.),3.))*7.,(P.y+uOrg.y)/25.));vec2 tl=vec2(h21(cell),h21(cell+7.))-.5;
    vec3 n1=normalize(vec3(-gd*.35+mn.xy*.05,1.));vec3 n2=normalize(vec3(tl*.030-gd*.10+mn.xy*.12,1.));c=lit(X,n1,n2,a,.20,0.,sv,ao,V,bounce);}
   else{vec3 a=texture(uPT0,u).rgb,b=texture(uPT1,u).rgb;c=(a*uPTk.x*ao*irr(vec3(0,0,1))+b*uPTk.y*uSunC*gobo(P)*sv)*uPTk.z+bounce*.4;
   if(uPTk.w>0.){vec2 g=u*uPTr.zw;float n=(vn(g*.72)-.5)*.20+(vn(g*1.21+7.)-.5)*.30;c*=1.+n*uPTk.w;c*=1.-.30*uPTk.w*smoothstep(.80,.96,vn(g*.41+31.));c*=1.+.30*uPTk.w*smoothstep(.86,.98,vn(g*.55+71.));}}}}
 // wall
 if(cW>.001&&cT<.999){vec2 e=P+k*zw;vec2 g=grad2(e);vec3 N=vec3(g,0.);vec4 a=uShA[idw];vec3 X=vec3(e+g*.6,zw);
  float sv=sunRelief(X,.6)*sunBalls(X,-1);float ao=mix(.28,.95,sat(zw/a.x))*aoBalls(X,N,-1);
  vec3 pl=uPlate.rgb*(uSunC*uSun.z*gobo(e)*.75+irr(vec3(0,0,1))*.8);vec3 bounce=pl*.34*mix(1.,.55,sat(zw/a.x));
  vec3 w=lit(X,N,N,uShC[idw].rgb,a.z,a.w,sv,ao*.85,V,bounce);c=mix(c,w,cW);zOut=zw;}
 // top
 if(cT>.001){vec4 a=uShA[id1];float bv=max(a.y,.01);float t=sat(1.+s1/bv)*smoothstep(0.,7.,H);vec2 g=t>0.?grad2(q1):vec2(0.);vec3 N=normalize(vec3(g*t*t*1.15,1.));vec3 mn=micro(q1*1.3,(.008+.024*a.z)*(1.-a.w*.8));vec3 Ns=normalize(N+vec3(mn.xy,0.));
  vec3 X=vec3(q1,H);float sv=sunBalls(X,-1);float ao=aoBalls(X,N,-1);if(H<.6&&uBk>.5){vec2 bu=suv(q1);if(bu.x>0.&&bu.y>0.&&bu.x<1.&&bu.y<1.){vec2 bk=texture(uBake,bu).rg;sv*=bk.r;ao*=bk.g;}}if(uKeyN>0){sv*=keySun(q1,H);ao*=keyAo(q1,H);}sv*=barSh(X);
  float rg=mix(a.z,max(a.z,.52),smoothstep(0.,.25,t)*a.w);vec3 w=lit(X,N,Ns,uShC[id1].rgb,rg,a.w,sv,ao,V,vec3(0.));c=mix(c,w,cT);zOut=mix(zOut,H,step(.5,cT));}
 o=vec4(c,1.);oT=vec4(zOut,0.,0.,1.);}
`;
export const BALL_VS=HEAD+COMMON+`
uniform mat3 uInv;uniform int uBase;uniform int uKind; // 0 balls 1 pins
uniform sampler2D uPins;uniform vec2 uOff;
flat out vec4 vB;flat out int vI;out vec3 vW;
const vec2 Q[4]=vec2[4](vec2(-1,-1),vec2(1,-1),vec2(-1,1),vec2(1,1));
void main(){int i=uBase+gl_InstanceID;vI=i;vec4 b;float ex=0.;
 if(uKind==0)b=ballAt(i);else{b=texelFetch(uPins,ivec2(i&63,i>>6),0);b.xy=vec2(b.x,-b.y)+uOff;}
 vB=b;vec3 C=uKind==0?b.xyz:vec3(b.xy,b.z*.5);float R=(uKind==0?b.w:b.w)+1.2;
 vec3 F=normalize(uEye-C);vec3 X=normalize(cross(vec3(0,1,0),F));vec3 Y=cross(F,X);vec2 q=Q[gl_VertexID];
 vec3 P;if(uKind==0){float D=length(uEye-C);float rr=R*D/sqrt(D*D-R*R);P=C+(X*q.x+Y*q.y)*rr;}
 else{vec3 ax=vec3(0,0,1);vec3 ap=ax-F*dot(ax,F);float hl=b.z*.5;P=C+(X*q.x+Y*q.y)*R+ap*hl*sign(dot(X*q.x+Y*q.y,ap)+1e-5);}
 vW=P;vec3 a=uInv*(P-uEye);gl_Position=vec4(2.*a.x-a.z,2.*a.y-a.z,0.,a.z);}`;
export const BALL_FS=HEAD+COMMON+`
flat in vec4 vB;flat in int vI;in vec3 vW;out vec4 o;uniform int uKind;uniform float uPx;uniform sampler2D uT;uniform vec3 uTint;uniform float uRough;uniform sampler2D uMat;
vec3 plateCol(vec3 X){int id;float g;float s=map2(X.xy,id,g);float Hw=uShA[id].x;bool top=s<0.;vec3 alb=top?uShC[id].rgb:plt(X.xy);
 vec3 S=uSunC*gobo(X.xy);if(top&&uShA[id].w>.5)return alb*(irr(vec3(0,0,1))*.42+S*.05);float sv=1.;
 {vec3 Y=vec3(X.xy,.0);vec3 oc=vB.xyz-Y;float tc=dot(oc,uSun);if(tc>0.&&uKind==0){float d=sqrt(max(dot(oc,oc)-tc*tc,0.))-vB.w;sv*=soft(d/(tc*uPen+.6));}
  if(!top){vec2 p2=X.xy+uSun.xy/uSun.z*9.;int a;float b;float s2=map2(p2,a,b);sv*=smoothstep(-1.,1.5,s2);}}
 float ao=top?1.:mix(.45,1.,sat(s/16.));vec3 oc=vB.xyz-X;float d2=dot(oc,oc);ao*=1.-sat(.9*vB.w*vB.w/d2*max(oc.z,0.)/sqrt(d2));
 return alb*(S*uSun.z*sv+irr(vec3(0,0,1))*ao);}
float uNv=1.;
vec3 trace(vec3 X,vec3 R,int self,int depth){float tb=1e9;vec3 bN=vec3(0.);float hit=0.;int hb=0;
 EACH3(X.xy,if(bi!=self||uKind==1){vec3 oc=X-b.xyz;float bb=dot(oc,R);float cc=dot(oc,oc)-b.w*b.w;float h=bb*bb-cc;if(h>0.){float t=-bb-sqrt(h);if(t>.01&&t<tb){tb=t;bN=normalize(oc+R*t);hit=1.;hb=bi;}}})
 for(int i=0;i<uBigN;i++){vec3 oc=X-uBig[i].xyz;float bb=dot(oc,R);float cc=dot(oc,oc)-uBig[i].w*uBig[i].w;float h=bb*bb-cc;if(h>0.){float t=-bb-sqrt(h);if(t>.01&&t<tb){tb=t;hit=2.;hb=i;bN=normalize(oc+R*t);}}}
 // relief
 float tr=1e9;vec3 rc=vec3(0.);
 {float t=.5;for(int i=0;i<10;i++){vec3 q=X+R*t;if(q.z<0.){float tt=X.z/(-R.z);tr=tt;rc=plateCol(X+R*tt);break;}if(q.z>uHmax&&R.z>0.)break;if(t>tb||t>260.)break;int id;float g;float s=map2(q.xy,id,g);float d=ext(s,q.z-uShA[id].x);float dp=ext(g,q.z-uPinH);
   if(d<.35){tr=t;vec3 A=uShC[id].rgb;bool tp=q.z>uShA[id].x-1.;vec2 gr=grad2(q.xy);float nl=tp?uSun.z:sat(dot(gr,uSun.xy));rc=A*(uSunC*gobo(q.xy)*nl+irr(tp?vec3(0,0,1):vec3(gr,0.))*.8+(tp?vec3(0.):plt(q.xy)*uSunC*.28*uSun.z*gobo(q.xy)));if(uShA[id].w>.5)rc=env(reflect(R,vec3(gr,.0)),2.)*A;break;}
   if(dp<.35){tr=t;rc=env(normalize(reflect(R,normalize(vec3(R.yx*vec2(-1,1),.2)))),2.)*.6;break;}
   t+=max(min(d,dp)*.95,.6);if(i==9&&R.z<0.){float tt=X.z/(-R.z);tr=tt;rc=plateCol(X+R*tt);}}}
 if(tr<tb)return rc;
 if(hit>0.){vec3 Y=X+R*tb;if(hit>1.5){return uBigC[hb].rgb*(uSunC*gobo(Y.xy)*sat(dot(bN,uSun))*.9+irr(bN)+plt(Y.xy)*uSunC*.2*(1.-bN.z));}
  vec3 R2=reflect(R,bN);vec3 e;if(R2.z<0.){float tt=Y.z/(-R2.z);vec3 Z=Y+R2*tt;e=plt(Z.xy)*(uSunC*uSun.z*gobo(Z.xy)*.55+irr(vec3(0,0,1))*.55);}else e=env(R2,max(mirLod(uPx,vB.w,uNv)+.8,1.5));
  return e*tintAt(hb)*mix(.55,1.,sat(bN.z*.5+.5));}
 return env(R,mirLod(uPx,vB.w,uNv));}
void main(){vec3 rd=normalize(vW-uEye);vec3 X,N;float cov=1.;
 if(uKind==0){vec3 oc=uEye-vB.xyz;float bb=dot(oc,rd);vec3 pc=oc-rd*bb;float dl=length(pc);float px=uPx*1.02;cov=sat((vB.w-dl)/px+.5);if(cov<=0.)discard;float h=max(vB.w*vB.w-dl*dl,0.);X=uEye+rd*(-bb-sqrt(h));N=normalize(X-vB.xyz);}
 else{ // capsule standing on the plate: axis z, radius w, height z
  float R=vB.w,H=vB.z-R;vec2 oc=uEye.xy-vB.xy;float a=dot(rd.xy,rd.xy),b=dot(oc,rd.xy),c=dot(oc,oc)-R*R;float h=b*b-a*c;float t=1e9;X=vec3(0.);N=vec3(0.);bool ok=false;
  float dmin=abs(oc.x*rd.y-oc.y*rd.x)/max(sqrt(a),1e-5);
  if(h>0.){t=(-b-sqrt(h))/a;vec3 q=uEye+rd*t;if(q.z<H&&q.z>0.){X=q;N=vec3((q.xy-vB.xy)/R,0.);ok=true;}}
  if(!ok){vec3 o2=uEye-vec3(vB.xy,H);float bb=dot(o2,rd);vec3 pc=o2-rd*bb;float dl=length(pc);cov=sat((R-dl)/uPx+.5);if(cov<=0.)discard;float hh=max(R*R-dl*dl,0.);X=uEye+rd*(-bb-sqrt(hh));N=normalize(X-vec3(vB.xy,H));if(X.z<0.)discard;}
  else cov=1.;}
 float zr=texelFetch(uT,ivec2(gl_FragCoord.xy),0).r;if(zr>X.z+.5&&zr>2.){discard;}
 vec3 R=reflect(rd,N);float nv=sat(dot(-rd,N));uNv=nv;
 vec3 mm=texture(uMat,(N.xy*vB.w+vec2(float(vI)*13.7,float(vI)*7.1))/140.).xyz*2.-1.;R=normalize(R+vec3(mm.xy,0.)*.012*sat(nv*nv*2.2));
 vec3 T=uKind==0?tintAt(vI):uTintA[0];vec3 F=T+(1.-T)*pow(1.-nv,5.);
 // at the very rim one pixel holds a whole fan of directions: take the plate behind the ball, not a single ray
 vec3 c;float rm=uKind==0&&R.z<-.06?1.-smoothstep(.36,.62,nv):0.;if(rm<1.)c=trace(X+N*.02,R,vI,0);if(rm>0.){vec2 dp=R.xy*X.z/(-R.z);dp*=min(1.,vB.w*3./(length(dp)+1e-3));vec3 q=plateCol(vec3(X.xy+dp,0.));c=rm<1.?mix(c,q,rm):q;}c*=F;
 float sv=sunReliefN(X+N*.3,.5,14)*sunBalls(X+N*.3,vI);
 float a=max(.055,1.1*uPx/vB.w);vec3 Hh=normalize(uSun-rd);c+=F*uSunC*gobo(X.xy)*sv*min(ggx(sat(dot(N,Hh)),a)*.10,9.);
 o=vec4(c*cov,cov);}
`;
export const POST_VS=HEAD+`out vec2 v;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);v=p;gl_Position=vec4(p*2.-1.,0.,1.);}`;
export const DOWN_FS=HEAD+`in vec2 v;out vec4 o;uniform sampler2D uA;uniform vec2 uD;uniform float uTh;uniform vec2 uSc;void main(){vec3 c=vec3(0.);for(int y=-1;y<3;y++)for(int x=-1;x<3;x++)c+=min(texture(uA,min(v*uSc+(vec2(x,y)-.5)*uD,uSc-uD*.5)).rgb,vec3(24.));c/=16.;if(uTh>0.){float l=max(c.r,max(c.g,c.b));c*=smoothstep(uTh,uTh*3.,l);}o=vec4(c,1.);}`;
export const BLUR_FS=HEAD+`in vec2 v;out vec4 o;uniform sampler2D uA;uniform vec2 uD;void main(){vec3 c=texture(uA,v).rgb*.196;float w[5]=float[5](.175,.122,.066,.028,.011);for(int i=1;i<6;i++){vec2 d=uD*float(i)*1.4;c+=(texture(uA,v+d).rgb+texture(uA,v-d).rgb)*w[i-1];}o=vec4(c,1.);}`;
export const FINAL_FS=HEAD+`in vec2 v;out vec4 o;uniform sampler2D uA;uniform sampler2D uB;uniform float uExp;uniform float uVig;uniform vec2 uRes;uniform vec2 uSc;uniform float uAA;
// edges of a single moving frame; a resting picture is averaged from many frames instead
vec3 tm(vec2 p,vec2 mx){vec3 c=texture(uA,clamp(p,vec2(0.),mx)).rgb;return c/(1.+max(c.r,max(c.g,c.b)));}
float lu(vec3 c){return dot(c,vec3(.32,.56,.12));}
vec3 edge(vec2 w,vec2 h,vec2 mx,vec3 c0){vec3 c=c0/(1.+max(c0.r,max(c0.g,c0.b)));float nw=lu(tm(w+vec2(-h.x,h.y),mx)),ne=lu(tm(w+h,mx)),sw=lu(tm(w-h,mx)),se=lu(tm(w+vec2(h.x,-h.y),mx)),m=lu(c);
 float lo=min(m,min(min(nw,ne),min(sw,se))),hi=max(m,max(max(nw,ne),max(sw,se)));if(hi-lo<max(.035,hi*.12))return c0;
 vec2 d=vec2((nw+ne)-(sw+se),(ne+se)-(nw+sw));d=vec2(d.x,-d.y);float r=1./(min(abs(d.x),abs(d.y))+max((nw+ne+sw+se)*.03125,.0078));d=clamp(d*r,-8.,8.)*h*2.;
 vec3 a=.5*(tm(w-d/6.,mx)+tm(w+d/6.,mx));vec3 b=a*.5+.25*(tm(w-d*.5,mx)+tm(w+d*.5,mx));float lb=lu(b);vec3 q=lb<lo||lb>hi?a:b;return q/max(1.-max(q.r,max(q.g,q.b)),.02);}
vec3 neutral(vec3 c){float s=.76,d=.15;float x=min(c.r,min(c.g,c.b));float off=x<.08?x-6.25*x*x:.04;c-=off;float p=max(c.r,max(c.g,c.b));if(p<s)return c;float dd=1.-s;float np=1.-dd*dd/(p+dd-s);c*=np/p;float g=1.-1./(d*(p-np)+1.);return mix(c,vec3(np),g);}
void main(){vec2 h=.5/uRes,w=min(v*uSc,uSc-h);vec3 c=texture(uA,w).rgb;if(uAA>.01)c=mix(c,edge(w,h,uSc-h,c),uAA);if(uSc.x<.995){vec3 n=texture(uA,min(w+vec2(h.x*2.,0.),uSc-h)).rgb+texture(uA,w-vec2(h.x*2.,0.)).rgb+texture(uA,min(w+vec2(0.,h.y*2.),uSc-h)).rgb+texture(uA,w-vec2(0.,h.y*2.)).rgb;c=max(c+(c*4.-n)*.09,0.);}c+=texture(uB,v).rgb*.55;vec2 q=(v-.5)*vec2(uRes.x/uRes.y,1.);c*=1.-uVig*smoothstep(.35,1.25,length(q));c=neutral(c*uExp);c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));
 float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));o=vec4(c+(n-.5)/255.,1.);}`;
export const COPY_FS=HEAD+`in vec2 v;out vec4 o;uniform sampler2D uA;void main(){o=vec4(texture(uA,v).rgb,1.);}`;

export const BAR_VS=HEAD+`uniform vec4 uB;uniform vec3 uEye;uniform mat3 uInv;out vec3 vP;const vec2 Q[4]=vec2[4](vec2(0,0),vec2(1,0),vec2(0,1),vec2(1,1));void main(){vec2 q=Q[gl_VertexID];vec3 P=vec3(mix(-uB.z,uB.z,q.x),mix(uB.x-30.,uB.w+60.,q.y),uB.y);vP=P;vec3 a=uInv*(P-uEye);gl_Position=vec4(2.*a.x-a.z,2.*a.y-a.z,0.,a.z);}`;
export const BAR_FS=HEAD+COMMON+`in vec3 vP;out vec4 o;uniform vec4 uB;uniform vec3 uBarC;uniform sampler2D uMat;uniform float uPx;
void main(){vec3 V=normalize(uEye-vP);float d=uB.x-vP.y;float top=sat(.5-d/uPx);float bv=3.2;float t=sat(1.+d/bv);vec3 N=normalize(vec3(0.,-t*t*1.2,1.));vec3 mn=texture(uMat,(vP.xy)/310.).xyz*2.-1.;vec3 Ns=normalize(N+vec3(mn.xy*.006,0.));
 vec3 S=uSunC*gobo(vP.xy)*barSh(vP);float ba=1.;if(uBigN>0){S*=sunBalls(vP,-1);ba=aoBalls(vP,N,-1);}vec3 R=reflect(-V,Ns);vec3 c=uBarC*(S*sat(dot(N,uSun))+irr(N)*ba)+env(R,3.2)*ba*(.04+.5*pow(1.-sat(dot(N,V)),5.))+spec(Ns,V,uSun,.3,vec3(.05))*S;
 float k=V.y/V.z;float wall=0.;vec3 w=vec3(0.);if(k<0.){float z=uB.y-d/(-k);wall=step(0.,z)*sat(.5+z);w=uBarC*irr(vec3(0,-1,0))*1.2+uPlate.rgb*.12*uSunC;}
 vec3 col=mix(w,c,top);float a=max(top,wall);if(a<.002)discard;o=vec4(col*a,a);}`;

export const BIG_VS=HEAD+`uniform vec4 uB;uniform vec3 uEye;uniform mat3 uInv;uniform float uFuzz;out vec3 vW;const vec2 Q[4]=vec2[4](vec2(-1,-1),vec2(1,-1),vec2(-1,1),vec2(1,1));
void main(){vec3 C=uB.xyz;float R=uB.w*(1.+uFuzz*.06)+1.2;vec3 F=normalize(uEye-C);vec3 X=normalize(cross(vec3(0,1,0),F));vec3 Y=cross(F,X);vec2 q=Q[gl_VertexID];float D=length(uEye-C);float rr=R*D/sqrt(D*D-R*R);vec3 P=C+(X*q.x+Y*q.y)*rr;vW=P;vec3 a=uInv*(P-uEye);gl_Position=vec4(2.*a.x-a.z,2.*a.y-a.z,0.,a.z);}`;
export const BIG_FS=HEAD+COMMON+`in vec3 vW;out vec4 o;uniform vec4 uB;uniform vec4 uQ;uniform sampler2D uAlb;uniform sampler2D uNrm;uniform sampler2D uT;uniform float uPx;uniform float uFuzz;uniform vec4 uAt;uniform float uNk;uniform int uSelf;uniform float uCoat;
vec3 qr(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
vec3 trc(vec3 X,vec3 R,float lod,vec3 pl){if(R.z<0.){float t=X.z/(-R.z);vec3 P=X+R*t;return mix(pl,env(vec3(R.xy,-R.z),lod),smoothstep(300.,1200.,t));}return env(R,lod);}
void main(){vec3 rd=normalize(vW-uEye);vec3 oc=uEye-uB.xyz;float bb=dot(oc,rd);vec3 pc=oc-rd*bb;float dl=length(pc);float R=uB.w;float cov=sat((R-dl)/uPx+.5);
 if(uFuzz>0.){vec3 pn=normalize(pc);vec3 on=qr(vec4(-uQ.xyz,uQ.w),pn);float a=h21(floor(vec2(atan(on.x,on.z)*160.,on.y*150.)));float a2=h21(floor(vec2(atan(on.y,on.x)*260.,on.z*230.)));cov=max(cov,sat((R*(1.+uFuzz*(.012+.05*a*a2))-dl)/uPx)*.55);}
 if(cov<=0.)discard;float h=max(R*R-dl*dl,0.);vec3 X=uEye+rd*(-bb-sqrt(h));vec3 N=normalize(X-uB.xyz);vec3 V=-rd;float nv0=sat(dot(N,V));
 float zr=texelFetch(uT,ivec2(gl_FragCoord.xy),0).r;if(zr>X.z+.5&&zr>2.)discard;
 vec3 n=qr(vec4(-uQ.xyz,uQ.w),N);vec2 uv=vec2(atan(n.x,n.z)/(2.*PI)+.5,acos(clamp(n.y,-1.,1.))/PI);
 vec2 ts=vec2(textureSize(uAlb,0));float ang=uPx*(length(uEye-X)/uEye.z)/R/max(nv0,.22);float lod=log2(max(ts.x/(2.*PI)*ang,1e-3))-.35;vec2 ua=vec2(uv.x,uAt.x+uv.y*uAt.y);vec3 alb=textureLod(uAlb,ua,lod).rgb;
 vec3 T=normalize(vec3(n.z,0.,-n.x)+vec3(1e-6)),B=normalize(vec3(0,1,0)-n*n.y+vec3(1e-6));vec3 nn=n;float rough=uCoat;
 if(uNk>0.){vec2 tn=vec2(textureSize(uNrm,0));float ln=log2(max(tn.x/(2.*PI)*ang,1e-3))-.3;float vv=clamp(uv.y,.004,.996);float a=textureLod(uNrm,vec2(uv.x,vv/3.),ln).r*2.-1.,b=textureLod(uNrm,vec2(uv.x,(1.+vv)/3.),ln).r*2.-1.;rough=textureLod(uNrm,vec2(uv.x,(2.+vv)/3.),ln).r;nn=normalize(n+(T*a+B*b)*uNk);}
 vec3 M=qr(uQ,nn);float nv=sat(dot(M,V));float nl=sat(dot(M,uSun));float sv=sunRelief(X+N*.6,.6)*sunBalls(X+N*.4,uSelf)*smoothstep(-.05,.12,dot(N,uSun));
 vec3 S=uSunC*gobo(X.xy)*sv;float up=.5+.5*M.z;float ao=aoBalls(X,N,uSelf)*mix(.35,1.,sat(X.z/(R*.9)));
 {int id;float g;float s=map2(X.xy+N.xy*2.,id,g);if(uShA[id].x>4.)ao*=mix(.45,1.,sat(max(s,X.z-uShA[id].x)/14.));}
 vec3 pl=plt(X.xy)*(uSunC*uSun.z*gobo(X.xy)*.85+irr(vec3(0,0,1)));vec3 bounce=pl*(1.-up)*.62*mix(.4,1.,sat(X.z/R));
 vec3 c=alb*(S*nl+irr(M)*ao*mix(.6,1.,up)+bounce*ao);
 float F=.04+.96*pow(1.-nv,5.);F=mix(F,.04,rough*.8);vec3 Rr=reflect(rd,M);c+=trc(X,Rr,1.+rough*7.,pl)*F*ao*(1.-rough*.45)+spec(M,V,uSun,max(rough,.06),vec3(.04))*S*1.0;
 if(uFuzz>0.){float rim=pow(1.-nv0,2.4);c+=alb*(S*.55+irr(N)*.9*ao)*rim*1.3;}
 o=vec4(c*cov,cov);}`;

export const ROD_VS=HEAD+`uniform sampler2D uRods;uniform vec2 uOff;uniform vec3 uEye;uniform vec3 uSun;uniform mat3 uInv;uniform int uSh;uniform int uBase;flat out vec4 vA;flat out vec4 vZ;out vec3 vW;const vec2 Q[4]=vec2[4](vec2(-1,-1),vec2(1,-1),vec2(-1,1),vec2(1,1));
void main(){int i=uBase+gl_InstanceID;vec4 a=texelFetch(uRods,ivec2((i*2)&127,(i*2)>>7),0),b=texelFetch(uRods,ivec2((i*2+1)&127,(i*2+1)>>7),0);a.xy=vec2(a.x,-a.y)+uOff;b.xy=vec2(b.x,-b.y)+uOff;float r=a.w;
 if(uSh==1){vec2 l=uSun.xy/uSun.z;a.xy-=l*a.z;b.xy-=l*b.z;a.z=b.z=0.;r+=2.5;}vA=a;vZ=b;vec2 q=Q[gl_VertexID];vec3 P;
 if(uSh==1){vec2 d=b.xy-a.xy;float L=length(d)+1e-4;d/=L;vec2 n=vec2(-d.y,d.x);P=vec3(mix(a.xy-d*r,b.xy+d*r,q.x*.5+.5)+n*q.y*r,0.);}
 else{vec3 C=.5*(a.xyz+b.xyz),ax=b.xyz-a.xyz;float L=length(ax)+1e-4;ax/=L;vec3 F=normalize(uEye-C);vec3 S=cross(ax,F);float sl=length(S);S=sl<.02?normalize(cross(vec3(0,1,0),F)):S/sl;vec3 U=cross(F,S);P=C+S*q.x*(r+1.5)+U*q.y*(L*.5*sl+r+1.5);}
 vW=P;vec3 e=uInv*(P-uEye);gl_Position=vec4(2.*e.x-e.z,2.*e.y-e.z,0.,e.z);}`;
export const ROD_FS=HEAD+COMMON+`uniform float uShZ;flat in vec4 vA;flat in vec4 vZ;in vec3 vW;out vec4 o;uniform int uSh;uniform float uPx;uniform sampler2D uT;
float cap(vec3 ro,vec3 rd,vec3 pa,vec3 pb,float r){vec3 ba=pb-pa,oa=ro-pa;float baba=dot(ba,ba),bard=dot(ba,rd),baoa=dot(ba,oa),rdoa=dot(rd,oa),oaoa=dot(oa,oa);float a=baba-bard*bard,b=baba*rdoa-baoa*bard,c=baba*oaoa-baoa*baoa-r*r*baba;float h=b*b-a*c;if(h>=0.){float t=(-b-sqrt(h))/a;float y=baoa+t*bard;if(y>0.&&y<baba)return t;vec3 oc=y<=0.?oa:ro-pb;b=dot(rd,oc);c=dot(oc,oc)-r*r;h=b*b-c;if(h>0.)return -b-sqrt(h);}return -1.;}
void main(){if(uSh==1){if(texelFetch(uT,ivec2(gl_FragCoord.xy),0).r>uShZ)discard;vec2 pa=vW.xy-vA.xy,ba=vZ.xy-vA.xy;float hh=dot(pa,ba)/max(dot(ba,ba),1e-4);float h=sat(hh);float d=length(pa-ba*h)-vA.w;float w=.6+.04*vZ.w;float k=(1.-smoothstep(-w,w+.6,d))*(1.-smoothstep(-.12,.30,max(-hh,hh-1.)*length(ba)));o=vec4(vec3(1.-k*.66*gobo(vW.xy)*vec3(.98,.95,.90)),1.);return;}
 vec3 rd=normalize(vW-uEye);float r=vA.w;float t=cap(uEye,rd,vA.xyz,vZ.xyz,r);vec3 ba=normalize(vZ.xyz-vA.xyz+1e-5);vec3 nn=normalize(cross(rd,ba));float dl=abs(dot(uEye-vA.xyz,nn));float cov=1.;if(t<0.){discard;}cov=sat((r-dl)/uPx+.6);if(cov<=0.)discard;
 vec3 X=uEye+rd*t;float zr=texelFetch(uT,ivec2(gl_FragCoord.xy),0).r;if(zr>X.z+.5&&zr>2.)discard;float y=clamp(dot(X-vA.xyz,ba),0.,length(vZ.xyz-vA.xyz));vec3 N=normalize(X-vA.xyz-ba*y);vec3 V=-rd;int kd=int(vZ.w);if(kd==2)N=normalize(N-ba*dot(N,ba)*.94);vec3 c;vec3 S=uSunC*gobo(X.xy);float sv=sunRelief(X+N,.6)*sunBalls(X+N,-1);
 vec3 pl=plt(X.xy)*(uSunC*uSun.z*.6*gobo(X.xy)+irr(vec3(0,0,1)))*.5*(1.-N.z)*.5;
 if(kd==0){float tw=sin((y*1.9+atan(dot(N,cross(ba,vec3(.3,.5,.8))),dot(N,normalize(vec3(.3,.5,.8)-ba*dot(ba,vec3(.3,.5,.8)))))*2.));vec3 a=vec3(.83,.82,.78)*(.80+.2*tw);c=a*(S*sv*sat(dot(N,uSun))+irr(N)+pl);}
 else{vec3 F0=kd==1?uTintA[0]:kd==2?vec3(1.,.178,.125):uTintA[3];vec3 R=reflect(rd,N);vec3 pc=plt(X.xy)*(uSunC*.42*gobo(X.xy)+irr(vec3(0,0,1))*.8);vec3 e=mix(pc,env(normalize(vec3(R.xy,abs(R.z)+.02)),kd==1?3.2:1.2),smoothstep(-.10,.10,R.z));if(kd==2)c=F0*(S*sv*sat(dot(N,uSun))+irr(N)+pl)+env(R,2.5)*.05;else c=e*F0;c+=spec(N,V,uSun,.22,F0)*S*sv*.6;}
 o=vec4(c*cov,cov);}`;
export const WALL_FS=HEAD+COMMON+`in vec3 vP;layout(location=0) out vec4 o;layout(location=1) out vec4 oT;uniform sampler2D uHp;uniform float uPH;uniform vec4 uHg;uniform float uPx;uniform vec4 uPlq;uniform vec3 uPlqC;uniform sampler2D uMat;
// pins in a hexagonal field. uHg: x0,yTop,pitch,row pitch; heights live in uHp
vec2 ctr(ivec2 c){return vec2(uHg.x+(float(c.x)+((c.y&1)==1?.5:0.)+.5)*uHg.z,uHg.y-(float(c.y)+.5)*uHg.w);}
float hgt(ivec2 c){ivec2 s=textureSize(uHp,0);return texelFetch(uHp,clamp(c,ivec2(0),s-1),0).r;}
ivec2 near(vec2 p){float r=(uHg.y-p.y)/uHg.w-.5;int j=int(floor(r));ivec2 A=ivec2(int(floor((p.x-uHg.x)/uHg.z-((j&1)==1?.5:0.))),j);int k=j+1;ivec2 B=ivec2(int(floor((p.x-uHg.x)/uHg.z-((k&1)==1?.5:0.))),k);vec2 a=ctr(A)-p,b=ctr(B)-p;return dot(a,a)<dot(b,b)?A:B;}
bool hit(vec3 ro,vec3 rd,ivec2 c,float R,out float t,out vec3 N){vec3 p=vec3(ctr(c),hgt(c));vec3 oc=ro-p;float b=dot(oc,rd),h=b*b-dot(oc,oc)+R*R;if(h>0.){t=-b-sqrt(h);vec3 q=oc+rd*t;if(q.z>=0.&&t>.01){N=q/R;return true;}}
 vec2 o2=oc.xy;float a=dot(rd.xy,rd.xy);b=dot(o2,rd.xy);float cc=dot(o2,o2)-R*R;h=b*b-a*cc;if(h>0.&&a>1e-6){t=(-b-sqrt(h))/a;float z=ro.z+rd.z*t;if(t>.01&&z<p.z&&z>-60.){N=vec3((o2+rd.xy*t)/R,0.);return true;}}return false;}
void main(){vec3 rd=normalize(vP-uEye);float PH=uPH;vec2 kk=rd.xy/(-rd.z);vec2 pt=vP.xy-kk*PH;float dq=rbox(pt-uPlq.xy,uPlq.zw,22.);
 if(dq<.5*uPx){float t=sat(1.+dq/4.);vec2 g=normalize(max(abs(pt-uPlq.xy)-uPlq.zw+22.,1e-3))*sign(pt-uPlq.xy);vec3 N=normalize(vec3(g*t*t,1.));vec3 mn=texture(uMat,(pt+uOrg)/260.).xyz*2.-1.;vec3 Ns=normalize(N+vec3(mn.xy*.016,0.));vec3 S=uSunC*gobo(pt);vec3 c=uPlqC*(S*sat(dot(N,uSun))+irr(N))+env(reflect(rd,Ns),3.4)*(.04+.5*pow(1.-sat(dot(N,-rd)),5.))+spec(Ns,-rd,uSun,.34,vec3(.04))*S;o=vec4(c,1.);oT=vec4(PH,0,0,1);return;}
 // plaque side
 float dw=1.;{float a=0.,b=1.;for(int i=0;i<6;i++){float m1=mix(a,b,.382),m2=mix(a,b,.618);if(rbox(vP.xy-kk*PH*m1-uPlq.xy,uPlq.zw,22.)<rbox(vP.xy-kk*PH*m2-uPlq.xy,uPlq.zw,22.))b=m2;else a=m1;}dw=rbox(vP.xy-kk*PH*.5*(a+b)-uPlq.xy,uPlq.zw,22.);if(dw<0.){float z=PH*.5*(a+b);vec2 q=vP.xy-kk*z-uPlq.xy;vec2 g=normalize(max(abs(q)-uPlq.zw+22.,1e-3))*sign(q);vec3 N=vec3(g,0.);o=vec4(uPlqC*(uSunC*sat(dot(N,uSun))*gobo(vP.xy)+irr(N)),1.);oT=vec4(z,0,0,1);return;}}
 float R=uHg.z*.482;float top=uHmax+R;vec3 ro=vP-rd*(top/(-rd.z));float len=top/(-rd.z);float lat=length(rd.xy)*len;int n=clamp(int(lat/4.5)+1,2,6);bool ok=false;float tb=1e9;vec3 Nb=vec3(0,0,1);ivec2 cb=ivec2(0),cl=ivec2(-9);
 for(int i=0;i<n;i++){vec3 q=ro+rd*(len*(float(i)+.35)/float(n));ivec2 k=near(q.xy);if(k==cl)continue;cl=k;float t;vec3 nn;if(hit(ro,rd,k,R,t,nn)&&t<tb){tb=t;Nb=nn;cb=k;ok=true;break;}}
 vec3 col=vec3(.004,.008,.02);float zo=0.;
 if(ok){vec3 X=ro+rd*tb;float hb=hgt(cb);zo=X.z;float dk=sat((X.z-hb)/R+1.);
  // sun: walk over the heads around
  float sh=1.;vec2 l=uSun.xy/length(uSun.xy);float tz=uSun.z/length(uSun.xy);for(int i=1;i<7;i++){float d=float(i)*uHg.z*.62;vec2 q=X.xy+l*d;ivec2 c=near(q);if(c==cb)continue;vec2 e=q-ctr(c);float hh=hgt(c)+sqrt(max(R*R-dot(e,e),0.));float z=X.z+d*tz;sh=min(sh,smoothstep(-2.6,1.6,z-hh));}
  float sq=rbox(X.xy+uSun.xy/uSun.z*max(PH-X.z,0.)-uPlq.xy,uPlq.zw,22.);sh*=smoothstep(-1.,2.,sq);float ao=mix(.42,1.,smoothstep(-6.,18.,sq));
  // sky seen over the taller neighbours
  float oc=0.;for(int i=0;i<6;i++){float a=float(i)*1.0472+.5236*float(cb.y&0);vec2 q=ctr(cb)+vec2(cos(a),sin(a))*uHg.z;oc+=max(hgt(near(q))-X.z,0.);}ao*=1./(1.+oc*.012);
  float up=smoothstep(3.,34.,hb);vec3 T=mix(vec3(.12,.16,.30),vec3(.90,.89,.87),up);float nv=sat(dot(-rd,Nb));vec3 F=T+(1.-T)*pow(1.-nv,5.);vec3 Rr=reflect(rd,Nb);
  vec3 e=Rr.z>-.1?env(normalize(vec3(Rr.xy,max(Rr.z,.03))),max(mirLod(uPx,R,nv),5.1)):vec3(.02,.03,.06);e*=mix(.25,1.,dk)*ao*mix(.62,1.12,up);
  // the neighbour in the way of the reflection
  {vec2 q=X.xy+normalize(Rr.xy+1e-4)*uHg.z*.8;float hn=hgt(near(q))+R*.6;float zr=X.z+uHg.z*.8*Rr.z/max(length(Rr.xy),.05);e*=mix(.30,1.,smoothstep(-3.,4.,zr-hn));}
  vec3 S=uSunC*gobo(X.xy)*sh*barSh(X);col=e*F+spec(Nb,-rd,uSun,.44,T)*S*1.15*mix(.3,1.,dk)+spec(Nb,-rd,uSun,.16,T)*S*.35;}
 o=vec4(col,1.);oT=vec4(zo,0.,0.,1.);}`;
export const BAKE_FS=HEAD+COMMON+`in vec2 v;out vec4 o;void main(){vec2 P=vec2(uRect.x+v.x*uRect.z,uRect.y-v.y*uRect.w);int id;float g;float s0=map2(P,id,g);float Hw=uShA[id].x;float s=max(s0,0.);
 float sv=sunRelief(vec3(P,0.),.4);float ao=1.;for(int i=1;i<5;i++){float hz=float(i*i)*3.2;float d=min(ext(s,hz-Hw),ext(max(g,0.),hz-uPinH));ao-=max(hz-d,0.)/hz*(.30/float(i));}o=vec4(sv,max(ao,.12),0.,1.);}`;

// hanging enamel tags: rounded slabs that can turn, with a printed logo
export const TAG_VS=HEAD+`uniform sampler2D uTags;uniform vec2 uOff;uniform vec3 uEye;uniform vec3 uSun;uniform mat3 uInv;uniform int uSh;flat out vec4 vA;flat out vec4 vZ;flat out vec4 vC;flat out vec4 vL;out vec3 vW;const vec2 Q[4]=vec2[4](vec2(-1,-1),vec2(1,-1),vec2(-1,1),vec2(1,1));
void main(){int i=gl_InstanceID*4;vA=texelFetch(uTags,ivec2(i,0),0);vZ=texelFetch(uTags,ivec2(i+1,0),0);vC=texelFetch(uTags,ivec2(i+2,0),0);vL=texelFetch(uTags,ivec2(i+3,0),0);vA.xy=vec2(vA.x,-vA.y)+uOff; // A: x,y,z,thickness  Z: cos,sin,hw,hh  C: colour,radius  L: atlas rect
 vec2 q=Q[gl_VertexID];float m=6.;vec2 ax=vec2(vZ.x,vZ.y),ay=vec2(-vZ.y,vZ.x);vec2 c=vA.xy;float z=vA.z+vA.w;float g=0.;if(uSh==1){vec2 l=uSun.xy/uSun.z;c-=l*(vA.z+vA.w*.5);z=0.;m=10.+length(l)*vA.w*.5;}else{vec2 k=(uEye.xy-vA.xy)/(uEye.z-z);m=3.+length(k)*vA.w;}
 vec3 P=vec3(c+ax*q.x*(vZ.z+m)+ay*q.y*(vZ.w+m),z);vW=P;vec3 e=uInv*(P-uEye);gl_Position=vec4(2.*e.x-e.z,2.*e.y-e.z,0.,e.z);}`;
export const TAG_FS=HEAD+COMMON+`flat in vec4 vA;flat in vec4 vZ;flat in vec4 vC;flat in vec4 vL;in vec3 vW;out vec4 o;uniform int uSh;uniform float uPx;uniform sampler2D uT;uniform sampler2D uLogo;uniform sampler2D uMat;
vec2 loc(vec2 p){p-=vA.xy;return vec2(dot(p,vec2(vZ.x,vZ.y)),dot(p,vec2(-vZ.y,vZ.x)));}
float hole(vec2 q){return length(q-vec2(0.,vZ.w-13.));}
float sl(vec2 p,vec2 d,out float tm){float a=0.,c=1.;for(int i=0;i<7;i++){float m1=mix(a,c,.382),m2=mix(a,c,.618);if(rbox(loc(p+d*m1),vZ.zw,vC.w)<rbox(loc(p+d*m2),vZ.zw,vC.w))c=m2;else a=m1;}tm=.5*(a+c);return rbox(loc(p+d*tm),vZ.zw,vC.w);}
void main(){if(uSh==1){if(texelFetch(uT,ivec2(gl_FragCoord.xy),0).r>8.)discard;vec2 l=uSun.xy/uSun.z;float tm;float d=sl(vW.xy+l*vA.z,l*vA.w,tm);float w=1.+uPen*vA.z*.9;float k=1.-smoothstep(-w,w,d);if(k<=0.)discard;o=vec4(vec3(1.-k*.70*gobo(vW.xy)*vec3(.98,.95,.90)),1.);return;}
 vec3 V=normalize(uEye-vW);vec2 kk=V.xy/V.z;vec2 q=loc(vW.xy);float d=rbox(q,vZ.zw,vC.w);float ct=sat(.5-d/uPx);float zt=vA.z+vA.w;vec3 c=vec3(0.);float a=ct;vec3 S=uSunC*gobo(vW.xy);
 vec2 X=vec2(vZ.x,vZ.y),Y=vec2(-vZ.y,vZ.x);
 float zr=texelFetch(uT,ivec2(gl_FragCoord.xy),0).r;if(zr>zt+.5)discard;
 if(ct<1.){float tm;float dw=sl(vW.xy,-kk*vA.w,tm);float cw=sat(.5-dw/uPx);if(cw>0.){vec2 g=loc(vW.xy-kk*vA.w*tm);vec2 e=max(abs(g)-vZ.zw+vC.w,0.);vec2 n=(length(e)<1e-3?vec2(abs(g.x)-vZ.z>abs(g.y)-vZ.w?1.:0.,abs(g.x)-vZ.z>abs(g.y)-vZ.w?0.:1.):normalize(e))*sign(g);vec3 N=vec3(X*n.x+Y*n.y,0.);c=vC.rgb*(S*sat(dot(N,uSun))+irr(N)*.8+uPlate.rgb*uSunC*.22);a=max(a,cw);}}
 if(ct>0.){float t=sat(1.+d/2.6);vec2 e=max(abs(q)-vZ.zw+vC.w,0.);vec2 n=(length(e)<1e-3?vec2(abs(q.x)-vZ.z>abs(q.y)-vZ.w?1.:0.,abs(q.x)-vZ.z>abs(q.y)-vZ.w?0.:1.):normalize(e))*sign(q);vec3 N=normalize(vec3((X*n.x+Y*n.y)*t*t*1.1,1.));vec3 mn=texture(uMat,(q+vL.xy*900.)/230.).xyz*2.-1.;vec3 Ns=normalize(N+vec3(mn.xy*.009,0.));
  vec3 alb=vC.rgb;if(vL.z>0.){vec2 lc=vec2(0.,-5.);vec2 u=(q-lc)/vec2(vL.z,vL.w)*.5;u.y=-u.y;float au=vL.z*2.;
    vec2 uv=vL.xy+(u+.5)*vec2(.25,.25);if(abs(u.x)<.49&&abs(u.y)<.49){vec4 g=textureLod(uLogo,uv,max(log2(512.*uPx/au)-.35,0.));alb=mix(alb,g.rgb,smoothstep(.0,.5,g.a));}}
  float ho=hole(q);vec3 P=vec3(vW.xy,zt);float sv=sunBalls(P,-1);
  vec3 w=alb*(S*sv*sat(dot(N,uSun))+irr(N))+env(reflect(-V,Ns),2.6)*(.045+.6*pow(1.-sat(dot(N,V)),5.))+spec(Ns,V,uSun,.2,vec3(.04))*S*sv;
  if(ho<7.4){float r=sat((ho-3.6)/3.8);vec2 gg=normalize(q-vec2(0.,vZ.w-13.)+1e-4)*(r*2.-1.);vec3 M=normalize(vec3(X*gg.x+Y*gg.y,sqrt(max(1.-dot(gg,gg)*.9,.05))));vec3 st=env(reflect(-V,M),3.2)*vec3(.8,.79,.77)+spec(M,V,uSun,.25,vec3(.7))*S;w=mix(w,st,sat((7.4-ho)/uPx));w=mix(w,uPlate.rgb*irr(vec3(0,0,1))*.35,sat((3.6-ho)/uPx+.5));}
  c=mix(c,w,ct);}
 if(a<=0.)discard;o=vec4(c*a,a);}`;
