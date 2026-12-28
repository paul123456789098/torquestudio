const HEAD=`precision highp float;precision highp int;precision highp sampler2D;`;
const LAB=`
uniform float uClock;uniform sampler2D uNoise;uniform float uGr;
// response of a negative and its print, one curve for each colour
vec3 neg(vec3 x){const float C=1.32;vec3 a=pow(max(x,vec3(0.))/.18,vec3(C));float W=pow(7./.18,C);return a/(a+4.4)*(W+4.4)/W;}
vec3 srgb(vec3 c){return mix(12.92*c,1.055*pow(max(c,vec3(1e-6)),vec3(1./2.4))-.055,step(vec3(.0031308),c));}
vec3 lin(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(vec3(.04045),c));}
vec3 dev(vec3 a){vec3 y=neg(a);float l=dot(y,vec3(.2126,.7152,.0722));y=l+(y-l)*1.10;float t=clamp(l,0.,1.);y*=mix(vec3(.985,.995,1.03),vec3(1.02,1.,.975),t);y=.010*vec3(.9,1.,1.25)*(1.-t)*(1.-t)+y*.99;return srgb(clamp(y,0.,1.));}
// silver: a new pattern 24 times a second, strongest in the middle greys
vec3 silver(vec3 d,vec2 px){vec2 o=vec2(fract(uClock*.7548777),fract(uClock*.5698403));vec4 n=texture(uNoise,px/uGr/512.+o)*2.-1.;float l=dot(d,vec3(.333));return d+(n.rgb*.42+n.a*.9)*.0215*(.35+1.5*sqrt(clamp(l*(1.-l),0.,1.)));}`;
export const FILM=HEAD+LAB+`
uniform sampler2D uA,uB,uZ,uGob;uniform float uK,uNight,uFade,uHot,uT,uDark;uniform vec3 uPar;uniform vec4 uAir,uHand,uNd;uniform vec4 uXA,uXB,uFit,uEdge;uniform vec2 uRes;out vec4 o;
// sharp enlarging: catmull-rom in five looks
vec3 cr(sampler2D t,vec2 uv){vec2 s=vec2(textureSize(t,0)),p=uv*s,c=floor(p-.5)+.5,f=p-c,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w12=w1+w2,q0=(c-1.)/s,q3=(c+2.)/s,q12=(c+w2/w12)/s;
 vec3 r=texture(t,q12).rgb*w12.x*w12.y+texture(t,vec2(q12.x,q0.y)).rgb*w12.x*w0.y+texture(t,vec2(q12.x,q3.y)).rgb*w12.x*w3.y+texture(t,vec2(q0.x,q12.y)).rgb*w0.x*w12.y+texture(t,vec2(q3.x,q12.y)).rgb*w3.x*w12.y;return max(r/(w12.x*w12.y+w12.x*(w0.y+w3.y)+w12.y*(w0.x+w3.x)),0.);}
void main(){vec2 px=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y),uv=(px/uRes-.5)*uFit.xy+uFit.zw;float raw=uv.y;uv.y=uv.y<0.?-uv.y*.10:1.-abs(uv.y-1.);
 // the hand moves the camera a little: what is near slides more than what is far
 if(uPar.x!=0.||uPar.y!=0.){vec2 u=uv;for(int i=0;i<3;i++)u=uv-uPar.xy*(texture(uZ,u).r-uPar.z);uv=u;}
 float hot=0.;if(uHot>0.){vec3 q=texture(uA,uv*uXA.xy+uXA.zw).rgb;hot=uHot*smoothstep(.12,.45,q.r-q.b);vec3 z=texture(uA,(uv+vec2(0.,.035))*uXA.xy+uXA.zw).rgb;float air=uHot*.6*smoothstep(.10,.5,z.r-z.b);
  uv+=vec2(sin(uv.y*62.-uT*11.+2.*sin(uv.y*23.-uT*5.)),.6*sin(uv.y*41.-uT*9.+uv.x*30.))*.00052*max(hot,air);}
 vec3 a=cr(uA,uv*uXA.xy+uXA.zw),c=a;if(uK>.002){vec3 b=cr(uB,uv*uXB.xy+uXB.zw);c=sqrt(mix(a*a,b*b,uK));}
 if(hot>0.){float n=sin(uv.x*61.+3.*sin(uv.y*34.-uT*1.7)+uT*.9)*sin(uv.y*52.-uT*2.6+2.*sin(uv.x*27.+uT*.7));vec2 w=(px/uRes-uHand.xy)*vec2(uRes.x/uRes.y,1.);c=c*(1.+hot*(.045*n+.018*sin(uT*7.3)*sin(uT*3.1)))+hot*exp(-dot(w,w)*22.)*vec3(.20,.13,.05);}
 if(uAir.x>0.){float d=1./(uv.y+uAir.y);vec2 g=vec2((uv.x-.5)*d*uAir.z,d*uAir.w)+vec2(sin(uT*.63)+.5*sin(uT*1.37+1.),.6*sin(uT*.51+2.))*.006+uHand.zw*.010;float l=textureLod(uGob,g,4.3).r*.6+textureLod(uGob,g*.6+.37,5.2).r*.6;c*=mix(vec3(1.),vec3(.70,.755,.83),uAir.x*smoothstep(.12,.62,l));}
 if(uNight>.001){// day for night: a stop and a half down, a blue glass on the lens, the sun stays as the moon
  vec3 L=lin(c);float l=dot(L,vec3(.2126,.7152,.0722)),h=smoothstep(.70,1.,l);h*=h;vec3 n=pow(l,1.5)*vec3(.115,.205,.445)+L*vec3(.014,.026,.060);n=mix(n,l*vec3(.86,.93,1.),h);c=srgb(mix(L,n,uNight));}
 // the stone that is about to cover the picture keeps the light off it
 float e=min(px.y-uEdge.x,uEdge.y-px.y)/uEdge.z;c*=1.-uEdge.w*exp(-max(e,0.)*1.6)*.42;
 if(uNd.w>0.){float g=smoothstep(0.,1.,dot(px/uRes-.5,uNd.xy)-uNd.z);c=srgb(lin(c)*mix(1.,uNd.w,g));}// a graduated glass before the lens
 if(uDark>0.)c=mix(c,c*vec3(.10,.12,.17),smoothstep(uDark-.26,uDark,raw));
 o=vec4(silver(c*uFade,px),1.);}`;
