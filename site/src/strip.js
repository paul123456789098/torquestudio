// a reel on the screen: two neighbouring frames are moved to where the camera stands right now and joined
import {CAM,TONE} from './glsl.js';import {prog,use,tri,G,tex,sub} from './gl.js';import {along,clamp,see} from './cam.js';
// written out twice: handing the lists of balls to a function would copy them for every pixel
const find=(n,S,Z)=>`vec4 find${n}(sampler2D s,vec3 C,mat3 R,float tx,vec3 d){
 vec2 u0=seen(Co+d*40.,C,R,tx,as);float m=raw(s,u0),lo=m,hi=m;for(int i=0;i<4;i++){vec2 o=vec2(i<2?(i==0?-1.:1.):0.,i<2?0.:(i==2?-1.:1.))*rad;float v=raw(s,u0+o);lo=min(lo,v);hi=max(hi,v);}
 vec4 a=settle(s,C,R,tx,d,D2(hi));if(hi-lo>.012){vec4 b=settle(s,C,R,tx,d,D2(lo));bool ga=a.z<1.6,gb=b.z<1.6;a=(ga&&gb)?(a.w<b.w?a:b):ga?a:gb?b:(a.z<b.z?a:b);}
 // a ball that has its own path is not part of the still world
 // neither is the soft edge it left on the film while the shutter was open
 if(nb>0&&t0.x>0){vec2 g=1.5/dn;float n=raw(s,a.xy);vec2 at=a.xy;for(int i=0;i<4;i++){vec2 o=vec2(i<2?(i==0?-g.x:g.x):0.,i<2?0.:(i==2?-g.y:g.y));float v=raw(s,a.xy+o);if(v>n){n=v;at=a.xy+o;}}float Dn=D2(n);vec3 dd=rayAt(a.xy,R,tx,as),P=C+rayAt(at,R,tx,as)*Dn;for(int k_=0;k_<8;k_++){int i=who(k_);if(i<0)break;vec3 e=${S}[i].xyz-C;float l=length(e),ca=dot(dd,e)/l,w=${S}[i].w*1.05/l+.0022;if(${Z}[i].z>-50.&&${S}[i].z>-50.)w+=min(.05,length(cross(${Z}[i].xyz-${S}[i].xyz,e/l))/l*shut);vec3 f=P-${S}[i].xyz;float r=${S}[i].w*1.16;if((ca>0.&&1.-ca*ca<w*w&&Dn>l-${S}[i].w*1.4-tol(l))||dot(f,f)<r*r){
   // take what stands right beside it instead
   vec3 k=dd*R,h=e*R;vec2 tc=h.xy/max(-h.z,1e-3),dt=k.xy/max(-k.z,1e-3)-tc;float q0=length(dt)+1e-5;tc+=dt/q0*max(q0,w/sqrt(max(1.-w*w,.05))*sqrt(1.+dot(tc,tc))*1.03);vec2 uv=clamp(vec2(.5+.5*tc.x/tx,.5-.5*tc.y/tx*as),vec2(.001),vec2(.999));a=vec4(uv,8.,D2(raw(s,uv)));break;}}}
 return a;}
`;
const TW=56,TH=30;const FS=`#define NB 44\n#define TW ${TW}\n#define TH ${TH}\n`+CAM+TONE+`
in vec2 q;out vec4 o;uniform sampler2D A,B,txt;uniform vec3 Ca,Cb;uniform mat3 Ra,Rb;uniform float ta,tb,as,mixT,far,two,dim,flash;uniform vec4 pk;uniform float ck;uniform vec2 dn,rad;uniform vec4 roll;uniform float shut;uniform int nb;uniform sampler2D tile;
ivec4 t0,t1;int who(int k){return (k<4?t0[k]:t1[k-4])-1;}
uniform vec4 Sa[NB],Sb[NB],Sn[NB];
uniform vec3 Tp,Tx,Ty;uniform vec4 Tc;uniform float Tn,Td;
float raw(sampler2D s,vec2 uv){vec2 c=(floor(clamp(uv,vec2(.0005),vec2(.9995))*dn)+.5)/dn;return textureLod(s,vec2(c.x*pk.z,pk.x+c.y*pk.y),0.).r;}
float D2(float v){return v<.030?far:pk.w/(v*v);}
// how far off the distance map can be out there
float tol(float D){return .020*D*sqrt(D/pk.w);}
// the frame is smaller than the screen: read it with a cubic, not a smear
vec3 tx1(sampler2D s,float x,float y){return textureLod(s,vec2(clamp(x,.0004,.9996),clamp(y,.0007,.9993*ck)),0.).rgb;}
vec3 col(sampler2D s,vec2 uv){vec2 T=vec2(textureSize(s,0)),p=vec2(clamp(uv.x,.0007,.9993),clamp(uv.y,.0012,.9988)*ck)*T,c=floor(p-.5)+.5,f=p-c;const float C=.62;
 vec2 w0=f*(-C+f*(2.*C-C*f)),w1=1.+f*f*(C-3.+(2.-C)*f),w2=f*(C+f*(3.-2.*C+(C-2.)*f)),w3=f*f*(C*f-C),w=w1+w2,a=(c-1.)/T,b=(c+w2/w)/T,e=(c+2.)/T;
 float k0=w.x*w0.y,k1=w0.x*w.y,k2=w.x*w.y,k3=w3.x*w.y,k4=w.x*w3.y;return max((tx1(s,b.x,a.y)*k0+tx1(s,a.x,b.y)*k1+tx1(s,b.x,b.y)*k2+tx1(s,e.x,b.y)*k3+tx1(s,b.x,e.y)*k4)/(k0+k1+k2+k3+k4),0.);}
// one guess at how far the surface is, corrected until the point really lands on this pixel
vec4 settle(sampler2D s,vec3 C,mat3 R,float tx,vec3 d,float D){vec2 uv;for(int i=0;i<3;i++){uv=seen(Co+d*D,C,R,tx,as);vec3 P=C+rayAt(uv,R,tx,as)*D2(raw(s,uv));D=length(P-Co);}
 uv=seen(Co+d*D,C,R,tx,as);vec3 P=C+rayAt(uv,R,tx,as)*D2(raw(s,uv));vec3 l=(P-Co)*Ro;vec2 b=(l.xy/max(-l.z,1e-3)-vw.xy)/vw.zw*.5+.5;float off=max(0.,max(max(-uv.x,uv.x-1.),max(-uv.y,uv.y-1.))*60.);return vec4(uv,length((b-q)*px)+off,D);}
// where this point of the world was in the other frame, and how sure we are: the near surface wins over the far one behind it
`+find('A','Sa','Sb')+find('B','Sb','Sa')+`vec3 ball(sampler2D s,vec3 C,mat3 R,float tx,vec3 P,vec4 n,vec4 a,out float ok){vec3 e=(P-n.xyz)*(a.w/n.w);float back=1.;if(roll.w>0.){float g=(a.x-n.x)/roll.w;vec3 k=roll.xyz;e=e*cos(g)+cross(k,e)*sin(g)+k*dot(k,e)*(1.-cos(g));back=smoothstep(.02,.30,dot(normalize(e),normalize(C-a.xyz)));}vec2 uv=seen(a.xyz+e*.985,C,R,tx,as),uc=seen(a.xyz+e*.62,C,R,tx,as);float D=D2(raw(s,uc)),X=length(a.xyz+e*.62-C);bool tiny=a.w/X/tx*dn.x<7.;ok=(a.z<-50.||uv.x<0.||uv.x>1.||uv.y<0.||uv.y>1.)?0.:(!tiny&&(D<X-.8-tol(X)||D>X+1.6+tol(X)))?.02:1.;ok*=back+.001;return col(s,uv);}
void main(){vec3 d=normalize(ray(q));int me=-1;float tm=1e9;t0=t1=ivec4(0);if(nb>0){ivec2 c=ivec2(clamp(q,0.,.9999)*vec2(TW,TH));t0=ivec4(texelFetch(tile,c,0)*255.+.5);if(t0.w>0)t1=ivec4(texelFetch(tile,c+ivec2(0,TH),0)*255.+.5);}
 for(int k_=0;k_<8;k_++){int i=who(k_);if(i<0)break;vec3 oc=Co-Sn[i].xyz;float b=dot(oc,d),h=b*b-dot(oc,oc)+Sn[i].w*Sn[i].w;if(h>0.){float t=-b-sqrt(h);if(t>0.&&t<tm){tm=t;me=i;}}}
 vec4 a=findA(A,Ca,Ra,ta,d),b=a;float wa=(1.-mixT)*exp(-min(a.z*a.z*.10,14.))+1e-7*(1.-mixT)+1e-9,wb=0.,D=a.w;vec3 c=col(A,a.xy);float best=a.z;
 if(two>.5){b=findB(B,Cb,Rb,tb,d);wb=mixT*exp(-min(b.z*b.z*.10,14.))+1e-7*mixT+1e-9;c=(c*wa+col(B,b.xy)*wb)/(wa+wb);D=(a.w*wa+b.w*wb)/(wa+wb);best=wa>wb?a.z:b.z;}
 // something of the still world stands before the ball only if both frames say so
 if(me>=0&&!(a.z<1.6&&(two<.5||b.z<1.6)&&max(a.w,two>.5?b.w:0.)<tm-.15-tol(tm))){vec3 P=Co+d*tm;float ka,kb=0.;vec3 u=ball(A,Ca,Ra,ta,P,Sn[me],Sa[me],ka),v=u;if(two>.5)v=ball(B,Cb,Rb,tb,P,Sn[me],Sb[me],kb);ka=ka*(1.-mixT)+1e-5;kb=kb*mixT+1e-6*two;vec3 e=(u*ka+v*kb)/(ka+kb);vec3 n=(P-Sn[me].xyz)/Sn[me].w;float rim=smoothstep(0.,fwidth(dot(n,d))*1.2+.02,-dot(n,d));c=mix(c,e,rim);D=tm;}
 // titles that stand in the scene
 if(Tn>.0){vec3 n=cross(Tx,Ty);float t=dot(Tp-Co,n)/dot(d,n);if(t>0.){vec3 P=Co+d*t-Tp;vec2 u=vec2(dot(P,Tx)/dot(Tx,Tx),dot(P,Ty)/dot(Ty,Ty));if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.){float k=texture(txt,vec2(u.x,1.-u.y)).a*Tn;float open=smoothstep(Td*.985,Td*1.0+.001,D);c=mix(c,Tc.rgb,k*open);}}}
 c*=dim;o=vec4(grain(c+flash,gl_FragCoord.xy),1);}
`;
let P;export const build=()=>P=prog(FS);
// a coarse map of the screen: up to eight balls for each patch of it, the biggest first
const TM=new Uint8Array(TW*TH*2*4),TC=new Uint8Array(TW*TH);let TX;
function tiles(q,cam,ca,cb,vw,shut){TM.fill(0);TC.fill(0);const put=(i,x,y,rx,ry)=>{const a=Math.max(0,Math.floor((x-rx)*TW)),b=Math.min(TW-1,Math.floor((x+rx)*TW)),c=Math.max(0,Math.floor((y-ry)*TH)),d=Math.min(TH-1,Math.floor((y+ry)*TH));for(let v=c;v<=d;v++)for(let u=a;u<=b;u++){const k=v*TW+u,n=TC[k];if(n>=8)continue;const at=j=>((j<4?0:TW*TH)+k)*4+(j&3);if(n&&TM[at(n-1)]===i+1)continue;TM[at(n)]=i+1;TC[k]=n+1;}};
 const add=(i,P,r,m)=>{const s=see(cam,P),z=s[2];if(z<.05)return;const g=Math.sqrt(1+s[0]*s[0]+s[1]*s[1]),w=(Math.min(3,r/Math.max(.05,z-r))*g*1.12+m);put(i,(s[0]-vw[0])/vw[2]*.5+.5,(s[1]-vw[1])/vw[3]*.5+.5,w/vw[2]*.5,w/vw[3]*.5);};
 for(let i=0;i<q.n;i++){const g=(L)=>[L[i*4],L[i*4+1],L[i*4+2]],r=q.now[i*4+3];add(i,g(q.now),r,.004);const a=g(q.a),b=g(q.b),mv=a[2]>-50&&b[2]>-50?Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])*shut:0;for(const [P,C] of [[a,ca],[b,cb]]){if(P[2]<-50)continue;const e=P.map((v,j)=>v-C.p[j]),l=Math.hypot(...e);add(i,P,r*1.06+mv,.008);add(i,e.map((v,j)=>cam.p[j]+v/l*900),(r*1.06+mv)/l*900,.008);}}
 TX||=tex(TW,TH*2,{near:1,data:null});sub(TX,TW,TH*2,TM);return TX;}
