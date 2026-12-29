// a reel on the screen: two neighbouring frames are moved to where the camera stands right now and joined
import {CAM,TONE} from './glsl.js';import {prog,use,G,tex,sub,back,fbo2,kill2} from './gl.js';import {along,clamp,see} from './cam.js';import {MAX} from './balls.js';import * as pour from './pour.js';
// the screen is cut into patches. most of them have no ball near and get a short program, the rest get the long one
const TW=56,TH=30,TN=12;
const VT=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D tile;uniform float want;out vec2 q;
void main(){ivec2 c=ivec2(gl_InstanceID%${TW},gl_InstanceID/${TW});float has=want<0.?want:texelFetch(tile,c,0).r>0.?1.:0.;int v=gl_VertexID;ivec2 k=ivec2(v==1||v==2||v==4?1:0,v==2||v==4||v==5?1:0);q=vec2(c+k)/vec2(${TW},${TH});gl_Position=has==want?vec4(q*2.-1.,0,1):vec4(2,2,2,1);}`;
export const READ=`vec2 cu(vec2 u){return vec2((u.x-cr.x)*cr.y,u.y);}
float raw(sampler2D s,vec2 uv){uv=cu(uv);vec2 c=(floor(clamp(uv,vec2(.0005),vec2(.9995))*dn)+.5)/dn;return textureLod(s,vec2(c.x*pk.z,pk.x+c.y*pk.y),0.).r;}
float D2(float v){return v<.030?far:pk.w/(v*v);}
// the exact distance: the coarse map picks the tooth of the zigzag, the tooth gives the place on it
float Df(sampler2D s,vec2 uv){if(nf<.5)return D2(raw(s,uv));uv=cu(uv);vec2 c=(floor(clamp(uv,vec2(.0005),vec2(.9995))*dn)+.5)/dn;vec2 p=vec2(c.x*pk.z,pk.x+c.y*pk.y);vec3 w=textureLod(s,p,0.).rgb;float a=w.r;if(a<.030)return far;float t=textureLod(s,p+vec2(pk.z,0.),0.).r,x=a*nf,u=.5-.5*t,v=.5+.5*t,q1=round(x-u)+u,q2=round(x-v)+v,k1=abs(q1-x)*12.,k2=abs(q2-x)*12.;
 // where the zigzag turns, a second one a quarter of a tooth aside tells the slopes apart: it travels in the colour of the coarse map
 if(fq>.5&&a<.39){float z=(w.b-w.r)/.6;k1+=min(abs(abs(2.*fract(q1+.25)-1.)-z),.4)*7.;k2+=min(abs(abs(2.*fract(q2+.25)-1.)-z),.4)*7.;}
 float g=(k1<k2?q1:q2)/nf;if(abs(g-a)>.013)g=a;return pk.w/(g*g);}
// how far off the distance map can be out there
float tol(float D){return nf<.5?.020*D*sqrt(D/pk.w):.03+.0024*D*sqrt(D/pk.w);}
// the frame is smaller than the screen: read it with a cubic, not a smear
vec3 tx1(sampler2D s,float x,float y){return textureLod(s,vec2(clamp(x,.0004,.9996),clamp(y,.0007,.9993*ck)),0.).rgb;}
vec3 col(sampler2D s,vec2 uv){uv=cu(uv);vec2 T=vec2(textureSize(s,0)),p=vec2(clamp(uv.x,.0007,.9993),clamp(uv.y,.0012,.9988)*ck)*T,c=floor(p-.5)+.5,f=p-c;const float C=.62;
 vec2 w0=f*(-C+f*(2.*C-C*f)),w1=1.+f*f*(C-3.+(2.-C)*f),w2=f*(C+f*(3.-2.*C+(C-2.)*f)),w3=f*f*(C*f-C),w=w1+w2,a=(c-1.)/T,b=(c+w2/w)/T,e=(c+2.)/T;
 float k0=w.x*w0.y,k1=w0.x*w.y,k2=w.x*w.y,k3=w3.x*w.y,k4=w.x*w3.y;return max((tx1(s,b.x,a.y)*k0+tx1(s,a.x,b.y)*k1+tx1(s,b.x,b.y)*k2+tx1(s,e.x,b.y)*k3+tx1(s,b.x,e.y)*k4)/(k0+k1+k2+k3+k4),0.);}
// a frame ends somewhere: before its edge it leaves the place to the other one
float fade_(vec2 u){float x=cu(u).x,e=min(min(x,1.-x),min(u.y,1.-u.y));return e<0.?3.5-e*90.:3.5*(1.-smoothstep(0.,.045,e));}
// one guess at how far the surface is, corrected until the point really lands on this pixel
vec4 settle(sampler2D s,vec3 C,mat3 R,float tx,vec3 d,float D){vec2 uv;for(int i=0;i<3;i++){uv=seen(Co+d*D,C,R,tx,as);vec3 P=C+rayAt(uv,R,tx,as)*(i==2?Df(s,uv):D2(raw(s,uv)));D=length(P-Co);}
 uv=seen(Co+d*D,C,R,tx,as);vec3 P=C+rayAt(uv,R,tx,as)*Df(s,uv);vec3 l=(P-Co)*Ro;vec2 b=(l.xy/max(-l.z,1e-3)-vw.xy)/vw.zw*.5+.5;float ux=cu(uv).x,off=max(0.,max(max(-ux,ux-1.),max(-uv.y,uv.y-1.))*60.);return vec4(uv,length((b-q)*px)+off,D);}
