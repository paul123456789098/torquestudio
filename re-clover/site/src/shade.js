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
precision highp sampler2DArray;uniform sampler2D uA,uB,uZ,uGob;uniform sampler2DArray uZa;uniform float uLy;uniform float uK,uNight,uFade,uHot,uT,uDark;uniform vec3 uPar;uniform vec4 uAir,uHand,uNd;uniform vec4 uXA,uXB,uFit,uEdge,uWi,uFl;uniform vec3 uMz;uniform vec2 uRes;out vec4 o;
// ten over the distance: of the first shot or of a frame on the way
float near(vec2 u){return uLy<0.?texture(uZ,u).r:texture(uZa,vec3(u,uLy)).r*1.25;}
// sharp enlarging: catmull-rom in five looks
vec3 cr(sampler2D t,vec2 uv){vec2 s=vec2(textureSize(t,0)),p=uv*s,c=floor(p-.5)+.5,f=p-c,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w12=w1+w2,q0=(c-1.)/s,q3=(c+2.)/s,q12=(c+w2/w12)/s;
 vec3 r=texture(t,q12).rgb*w12.x*w12.y+texture(t,vec2(q12.x,q0.y)).rgb*w12.x*w0.y+texture(t,vec2(q12.x,q3.y)).rgb*w12.x*w3.y+texture(t,vec2(q0.x,q12.y)).rgb*w0.x*w12.y+texture(t,vec2(q3.x,q12.y)).rgb*w3.x*w12.y;return max(r/(w12.x*w12.y+w12.x*(w0.y+w3.y)+w12.y*(w0.x+w3.x)),0.);}