export const SLAB=HEAD+LAB+`
uniform sampler2D uE,uS,uS2,uGob,uTx;uniform float uK,uRem,uT,uPad;uniform vec4 uR,uSpan,uSun,uEnv,uWin,uWin2,uTr,uPl;uniform vec3 uTg;uniform vec2 uRes,uSc,uEdgeOn;uniform int uMode;out vec4 o;
vec3 dec(sampler2D t,vec2 u,float s){return pow(texture(t,u).rgb,vec3(2.2))*s;}
// the shade of a clover bush moving in the wind: two depths, two softnesses
float bush(vec2 r){float t=uT;vec2 sw=vec2(sin(t*.63)+.5*sin(t*1.37+1.),.6*sin(t*.51+2.)+.4*sin(t*1.13));
 // the sun is low: shadows are drawn out along its way
 vec2 p=mat2(.80,-.60,.60,.80)*r;p=vec2(p.x*.62,p.y)/104.;p+=.0030*vec2(sin(p.y*17.+t*.9),sin(p.x*15.-t*.8));float a=textureLod(uGob,p+sw*.0021,3.9).r*.55+textureLod(uGob,p+sw*.0021+.003,4.6).r*.45,b=textureLod(uGob,mat2(.86,-.5,.5,.86)*p*.55+sw*.0052+vec2(.37,.12),5.6).r;
 return (1.-.90*smoothstep(.10,.66,a))*(1.-.86*smoothstep(.06,.52,b));}
float box(vec2 p,vec2 h,float s){vec2 d=smoothstep(h+s,h-s,abs(p));return d.x*d.y;}
void main(){vec2 px=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y),q=(px-uR.xy)/uR.zw;if(q.y<0.||q.y>=1.)discard;vec2 r=(px-uR.xy)/uRem,t0=r*uPl.xy+uPl.zw;t0=1.-abs(mod(t0,2.)-1.);if(t0.x<uSpan.x||t0.x>uSpan.y)discard;vec2 uv=vec2((t0.x-uSpan.x)/(uSpan.y-uSpan.x)*(1.-2.*uPad)+uPad,t0.y);
 vec3 E=dec(uE,uv,uSc.x),S=dec(uS,uv,uSc.y);if(uK>.002)S=mix(S,dec(uS2,uv,uSc.y),uK);
 float m=1.;if(uMode==1){// light through a tall window falls on the wall and is broken by leaves
   vec2 w=r-uWin.xy;w.x+=w.y*uWin2.x;float s=uWin2.y,f=box(w,uWin.zw,s);vec2 c=abs(mod(w/uWin.zw*vec2(1.5,1.)+vec2(.5,0.),1.)-.5)*uWin.zw/vec2(1.5,1.);f*=smoothstep(.32-s*.6,.32+s*.9,min(c.x,1e3));f*=smoothstep(.30-s*.6,.30+s*.9,abs(w.y));m=f*mix(1.,bush(r+uWin2.zw),.80);}
 else{m=mix(1.,bush(r+uWin2.zw),uWin2.x);/* the edge of a roof: above it the stone lies in open shade */if(uWin.w>.5)m*=smoothstep(-uWin.z,uWin.z,r.y-uWin.x-uWin.y*r.x+.25*sin(r.x*.9)*uWin.z);}
 vec3 L=E*uEnv.rgb*uEnv.a+S*uSun.rgb*uSun.a*m;
 if(uTg.x>0.){vec2 t=(r-uTr.xy)/uTr.zw;if(t.x>0.&&t.x<1.&&t.y>0.&&t.y<1.){vec2 f=smoothstep(vec2(0.),vec2(.16,.24),t)*smoothstep(vec2(0.),vec2(.16,.24),1.-t);L+=E*texture(uTx,t).rgb*vec3(1.,.95,.86)*uTg.x*f.x*f.y;}}
 // the sawn edge
 float d=min(mix(1e3,q.y*uR.w,uEdgeOn.x),mix(1e3,(1.-q.y)*uR.w,uEdgeOn.y))/uRem;L*=1.+.55*smoothstep(.13,.02,d);
 vec2 v=px/uRes-.5;L*=1.-.30*dot(v,v);
 o=vec4(silver(dev(L*1.34),px),1.);}`;