`;
export const BASE=(geo)=>CAM+TONE+(geo?'layout(location=0) out vec4 o1;layout(location=1) out vec4 o2;':'out vec4 o;')+`
in vec2 q;uniform sampler2D A,B,Pl,txt;uniform vec3 Ca,Cb;uniform mat3 Ra,Rb;uniform float ta,tb,as,mixT,far,two,dim,flash,nf,fq,ck;uniform vec4 pk;uniform vec2 dn,rad,crA,crB,dof,gd;vec2 cr;
uniform vec3 Tp,Tx,Ty;uniform vec4 Tc;uniform float Tn,Td;
`+READ;
// every ball has a place now and in both frames next to it (the middle of the open shutter) and the way it went while the shutter was open: rows of a small table
const TABLE=`
uniform sampler2D tile,bt;uniform vec4 roll;uniform float mv_,halo,mir;uniform vec2 gw;float ring_,soft_;ivec4 kA,kB,kC;int who(int k){return (k<4?kA[k]:k<8?kB[k-4]:kC[k-8])-1;}
vec4 bN(int i){return texelFetch(bt,ivec2(i,0),0);}vec4 bA(int i){return texelFetch(bt,ivec2(i,1),0);}vec4 bB(int i){return texelFetch(bt,ivec2(i,2),0);}
vec3 mA(int i){return mv_>.5?texelFetch(bt,ivec2(i,3),0).xyz:vec3(0);}vec3 mB(int i){return mv_>.5?texelFetch(bt,ivec2(i,4),0).xyz:vec3(0);}
// does a ball stand on this line of sight in a frame, with the soft edge it left while the shutter was open. s: its place, mv: its way
bool on(vec4 s,vec3 mv,vec3 C,vec3 dd,float k,out float l,out vec3 h,out float w,out float mm){vec3 e=s.xyz-C;l=length(e);h=e/l;vec3 r=dd-h*dot(dd,h),m=(mv-h*dot(mv,h))/l;mm=dot(m,m);float t=mm>1e-8?clamp(dot(r,m)/mm,-.5,.5):0.;w=(s.w*(1.+(k-1.)*gw.x)+.75*(.3+.7*gw.x)*dof.x*abs(l-dof.y)/dof.y)/l+.0030*gw.y;ring_=0.;if(halo>0.){float n=length(r);ring_=n>w?1.:0.;soft_=dot(dd,h)>0.?1.-smoothstep(w,w+s.w*halo*1.3/l,n):0.;w+=s.w*halo*smoothstep(-.3,.1,r.z/max(n,1e-6))/l;}return dot(dd,h)>0.&&length(r-m*t)<w;}
// how much of the pixel a ball covers now: its edge is as soft as its way during the shutter and the lens make it
float edge(int i,vec3 d,out float t){vec4 s=bN(i);vec3 e=s.xyz-Co;float b=dot(e,d);t=1e9;if(b<.05)return 0.;vec3 u=d*b-e;float g=length(u),W=abs(dot(mix(mA(i),mB(i),mixT),u))/max(g,1e-4)+dof.x*abs(b-dof.y)/dof.y+b*2.*vw.z/px.x;t=b-sqrt(max(s.w*s.w-g*g,0.));return clamp((s.w-g)/W+.5,0.,1.);}
`;
const LOOP='for(int k_=0;k_<12;k_++)';
// where this point of the world was in the other frame, and how sure we are: the near surface wins over the far one behind it.  S: the ball's place in the frame we read, Z: its way
export const find=(n,S,Z,balls)=>`vec4 find${n}(sampler2D s,vec3 C,mat3 R,float tx,vec3 d){${n==='K'?'':`cr=cr${n};`}
 vec2 u0=seen(Co+d*40.,C,R,tx,as);float m=raw(s,u0),lo=m,hi=m;for(int i=0;i<4;i++){vec2 o=vec2(i<2?(i==0?-1.:1.):0.,i<2?0.:(i==2?-1.:1.))*rad;float v=raw(s,u0+o);lo=min(lo,v);hi=max(hi,v);}
 vec4 a=settle(s,C,R,tx,d,D2(hi));if(hi-lo>.012){vec4 b=settle(s,C,R,tx,d,D2(lo));bool ga=a.z<1.6,gb=b.z<1.6;a=(ga&&gb)?(a.w<b.w?a:b):ga?a:gb?b:(a.z<b.z?a:b);}
 // thin things far from the first guess: a rail by the lens, a mast behind the stand
 for(int i=0;i<2;i++){float e=i==0?gd.x:gd.y,v=D2(raw(s,seen(Co+d*e,C,R,tx,as)));if(abs(v-e)>e*.65)continue;vec4 b=settle(s,C,R,tx,d,v);if(b.z<1.6?(a.z>=1.6||b.w<a.w):b.z<a.z)a=b;}
`+(balls?` // a ball that has its own path is not part of the still world
 {vec2 g=1.5/dn;float n=raw(s,a.xy);vec2 at=a.xy;for(int i=0;i<4;i++){vec2 o=vec2(i<2?(i==0?-g.x:g.x):0.,i<2?0.:(i==2?-g.y:g.y));float v=raw(s,a.xy+o);if(v>n){n=v;at=a.xy+o;}}float Dn=Df(s,at);vec3 dd=rayAt(a.xy,R,tx,as);
  ${LOOP}{int i=who(k_);if(i<0)break;vec4 si=${S}(i);if(si.z<-50.)continue;/* it stands now where it stood then: the frame is right as it is */{vec3 e_=si.xyz-bN(i).xyz;/* unless the camera went aside: then the thin rim it left on the place behind it comes out */if(dot(e_,e_)<1.6e-4*si.w*si.w&&(mir<.5||dot(Co-C,Co-C)<3e-7))continue;}float l,w,mm;vec3 h;soft_=0.;bool on_=on(si,${Z}(i),C,dd,1.05,l,h,w,mm);if(soft_>0.&&Dn>l-si.w)a.z=max(a.z,8.*soft_*min(1.,9.*mixT*(1.-mixT)));if(on_&&Dn>l-si.w*1.4-.03-.014*l*sqrt(l/pk.w)&&(ring_<.5||Dn<l+.4)){
    // the stand repeats every seat: step along the row until the ball is out of the way
    // a ball on the ground hides only a thin rim more than it covers now: the place next to it, turned inwards, goes on without a seam
    if(mir>.5){vec3 r_=dd-h*dot(dd,h);float n_=length(r_),g_=min(2.*w-n_,.98);a=vec4(clamp(seen(C+(h*sqrt(1.-g_*g_)+r_/max(n_,1e-5)*g_)*40.,C,R,tx,as),vec2(.001),vec2(.999)),/* right at the edge it is as good as what lies outside, deeper the other frame knows better */1.7+9.*smoothstep(.02,.17,1.-n_/w),0.);a.w=D2(raw(s,a.xy));break;}
    w+=.5*sqrt(mm);vec3 k=dd*R;h=h*R;vec2 tc=h.xy/max(-h.z,1e-3),dt=k.xy/max(-k.z,1e-3)-tc;float W=w/sqrt(max(1.-w*w,.05))*sqrt(1.+dot(tc,tc))*1.05,q0=length(dt);vec2 uv=a.xy;if(q0<W){float sx=(dt.x<0.?-1.:1.)*(2.*sqrt(max(W*W-dt.y*dt.y,0.))-abs(dt.x));vec2 ub=clamp(vec2(.5+.5*(tc.x+sx)/tx,.5-.5*(tc.y+dt.y)/tx*as),vec2(.001),vec2(.999));
     vec3 Q=C+dd*D2(raw(s,ub)),T=abs(Q.x)<42.2?vec3(1,0,0):normalize(vec3(-Q.y,Q.x-sign(Q.x)*42.2,1e-4));vec3 l0=Q*R-C*R,l1=(Q+T*.52)*R-C*R;vec2 st=l1.xy/max(-l1.z,1e-3)-l0.xy/max(-l0.z,1e-3);float n1=max(length(st),1e-5);vec2 sd=st/n1;float bb=dot(dt,sd),rt=sqrt(max(bb*bb-q0*q0+W*W,0.)),s1=ceil((rt-bb)/n1),s2=ceil((rt+bb)/n1);uv=clamp(seen(Q+T*.52*(s1<s2?s1:-s2),C,R,tx,as),vec2(.001),vec2(.999));}
    a=vec4(uv,12.-1.5*min(q0/W,1.),D2(raw(s,uv)));break;}}}
`:'')+` return a;}
`;
const ball=(n,S,Z)=>`vec3 ball${n}(sampler2D s,vec3 C,mat3 R,float tx,vec3 P,int me,out float ok){cr=cr${n};vec4 n=bN(me),a=${S}(me);if(a.z<-50.){ok=0.;return vec3(0);}vec3 e=(P-n.xyz)*(a.w/n.w);float back=1.;if(roll.w>0.){float g=(a.x-n.x)/roll.w;vec3 k=roll.xyz;e=e*cos(g)+cross(k,e)*sin(g)+k*dot(k,e)*(1.-cos(g));back=smoothstep(.02,.30,dot(normalize(e),normalize(C-a.xyz)));}
 vec3 mv=${Z}(me),c0=a.xyz;float sh=.985-min(.14,.3*length(mv)/a.w);vec2 uv=seen(c0+e*sh,C,R,tx,as),uc=seen(c0+e*.62,C,R,tx,as);
 // what stood before it in that frame: another ball is known by its own path, the still world by the distance map
 vec3 pt=c0+e*sh-C;float X=length(pt),hid=0.;pt/=X;bool by=false;${LOOP}{int j=who(k_);if(j<0)break;if(j==me)continue;vec4 sj=${S}(j);if(sj.z<-50.)continue;vec3 mj=${Z}(j),g=sj.xyz-C;float b=dot(g,pt);if(b>0.&&b<X-.05){float q=length(g-pt*b),r=sj.w+.5*length(mj)+.004*b;hid=max(hid,smoothstep(r*1.07,r*1.01,q));by=by||q<r*1.35;}}
 float D=Df(s,uc),Y=length(c0+e*.62-C);bool tiny=by||a.w/Y/tx*dn.x<7.;ok=(cu(uv).x<0.||cu(uv).x>1.||uv.y<0.||uv.y>1.)?0.:(!tiny&&(D<Y-.8-tol(Y)||D>Y+1.6+tol(Y)))?.02:1.;ok*=(1.-.985*hid)*(back+.001);return col(s,uv);}
