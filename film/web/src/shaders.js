// the projector. frames counted by a path tracer are thrown back on the walls they were taken of; sun, air, water and lens are worked out here
export const NUM='const float PI=3.14159265;float sq(float x){return x*x;}float lum(vec3 c){return dot(c,vec3(.2126,.7152,.0722));}\nfloat ign(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}\n';
// code of the frames: a log curve, 16 stops of light in 8 bits
export const CODE=`uniform float uLif; // light added to the shade, in stops
uniform vec2 uChr; // how strong the warm and the cool side of the light are allowed to be
vec3 dec(vec3 v){return (exp2(v*8.5887146)-1.)/24.;}   // log2(1+16*24)=8.5887
// one grey picture: brightness on top, under it how warm and how blue
float gS=0.; // 1 while the sky is read: it takes no fill, its colours are a little stronger
vec3 mk(float y,float r,float b){y+=(1.-gS)*uLif*.11643*(1.-smoothstep(.10,.44,y));vec2 c=atanh(clamp(vec2(r,b),.004,.996)*2.-1.)/8.;c*=gS>.5?1.22:c.x>c.y?uChr.x:uChr.y;vec3 v=dec(vec3(y+c.x,y,y+c.y));return vec3(v.x,max((v.y-.2126*v.x-.0722*v.z)/.7152,0.),v.z);}
vec3 lay(sampler2DArray t,vec2 q,float l){vec2 e=1.5/vec2(textureSize(t,0).xy);vec2 a=clamp(vec2(q.x,q.y*2./3.),vec2(e.x,e.y),vec2(1.-e.x,2./3.-e.y));vec2 s=clamp(vec2(q.x*.5,q.y/3.),e,vec2(.5,1./3.)-e);return mk(textureLod(t,vec3(a.x,a.y+1./3.,l),0.).r,textureLod(t,vec3(s,l),0.).r,textureLod(t,vec3(s.x+.5,s.y,l),0.).r);}
vec3 lay(sampler2D t,vec2 q,vec4 R){vec2 e=1.5/(vec2(textureSize(t,0))*R.zw);vec2 a=clamp(vec2(q.x,q.y*2./3.),vec2(e.x,e.y),vec2(1.-e.x,2./3.-e.y));vec2 s=clamp(vec2(q.x*.5,q.y/3.),e,vec2(.5,1./3.)-e);return mk(textureLod(t,R.xy+vec2(a.x,a.y+1./3.)*R.zw,0.).r,textureLod(t,R.xy+s*R.zw,0.).r,textureLod(t,R.xy+vec2(s.x+.5,s.y)*R.zw,0.).r);}
`;
export const MESH_VS=`layout(location=0) in vec3 aP;layout(location=1) in float aT;layout(location=2) in vec2 aU;uniform mat4 uVP,uM;uniform vec3 uLo,uSz;uniform vec4 uUv;uniform vec2 uSwy;out vec3 vP;out vec2 vU;flat out float vT;void main(){vU=uUv.xy+aU*uUv.zw;vec3 l=uLo+aP*uSz;if(uSwy.x>0.){float t=uSwy.y,k=exp(-pow((l.z-.62)/.26,2.));l.x+=uSwy.x*(k*.020*(sin(t*1.7+l.x*9.+l.z*4.)+.5*sin(t*2.9+l.y*7.))+.010*l.z*sin(t*.43)+.004*l.z*sin(t*1.05));l.y+=uSwy.x*(k*.018*sin(t*1.4+l.x*8.)+.006*l.z*sin(t*.61+1.));}vec4 p=uM*vec4(l,1.);vP=p.xyz;vT=aT;gl_Position=uVP*p;}`;
// the set as the lens sees it: which way a surface looks, what it is, and the skin of the concrete itself, taken from its own sheet at the full sharpness of the screen
export const GBUF_FS=`in vec3 vP;in vec2 vU;flat in float vT;uniform vec3 uC;uniform vec4 uClip,uMap,uTin;uniform float uHide;uniform sampler2D uSheet,uMicro;layout(location=0) out vec4 o;layout(location=1) out vec4 a;void main(){float t=texture(uSheet,vU*uMap.xy+uMap.zw).r,m=texture(uMicro,vU*.5882353+vec2(.13,.41)).r;t=mix(1.,4.*t*t*m*m,uTin.w);if((uClip.w!=0.&&dot(vP,uClip.xyz)<uClip.w)||abs(vT-uHide)<.5)discard;vec3 n=normalize(cross(dFdx(vP),dFdy(vP)));if(dot(n,uC-vP)<0.)n=-n;o=vec4(n*.5+.5,vT/255.);a=vec4(sqrt(uTin.rgb*t),sqrt(t*.5));}`;
export const NONE_FS='void main(){}';
// what stands in front is taken one point wider: the mixed colours along its outline never land on what is behind it
export const WIDE_FS='uniform highp sampler2D uD;void main(){ivec2 p=ivec2(gl_FragCoord.xy),e=textureSize(uD,0)-1;float m=1.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++)m=min(m,texelFetch(uD,clamp(p+ivec2(x,y),ivec2(0),e),0).r);gl_FragDepth=m;}';
// light through the lettering: how much of the sun a point sees past a wall 0<y<D with openings F (metres, positive inside)
export const WALL=`uniform sampler2D uF;uniform vec4 uFr;uniform float uFk,uD;uniform vec3 uS;uniform vec4 uMan;
float sdf(vec2 q){vec2 u=(q-uFr.xy)/uFr.zw;if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)return -1.;return (textureLod(uF,u,0.).r-.5)*uFk;}
float manS(vec3 p){if(uMan.w<=0.)return 1.;float q=dot(uS.xy,uS.xy),t=dot(uMan.xy-p.xy,uS.xy)/q;if(t<=0.)return 1.;vec2 d=p.xy+uS.xy*t-uMan.xy;float z=p.z+uS.z*t,b=.004*t+.012,r=mix(.20,.135,smoothstep(1.32,1.48,z));return 1.-smoothstep(b,-b,length(d)-r)*smoothstep(uMan.w+b,uMan.w-b,z);}
float sunV(vec3 p){if(p.y>=uD)return 1.;float t0=max(0.,-p.y/uS.y),t1=(uD-p.y)/uS.y,r=1e3;for(int k=0;k<4;k++){float t=mix(t0,t1,float(k)/3.);r=min(r,sdf(p.xz+uS.xz*t));}float w=.0046*(t0+.35*(t1-t0))+.007;return smoothstep(-w,w,r)*manS(p);}
`;
export const SHAD=`uniform highp sampler2DShadow uSh;uniform mat4 uShM;float shad(vec3 p){vec4 q=uShM*vec4(p,1.);vec3 s=q.xyz*.5+.5;if(s.x<0.||s.y<0.||s.x>1.||s.y>1.)return 0.;return textureLod(uSh,vec3(s.xy,s.z-.0004),0.);}\n`;
// the lamp of ten in the evening: six sheets in a ring
export const LANT=`uniform sampler2DArray uLs;uniform vec4 uLp;uniform vec2 uLr;const float AP=.4572614,UN=.40;
float lampV(vec3 p,out float r2){vec3 d=p-uLp.xyz;r2=dot(d,d);float a=atan(d.x,d.y)+uLr.x,k=floor(a/(PI/3.)+.5),b=a-k*PI/3.,h=length(d.xy);float s=AP/(h*cos(b));if(s>1.)return d.z<-.04?0.:1.;float u=tan(b)*AP/UN,v=(d.z*s+.13)/UN;vec2 q=vec2(-u/1.32+.5,(v+.05)/1.09);if(q.y<0.)return 0.;if(q.y>1.)return 1.;if(q.x<0.||q.x>1.)return 0.;float f=(textureLod(uLs,vec3(q,mod(k+60.,6.)),0.).r-.5)*.24*UN,w=uLr.y*(1.-s)+.0008;return smoothstep(-w,w,f);}
`;
export const FILM_FS=`in vec2 uv;layout(location=0) out vec4 o;
uniform sampler2D uDep,uG,uPap;uniform mat4 uIVP,uVP;uniform vec3 uC;uniform int uMode;uniform float uE;
uniform sampler2DArray uKey,uLo;uniform highp sampler2DArrayShadow uKd;uniform mat4 uKm[4];uniform vec4 uKi[4];uniform int uKn; // layer or -1, index in lo, 1/exposure, weight
uniform sampler2D uA0,uIa;uniform mat4 uAm;uniform vec4 uAe;uniform vec4 uIw;uniform vec4 uIo[4];uniform vec3 uSun;uniform vec3 uIe;
uniform sampler2D uRef,uPud,uTile;uniform vec4 uWat;uniform float uT;uniform vec3 uSkyC;
uniform mat4 uBm;uniform vec4 uBay[24];uniform vec4 uBex[24];uniform vec2 uBeh[24];uniform float uYo[25];uniform sampler2DArray uMask;uniform vec4 uBv;uniform sampler2DArray uPaint;uniform vec4 uPo[10],uPu[10],uPv[10],uPc[10];uniform int uPn;uniform vec4 uOg;uniform sampler2D uTau;uniform sampler2D uSkyT;uniform vec4 uSkP;uniform vec3 uSkA,uSkB;uniform float uTy,uA0k,uRev,uLg;
${NUM}${CODE}${WALL}${LANT}
// a frame holds the light only; the skin of the wall is laid back on by the page
vec3 key(int i,vec2 q){vec4 k=uKi[i];return (k.x>=0.?lay(uKey,q,k.x):lay(uLo,q,k.y))*k.z;}
const vec4 ALL=vec4(0,0,1,1);
float wave(vec2 p,float t){float a=0.;a+=sin(dot(p,vec2(1.7,.6))+t*1.1);a+=.7*sin(dot(p,vec2(-1.1,2.3))+t*1.5+1.);a+=.5*sin(dot(p,vec2(3.9,-1.6))+t*2.1+2.);a+=.35*sin(dot(p,vec2(-4.6,-5.2))+t*2.7);a+=.22*sin(dot(p,vec2(9.3,4.1))-t*3.6);return a;}
vec2 waveN(vec2 p,float t){float e=.02,h=wave(p,t);return vec2(wave(p+vec2(e,0),t)-h,wave(p+vec2(0,e),t)-h)/e;}
// the place in the old frame where this very surface is seen: at an outline step aside to the side that belongs to it. the comparison is soft, so the outline is not a staircase
vec3 gN=vec3(0,0,1);
float dz(float l){return 900.*(1.-.08/max(l,.081))/(900.-.08);}
// how the distance changes on this plane across the old picture; one over the distance is a straight line there. gD: how squarely that camera saw the wall, below nothing it stood behind it
float gD=1.;uniform float uGz;
vec2 slope(mat4 M,vec4 q){vec3 r0=vec3(M[0][0],M[1][0],M[2][0]),r1=vec3(M[0][1],M[1][1],M[2][1]),r3=vec3(M[0][3],M[1][3],M[2][3]),t1=normalize(cross(gN,abs(gN.z)<.9?vec3(0,0,1):vec3(1,0,0))),t2=cross(gN,t1);vec2 n=q.xy/q.w,a=(vec2(dot(r0,t1),dot(r1,t1))-n*dot(r3,t1))*.5/q.w,b=(vec2(dot(r0,t2),dot(r1,t2))-n*dot(r3,t2))*.5/q.w;float la=dot(r3,t1),lb=dot(r3,t2),D=a.x*b.y-a.y*b.x;gD=D*4.*q.w*q.w/(length(r0)*length(r1));D=abs(D)<1e-9?1e-9:D;return vec2(la*b.y-lb*a.y,lb*a.x-la*b.x)/D;}
float cov(vec2 s,vec2 o,float l,float w,vec2 h,float tl){float d=1./max(1./w+dot(h,o),1e-3);return texture(uKd,vec4(s+o,l,dz(d-tl)))-texture(uKd,vec4(s+o,l,dz(d+tl)));}
vec2 snap(vec2 s,float l,mat4 M,vec4 q,out float v){vec2 g=slope(M,q),px=vec2(1./1280.,1./700.),h=-g/(q.w*q.w);if(gD<=0.){v=0.;return s;}float sq_=uGz>0.?smoothstep(.04,.22,gD)+1e-6:1.;float tl=clamp(.03+.004*q.w+2.*dot(abs(g),px),.03,3.);v=sq_;if(cov(s,vec2(0),l,q.w,h,tl)>.97)return s;
 float R=1.3;for(int r=0;r<5;r++){vec2 m=vec2(0);for(int k=0;k<12;k++){float a=float(k)*.5235988;vec2 u=vec2(cos(a),sin(a));m+=u*cov(s,u*px*R,l,q.w,h,tl);}
  if(dot(m,m)>.03){m=normalize(m);float lo=0.,hi=R*1.7;for(int j=0;j<6;j++){float e=.5*(lo+hi);if(cov(s,m*px*e,l,q.w,h,tl)>.97)hi=e;else lo=e;}v=1e-5;return s+m*px*hi;}R*=1.62;} // a neighbour stands in only where no other frame has seen the place itself
 v=0.;return s;}
vec3 skyAt(vec3 rd){if(uSkP.x<.5){float h=clamp(rd.z,0.,1.);return mix(uSkA,uSkB,pow(h,.55))*uSkP.z;}float a=uSkP.y*6.2831853,ca=cos(a),sa=sin(a);vec2 d=rd.xy/max(length(rd.xy),1e-5);d=vec2(d.x*ca+d.y*sa,d.y*ca-d.x*sa);gS=1.;vec3 v=lay(uSkyT,.5+.5*uSkP.w*(acos(clamp(rd.z,.002,1.))/1.5707963)*d,vec4(0,0,1,1))*uSkP.z;gS=0.;return v;}
// frames lie over each other: the nearest on top, under it the ones that see more; where one ends it melts into the one below
vec3 film(vec3 P,bool sky,vec3 rd,out float ok){ok=1.;if(sky)return skyAt(rd);vec3 c=vec3(0);float A=0.,L=1.,bo=-9.;vec2 bs=vec2(.5);int bi=0;ok=0.;
 for(int j=0;j<4;j++){int i=uKn-1-j;if(i<0)break;vec4 q=uKm[i]*vec4(P,1.);if(q.w<=0.)continue;vec2 s=q.xy/q.w*.5+.5;vec2 e=min(s,1.-s);float m=min(e.x,e.y*1.4);if(m<0.){if(m>bo){bo=m;bs=s;bi=i;}continue;}float v=1.;
  if(uKi[i].x>=0.)s=snap(s,uKi[i].x,uKm[i],q,v);float t=uKi[i].w*smoothstep(0.,.20,m+.004)*(v+1e-8);if(t<=0.)continue;c+=key(i,s)*t*L;A+=t*L;L*=1.-t;ok=max(ok,v);if(L<.004)break;} // the uppermost first: what is quite covered is not read at all
 return A>0.?c/A:bo>-9.?key(bi,clamp(bs,.003,.997)):c;}
void paint(inout vec3 c,vec3 P,vec3 N,vec3 dx,vec3 dy){for(int i=0;i<10;i++){if(i>=uPn)break;vec2 q,gx,gy;if(uPu[i].w>0.){float r=uPu[i].w;if(abs(length(P.xy)-r)>.2)continue;float a=atan(P.x,P.y)-uPo[i].x;a-=6.2831853*floor(a/6.2831853+.5);vec3 t=vec3(cos(a+uPo[i].x),-sin(a+uPo[i].x),0.)/uPu[i].x;q=vec2(a*r/uPu[i].x+.5,(P.z-uPo[i].z-uPv[i].x*a*r)/uPv[i].z);gx=vec2(dot(dx,t),dx.z/uPv[i].z);gy=vec2(dot(dy,t),dy.z/uPv[i].z);}else{vec3 d=P-uPo[i].xyz,U=uPu[i].xyz/dot(uPu[i].xyz,uPu[i].xyz),W=uPv[i].xyz/dot(uPv[i].xyz,uPv[i].xyz);if(abs(dot(d,cross(normalize(U),normalize(W))))>.03)continue;q=vec2(dot(d,U),dot(d,W));gx=vec2(dot(dx,U),dot(dx,W));gy=vec2(dot(dy,U),dot(dy,W));}if(q.x<0.||q.y<0.||q.x>1.||q.y>1.)continue;float a=textureGrad(uPaint,vec3(q,uPo[i].w),gx,gy).r*uPc[i].a;c=uPv[i].w>.5?mix(c,uPc[i].rgb/uE,a):c*mix(vec3(1.),uPc[i].rgb,a);}}
// the light of a frame can be moved while the wall it lies on stays: sheets in the wind, a swing, two people dancing
uniform ivec2 uMi;uniform vec4 uMv[12];uniform vec2 uMg;
vec2 life(int i,vec2 s){int r=i==uMi.x?0:i==uMi.y?1:-1;if(r<0)return s;for(int e=0;e<2;e++){vec4 A=uMv[r*6+e*3],B=uMv[r*6+e*3+1],C=uMv[r*6+e*3+2];if(A.z<=0.)continue;vec2 q=abs(s-A.xy)/A.zw;float m=smoothstep(1.,.6,q.x)*smoothstep(1.,.6,q.y);if(m<=0.)continue;vec2 v=s-B.xy,d;
 if(B.z<.5)d=vec2(C.y*v.y-C.x*v.y/1.828+C.z,C.x*v.x*1.828+C.w);else if(B.z<1.5){float h=max(-v.y,0.);d=C.y*h*vec2(sin(uT*1.25+s.x*10.)+.45*sin(uT*2.3+s.x*24.+1.),.30*sin(uT*1.9+s.x*15.));}else d=vec2(0.,C.y*v.y);s-=d*m;}return s;}
// a room: rgb the light, alpha where it falls on concrete and not on a chair
// one room as its frame shows it: the light, and which part of the point is concrete
vec4 bayAt(int i,vec2 s){vec4 b=uBay[i],x=uBex[i];s=life(i,clamp(s,.001,.999));vec4 c=vec4((i==uMi.x?uMg.x:i==uMi.y?uMg.y:1.)*(b.z>=0.&&x.w<=0.?lay(uKey,s,b.z):lay(uLo,s,b.w))*x.x,textureLod(uMask,vec3(s,uBeh[i].x),0.).r);if(x.w>0.)c=mix(c,vec4(lay(uLo,s,x.z)*x.y,textureLod(uMask,vec3(s,uBeh[i].y),0.).r),x.w);return c;}
vec2 bayUv(int i,vec3 P){vec4 q=uBm*vec4(P-vec3(uBay[i].x,0.,uBay[i].y),1.);return q.w>0.?q.xy/q.w*.5+.5:vec2(-9.);}
vec4 bayC(int i,vec3 P,out float ok){ok=0.;vec2 s=bayUv(i,P);if(s.x<-8.)return vec4(0,0,0,1);vec2 e=min(s,1.-s);ok=smoothstep(-.001,.02,min(e.x,e.y));vec4 c=bayAt(i,s);
 // a chair does not lie on the wall behind it: seen from the side it stands on a plane of its own, and the wall goes on behind it
 float y=uYo[int(uBeh[i].x+.5)],t=(y-uC.y)/(P.y-uC.y);bool bare=y<0.;if(y==0.||!bare&&(t>=1.||t<=0.))return c;float k=bare?1.:smoothstep(.004,.035,length(uC.xz-vec2(uBay[i].x,uBay[i].y+2.11))/(y-uC.y));if(k<=0.)return c;
 vec4 w=c;if(c.a<.985){vec4 a=vec4(0);float n=0.;for(int r=0;r<5&&n<=0.;r++){float d=.018*pow(1.75,float(r));for(int m=0;m<4;m++){vec2 u=m==0?vec2(d,0):m==1?vec2(-d,0):m==2?vec2(0,d*1.6):vec2(0,-d*1.6);vec4 q=bayAt(i,s+u);if(q.a>.985){a+=q;n+=1.;}}}if(n>0.)w=a/n;w.a=1.;}if(bare)return w; // the lamp of ten o'clock stands there itself or not at all
 vec2 z=bayUv(i,uC+(P-uC)*t);if(z.x>0.&&z.y>0.&&z.x<1.&&z.y<1.){vec4 o=bayAt(i,z);w=mix(w,o,smoothstep(.93,.45,o.a));}
 return mix(c,w,k);}
// ten in the evening: the room round the lamp
vec3 lampC(float id,vec3 P,vec3 N,vec3 al,float T){float r2;if(id==12.){vec3 L=uLp.xyz-P;r2=dot(L,L);L/=sqrt(r2);return al*(uSkyC+uLp.w*vec3(1.,.74,.48)*max(dot(N,L),0.)/r2*.085);}
 vec4 q=uAm*vec4(P,1.);vec2 s=clamp(q.xy/q.w*.5+.5,.0005,.9995);vec3 n=N,c=lay(uA0,s,ALL)*uAe.x*T;float V=lampV(P,r2);vec3 L=normalize(uLp.xyz-P);if(abs(P.x-uLp.x)<.30&&abs(P.y-uLp.y)<.30&&P.z<uLp.z){float g=smoothstep(uLp.z-.95,uLp.z-.15,P.z);return al*uLp.w*vec3(1.,.66,.40)*(.0075+.004*max(-N.y,0.)+.012*abs(N.x))*(1.-.72*g);}return c+al*(lay(uIa,s,ALL)*uAe.y+uLp.w*vec3(1.,.74,.48)*max(dot(n,L),0.)*V/r2/PI);}
void main(){float z=textureLod(uDep,uv,0.).r;vec4 g=textureLod(uG,uv,0.);float id=floor(g.a*255.+.5);vec4 h=uIVP*vec4(uv*2.-1.,z*2.-1.,1.);vec3 P=h.xyz/h.w,rd=normalize(P-uC);bool sky=z>=.99999;vec3 dPx=dFdx(P),dPy=dFdy(P);vec3 N=normalize(g.xyz*2.-1.);gN=N;vec3 c=vec3(0);float ok=1.;vec4 pa=textureLod(uPap,uv,0.);float T=sky?1.:2.*pa.a*pa.a;vec3 al=pa.rgb*pa.rgb;vec4 F=vec4(0,0,0,1);float leaf=0.;
 if(id==20.&&!sky){float rim=pow(1.-max(dot(N,-rd),0.),2.5)*max(.35+.5*N.y+.6*N.z,0.);c=vec3(.017,.0155,.0145)*(vec3(.95,.86,.76)*.7+uSun*sunV(P)*max(dot(N,uS),0.)*.6)+vec3(1.,.80,.58)*rim*.16;}
 else if(uMode==0){c=film(P,sky,rd,ok)*T;}
 else if(uMode==1){vec4 q=uAm*vec4(P,1.);vec2 s=clamp(q.xy/q.w*.5+.5,.0005,.9995);
   if(sky)c=skyAt(rd);
   else if(id==14.&&uKn>0){c=film(P,sky,rd,ok)*T*uAe.z;}
   else if(uTy>.5&&abs(P.y)<.05&&sdf(P.xz)>0.){ // an opening that was typed a moment ago: look through the thickness of the wall
     float tE=uD/max(rd.y,.02);vec2 a0=P.xz,dv=rd.xz*tE;float t=1.;for(int i=1;i<=20;i++){float u=float(i)/20.;if(sdf(a0+dv*u)<0.){float lo=u-.05,hi=u;for(int j=0;j<5;j++){float m=.5*(lo+hi);if(sdf(a0+dv*m)<0.)hi=m;else lo=m;}t=lo;break;}}
     if(t>=1.)c=skyAt(rd);else{vec3 R=P+rd*tE*t;float e=.05;vec2 gd=vec2(sdf(R.xz+vec2(e,0))-sdf(R.xz-vec2(e,0)),sdf(R.xz+vec2(0,e))-sdf(R.xz-vec2(0,e)));vec3 n=normalize(vec3(gd.x,0.,gd.y)+vec3(1e-5,0,0));vec3 al=textureLod(uTile,vec2(R.x+R.z,R.y)*.35,1.).rgb;al*=al*1.1;float w=R.y/uD;vec3 E=skyAt(vec3(0,.8,.6))*(.10+.75*w*w)*(.6+.4*max(n.z,-.2))+uSun*.045;c=al*(E+uSun*max(dot(n,uS),0.)*sunV(R+n*.02)/PI*.6);}}
   else{float v=1.;if(uA0k>=0.)s=snap(s,uA0k,uAm,q,v);vec3 n=N;c=lay(uA0,s,ALL)*uAe.x*T;
   vec3 I=vec3(0);for(int i=0;i<4;i++)I+=lay(uIa,s,uIo[i])*uIw[i];float V=sunV(P);c+=al*(I*uAe.y*uIe+uSun*max(dot(n,uS),0.)*V/PI);
   if(id==3.){vec3 H=normalize(uS-rd);float a=.30,a2=a*a*a*a,nh=max(dot(n,H),0.),D=a2/(PI*sq(nh*nh*(a2-1.)+1.));c+=uSun*V*max(n.z,0.)*D*.06*uAe.w;}}}
 else if(uMode==2){if(sky){c=skyAt(rd);}else if(uLp.w>0.&&(id==116.||id==12.||id==13.||(id==10.&&P.y>.015&&abs(P.x-uBay[16].x)<4.03&&P.z>uBay[16].y-.03&&P.z<uBay[16].y+4.63))){c=lampC(id,P,N,al,T)*uAe.w;}else{float k;if(id>=100.)F=bayC(int(id-100.),P,k);else{F.rgb=film(P,sky,rd,ok);if(uBv.x>0.&&id==10.){ // each frame of the strip has the light of its own hour on the concrete round it
     float C=clamp(floor((P.x+27.)/9.),0.,5.),R=clamp(3.-floor((P.z-.36)/5.6),0.,3.);int i=int(R*6.+(mod(R,2.)<.5?C:5.-C));F=mix(F,bayC(i,P,k),uBv.x);}}c=F.rgb*mix(1.,T,F.a);}
   if(uOg.x>=0.&&!sky){ // ten years on: the front grows pale and the creeper takes it, leaf by leaf
     vec4 q=uAm*vec4(P,1.);vec2 s=q.xy/q.w*.5+.5;if(q.w>0.&&s.x>0.&&s.y>0.&&s.x<1.&&s.y<1.){vec3 t=textureLod(uTau,s,0.).rgb;float iv=smoothstep(.04,.45,t.g),gr=smoothstep(-.012,.012,uOg.x*1.04-(t.r-.1)/.9);vec3 o=lay(uA0,s,ALL)*uAe.x*mix(1.,T,t.b);float wd=t.g;if(id<100.&&wd<.3)for(int k=0;k<8;k++){float a=float(k)*.7853982;wd=max(wd,textureLod(uTau,s+vec2(cos(a),sin(a)*1.828)*(k%2==0?.0011:.0021),0.).g);} // round a leaf that is not there yet the wall is still the young one
     leaf=iv*gr;c=mix(c,o,id>=100.?leaf:mix(uOg.y,gr,smoothstep(.01,.16,wd)));}}}

 if(id==14.)c*=vec3(.74,.728,.705)*(N.y<-.5?uLg:1.); // the edge in front stands against the light
 if(uRev>0.&&!sky&&id!=20.)c=max(c,al*vec3(.030,.026,.022)); // no hole is quite black
 if(uMode==0&&id==3.&&uMan.w>0.&&!sky)c*=mix(.34,1.,manS(P));
 if(id==2.&&uRev>0.&&!sky){float w=clamp(P.y/1.5,0.,1.);c*=mix(1.,.16+.62*w*w,uRev);} // the thickness of the wall: deeper in, less sky
 if(id==10.&&P.y<.03&&!sky){float x=abs(fract((P.x+27.)/9.+.5)-.5)*9.,z=abs(fract((P.z-.36)/5.6+.5)-.5)*5.6,f=length(dPx)+length(dPy);c*=1.-.80*(1.-leaf)*(1.-smoothstep(.008,.010+f*.7,min(x,z)))*min(1.,.03/f);} // a joint between one hour and the next
 if(!sky&&uPn>0)paint(c,P,N,dPx,dPy);
 // standing water: what is above it, seen again from below
 if(uWat.x>0.&&!sky){float m=0.;if(id==4.)m=1.;else if(id==3.){vec2 s=(P.xy-vec2(-15.,-46.))/vec2(30.,76.);m=smoothstep(.44,.56,texture(uPud,vec2(s.x,1.-s.y)).r);}if(m>0.){vec2 w=waveN(P.xy*uWat.y,uT)*uWat.z;float cz=max(-rd.z,.001),F=.02+.98*pow(1.-cz,5.);vec2 off=w*vec2(1.,2.2)*min(1.,6./length(P-uC));vec3 r=textureLod(uRef,clamp(uv+off*.02-vec2(0.,3.2/float(textureSize(uRef,0).y)),.002,.998),0.).rgb/max(uE,1e-4);c=mix(c,c*(1.-F)+r*F,m);}}
 o=vec4(max(c*uE,0.),1.);}`;