// a sheet of light, folded so that it lands as a word
export const LIGHT_V=HEAD+`uniform sampler2D uTa,uTb;uniform ivec2 uN;uniform vec4 uM,uW;out vec2 vG;flat out int vC;
vec2 rip(vec2 u,float t){vec2 a=vec2(sin(u.x*9.+t+2.*sin(u.y*7.-t*.6)),sin(u.y*11.-t*.8+2.*sin(u.x*6.+t*.5)));vec2 b=vec2(sin(u.y*23.+a.x*1.7+t*1.3),sin(u.x*19.-a.y*1.9-t));return a*.65+b*.35;}
void main(){int q=gl_VertexID/6,k=gl_VertexID-q*6,w=uN.x-1;ivec2 b=ivec2(q%w,q/w);ivec2 g=k==0?b:k==1?b+ivec2(1,0):k==2?b+ivec2(0,1):k==3?b+ivec2(1,0):k==4?b+ivec2(1,1):b+ivec2(0,1);
 vec2 u=vec2(g)/vec2(uN-1),I=vec2(u.x-.5,(u.y-.5)*uM.y);vec2 T=mix(texelFetch(uTa,g,0).xy,texelFetch(uTb,g,0).xy,uM.z);int c=gl_InstanceID;float dsp=float(c-1)*uW.z;vec2 rp=rip(I*2.6,uW.y);
 // out of focus the rays have not met yet: every one is on its way from its place in the glass
 vec2 P=mix(T,I*1.16+rp*.055,uW.x)+rp*uW.w+(T-I)*dsp;vG=vec2(g);vC=c;gl_Position=vec4(P.x*2.*uM.w,P.y*2.*uM.w/uM.y,0.,1.);}`;
export const LIGHT_F=HEAD+`in vec2 vG;flat in int vC;uniform vec2 uB;out vec4 o;void main(){vec2 a=dFdx(vG),b=dFdy(vG);float q=abs(a.x*b.y-a.y*b.x);if(!(q<1e7))discard;float I=min(q*uB.x,uB.y);o=vec4(vC==0?I:0.,vC==1?I:0.,vC==2?I:0.,1.);}`;
export const GLOW=HEAD+`uniform sampler2D uL,uG;uniform vec2 uKk;in vec2 vv;out vec4 o;void main(){vec2 u=gl_FragCoord.xy/vec2(textureSize(uL,0));o=vec4(texture(uL,u).rgb*uKk.x+texture(uG,u).rgb*uKk.y,1.);}`.replace('in vec2 vv;','');
export const BLUR=HEAD+`uniform sampler2D uT_;uniform vec2 uS_,uD;out vec4 o;void main(){vec2 p=gl_FragCoord.xy/uD;vec3 c=texture(uT_,p).rgb*.227;for(int i=1;i<5;i++){float w=i==1?.1946:i==2?.1216:i==3?.0541:.0162;vec2 d=uS_*float(i);c+=(texture(uT_,p+d).rgb+texture(uT_,p-d).rgb)*w;}o=vec4(c,1.);}`;