`;
const hide=(n,S,Z)=>`bool hide${n}(vec3 dd,vec3 C){${LOOP}{int i=who(k_);if(i<0)break;vec4 s=${S}(i);if(s.z<-50.)continue;float l,w,mm;vec3 h;if(on(s,${Z}(i),C,dd,1.09,l,h,w,mm))return true;}return false;}
`;
const TILE=`kA=kB=kC=ivec4(0);{ivec2 c=ivec2(clamp(q,0.,.9999)*vec2(${TW},${TH}));kA=ivec4(texelFetch(tile,c,0)*255.+.5);if(kA.w>0)kB=ivec4(texelFetch(tile,c+ivec2(0,${TH}),0)*255.+.5);if(kB.w>0)kC=ivec4(texelFetch(tile,c+ivec2(0,${2*TH}),0)*255.+.5);}
`;
// first pass: where this point of the world stood in both frames, which of them to believe, how far it is
// the rim of the bowl, known to the centimetre, seen from anywhere inside: over it there is only the sky and the masts, under it nothing lies further than the rim
export const BRIM=`uniform float brim;bool sky_,hid_=false;float Dr_,Dm_;
float rimT(vec3 C,vec3 d){float s=d.y<0.?-1.:1.,t=(s*103.2-C.y)/(abs(d.y)<1e-4?s*1e-4:d.y),x=C.x+d.x*t;if(abs(x)>42.2){vec2 o=vec2(C.x-sign(x)*42.2,C.y);float a=dot(d.xy,d.xy),b=dot(o,d.xy);t=(-b+sqrt(max(b*b-a*(dot(o,o)-103.2*103.2),0.)))/a;}return t;}
// how high the rim stands in a frame over this place of it
float rimY(vec2 u,vec3 C,mat3 R,float tx){vec3 k=rayAt(u,R,tx,as),P=C+k*rimT(C,k);return seen(vec3(P.xy,28.12),C,R,tx,as).y;}
// a mast is a cage of thin bars: it goes as one flat thing, with the sky between the bars. x: how far away, y: how many metres beside it
vec2 mast(vec3 C,vec3 d){float g=length(d.xy);vec2 r=vec2(0.,99.);for(int i=0;i<4;i++){vec2 m=vec2(i<2?90.:-90.,(i&1)==0?90.:-90.)-C.xy;float u=dot(m,d.xy)/(g*g),z=C.z+d.z*u,h=abs(m.x*d.y-m.y*d.x)/g-(z>41.?7.:3.6);if(u>0.&&z<56.&&h<r.y)r=vec2(u,h);}return r;}
void rim_(vec3 d){sky_=false;Dr_=1e9;Dm_=0.;if(brim<.5||Co.z>27.)return;Dr_=rimT(Co,d);sky_=Co.z+d.z*Dr_>28.12;if(sky_){vec2 m=mast(Co,d);if(m.y<0.)Dm_=m.x;}}
`;
export const OVERS=`uniform float shr;float over_(vec3 d){if(shr<.5||shd.w<=0.)return 0.;rim_(d);return Dr_>1e8?0.:clamp((Co.z+d.z*Dr_-28.12)/(Dr_*2.*vw.w/px.y)+.5,0.,1.);}
`;
export const OVER_=`void over(inout vec4 a,sampler2D s,vec3 C,mat3 R,float tx,vec3 d){if(brim<.5||Dr_>1e8)return;if(a.w<Dr_*.45&&a.z<1.6)return;
 // the sky: a frame that saw it close to its own rim, behind a mast or behind a ball leaves it to the other one, little by little
 if(sky_){/* how high over the edge this place is, in parts of the frame */float hv=(Co.z+d.z*Dr_-28.12)*as/(2.*tx*Dr_);/* seen from below, the seats of the last row stand over the edge */if(Dm_<=0.&&!hid_&&a.z<1.6&&abs(a.w-Dr_)<.13*Dr_&&raw(s,vec2(a.x,rimY(a.xy,C,R,tx)-max(hv,.0022)-.0008))>.030)return;
  float D=Dm_>0.?Dm_:far;vec2 u=seen(Co+d*D,C,R,tx,as);float y=rimY(u,C,R,tx)-.0026,z=4.*(1.-smoothstep(-.004,.030,y-u.y));/* as high over the edge as it is here: low down are the tops of the last row, higher up nothing but sky */u.y=min(u.y,y-min(hv,.0085));
  if(Dm_<=0.){z=max(z,8.*(1.-smoothstep(.2,5.,mast(C,rayAt(u,R,tx,as)).y)));if(max(max(raw(s,u),raw(s,u-vec2(0.,.005))),max(raw(s,u+vec2(.003,0.)),raw(s,u-vec2(.003,0.))))>.030)z=max(z,8.);}
  a=vec4(u,z,D);}
 else if(a.z<=9.){if(a.w>Dr_*1.08)a=settle(s,C,R,tx,d,Dr_);a.y=max(a.y,rimY(a.xy,C,R,tx)+.0006);}}