// ---- the stone before the casting. All of it happens on the flat of the stone, in centimetres, and is seen by the same lens
uniform mat3 uGi,uDm;uniform vec4 uGo,uLo,uLs,uPb;uniform vec3 uSd;uniform sampler2D uDp,uDh,uPt,uLf,uPm;
// the light as it was before the film had seen it
vec3 un(vec3 d){const float C=1.32;float W=pow(7./.18,C);vec3 y=min(lin(d)*W/(W+4.4),vec3(.985));return .18*pow(4.4*y/(1.-y),vec3(1./C));}
// how much powder is taken off: by the page on its way down, by the hand
float gone(vec2 p){vec2 q=vec2(dot(p,vec2(.8,.6)),dot(p,vec2(-.6,.8)));float n=texture(uNoise,q*vec2(.9,2.1)/512.).r+.55*texture(uNoise,q*vec2(2.3,5.2)/512.+.3).g+.20*texture(uNoise,q*vec2(5.,16.)/512.+.6).b-.875,t=clamp((uGo.z-q.x)/4.6+n*.42,0.,1.4);vec2 b=texture(uPt,p/22.+.5).rg;return .46*t*t+.46*b.r*(.88+.35*(texture(uNoise,p*9./512.).b-.5))-.042*b.g*(1.-b.r);}
float left(vec2 p,float l){return textureLod(uDh,p/22.+.5,l).r*.5-.074-gone(p);}
vec3 stone(vec3 c,vec2 uv){vec3 g=uGi*vec3(uv,1.);if(g.z<=0.)return c;vec2 p=g.xy/g.z;float iw=max(g.z*uGo.y,.05),co=2.47*abs(1.-iw)/iw,on=smoothstep(11.+co*.3,10.9-co*.3,max(abs(p.x),abs(p.y)));if(on<=0.)return c;vec3 X=un(c);
 if(uGo.w>0.){float l=max(0.,log2(co*23.3)),r=left(p,l),k=smoothstep(.13,.01,abs(r)),e=.005+co*.10;r+=k*((texture(uNoise,p*83./512.).b-.5)*.085*smoothstep(.16,.02,co)+(texture(uNoise,p*29./512.).a-.5)*.070*smoothstep(.34,.06,co));float cv=smoothstep(-e,e,r);
  // what is still there throws its shadow on the bare stone
  if(cv<.999){float sh=0.,j=texture(uNoise,gl_FragCoord.xy/512.+fract(uClock*.618)).a;for(int i=0;i<7;i++){float s=(float(i)+j)*(float(i)+j)*.026+.015;sh=max(sh,smoothstep(-.012,.055+co*.12,left(p+s*vec2(-.742,.669),l)-s*.231));}X*=1.-.37*sh;}
  if(cv>.001){vec3 q=uDm*vec3(uv,1.);float d=.045+co*.35,w0=gone(p);vec2 w=(vec2(gone(p+vec2(d,0.)),gone(p+vec2(0.,d)))-w0)/d;w+=((texture(uNoise,p*61./512.).rg-.5)*.9*smoothstep(.16,.03,co)+(texture(uNoise,p*24./512.).gb-.5)*.6*smoothstep(.3,.06,co))*smoothstep(.02,.30,length(w));X=mix(X,un(cr(uDp,q.xy/q.z))*(.62+1.69*clamp(.225-.724*w.x+.652*w.y,0.,.62)),cv);}}
 if(uLs.x>0.||uSd.z>0.){vec2 q=p-uLo.xy;q=vec2(q.x*uLo.z+q.y*uLo.w,q.y*uLo.z-q.x*uLo.w);vec2 t=(q-vec2(0.,-1.6))/13.+.5;vec3 F=vec3(0.);float l=max(uLs.w,log2(max(co*65.,1.)));
  if(uLs.x>0.&&t.x>0.&&t.y>0.&&t.x<1.&&t.y<1.){float d=.36*exp2(l)/1536.;F=(textureLod(uLf,t+d*vec2(1.,.4),l).rgb+textureLod(uLf,t+d*vec2(-.4,1.),l).rgb+textureLod(uLf,t+d*vec2(-1.,-.4),l).rgb+textureLod(uLf,t+d*vec2(.4,-1.),l).rgb)*.25+textureLod(uLf,t,5.2).rgb*.10+textureLod(uLf,t,6.8).rgb*.10;}
  float pen=uLs.z+co*.35,sk=uLs.y*smoothstep(.5-pen,.5+pen,texture(uPm,(q-uPb.xy)/(uPb.zw-uPb.xy)).r),s=p.x*.9+p.y*.3+2.6*(textureLod(uGob,p/64.+vec2(sin(uT*.4),0.)*.004,5.).r-.4),sd=uSd.z*smoothstep(-2.4,2.4,uSd.x-s)*(1.-smoothstep(-2.4,2.4,uSd.y-s));
  X*=.62*(1.-.34*sd)*mix(vec3(1.),vec3(.925,.985,1.085),sd)+.38*(1.-sd)*(1.-sk)+.38*uLs.x*F;}
 return mix(c,srgb(neg(X)),on);}