// o: rect in device pixels, cam = where we look from, reel, position on the strip
export function strip(R,t,o){const a=R.has(Math.floor(t))?Math.floor(t):null,n=R.n;let i0,i1,A,B;const f=Math.floor(t),g=o.wrap?(f+1)%n:Math.min(n-1,f+1);A=R.has(f);B=R.has(g);i0=f;i1=g;if(!A&&!B){const b=R.best(t);if(!b)return false;i0=i1=b[0];A=B=b[1];}else if(!A){A=B;i0=i1;}else if(!B||g===f){B=A;i1=i0;}
 const fa=R.frames[i0],fb=R.frames[i1],ca=along(R.o.cam,R.o.f0,fa),cb=along(R.o.cam,R.o.f0,fb),m=R.o,two=i0!==i1?1:0;let k=two?t-f:0;if(two&&o.step>0){k=clamp((k-.5)*(1+o.step*12)+.5);}else if(two)k=clamp((k-.5)*1.7+.5);
 const u={A,B,Ca:ca.p,Cb:cb.p,Ra:ca.R,Rb:cb.R,ta:ca.tx,tb:cb.tx,as:m.w/m.h,mixT:k,two,far:900,pk:[m.h/m.th,(m.dh-1)/m.th,m.dw/m.w,m.n0],vw:o.vw,Co:o.cam.p,Ro:o.cam.R,px:[o.w,o.h],ev:0,seed:o.seed,gr:o.gr,noise:o.noise,dim:o.dim??1,flash:o.flash||0,Tn:0,nb:0,ck:m.h/m.th,dn:[m.dw,m.dh],rad:o.rad||[.012,.02]};u.pk[0]=(m.dy+.5)/m.th;
 if(o.title){const T=o.title;Object.assign(u,{Tp:T.p,Tx:T.x,Ty:T.y,Tc:[...T.c,1],Tn:T.k??1,Td:T.d,txt:T.tex});}
 if(o.balls){const q=typeof o.balls==='function'?o.balls(fa,o.wrap&&i1<i0?fa+(R.frames[1]-R.frames[0]):fb):o.balls;u.nb=q.n;u.Sn=q.now;u.Sa=q.a;u.Sb=q.b;u.roll=q.roll||[0,1,0,0];u.shut=.27/Math.max(1,Math.abs(fb-fa));u.tile=tiles(q,o.cam,ca,cb,o.vw,u.shut);}
 use(P,u);tri();return true;}