`;
const GEO=balls=>BASE(1)+BRIM+OVER_+(balls?TABLE:'')+find('A','bA','mA',balls)+find('B','bB','mB',balls)+`void main(){vec3 d=normalize(ray(q));${balls?TILE:''}
 // a frame always leaves a little room for the other one, which may see what is hidden in this one
 rim_(d);vec4 a=findA(A,Ca,Ra,ta,d);over(a,A,Ca,Ra,ta,d);vec4 b=a;cr=crA;float za=a.z+(two>.5?fade_(a.xy):0.),wa=(two>.5?1.-mixT*.998:1.)*exp(-min(za*za*.10,14.))+1e-8*(1.-mixT)+1e-9,wb=0.,D=a.w;
 if(two>.5){b=findB(B,Cb,Rb,tb,d);over(b,B,Cb,Rb,tb,d);cr=crB;float zb=b.z+fade_(b.xy);wb=(.002+.998*mixT)*exp(-min(zb*zb*.10,14.))+1e-8*mixT+1e-9;D=(a.w*wa+b.w*wb)/(wa+wb);}
 o1=vec4(a.xy-seen(Co+d*40.,Ca,Ra,ta,as),b.xy-seen(Co+d*40.,Cb,Rb,tb,as));o2=vec4(wb/(wa+wb),D,a.z<1.6&&(two<.5||b.z<1.6)?max(a.w,two>.5?b.w:0.):2e4,(wa>wb?a.z:b.z)>9.?1.:0.);}