void main(){vec2 px=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y),uv=(px/uRes-.5)*uFit.xy+uFit.zw;float raw=uv.y;uv.y=uv.y<0.?-uv.y*.10:1.-abs(uv.y-1.);
 // the hand moves the camera a little: what is near slides more than what is far
 // the wind: stems are held at the ground, heads go their own way, the sky stays where it is
 vec2 wi=vec2(0.);if(uWi.x>0.){float g=smoothstep(.95,.28,uv.y);wi.x=((sin(uT*1.07+uv.x*5.3)+.55*sin(uT*2.31+uv.x*11.7+1.3)+.28*sin(uT*3.9+uv.x*23.+uv.y*9.))*uWi.x+uWi.y*(.75+.25*sin(uv.x*9.+uT*1.7)))*g;wi.y=abs(wi.x)*.18*g;}
 if(uPar.x!=0.||uPar.y!=0.||uWi.x>0.){vec2 u=uv;for(int i=0;i<3;i++){float z=near(u);u=uv-uPar.xy*(z-uPar.z)-wi*min(z/uPar.z,2.2);}uv=u;}
 // water far away never stands still
 float wa=0.;if(uWi.w>0.){wa=uWi.w*smoothstep(.70,.77,uv.y)*smoothstep(.24,.14,near(uv));if(wa>0.){vec2 q=vec2(uv.x*21.,uv.y*96.)/512.;uv+=wa*vec2(.0034,.0011)*(vec2(texture(uNoise,q+vec2(uT*.0021,uT*.0013)).r,texture(uNoise,q*1.7+vec2(-uT*.0017,uT*.0031)).g)-.5)*2.;}}
 float hot=0.;if(uHot>0.){vec3 q=texture(uA,uv*uXA.xy+uXA.zw).rgb;hot=uHot*smoothstep(.12,.45,q.r-q.b);vec3 z=texture(uA,(uv+vec2(0.,.035))*uXA.xy+uXA.zw).rgb;float air=uHot*.6*smoothstep(.10,.5,z.r-z.b);
  uv+=vec2(sin(uv.y*62.-uT*11.+2.*sin(uv.y*23.-uT*5.)),.6*sin(uv.y*41.-uT*9.+uv.x*30.))*.00052*max(hot,air);}
 uv=1.-abs(1.-abs(uv));// past the edge the picture turns back
 vec3 a,c;if(uMz.z>.0012){// the shutter is open for a forty-eighth of a second and the camera goes on
  c=vec3(0.);float j=texture(uNoise,px/512.+fract(uClock*.618)).a-.5;for(int i=0;i<6;i++){vec2 u=uMz.xy+(uv-uMz.xy)*(1.+uMz.z*((float(i)+j)/5.-.5));vec3 p=texture(uA,u*uXA.xy+uXA.zw).rgb,q=texture(uB,u*uXB.xy+uXB.zw).rgb;c+=mix(p*p,q*q,uK);}c=sqrt(c/6.);a=c;}
 else{a=cr(uA,uv*uXA.xy+uXA.zw);c=a;if(uK>.002){vec3 b=cr(uB,uv*uXB.xy+uXB.zw);c=sqrt(mix(a*a,b*b,uK));}}
 if(uGo.x>0.)c=stone(c,uv);
 if(wa>0.){vec2 q=vec2(uv.x*34.,uv.y*120.)/512.;float n=texture(uNoise,q+vec2(uT*.0031,uT*.0011)).b*.5+texture(uNoise,q*1.6-vec2(uT*.0023,uT*.0042)).r*.5;c=mix(c,c*vec3(.80,.755,.815),wa*smoothstep(.80,.96,dot(c,vec3(.333)))*(1.-smoothstep(.40,.60,n)));}
 if(hot>0.){float n=sin(uv.x*61.+3.*sin(uv.y*34.-uT*1.7)+uT*.9)*sin(uv.y*52.-uT*2.6+2.*sin(uv.x*27.+uT*.7));vec2 w=(px/uRes-uHand.xy)*vec2(uRes.x/uRes.y,1.);c=c*(1.+hot*(.045*n+.018*sin(uT*7.3)*sin(uT*3.1)))+hot*exp(-dot(w,w)*22.)*vec3(.20,.13,.05);}
 if(uFl.z>0.){// the sun comes out between two leaves and floods the lens
  vec2 s=(uFl.xy-uFit.zw)/uFit.xy,p=px/uRes-.5,k=vec2(uRes.x/uRes.y,1.);float r=length((p-s)*k);vec3 v=vec3(1.,.70,.58)*(.17*exp(-r*2.1)+.12*exp(-r*7.));vec2 e=-s;
  v+=vec3(.30,.42,.85)*.060*smoothstep(.085,.070,length((p-e*.55)*k))+vec3(.85,.50,.32)*.040*smoothstep(.17,.150,length((p-e*1.25)*k))*(.4+.6*smoothstep(.10,.16,length((p-e*1.25)*k)))+vec3(.35,.80,.62)*.050*smoothstep(.036,.028,length((p-e*.24)*k));c=1.-(1.-c)*(1.-v*uFl.z);}
 if(uAir.x>0.){float d=1./(uv.y+uAir.y);vec2 g=vec2((uv.x-.5)*d*uAir.z,d*uAir.w)+vec2(sin(uT*.63)+.5*sin(uT*1.37+1.),.6*sin(uT*.51+2.))*.006+uHand.zw*.010;float l=textureLod(uGob,g,4.3).r*.6+textureLod(uGob,g*.6+.37,5.2).r*.6;c*=mix(vec3(1.),vec3(.70,.755,.83),uAir.x*smoothstep(.12,.62,l));}
 if(uNight>.001){// day for night: a stop and a half down, a blue glass on the lens, the sun stays as the moon
  vec3 L=lin(c);float l=dot(L,vec3(.2126,.7152,.0722)),h=smoothstep(.70,1.,l);h*=h;vec3 n=pow(l,1.5)*vec3(.115,.205,.445)+L*vec3(.014,.026,.060);n=mix(n,l*vec3(.86,.93,1.),h);c=srgb(mix(L,n,uNight));}
 // the stone that is about to cover the picture keeps the light off it
 float e=min(px.y-uEdge.x,uEdge.y-px.y)/uEdge.z;c*=1.-uEdge.w*exp(-max(e,0.)*1.6)*.42;
 if(uNd.w>0.){float g=smoothstep(0.,1.,dot(px/uRes-.5,uNd.xy)-uNd.z);float k=smoothstep(.46,-.04,px.y/uRes.y);c=srgb(lin(c)*mix(1.,uNd.w,g)*mix(vec3(1.),vec3(.68,.68,.82),k));}// a graduated glass before the lens
 if(uDark>0.)c=mix(c,c*vec3(.10,.12,.17),smoothstep(uDark-.26,uDark,raw));
 o=vec4(silver(c*uFade,px),1.);}`;
export const SLAB=HEAD+LAB+`
uniform sampler2D uE,uS,uS2,uGob,uTx;uniform float uK,uRem,uT,uPad,uMb;uniform vec4 uR,uSpan,uSun,uEnv,uWin,uWin2,uTr,uPl;uniform vec3 uTg;uniform vec2 uRes,uSc,uEdgeOn;uniform int uMode;out vec4 o;
// the leaf in the visitor's hand stands between the sun and the table. rgb: light it lets through, a: the sun it takes
uniform sampler2D uLf,uPm;uniform vec4 uLo,uLs,uPb;uniform float uLk;
vec4 held(vec2 r){vec2 d=(r-uLo.xy)*vec2(1.,-1.)/uLs.y,q=vec2(d.x*uLo.z+d.y*uLo.w,d.y*uLo.z-d.x*uLo.w),t=(q-vec2(0.,-1.6))/13.+.5;if(t.x<0.||t.y<0.||t.x>1.||t.y>1.)return vec4(0.);float l=uLs.w,e=.36*exp2(l)/1536.;
 vec3 F=(textureLod(uLf,t+e*vec2(1.,.4),l).rgb+textureLod(uLf,t+e*vec2(-.4,1.),l).rgb+textureLod(uLf,t+e*vec2(-1.,-.4),l).rgb+textureLod(uLf,t+e*vec2(.4,-1.),l).rgb)*.25;vec2 b=min(t,1.-t);return vec4(F*uLs.x*smoothstep(0.,.05,min(b.x,b.y)),smoothstep(.5-uLs.z,.5+uLs.z,texture(uPm,(q-uPb.xy)/(uPb.zw-uPb.xy)).r));}