export const HAZE_FS=`in vec2 uv;out vec4 o;uniform sampler2D uDep;uniform mat4 uIVP;uniform vec3 uC;uniform int uMode;uniform vec4 uHz;uniform vec3 uHc;uniform vec2 uJ;uniform sampler3D uNz;uniform float uT;uniform vec4 uBox;
${NUM}${WALL}${SHAD}${LANT}
float hg(float c,float g){return (1.-g*g)/(4.*PI*pow(1.+g*g-2.*g*c,1.5));}
void main(){float z=textureLod(uDep,uv,0.).r;vec4 h=uIVP*vec4(uv*2.-1.,z*2.-1.,1.);vec3 P=h.xyz/h.w,rd=P-uC;float L=length(rd);rd/=L;L=min(L,uHz.y);float t0=0.;
 if(uMode==1&&rd.y>1e-4)L=min(L,(uD-uC.y)/rd.y);
 int NS=int(uBox.y);float st=(L-t0)/float(NS),j=fract(ign(gl_FragCoord.xy+uJ*37.)+uJ.x),a=0.;
 float ph=uMode==3?1.:hg(dot(rd,uS),uHz.z)*.8+hg(dot(rd,uS),-.15)*.2;
 for(int i=0;i<40;i++){if(i>=NS)break;float t=t0+(float(i)+j)*st;vec3 p=uC+rd*t;if(p.z<uBox.x)break;float v,r2;if(uMode==1)v=sunV(p);else if(uMode==3){v=lampV(p,r2);float c=dot(rd,normalize(p-uLp.xyz));v*=hg(-c,.35)*1.6/max(r2,.02);}else v=shad(p);
  if(v>0.){float n=textureLod(uNz,p*vec3(.052,.036,.052)+vec3(uT*.0021,uT*.0032,-uT*.0011),0.).r*.65+textureLod(uNz,p*.171+vec3(-uT*.004,.3,uT*.003),0.).r*.35;a+=v*(.25+1.5*n)*exp(-uHz.w*t);}}
 o=vec4(uHc*(a*st*ph*uHz.x),1.);}`;