`;
// second pass: over an edge the nearest answer is taken, elsewhere the answers are smooth
export const TAKE=`uniform sampler2D G1,G2;uniform vec2 gz;void take_(vec2 q,vec3 d,out vec4 g,out vec2 ua,out vec2 ub){ivec2 i=ivec2(clamp(q,0.,.9999)*gz);vec4 n=texelFetch(G2,i,0),t=textureLod(G1,q,0.),m=texelFetch(G1,i,0),j=abs(t-m);g=textureLod(G2,q,0.);/* a leap from one place to another is never smoothed: half way there is nothing */if(abs(g.y-n.y)>.012*n.y||abs(g.x-n.x)>.3||g.w>.004||max(max(j.x,j.y),max(j.z,j.w))>.006){g=n;t=m;}ua=seen(Co+d*40.,Ca,Ra,ta,as)+t.xy;ub=seen(Co+d*40.,Cb,Rb,tb,as)+t.zw;}
uniform vec4 frt;void take(vec3 d,out vec4 g,out vec2 ua,out vec2 ub){take_(q,d,g,ua,ub);if(frt.w>0.)g.x=smoothstep(-frt.w,frt.w,dot(q,frt.xy)-frt.z);}
// a lens darkens its corners. a place that comes from the corner of a frame gets the light of the place where it stands now
float vg_(vec2 u){vec2 c=u-.5;return log2(1.-.48*pow(clamp(c.x*c.x*3.3+c.y*c.y,0.,1.),1.1));}
// over the frame the corners are left open, see pipe/more_sky.py
float vo_(vec2 u){float y=u.y-.5;if(y<-.5)y*=clamp(1.-(-.5-y)*1.6,0.,1.);return vg_(vec2(u.x,y+.5));}
vec2 at_(){vec2 t=(vw.xy+(q*2.-1.)*vw.zw)/mix(ta,tb,mixT*two);return vec2(.5+.5*t.x,.5-.5*t.y*as);}
vec3 lens_(vec3 c,vec2 u){return c*exp2((.75-.78*clamp(c,0.,.9))*clamp(vo_(at_())-vg_(u),-1.,1.));}
bool sky2(vec3 d,out vec3 c){if(!above(d,c))return false;vec3 l=d*Ru;vec2 t=l.xy/-l.z/upr.x;c*=exp2((.75-.78*clamp(c,0.,.9))*clamp(vo_(at_())-vo_(vec2(.5+.5*t.x,.5-.5*t.y*as)),-1.,1.));return true;}
vec3 cA(vec2 u){cr=crA;return lens_(col(A,u),u);}vec3 cB(vec2 u){cr=crB;return lens_(col(B,u),u);}
vec3 join(float m,vec2 ua,vec2 ub){return m<.004?cA(ua):m>.996?cB(ub):mix(cA(ua),cB(ub),m);}
`;
// along the rim the sky and the stand are both read, each on its own side, and the pixel gets as much of them as it covers
export const EDGE=`bool rimline(vec3 d,out vec4 g,out vec3 c){if(brim<.5)return false;rim_(d);if(Dr_>1e8)return false;float h=(Co.z+d.z*Dr_-28.12)/(Dr_*2.*vw.w/px.y);if(abs(h)>3.)return false;
 vec4 s,t;vec2 a,b,e,f;take_(q+vec2(0.,max(0.,2.6-h)/px.y),d,s,a,b);take_(q-vec2(0.,max(0.,2.6+h)/px.y),d,t,e,f);if(min(s.y,t.y)<Dr_*.45||s.w>.5||t.w>.5||(Dm_<=0.&&s.y<Dr_*1.2))return false;
 a.y=min(a.y,rimY(a,Ca,Ra,ta)-.0020);b.y=min(b.y,rimY(b,Cb,Rb,tb)-.0020);e.y=max(e.y,rimY(e,Ca,Ra,ta)+.0006);f.y=max(f.y,rimY(f,Cb,Rb,tb)+.0006);
 float k=clamp(h+.5,0.,1.);c=mix(join(t.x,e,f),join(s.x,a,b),k);g=k>.5?s:t;return true;}
`;
const WORDS=` c=shade(look(c,q),q,over_(d));
 // titles that stand in the scene
 if(Tn>.0){vec3 n=cross(Tx,Ty);float t=dot(Tp-Co,n)/dot(d,n);if(t>0.){vec3 P=Co+d*t-Tp;vec2 u=vec2(dot(P,Tx)/dot(Tx,Tx),dot(P,Ty)/dot(Ty,Ty));if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.){float k=texture(txt,vec2(u.x,1.-u.y)).a*Tn;float open=smoothstep(Td*.985,Td*1.0+.001,D);c=mix(c,Tc.rgb,k*open);}}}
 c*=dim;o=vec4(grain(c+flash,gl_FragCoord.xy),1);}