vec3 dec(sampler2D t,vec2 u,float s){return pow(texture(t,u).rgb,vec3(2.2))*s;}
vec3 cr(sampler2D t,vec2 uv){vec2 s=vec2(textureSize(t,0)),p=uv*s,c=floor(p-.5)+.5,f=p-c,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w12=w1+w2,q0=(c-1.)/s,q3=(c+2.)/s,q12=(c+w2/w12)/s;
 vec3 r=texture(t,q12).rgb*w12.x*w12.y+texture(t,vec2(q12.x,q0.y)).rgb*w12.x*w0.y+texture(t,vec2(q12.x,q3.y)).rgb*w12.x*w3.y+texture(t,vec2(q0.x,q12.y)).rgb*w0.x*w12.y+texture(t,vec2(q3.x,q12.y)).rgb*w3.x*w12.y;return max(r/(w12.x*w12.y+w12.x*(w0.y+w3.y)+w12.y*(w0.x+w3.x)),0.);}
vec3 decs(sampler2D t,vec2 u,float s){return pow(cr(t,u),vec3(2.2))*s;}
// the shade of a clover bush moving in the wind: two depths, two softnesses
float bush(vec2 r){float t=uT;vec2 sw=vec2(sin(t*.63)+.5*sin(t*1.37+1.),.6*sin(t*.51+2.)+.4*sin(t*1.13));
 // the sun is low: shadows are drawn out along its way
 vec2 p=mat2(.80,-.60,.60,.80)*r;p=vec2(p.x*.78,p.y)/112.;p+=.0030*vec2(sin(p.y*17.+t*.9),sin(p.x*15.-t*.8));float a=textureLod(uGob,p+sw*.0021,2.2).r*.5+textureLod(uGob,p+sw*.0021+.0016,3.2).r*.5,b=textureLod(uGob,mat2(.86,-.5,.5,.86)*p*.55+sw*.0052+vec2(.37,.12),5.6).r;
 return (1.-.90*smoothstep(.12,.80,a))*(1.-.80*smoothstep(.10,.60,b));}