export const BLUR_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX,uDep;uniform vec2 uD2;void main(){float z=textureLod(uDep,uv,0.).r;z=1./(1.0001-z);vec3 c=vec3(0);float W=0.;for(int i=-3;i<=3;i++){vec2 q=uv+uD2*float(i);float y=textureLod(uDep,q,0.).r;y=1./(1.0001-y);float w=exp(-float(i*i)*.16)*exp(-abs(y-z)/z*9.);c+=textureLod(uX,q,0.).rgb*w;W+=w;}o=vec4(c/W,1.);}`;
export const DOWN_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX;uniform vec2 uPx;uniform float uTh;void main(){vec3 c=textureLod(uX,uv,0.).rgb*4.;c+=textureLod(uX,uv+uPx*vec2(1,1),0.).rgb+textureLod(uX,uv+uPx*vec2(-1,1),0.).rgb+textureLod(uX,uv+uPx*vec2(1,-1),0.).rgb+textureLod(uX,uv+uPx*vec2(-1,-1),0.).rgb;c/=8.;c=min(c,vec3(40.));o=vec4(c,1.);}`;
export const UP_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX,uY;uniform vec2 uPx;uniform float uK;void main(){vec3 c=vec3(0);for(int i=0;i<9;i++){vec2 d=vec2(float(i%3)-1.,float(i/3)-1.);float w=(d.x==0.?2.:1.)*(d.y==0.?2.:1.);c+=textureLod(uX,uv+d*uPx,0.).rgb*w;}o=vec4(c/16.*uK+textureLod(uY,uv,0.).rgb,1.);}`;
export const LENS_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX,uAir,uB0,uB1,uB2,uDep;uniform vec2 uR;uniform float uE,uVig,uSat,uFr,uGr;uniform mat4 uRe;uniform float uShut;uniform vec3 uWarm;uniform vec4 uFade;uniform float uCon;
${NUM}
vec3 curve(vec3 x){return clamp((x*(2.55*x+.045))/(x*(2.45*x+.62)+.15),0.,1.);}
vec3 at(vec2 q){return textureLod(uX,q,0.).rgb;}
void main(){vec3 c;vec2 k=(uv-.5)*2.;k.y*=uR.y/uR.x;vec2 ca=(uv-.5)*dot(k,k)*.0011;if(uShut>0.){float z=textureLod(uDep,uv,0.).r;vec4 p=uRe*vec4(uv*2.-1.,z*2.-1.,1.);vec2 v=(uv-(p.xy/p.w*.5+.5))*uShut;float l=length(v*uR);v*=min(1.,uR.x*.05/max(l,1e-3));if(l>1.){float j=ign(gl_FragCoord.xy+uFr*5.)-.5;c=vec3(0);vec3 W=vec3(0);for(int i=0;i<10;i++){float t=(float(i)+.5)/5.-1.;vec3 w=vec3(max(t+.25,0.),1.-abs(t),max(.25-t,0.));c+=at(uv+v*((float((i*7)%10)+.5+j)/10.-.5)+ca*t)*w;W+=w;}c/=W;}else c=vec3(at(uv+ca).r,at(uv).g,at(uv-ca).b);}else c=vec3(at(uv+ca).r,at(uv).g,at(uv-ca).b);
 vec3 b0=textureLod(uB0,uv,0.).rgb/1.9,b1=textureLod(uB1,uv,0.).rgb/2.,b2=textureLod(uB2,uv,0.).rgb/2.4;
 c+=.08*(b0-c*.7)+.045*(b1-c*.4)+.026*(b2-c*.3);vec3 h=max(b0-1.1,0.)*.55+max(b1-.9,0.)*.45;c+=h*vec3(.085,.026,.006);c=max(c,0.);
 vec2 d=(uv-.5)*2.;d.y*=uR.y/uR.x;c/=sq(1.+uVig*dot(d,d));c*=uWarm;
 c=c*mat3(.900,.075,.025,.045,.905,.050,.020,.085,.895);float l=lum(c);c=max(l+(c-l)*uSat*1.12,0.);c=curve(c*.92);c=mix(c,c*c*(3.-2.*c),uCon);l=lum(c);float s=1.-l;c+=s*s*s*vec3(-.010,0.,.014)+l*s*4.*vec3(.010,.002,-.010)*(.5+l);
 c=mix(c,uFade.rgb,uFade.a);
 float n=ign(gl_FragCoord.xy+uFr*11.)+ign(gl_FragCoord.yx*1.13+uFr*7.+31.)-1.;c+=n*(1./255.+uGr*sqrt(max(l*(1.-l),0.)+.02));o=vec4(clamp(c,0.,1.),1.);}`;