`;
// balls: with things that fly;  still: one camera for the whole reel and a picture of the place with nothing flying
const CROWN=`float crown(sampler2D s,vec3 C,mat3 R,float tx,vec3 P,out vec3 c){vec2 uv=seen(P,C,R,tx,as),g=1.3/dn;float Y=length(P-C)+.35,m=0.;for(int i=0;i<9;i++){vec2 o=vec2(i%3-1,i/3-1)*g;m+=step(D2(raw(s,uv+o)),Y);}c=col(s,uv);return clamp(m/4.5,0.,1.);}
`;
// the still place comes from one long exposure, sharper than the film. the frames bring what moves: where a frame differs from it by more than light, the frame is right,
// where only the light has changed, the long exposure takes the light of the frame
const PLACE=`uniform float hq;
vec3 low_(sampler2D s,vec2 u,vec2 h,float l){u=cu(u);u.y*=ck;return .25*(textureLod(s,u+h,l).rgb+textureLod(s,u-h,l).rgb+textureLod(s,u+vec2(h.x,-h.y),l).rgb+textureLod(s,u+vec2(-h.x,h.y),l).rgb);}
vec3 place(sampler2D s,vec2 u,vec3 e,vec3 le,vec2 h){vec3 x=col(s,u);if(hq<.5)return x;vec3 l=low_(s,u,h,0.),f=abs(l-le);float w=smoothstep(.05,.12,max(f.r,max(f.g,f.b)));return mix(clamp(e*(l+.03)/(le+.03),0.,1.),x,w);}
`;
const FS=(balls,still)=>BASE(0)+(still?'float over_(vec3 d){return 0.;}':'')+(balls?'uniform sampler2D Ev;uniform float hasE;\n'+TABLE+(still?'':CROWN)+ball('A','bA','mA')+ball('B','bB','mB'):'')+(still?PLACE+(balls?hide('A','bA','mA')+hide('B','bB','mB'):''):TAKE+BRIM+EDGE+OVERS)+`void main(){cr=crA;vec3 d=normalize(ray(q));
`+(balls?` int me=-1,m2=-1;float tm=1e9,t2=1e9,km=0.,k2=0.;${TILE} ${LOOP}{int i=who(k_);if(i<0)break;float t,k=edge(i,d,t);if(k<=0.)continue;if(t<tm){t2=tm;m2=me;k2=km;tm=t;me=i;km=k;}else if(t<t2){t2=t;m2=i;k2=k;}}
`:'')+(still?` // the same point of the place is at the same spot of every frame; where a ball hid it, the clean picture knows it
 vec4 a=settle(Pl,Ca,Ra,ta,d,D2(raw(Pl,seen(Co+d*40.,Ca,Ra,ta,as))));float D=a.w,Z=a.z<1.6?a.w:2e4;vec3 c,x,y;
`+(balls?` vec3 dd=rayAt(a.xy,Ra,ta,as);bool ha=hideA(dd,Ca),hb=two>.5&&hideB(dd,Ca);vec3 e=ha||hb||hq>.5?col(Pl,a.xy):vec3(0),le=vec3(0);vec2 h_=1.6/vec2(textureSize(A,0));if(hq>.5)le=low_(Pl,a.xy,h_,1.);x=ha?e:place(A,a.xy,e,le,h_);y=two<.5?x:hb?e:place(B,a.xy,e,le,h_);
`:` vec3 e=vec3(0),le=e;vec2 h_=1.6/vec2(textureSize(A,0));if(hq>.5){e=col(Pl,a.xy);le=low_(Pl,a.xy,h_,1.);}x=place(A,a.xy,e,le,h_);y=two<.5?x:place(B,a.xy,e,le,h_);
`)+` c=mix(x,y,mixT);
 {vec3 s;vec2 u_=seen(Co+d*far,Ca,Ra,ta,as);if(u_.y<.05&&above(d,s)){c=mix(s,c,smoothstep(.004,.045,u_.y));if(u_.y<.03){D=far;Z=2e4;}}}
`:` vec4 g;vec2 ua,ub;vec3 c;if(!rimline(d,g,c)){take(d,g,ua,ub);c=join(g.x,ua,ub);}float D=g.y,Z=g.z;{vec3 s;float y_=min(seen(Co+d*far,Ca,Ra,ta,as).y,two>.5?seen(Co+d*far,Cb,Rb,tb,as).y:1.);if(y_<.05&&sky2(d,s)){c=mix(s,c,smoothstep(.004,.045,y_));if(y_<.03){D=far;Z=2e4;}}}
`)+(balls?` // something of the still world stands before the ball only if both frames say so. the one behind shows through the soft edge of the first
 for(int l=0;l<2;l++){int j=l==0?m2:me;float tj=l==0?t2:tm,k=l==0?k2:km;if(j<0||(l==0&&km>=1.))continue;if(Z<tj-.15-tol(tj))continue;
  vec4 s=bN(j);vec3 e=s.xyz-Co,u=d*dot(e,d)-e;float g=length(u);vec3 P=g>s.w*.998?s.xyz+u/g*s.w*.998:Co+d*tj;float ka,kb=0.;vec3 x=ballA(A,Ca,Ra,ta,P,j,ka),y=x;if(two>.5)y=ballB(B,Cb,Rb,tb,P,j,kb);ka=ka*(1.-mixT)+1e-5;kb=kb*mixT+1e-6*two;vec3 z=(x*ka+y*kb)/(ka+kb);
  // a chrome ball that bigger ones hid in both frames: a mirror still knows what it looks at
  float un=roll.w>0.?0.:1.-smoothstep(.03,.30,ka+kb);if(un>0.){if(hasE>.5){vec3 r=reflect(d,normalize(P-s.xyz));z=mix(z,textureLod(Ev,vec2(atan(r.x,-r.y)/6.2831853+.5,.5-asin(clamp(r.z,-1.,1.))/3.1415927),max(0.,log2(float(textureSize(Ev,0).x)*.70*vw.z*length(e)/(s.w*px.x)/max(.10,-dot(normalize(P-s.xyz),d))))).rgb,un);}else k*=1.-un;}
  c=mix(c,z,k*k*(3.-2.*k));if(k>.5)D=tj;}
`+(still?'':` // water that jumps off the wet ball goes with the ball, not with the stand behind it. a place both frames hid behind them is taken from beside the ball as it was filmed
 if(halo>0.){float fill=g.w>.5?1.:0.;vec4 n=bN(0);vec3 e=n.xyz-Co;float b=dot(e,d);vec3 u=d*b-e;float r=length(u)/n.w,k=smoothstep(.985,1.005,r);if(b>.05&&k>0.&&r<1.08+halo*1.1){fill*=k;k*=(1.-smoothstep(1.+halo*.7,1.+halo,r))*smoothstep(-.3,-.1,u.z/(r*n.w));vec3 x,y;cr=crA;float ka=max(crown(A,Ca,Ra,ta,bA(0).xyz+u,x)*k,fill)*(1.-mixT);cr=crB;float kb=two>.5?max(crown(B,Cb,Rb,tb,bB(0).xyz+u,y)*k,fill)*mixT:0.;if(two<.5){ka/=max(1.-mixT,1e-3);y=x;}c=c*(1.-ka-kb)+x*ka+y*kb;}}
`)+``:'')+WORDS;
let P;export const build=()=>{P={s0:prog(FS(0,1),'',VT),s1:prog(FS(1,1),'',VT),g0:prog(GEO(0),'',VT),g1:prog(GEO(1),'',VT),n0:prog(FS(0,0),'',VT),n1:prog(FS(1,0),'',VT)};pour.build(find);};
export const programs=()=>({...P,...pour.programs()});
export const heat=()=>[...['n0','n1'].map(k=>()=>{use(P[k],{});patches();}),...['g0','g1'].map(k=>()=>{const f=fbo2(8,8);start_(f);use(P[k],{});patches();back();kill2(f);})];
// the half-size sheet for the first pass
let GX;export function sheet(w,h){const a=Math.max(8,Math.ceil(w/2)),b=Math.max(8,Math.ceil(h/2));if(!GX||GX.w!==a||GX.h!==b){if(GX)kill2(GX);GX=fbo2(a,b);}return GX;}
export const start_=x=>{const gl=G();gl.disable(gl.SCISSOR_TEST);gl.bindFramebuffer(gl.FRAMEBUFFER,x.f);gl.viewport(0,0,x.w,x.h);};
// a coarse map of the screen: up to twelve balls for each patch of it, the biggest first
const TM=new Uint8Array(TW*TH*3*4),TC=new Uint8Array(TW*TH),BT=new Float32Array(MAX*20);let TX,BX;
function table(q){BT.set(q.now.subarray(0,q.n*4),0);BT.set(q.a.subarray(0,q.n*4),MAX*4);BT.set(q.b.subarray(0,q.n*4),MAX*8);if(q.ma){BT.set(q.ma.subarray(0,q.n*4),MAX*12);BT.set(q.mb.subarray(0,q.n*4),MAX*16);}else BT.fill(0,MAX*12);BX||=tex(MAX,5,{near:1,fmt:[G().RGBA32F,G().RGBA,G().FLOAT],data:null});sub(BX,MAX,5,BT);return BX;}
function tiles(q,cam,ca,cb,vw){TM.fill(0);TC.fill(0);const put=(i,x,y,rx,ry)=>{const a=Math.max(0,Math.floor((x-rx)*TW)),b=Math.min(TW-1,Math.floor((x+rx)*TW)),c=Math.max(0,Math.floor((y-ry)*TH)),d=Math.min(TH-1,Math.floor((y+ry)*TH));for(let v=c;v<=d;v++)for(let u=a;u<=b;u++){const k=v*TW+u,n=TC[k];if(n>=TN)continue;const at=j=>((j>>2)*TW*TH+k)*4+(j&3);if(n&&TM[at(n-1)]===i+1)continue;TM[at(n)]=i+1;TC[k]=n+1;}};
 const add=(i,P,r,m)=>{const s=see(cam,P),z=s[2];if(z<.05)return;const g=Math.sqrt(1+s[0]*s[0]+s[1]*s[1]),w=(Math.min(3,r/Math.max(.05,z-r))*g*1.12+m);put(i,(s[0]-vw[0])/vw[2]*.5+.5,(s[1]-vw[1])/vw[3]*.5+.5,w/vw[2]*.5,w/vw[3]*.5);};
 for(let i=0;i<q.n;i++){const g=(L)=>[L[i*4],L[i*4+1],L[i*4+2]],r=q.now[i*4+3];add(i,g(q.now),r,.004);const a=g(q.a),b=g(q.b),len=m=>m?Math.hypot(m[i*4],m[i*4+1],m[i*4+2]):0;for(const [P,C,mv] of [[a,ca,len(q.ma)],[b,cb,len(q.mb)]]){if(P[2]<-50)continue;const e=P.map((v,j)=>v-C.p[j]),l=Math.hypot(...e);add(i,P,r*1.06+mv,.008);add(i,e.map((v,j)=>cam.p[j]+v/l*900),(r*1.06+mv)/l*900,.008);}}
 TX||=tex(TW,TH*3,{near:1,data:null});sub(TX,TW,TH*3,TM);return TX;}
const patches=()=>G().drawArraysInstanced(G().TRIANGLES,0,6,TW*TH);
// o: rect in device pixels, cam = where we look from, reel, position on the strip
// a reel by itself: which of its frames is nearest to a film time, and how its picture is laid out
// narrow prints keep a part of the width: one part for the whole reel, or each frame its own
const win=(m,i)=>{const c=m.crs?m.crs[i]:m.cr;return c?[c[0],1/(c[1]-c[0])]:[0,1];};
export function third(R,f){if(!R||!R.on)return null;const t=R.at(f),i=Math.round(t);R.want(i,1);const x=R.has(i)||(R.best(t)||[])[1];if(!x)return null;const k=R.has(i)?i:R.best(t)[0],m=R.o,c=along(m.cam,m.f0,R.frames[k]);if(Math.abs(R.frames[k]-f)>9)return null;return {K:x,CK:c.p,RK:c.R,tK:c.tx,pkK:[(m.dy+.5)/m.th,(m.dh-1)/m.th,m.dw/(m.cw||m.w),m.n0],dnK:[m.dw,m.dh],nfK:m.fine||0,fqK:m.fq||0,ckK:m.h/m.th,crK:win(m,k)};}
const Z4=[0,0,0,0],O3=[1,1,1,0],I9=new Float32Array([1,0,0,0,1,0,0,0,1]);
export function strip(R,t,o){const n=R.n;let i0,i1,A,B;const f=Math.floor(t),g=o.wrap?(f+1)%n:Math.min(n-1,f+1);A=R.has(f);B=R.has(g);i0=f;i1=g;if(!A&&!B){const b=R.best(t);if(!b||(!R.done&&!R.here(f)&&Math.abs(b[0]-t)>2.5))return false;i0=i1=b[0];A=B=b[1];}else if(!A){A=B;i0=i1;}else if(!B||g===f){B=A;i1=i0;}
 let two=i0!==i1?1:0,k=two?t-f:0;if(two&&o.step>0){k=clamp((k-.5)*(1+o.step*12)+.5);}else if(two)k=clamp((k-.5)*1.7+.5);
 // while the light itself changes, a frame has nothing to lend to the next one
 /* solo 2: only where the film stands on a frame that was shot */if(two&&o.solo&&(k<=0||k>=1)&&(o.solo!==2||Math.abs(t-Math.round(t))<.03)){if(k>=1){A=B;i0=i1;}else{B=A;i1=i0;}two=k=0;}
 const fa=R.frames[i0],fb=R.frames[i1],ca=along(R.o.cam,R.o.f0,fa),cb=along(R.o.cam,R.o.f0,fb),m=R.o;
 const u={A,B,Ca:ca.p,Cb:cb.p,Ra:ca.R,Rb:cb.R,ta:ca.tx,tb:cb.tx,as:m.w/m.h,mixT:k,two,far:900,pk:[m.h/m.th,(m.dh-1)/m.th,m.dw/(m.cw||m.w),m.n0],vw:o.vw,Co:o.cam.p,Ro:o.cam.R,px:[o.w,o.h],ev:0,seed:o.seed,gr:o.gr,noise:o.noise,dim:o.dim??1,shd:o.shd||Z4,shc:o.shc||O3,shr:o.shr||0,upr:o.upr||Z4,Up:o.Up||null,Ru:o.Ru||I9,frt:o.frt||Z4,lk:o.lk||[0,1,1,0],lw:o.lw||0,flash:o.flash||0,Tn:0,dof:o.dof||[0,1],ck:m.h/m.th,dn:[m.dw,m.dh],nf:m.fine||0,fq:m.fq||0,crA:win(m,i0),crB:win(m,i1),rad:o.rad||[.012,.02],gd:o.gd||[9,150],brim:o.brim?1:0,want:-1};u.pk[0]=(m.dy+.5)/m.th;
 if(o.title){const T=o.title;Object.assign(u,{Tp:T.p,Tx:T.x,Ty:T.y,Tc:[...T.c,1],Tn:T.k??1,Td:T.d,txt:T.tex});}
 if(o.pour!=null&&pour.ready(o.pour)&&pour.ready(fa)&&pour.ready(fb))return pour.draw(u,o.pour,fa,fb,R.name,o.clean,o.title,o.hand);
 let q=null;if(o.balls){q=o.balls(fa,o.wrap&&i1<i0?fa+(R.frames[1]-R.frames[0]):fb,two?undefined:fa,m.blur||0);if(!q.n)q=null;}
 if(q){u.bt=table(q);u.mv_=m.blur?1:0;u.roll=q.roll||[0,1,0,0];u.halo=q.halo||0;u.mir=q.mir||0;u.gw=q.gw||[1,1];u.tile=tiles(q,o.cam,ca,cb,o.vw);const e=pour.mirrored();u.hasE=e?1:0;if(e)u.Ev=e;}
 // two rounds over the patches: the ones with balls, then the rest
 const two_=(a,b)=>{if(q){u.want=1;use(b,u);patches();}u.want=q?0:-1;use(a,u);patches();};
 if(o.plate){u.Pl=o.plate;u.hq=m.hq?1:0;two_(P.s0,P.s1);return true;}
 const x=sheet(o.w,o.h);if(!o.same){start_(x);two_(P.g0,P.g1);back();}u.G1=x.a;u.G2=x.b;u.gz=[x.w,x.h];two_(P.n0,P.n1);return true;}