float box(vec2 p,vec2 h,float s){vec2 d=smoothstep(h+s,h-s,abs(p));return d.x*d.y;}
void main(){vec2 px=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y),q=(px-uR.xy)/uR.zw;if(q.y<0.||q.y>=1.)discard;vec2 r=(px-uR.xy)/uRem,t0=r*uPl.xy+uPl.zw;t0=1.-abs(mod(t0,2.)-1.);if(t0.x<uSpan.x||t0.x>uSpan.y)discard;vec2 uv=vec2((t0.x-uSpan.x)/(uSpan.y-uSpan.x)*(1.-2.*uPad)+uPad,t0.y);
 vec3 E,S;if(abs(uMb)>.00004){/* the camera slides along the table while the shutter is open */E=S=vec3(0.);float j=texture(uNoise,px/512.+fract(uClock*.618)).a-.5;for(int i=0;i<8;i++){vec2 u=uv+vec2(uMb*((float(i)+j)/7.-.5),0.);E+=dec(uE,u,uSc.x);S+=dec(uS,u,uSc.y);}E/=8.;S/=8.;}else{E=decs(uE,uv,uSc.x);S=decs(uS,uv,uSc.y);}if(uK>.002)S=mix(S,decs(uS2,uv,uSc.y),uK);
 // on a very wide window the wall goes on to the left with a clean piece of itself, not with letters turned over
 if(uMode==1&&uSpan.y>.99&&r.x<2.4&&uEdgeOn.x>.5){vec2 u2=vec2((89.6+r.x)*uPl.x,uv.y);float w=smoothstep(2.4,.4,r.x);E=mix(E,decs(uE,u2,uSc.x),w);vec3 q2=decs(uS,u2,uSc.y);if(uK>.002)q2=mix(q2,decs(uS2,u2,uSc.y),uK);S=mix(S,q2,w);}
 float m=1.;if(uMode==1){// light through a tall window falls on the wall and is broken by leaves
   vec2 w=r-uWin.xy;w.x+=w.y*uWin2.x;float s=uWin2.y,f=box(w,uWin.zw,s);vec2 c=abs(mod(w/uWin.zw*vec2(1.5,1.)+vec2(.5,0.),1.)-.5)*uWin.zw/vec2(1.5,1.);f*=smoothstep(.32-s*.6,.32+s*.9,min(c.x,1e3));f*=smoothstep(.30-s*.6,.30+s*.9,abs(w.y));m=f*mix(1.,bush(r+uWin2.zw),.80);}
 else{m=mix(1.,bush(r+uWin2.zw),uWin2.x);/* the edge of a roof: above it the stone lies in open shade */if(uWin.w>.5)m*=smoothstep(-uWin.z,uWin.z,r.y-uWin.x-uWin.y*r.x+.25*sin(r.x*.9)*uWin.z);}
 vec3 sun=vec3(m);if(uLk>.003){vec4 f=held(r);sun*=1.-uLk*.80*f.a+uLk*f.rgb;}
 vec3 L=E*uEnv.rgb*uEnv.a+S*uSun.rgb*uSun.a*sun;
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