export const COPY_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX;uniform float uA;void main(){o=vec4(textureLod(uX,uv,0.).rgb,uA);}`;
export const LO_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX;void main(){o=textureLod(uX,uv,0.);}`;
export const BULB_VS=`uniform mat4 uVP;uniform vec4 uLp;uniform vec2 uAs;out vec2 q;void main(){q=vec2(gl_VertexID&1,(gl_VertexID>>1)&1)*2.-1.;vec4 p=uVP*vec4(uLp.xyz,1.);gl_Position=p+vec4(q*uAs*1.9,0.,0.);}`;
export const BULB_FS=`in vec2 q;out vec4 o;uniform vec3 uBc;void main(){float d=length(q);if(d>1.)discard;o=vec4(uBc*(d<.5?1.:exp(-(d-.5)*14.)),1.);}`;

export const SUN_FS=`in vec2 uv;out vec4 o;uniform vec4 uSu;uniform vec3 uHot,uFar;uniform float uAs2,uT;uniform sampler3D uNz;void main(){vec2 d=(uv-uSu.xy)*vec2(uAs2,1.);float r=length(d),n=textureLod(uNz,vec3(uv*vec2(uAs2,1.)*.55+vec2(uT*.006,uT*.003),uT*.004),0.).r;float g=exp(-r*r*uSu.z);o=vec4(mix(uFar,uHot,g)*(.92+.16*n),1.);}`;
