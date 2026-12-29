// how a picture is made: light layers of a place, the throw of the lantern, mist, glow, film. One source for the page and for the lab
import {gl,program,U,use,bind,fbo,tex,target,full,FSV,kill,ready} from './gl.js';
export const W0=960,H0=540;                      // glow and mist always work at this size, whatever the window
export const CAM=`
struct Cam{ mat3 R; vec3 p; vec3 k; };
vec3 rayOf(Cam c,vec2 uv){ return c.R*vec3((uv.x-.5+c.k.y)*c.k.x,((.5-uv.y)*.5625+c.k.z)*c.k.x,-1.); }
vec3 seen(Cam c,vec3 Q){ vec3 q=(Q-c.p)*c.R; float z=max(-q.z,1e-3); vec2 a=q.xy/(z*c.k.x); return vec3(a.x+.5-c.k.y,.5-(a.y-c.k.z)/.5625,-q.z); }
// a distance is never an average of a near thing and what stands behind it; the border between them runs smoothly through the cells
float tell(sampler2D d,vec2 u,float gap){ vec2 n=vec2(textureSize(d,0)),p=u*n-.5,f=fract(p); ivec2 i=ivec2(floor(p)),m=ivec2(n)-1; vec4 V=vec4(texelFetch(d,clamp(i,ivec2(0),m),0).r,texelFetch(d,clamp(i+ivec2(1,0),ivec2(0),m),0).r,texelFetch(d,clamp(i+ivec2(0,1),ivec2(0),m),0).r,texelFetch(d,clamp(i+1,ivec2(0),m),0).r),w=vec4((1.-f.x)*(1.-f.y),f.x*(1.-f.y),(1.-f.x)*f.y,f.x*f.y); float lo=min(min(V.x,V.y),min(V.z,V.w)),hi=max(max(V.x,V.y),max(V.z,V.w)); if(gap>0.?hi-lo>gap:lo<hi*(1.+gap)){ vec4 k=step(V,vec4((lo+hi)*.5)); if(dot(k,w)<.5) k=1.-k; w*=k; } return dot(V,w)/dot(w,vec4(1.)); }
float tellG(sampler2D d,vec2 u,float gap){ vec2 n=vec2(textureSize(d,0)),p=u*n-.5,f=fract(p); ivec2 i=ivec2(floor(p)),m=ivec2(n)-1; vec4 V=vec4(texelFetch(d,clamp(i,ivec2(0),m),0).g,texelFetch(d,clamp(i+ivec2(1,0),ivec2(0),m),0).g,texelFetch(d,clamp(i+ivec2(0,1),ivec2(0),m),0).g,texelFetch(d,clamp(i+1,ivec2(0),m),0).g),w=vec4((1.-f.x)*(1.-f.y),f.x*(1.-f.y),(1.-f.x)*f.y,f.x*f.y); float lo=min(min(V.x,V.y),min(V.z,V.w)),hi=max(max(V.x,V.y),max(V.z,V.w)); if(gap>0.?hi-lo>gap:lo<hi*(1.+gap)){ vec4 k=step(V,vec4((lo+hi)*.5)); if(dot(k,w)<.5) k=1.-k; w*=k; } return dot(V,w)/dot(w,vec4(1.)); }
uniform vec3 uLC; uniform vec2 uFit,uOff;
vec2 plate(vec2 v){ return .5+(vec2(v.x,1.-v.y)-.5)*uFit+uOff; }
vec3 spun(vec3 Q,vec2 cs){ vec2 d=Q.xy-uLC.xy; if(cs.y==0.||dot(d,d)>1.05||Q.z<uLC.z+.02||Q.z>3.7) return Q; return vec3(uLC.xy+vec2(d.x*cs.x-d.y*cs.y,d.x*cs.y+d.y*cs.x),Q.z); }
`;
export const FILM=`
const mat3 IN=mat3(.544812080,.140419345,.088817138,.373797444,.754107783,.178859755,.081380964,.105396747,.732315427);
const mat3 M2=mat3(1.127100582,-.141329763,-.141329763,-.110606643,1.157823702,-.110606643,-.016493939,-.016493939,1.251936407);
const mat3 R2=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187);
vec3 film(vec3 c,vec2 uv){ vec2 g=(uv-.5)*vec2(1.,.5625); c=max(c,0.)*5.464161*(1.-.64*dot(g,g)); vec3 x=clamp((log2(max(IN*c,1e-10))+12.47393)/16.499999,0.,1.),x2=x*x,x4=x2*x2; vec3 y=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232;
 y=pow(max(y,0.),vec3(1.28)); float l=dot(y,vec3(.2126,.7152,.0722)); y=l+(y-l)*1.38; y=clamp(R2*pow(max(M2*y,0.),vec3(2.2)),0.,1.); return mix(y*12.92,1.055*pow(max(y,1e-9),vec3(1./2.4))-.055,step(.0031308,y)); }
`;
const LOG='vec3 lin(vec3 e){ return (exp2(e*15.230)-1.)/600.; } float lin(float e){ return (exp2(e*15.230)-1.)/600.; }';
const RUB=`
uniform sampler2D tRev,tMask; uniform vec3 uTk[6]; uniform vec4 uRevR;
// where the foil is gone: the bare ticket, seen from the café table
float rubbed(vec3 P,vec2 q,out vec3 r,out float e){ r=vec3(0.); e=0.; for(int j=0;j<2;j++){ vec3 d=P-uTk[j*3],X=uTk[j*3+1],Y=uTk[j*3+2]; vec2 a=vec2(dot(d,X),dot(d,Y)); if(a.x>0.&&a.x<1.&&a.y>0.&&a.y<1.&&abs(dot(d,normalize(cross(X,Y))))<.012){ vec2 b=vec2((a.x+float(j))*.5,a.y); float m=textureLod(tMask,b,0.).r; e=textureLod(tMask,b+vec2(.004,.008),0.).r-textureLod(tMask,b-vec2(.004,.008),0.).r; r=lin(textureLod(tRev,(q-uRevR.xy)/uRevR.zw,0.).rgb)*(1.-clamp(-e,0.,1.)*.45); e=clamp(e*1.1,-.55,.9); return smoothstep(.30,.62,m); } } return 0.; }
`;
// what the lantern throws and what stands on its drums
const THROW=`
uniform highp sampler2DArray tArt; uniform vec3 uLamp; uniform int uBeams; uniform mat3 uBm[4]; uniform vec4 uBh[4]; uniform vec3 uTh,uSw; uniform vec2 uTurn; uniform vec3 uLeak;
vec3 art(float U,float V,vec2 g,float sw){ vec3 s=vec3(0.); int n=sw>.0008?9:1; float gy=max(g.y,sw/float(n)); for(int i=0;i<n;i++){ float v=fract(V+(n>1?(float(i)+.5)/float(n)-.5:0.)*sw)*4.,k=floor(v),f=v-k,e=min(f,1.-f)/max(gy*4.,1e-5); vec3 a=textureGrad(tArt,vec3(U,1.-f,k),vec2(g.x,0.),vec2(0.,gy*4.)).rgb; if(e<.5){ float j=f<.5?1.:-1.; a=mix(textureGrad(tArt,vec3(U,f<.5?0.:1.,mod(k-j+4.,4.)),vec2(g.x,0.),vec2(0.,gy*4.)).rgb,a,.5+e); } s+=a; } return s/float(n); }
vec3 pick(float U,out float t,out float w){ float c=clamp(floor(U*3.),0.,2.); vec3 is=vec3(c<.5,abs(c-1.)<.5,c>1.5); t=dot(is,uTh); w=dot(is,uSw); return is; }
// at a point: three strips of the picture, each with its own turn
vec3 hurl(vec3 P,int i,vec2 px){ vec3 d=P-uLamp; mat3 B=uBm[i]; float z=dot(d,B[2]); if(z<=0.) return uLeak*uBh[i].y; vec2 p=vec2(dot(d,B[0]),dot(d,B[1])*1.5)/(max(z,1e-3)*uBh[i].x); float U=p.x*.5+.5,t,w; pick(U,t,w); t+=uBh[i].z; vec2 e2=clamp((1.-abs(p))/vec2(.012,.018),0.,1.); float f=fract(U*3.),e=e2.x*e2.y*clamp((.5-abs(f-.5))/.02,0.,1.); 
 vec3 s=e>0.?art(U,t+.125+p.y*.125,px,w):vec3(0.); return mix(uLeak,s,e)*uBh[i].y; }
float carry(vec3 P){ vec3 d=P-uLamp; return pow(clamp(dot(d,d)/70.,.3,8.),.8)*(P.z<3.7?smoothstep(1.04,1.16,length(P.xy-uLC.xy)):1.); }   // the machine does not light itself
vec3 drum(Cam c,vec2 uv,vec2 px){ vec3 o=c.p-uLC,d=rayOf(c,uv); vec2 q=uTurn; o=vec3(o.x*q.x+o.y*q.y,-o.x*q.y+o.y*q.x,o.z)/1.6; d=vec3(d.x*q.x+d.y*q.y,-d.x*q.y+d.y*q.x,d.z)/1.6; o.z-=.632; float A=dot(d.yz,d.yz),B=dot(o.yz,d.yz),D=max(B*B-A*(dot(o.yz,o.yz)-.062001),0.),t=(-B-sqrt(D))/A; vec3 h=o+d*t; float a=atan(h.z,-h.y)/6.2831853,i=clamp(floor(h.x/.2+.5),-1.,1.); vec3 is=vec3(i<-.5,abs(i)<.5,i>.5); float u=(h.x-i*.2)/.171+.5; return art((i+1.+clamp(u,0.,1.))/3.,dot(is,uTh)+.125+a,vec2(px.x,px.y/max(abs(dot(normalize(d).yz,h.yz))/.249,.12)),dot(is,uSw)); }
// how much of the picture one pixel covers, at distance z
vec2 fine(vec3 P,float z,float k){ return min(vec2(z*k*.00062)/max(length(P-uLamp),.5)*vec2(.9,.22),vec2(.02,.006)); }
float trust(float z,float e){ float r=(z-e)/(LOOSE); return exp(-r*r); }
float inside(vec2 e){ vec2 b=smoothstep(vec2(-.004),vec2(.004),e)*smoothstep(vec2(-.004),vec2(.004),1.-e); return b.x*b.y; }
float OK;
`;
// a still place is made of two pictures: the street, and the near thing before it, cut out with its soft edge. Each is bent to where the camera is now
const LAYER=`
uniform sampler2D tZ,t0,t1,t2,t3; uniform Cam uS,uT; uniform float uLod; uniform vec3 uG[4]; uniform int uN; uniform vec2 uSpunS; uniform vec4 uRc;
uniform vec4 uSignA,uSignB; uniform vec3 uWave;               // sign: centre+half width, right+half height; phase, amount, base
vec2 at(vec2 u){ return (u-uRc.xy)/uRc.zw; }
#define TX(t) lin(textureLod(t,at(q),uLod).rgb)
float pulse(vec3 P){ vec3 d=P-uSignA.xyz; float x=dot(d.xy,uSignB.xy),n=abs(dot(d.xy,vec2(-uSignB.y,uSignB.x))),on=smoothstep(.7,.4,n)*smoothstep(.5,.2,abs(x)-uSignA.w)*smoothstep(.5,.2,abs(d.z)-uSignB.w); float r=.5+.5*cos((x/uSignA.w*1.6-uWave.x)*3.14159); return 1.+uWave.y*mix(uWave.z,pow(r,3.)*2.2-.55,on); }
`;
const UNDER=`#define LOOSE .022*e+.004
${LOG}${THROW}${LAYER}
uniform sampler2D tNz;
#define ZP(u) (1./max(tell(tZ,at(u),-.10),1e-4))
vec3 lookFor(vec3 d,vec2 uv,vec2 cs,float z,out float ok,out float t){ vec3 e=vec3(uv,1.); vec2 q=clamp(uv,0.,1.); t=max(-dot(spun(uS.p+rayOf(uS,q)*z,cs)-uT.p,uT.R[2]),.02); for(int i=0;i<3;i++){ e=seen(uS,spun(uT.p+d*t,vec2(cs.x,-cs.y))); z=ZP(e.xy); if(i<2) t=max(-dot(spun(uS.p+rayOf(uS,e.xy)*z,cs)-uT.p,uT.R[2]),.02); } ok=trust(z,e.z)*inside(e.xy); return vec3(e.xy,z); }
// where a pixel of the moved camera lies in the still. What nobody has seen is taken from beside the thing that hid it
vec3 warpP(vec2 uv,vec2 cs,out float ok){ vec3 d=rayOf(uT,uv); vec2 q=clamp(uv,0.,1.); float n=1./max(textureLod(tNz,at(q),0.).r,1e-4),z0=ZP(q),o1,o2,t1,t2; vec3 a=lookFor(d,uv,cs,z0,o1,t1); if(o1>.3&&n>z0*.93){ ok=o1; return a; } vec3 b=lookFor(d,uv,cs,n,o2,t2); if(o2>.3&&(o1<=.3||t2<t1)){ ok=o2; return b; } if(o1>.3){ ok=o1; return a; } ok=0.; vec2 e=seen(uS,spun(uT.p+d*n,vec2(cs.x,-cs.y))).xy; return vec3(e,ZP(e)); }
uniform sampler2D tWhite,tF0; uniform vec4 uWa,uWb;
vec3 stage(vec2 uv,out float z,out vec3 P){ vec3 w=warpP(uv,uSpunS,OK); vec2 q=clamp(w.xy,0.,1.); z=w.z; P=uS.p+rayOf(uS,q)*z;
 vec3 c=TX(t0)*uG[0]; if(uN>1){ vec3 s=TX(t1)*uG[1]; if(uWave.y>0.) s*=pulse(P); if(uWa.x>=0.){ vec2 r=vec2(q.x,clamp(q.y,.003,.997)/3.); s*=dot(textureLod(tF0,r,0.).rgb,uWa.xyz)+dot(textureLod(tF0,r+vec2(0.,1./3.),0.).rgb,vec3(uWa.w,uWb.xy))+dot(textureLod(tF0,r+vec2(0.,2./3.),0.).rg,uWb.zw); } c+=s; }
 if(uN>2) c+=TX(t2)*uG[2];
 if(uBeams>0){ vec3 a=TX(tWhite),l=vec3(0.); float zs=1./max(tellG(tZ,at(q),-.06),1e-4); vec3 Q=uS.p+rayOf(uS,q)*zs; vec2 g=fine(Q,zs,uS.k.x); for(int i=0;i<uBeams;i++) l+=hurl(Q,i,g); c+=a*l*carry(Q); }   // thin things (wires, twigs) do not tear the picture
 return c; }
`;
const OVER=`#define LOOSE .022*e+.004
${LOG}
#define tRev tX
${RUB}${THROW}${LAYER}
uniform sampler2D tUnder,tAl,tSkin; uniform int uOv; uniform float uSkin; uniform vec4 uArm,uArmF,uArmM[2]; uniform vec2 uArmP;
// a point of the picture on the sheet of a ticket
vec3 flat_(vec2 q,vec3 P){ vec3 d=rayOf(uS,q); for(int j=0;j<2;j++){ vec3 X=uTk[j*3+1],Y=uTk[j*3+2],n=normalize(cross(X,Y)),Q=uS.p+d*(dot(uTk[j*3]-uS.p,n)/dot(d,n)); vec2 a=vec2(dot(Q-uTk[j*3],X),dot(Q-uTk[j*3],Y)); if(a.x>0.&&a.x<1.&&a.y>0.&&a.y<1.) return Q; } return P; }
// the near thing is one body: its distance is smooth, so it bends without ever tearing
uniform float uF0; vec3 bend(vec2 uv,vec2 cs){ vec3 d=rayOf(uT,uv),e=seen(uS,spun(uT.p+d*uF0,vec2(cs.x,-cs.y))); for(int i=0;i<4;i++){ float z=1./max(textureLod(tZ,at(e.xy),0.).r,1e-4),t=max(-dot(spun(uS.p+rayOf(uS,e.xy)*z,cs)-uT.p,uT.R[2]),.02); e=vec3(seen(uS,spun(uT.p+d*t,vec2(cs.x,-cs.y))).xy,z); } return e; }
// U: the street as it is already drawn; its fourth number is distance (low) or how sure the picture is
vec4 over(vec2 uv,vec4 U,bool low){ vec3 c=U.rgb; float ok=U.a; if(uOv==0) return U; vec2 b=at(uv);
 if(b.x>-.08&&b.y>-.08&&b.x<1.08&&b.y<1.08){ float k; vec3 w=bend(uv,uSpunS); vec2 q=w.xy,r=at(q); if((r.x>0.||uRc.x<.001)&&(r.y>0.||uRc.y<.001)&&(r.x<1.||uRc.x+uRc.z>.999)&&(r.y<1.||uRc.y+uRc.w>.999)){ float a=textureLod(tAl,r,uLod).r; if(a>.003){ vec3 P=uS.p+rayOf(uS,q)*w.z,n=TX(t0)*uG[0]; if(uN>1) n+=TX(t1)*uG[1]*(uWave.y>0.?pulse(P):1.); if(uN>2) n+=TX(t2)*uG[2]; if(uN>3) n+=TX(t3)*uG[3]; n*=a;
   if(uSkin>0.&&(k=lin(textureLod(tSkin,r,uLod).r))>.002) n+=k*uSkin*drum(uS,q,vec2(.0016,.0011));
   if(uRevR.z>0.){ vec3 v; float e,m=rubbed(flat_(q,P),q,v,e); n=mix(n*(1.+e*(1.-m)),v,m); }
   c=n+c*(1.-a); ok=low?mix(ok,w.z,a):max(ok,a); } } }
 if(uArm.z>0.){ vec2 k=vec2(1.,.5625),e=(seen(uS,spun(uT.p+rayOf(uT,uv)*uArmF.w,vec2(uSpunS.x,-uSpunS.y))).xy-uArmP)*k; float f=clamp(uArmF.x,0.,uArmF.y-1.),i=min(floor(f),uArmF.y-2.),al=0.; f-=i; vec3 p=vec3(0.); for(int j=0;j<2;j++){ vec2 a=((mat2(uArmM[j].xy,uArmM[j].zw)*e)/k+uArmP-uArm.xy)/uArm.zw; if(a.x>0.&&a.y>0.&&a.x<1.&&a.y<1.){ vec4 A=textureLod(tX,vec2((i+float(j)+a.x)/uArmF.y,a.y),0.); float w=(j==0?1.-f:f)*A.a; p+=lin(A.rgb)*w; al+=w; } } c=c*(1.-al)+p*uArmF.z; ok=low?mix(ok,uArmF.w,al):max(ok,al); }
 return vec4(c,ok); }
`;
// everything a moment of the film consists of: two neighbouring frames, both bent to where the camera is between them, lit by the lantern as it stands now
const FRAMES=`#define LOOSE .040*e+.010
${LOG}${RUB}${THROW}
#define ZZ(d,u) exp2(tell(d,u,.014)*9.8-2.)
#define Z1(d,u) exp2(textureLod(d,u,0.).r*9.8-2.)
#define Z2(d,u) exp2(tellG(d,u,.012)*9.8-2.)
uniform Cam uA,uB,uT,uV,uW; uniform sampler2D a0,a1,d0,d1,n0,n1,w0,w1,s0,s1; uniform vec4 uKa,uKb; uniform vec2 uCa,uCb,uSpin; uniform float uF,uBlur,uWh,uCo; 
float back(Cam S,vec2 e,float z,vec2 cs){ return max(-dot(spun(S.p+rayOf(S,e)*z,cs)-uT.p,uT.R[2]),.02); }
// along the ray of this pixel: how far the first thing is that this frame has seen
vec2 find(Cam S,sampler2D D,vec3 d,vec2 uv,vec2 cs,float z){ float t=back(S,uv,z,cs); vec3 e=vec3(uv,1.); for(int i=0;i<3;i++){ e=seen(S,spun(uT.p+d*t,vec2(cs.x,-cs.y))); z=ZZ(D,e.xy); if(i<2) t=back(S,e.xy,z,cs); } return vec2(t,trust(z,e.z)*inside(e.xy)); }
// the same for a near thing: walk from the lens outwards in short steps until the ray meets it
vec2 close(Cam S,sampler2D D,vec3 d,vec2 uv,vec2 cs,float n){ float t=back(S,uv,n,cs)*.97,l; vec3 e; for(int i=0;i<10;i++){ e=seen(S,spun(uT.p+d*t,vec2(cs.x,-cs.y))); l=ZZ(D,e.xy)-e.z; t+=clamp(l,-.3*t,.05*t); if(abs(l)<.002*t) break; } e=seen(S,spun(uT.p+d*t,vec2(cs.x,-cs.y))); return vec2(t,trust(ZZ(D,e.xy),e.z)*inside(e.xy)); }
float peep(sampler2D t,vec4 k,vec2 e){ e=(e-k.xy)/k.zw; if(e.x<=0.||e.y<=0.||e.x>=1.||e.y>=1.) return 0.; float m=textureLod(t,e,0.).r; return m*m*1.2; }
// A is the frame nearer in time: it says what stands where; B fills in what A could not see
float where(vec2 uv,vec3 d,out vec3 P,out vec3 a,out vec3 b,out vec2 see){ vec2 q=clamp(uv,0.,1.); 
 float z0=ZZ(d0,q),nn=Z1(n0,q),nf=exp2(textureLod(n0,q,0.).g*9.8-2.); vec2 A=find(uA,d0,d,uv,uCa,z0),C=vec2(0.); if(A.y<=.3||nn<z0*.93) C=close(uA,d0,d,uv,uCa,nn); if(nf<min(z0,nn)*.93){ vec2 F=close(uA,d0,d,uv,uCa,nf); if(F.y>.3&&(C.y<=.3||F.x<C.x)) C=F; } float t=1e6; if(A.y>.3) t=A.x; if(C.y>.3) t=min(t,C.x);   // a second look only where something nearer is about 
 if(t>9e5){ A=find(uB,d1,d,uv,uCb,ZZ(d1,q)); C=close(uB,d1,d,uv,uCb,Z1(n1,q)); if(A.y>.3) t=A.x; if(C.y>.3) t=min(t,C.x); if(t>9e5) t=A.x; }
 P=uT.p+d*t; a=seen(uA,spun(P,vec2(uCa.x,-uCa.y))); b=seen(uB,spun(P,vec2(uCb.x,-uCb.y))); see=vec2(trust(ZZ(d0,a.xy),a.z)*inside(a.xy),trust(ZZ(d1,b.xy),b.z)*inside(b.xy)); if(uCo>0.){ float ma=textureLod(d0,a.xy,0.).b,mb=textureLod(d1,b.xy,0.).b; see=max(see,.9*vec2(mb*step(.8*a.z,ZZ(d0,a.xy))*inside(a.xy),ma*step(.8*b.z,ZZ(d1,b.xy))*inside(b.xy))); see*=1.-uCo*vec2(ma,mb); } return t; }   // behind a token the distance is a guess: the other frame need not agree with it closely
#define BG(d,e,z) (ZZ(d,e)>.85*(z)&&textureLod(d,e,0.).b*uCo<.5)
#ifndef VIS
uniform sampler2D tVis;
vec3 stage(vec2 uv,out float z,out vec3 P){ vec3 d=rayOf(uT,uv),a,b; vec2 S; float t=z=where(uv,d,P,a,b,S),va=S.x,vb=S.y,f=smoothstep(0.,1.,uF);
 vec2 vs=max(smoothstep(.5,.96,textureLod(tVis,vec2(uv.x,1.-uv.y),0.).rg),.02);   // a frame fades out before the place it cannot see, so there is no edge
 if(max(va,vb)<.1&&(uCo<=0.||textureLod(d0,a.xy,0.).b<.5)){ vec2 D=normalize((b.xy-a.xy)*vec2(1.,.5625)+vec2(1e-6,0.))*vec2(.0022,.0039); for(int i=1;i<14;i++){ vec2 h=D*float(i); if(BG(d0,a.xy-h,a.z)){ a.xy-=h; va=1.; break; } if(BG(d1,b.xy+h,b.z)){ b.xy+=h; vb=1.; break; } if(BG(d0,a.xy+h,a.z)){ a.xy+=h; va=1.; break; } if(BG(d1,b.xy-h,b.z)){ b.xy-=h; vb=1.; break; } } }   // seen by neither: what lies beside it
 float k0=(1.-f)*va*vs.x+.0005,k1=max(f,.5*(1.-va))*vb*vs.y+.0001,w=0.; float ts=va>=.3||va>=vb?back(uA,a.xy,Z2(d0,a.xy),uCa):back(uB,b.xy,Z2(d1,b.xy),uCb); vec3 c=vec3(0.),Ps=uT.p+d*ts; float cy=carry(Ps); vec2 g=fine(Ps,ts,uT.k.x),m=vec2(0.); int n=1; OK=1.;
 if(uBlur>0.){ m=(uv-seen(uV,spun(P,uSpin)).xy)*uBlur; float l=length(m*vec2(1.,.5625)); m*=min(1.,.06/max(l,1e-5)); n=int(clamp(l*640.,1.,9.)); }
 for(int i=0;i<n;i++){ vec2 s=n>1?m*((float(i)+.5)/float(n)-.5):vec2(0.); float x=k0,y=k1; if(n>1){ x=k0*step(a.z*.9,Z1(d0,a.xy+s))+1e-5; y=k1*step(b.z*.9,Z1(d1,b.xy+s))+1e-5; }
  vec3 l=textureLod(a0,a.xy+s,0.).rgb*x+textureLod(a1,b.xy+s,0.).rgb*y; 
  if(uWh>0.){ vec3 h=textureLod(w0,a.xy+s,0.).rgb*x+textureLod(w1,b.xy+s,0.).rgb*y; if(max(h.r,max(h.g,h.b))>1e-5*(x+y)){ vec3 Q=n>1?uT.p+rayOf(uT,uv+s)*ts:Ps,r=vec3(0.); for(int j=0;j<uBeams;j++) r+=hurl(Q,j,g); l+=h*r*cy; } }
  if(uKa.z>0.){ float k=peep(s0,uKa,a.xy+s)*x+peep(s1,uKb,b.xy+s)*y; if(k>.002*(x+y)) l+=k*drum(uT,uv+s,vec2(.0016,.0011)); }
  c+=l; w+=x+y; }
 c/=w; if(uRevR.z>0.){ vec3 r; float e,k=rubbed(P,seen(uW,P).xy,r,e); c=mix(c*(1.+e*(1.-k)),r,k); }
 return c; }
#endif
`;
const V4='in vec2 v; out vec4 o;';
const VISF=`#define VIS
${CAM}${FRAMES}${V4} void main(){ vec3 P,a,b; vec2 s,u=vec2(v.x,1.-v.y); where(u,rayOf(uT,u),P,a,b,s); o=vec4(s,0.,1.); }`;
const LOWF=S=>`${CAM}${S}${V4} void main(){ float z; vec3 P; vec3 c=stage(vec2(v.x,1.-v.y),z,P); o=vec4(min(c,vec3(200.)),z); }`;
const SHAFT=`${CAM}
#define LOOSE .1
${THROW}${V4} uniform Cam uT; uniform sampler2D tLow; uniform float uMist; uniform vec2 uAir;
float drift(vec3 p){ p+=uAir.x*vec3(.07,.045,-.085); return (sin(p.x*2.1+2.*sin(p.y*1.3+p.z*.7))+sin(p.y*2.7+1.7*sin(p.z*1.9-p.x*.8))+.7*sin(p.z*4.3+1.5*sin(p.x*3.1+p.y*2.2))+.45*sin(p.x*7.1-p.y*5.3+2.*sin(p.z*6.1)))/3.15; }
void main(){ vec2 uv=vec2(v.x,1.-v.y); float z=min(textureLod(tLow,v,0.).a,24.); vec3 d=rayOf(uT,uv),s=vec3(0.); float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))),L=length(d); 
 vec3 m=uLamp-uT.p; float tm=dot(m,d)/dot(d,d); 
 for(int i=0;i<26;i++){ float t=(float(i)+n)/26.; t=t*t*z; vec3 P=uT.p+d*t,r=P-uLamp; float q=dot(r,r),k=2.*(float(i)+n)/26.*z/26.*L; vec3 l=vec3(0.); for(int j=0;j<uBeams;j++) l+=hurl(P,j,vec2(.03,.008))-uLeak*uBh[j].y; s+=l*k/(q+.6)*smoothstep(.55,1.6,q)*(1.+uAir.y*drift(P)); }
 o=vec4(max(s,0.)*uMist,1.); }`;
export const END=`uniform sampler2D tGlow,tShaft; vec3 finish(vec3 c,vec2 uv){ vec2 f=vec2(uv.x,1.-uv.y); c+=texture(tShaft,f).rgb; vec4 g=texture(tGlow,f); return film(c*.95+g.rgb*.05+max(g.a,0.)*vec3(1.,.30,.07)*.03,uv); }`;
const FINALF=`${CAM}${FRAMES}${FILM}${V4} ${END} void main(){ vec2 uv=plate(v); float z; vec3 P; vec3 c=stage(uv,z,P); o=vec4(finish(c,uv),OK); }`;
const UNDERF=`${CAM}${UNDER}${V4} void main(){ float z; vec3 P; vec3 c=stage(plate(v),z,P); o=vec4(min(c,vec3(200.)),OK); }`;
const OVERL=`${CAM}${OVER}${V4} void main(){ o=min(over(plate(v),texelFetch(tUnder,ivec2(gl_FragCoord.xy),0),true),vec4(200.,200.,200.,1e3)); }`;
const OVERF=`${CAM}${OVER}${FILM}${V4} ${END} void main(){ vec2 uv=plate(v); vec4 c=over(uv,texelFetch(tUnder,ivec2(gl_FragCoord.xy),0),false); o=vec4(finish(c.rgb,uv),c.a); }`;
// ---- small passes
const DOWN=`${V4} uniform sampler2D t; uniform vec2 uP; uniform float uCap; void main(){ vec3 c=vec3(0.); for(int j=0;j<2;j++) for(int i=0;i<2;i++) c+=min(texture(t,v+(vec2(i,j)-.5)*uP).rgb,vec3(uCap)); o=vec4(c*.25,1.); }`;
const FOGGED=`${V4} uniform sampler2D t,tShaft; void main(){ o=vec4(min(texture(t,v).rgb+texture(tShaft,v).rgb,vec3(60.)),1.); }`;   // the haze of the street itself is already in the pictures
const GAUSS=`${V4} uniform sampler2D t; uniform vec2 uD; uniform float uS; uniform int uR; void main(){ vec4 c=texture(t,v); float w=1.; for(int i=1;i<=uR;i++){ float x=float(i),g=exp(-x*x/(2.*uS*uS)); c+=(texture(t,v+uD*x)+texture(t,v-uD*x))*g; w+=2.*g; } o=c/w; }`;
const HALO=`${V4} uniform sampler2D t; uniform vec2 uP; void main(){ vec3 c=vec3(0.); for(int j=0;j<2;j++) for(int i=0;i<2;i++) c+=texture(t,v+(vec2(i,j)-.5)*uP).rgb; c=max(c*.25-1.2,0.); o=vec4(c,1.); }`;
const JOIN=`${V4} uniform sampler2D b1,b2,b3,b4,h; void main(){ vec3 r=texture(h,v).rgb; o=vec4(.45*texture(b1,v).rgb+.28*texture(b2,v).rgb+.17*texture(b3,v).rgb+.10*texture(b4,v).rgb,r.r+(r.g+r.b)*.0); }`;
// the nearest thing around, for the start of the search
const NEAR=`${V4} uniform sampler2D t; uniform float uWay; void main(){ ivec2 n=textureSize(t,0); vec2 p=v*vec2(n),h=vec2(n)/vec2(120.,68.); float m=1e6; for(int y=0;y<8;y++) for(int x=0;x<8;x++){ ivec2 i=ivec2(p+((vec2(x,y)+.5)/8.-.5)*h*3.); m=min(m,uWay*texelFetch(t,clamp(i,ivec2(0),n-1),0).r); } o=vec4(m*uWay,0.,0.,1.); }`;
// distance without its thin things: what the throw of the lantern goes by
const THIN=`${V4} uniform sampler2D t; uniform vec2 uD; uniform int uR; uniform float uM; void main(){ ivec2 n=textureSize(t,0)-1,p=ivec2(gl_FragCoord.xy),D=ivec2(uD); float m=texelFetch(t,p,0).r*uM; for(int i=1;i<=uR;i++) m=max(m,max(texelFetch(t,clamp(p+D*i,ivec2(0),n),0).r*uM,texelFetch(t,clamp(p-D*i,ivec2(0),n),0).r*uM)); o=vec4(m*uM,0.,0.,1.); }`;
const PACK=`${V4} uniform sampler2D a,b; void main(){ ivec2 p=ivec2(gl_FragCoord.xy); o=vec4(texelFetch(a,p,0).r,texelFetch(b,p,0).r,0.,1.); }`;
// the same with the tokens that were taken out: where they were, and the distance with them
const PACK4=`${V4} uniform sampler2D a,b,m,w; void main(){ ivec2 p=ivec2(gl_FragCoord.xy); o=vec4(texelFetch(a,p,0).r,texelFetch(b,p,0).r,texelFetch(m,p,0).r,texelFetch(w,p,0).r); }`;
// and the nearest thing further around, for things that rush past the lens
const WIDE=`${V4} uniform sampler2D t; void main(){ ivec2 n=textureSize(t,0)-1,p=ivec2(gl_FragCoord.xy); float a=texelFetch(t,p,0).r,m=a; for(int y=-4;y<=4;y++) for(int x=-7;x<=7;x++) m=min(m,texelFetch(t,clamp(p+ivec2(x,y),ivec2(0),n),0).r); o=vec4(a,m,0.,1.); }`;
// ---- planes of a decoded frame -> colour, or distance
const YUV=`out vec4 o; vec3 un(vec3 y){ y=clamp(y,0.,.988); vec3 x=.0490365*pow(y/(1.-y),vec3(1.1904762)); float m=max(x.r,max(x.g,x.b)); return m>2.?x*(2.-12.*log(1.-min((m-2.)/6.,.965)))/m:x; }
 uniform usampler2D y,u,w; uniform int uM; float g(usampler2D t,vec2 p){ vec2 q=p-.5,f=fract(q); ivec2 i=ivec2(floor(q)),m=textureSize(t,0)-1; float a=float(texelFetch(t,clamp(i,ivec2(0),m),0).r),b=float(texelFetch(t,clamp(i+ivec2(1,0),ivec2(0),m),0).r),c=float(texelFetch(t,clamp(i+ivec2(0,1),ivec2(0),m),0).r),d=float(texelFetch(t,clamp(i+1,ivec2(0),m),0).r); return mix(mix(a,b,f.x),mix(c,d,f.x),f.y); }
void main(){ ivec2 p=ivec2(gl_FragCoord.xy); float Y=float(texelFetch(y,p,0).r)/1023.; if(uM==1){ o=vec4(Y,0.,0.,1.); return; } vec2 h=(vec2(p)+.5)*.5; float b=(g(u,h)-512.)/1023.*1.8556,r=(g(w,h)-512.)/1023.*1.5748; vec3 c=vec3(Y+r,Y-(.2126*r+.0722*b)/.7152,Y+b); o=vec4(uM==2?un(c):clamp(c,0.,1.),1.); }`;
// ---- to the screen: place or move or both, shade under the words, a breath of dither against banding
const SEE=`uniform sampler2D a,b; uniform float uX;
vec3 see(vec2 p){ if(uX>=1.) return texture(b,p).rgb; vec4 q=texture(a,p); return uX<0.?q.rgb:mix(texture(b,p).rgb,q.rgb,(1.-uX)*q.a); }   // where the still has nothing to show, the film does
`;
const SOFT=`${V4}${SEE} void main(){ vec3 c=vec3(0.); vec2 h=vec2(1./480.,1./270.); for(int j=0;j<4;j++) for(int i=0;i<4;i++) c+=see(v+(vec2(i,j)-1.5)*.25*h); o=vec4(c/16.,1.); }`;
// to the screen. Under the words the lens lets go: the street there is a little out of focus and in shadow
const SHOW=`${V4}${SEE} uniform sampler2D tS1,tS2; uniform float uK; uniform vec4 uBx[4]; uniform vec4 uBk; uniform vec4 uBd; uniform vec4 uBs; uniform float uSeed; 
float h(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
void main(){ vec2 e=v-.5; float r=dot(e,e); vec3 c=see(v); if(r>.05){ vec2 s=e*(r-.05)*.0042; c.r=see(v+s).r; c.b=see(v-s).b; } 
 vec2 p=vec2(v.x,1.-v.y); float k=1.,w=0.; for(int i=0;i<4;i++) if(uBk[i]>0.){ vec2 d=max(abs(p-uBx[i].xy)-uBx[i].zw,0.)/(i<2?uBs.xy:uBs.zw); float q=max(1.-length(d),0.); q*=q*(3.-2.*q)*uBk[i]; k*=1.-uBd[i]*q; w=max(w,q); }
 if(w>.6) c=mix(c,mix(texture(tS1,v).rgb,texture(tS2,v).rgb,smoothstep(.85,1.,w)),smoothstep(.6,1.,w)*.8); c*=pow(k*uK,.4545); 
 vec2 f=gl_FragCoord.xy+uSeed; o=vec4(c+(h(f)+h(f+17.31)-1.)/255.,1.); }`;
export class Look{
  constructor(){ const p=(f,n)=>program(FSV,f,n); this.p={low:p(LOWF(UNDER),'street low'),olow:p(OVERL,'near low'),under:p(UNDERF,'street'),shaft:p(SHAFT,'shaft'),final:p(OVERF,'near and film'),flow:p(LOWF(FRAMES),'film low'),ffinal:p(FINALF,'film final'),vis:p(VISF,'who sees what'),down:p(DOWN,'down'),fogged:p(FOGGED,'fogged'),gauss:p(GAUSS,'gauss'),halo:p(HALO,'halo'),join:p(JOIN,'join'),near:p(NEAR,'near'),wide:p(WIDE,'wide'),thin:p(THIN,'thin'),pack:p(PACK,'pack'),pack4:p(PACK4,'pack4'),yuv:p(YUV,'yuv'),show:p(SHOW,'show'),soft:p(SOFT,'soft')};
    const m=(w,h,f='rgba16f')=>fbo(tex(w,h,{fmt:f})); this.b={low:m(W0,H0),low0:m(W0,H0),sh:m(480,270),sh2:m(480,270),d1:m(480,270),d2:m(240,135),d3:m(120,68),d4:m(60,34),x1:m(480,270),x2:m(240,135),x3:m(120,68),x4:m(60,34),fg:m(W0,H0),h:m(480,270),h2:m(480,270),glow:m(480,270),v0:m(240,135,'rg16f'),v1:m(240,135,'rg16f'),vis:m(240,135,'rg16f'),s0:m(480,270,'rgb10'),s1:m(480,270,'rgb10'),s2:m(480,270,'rgb10'),st:m(480,270,'rgb10')} }
  compiled(){ const e=gl.getExtension('KHR_parallel_shader_compile'); return !e||Object.values(this.p).every(o=>o.u||gl.getProgramParameter(o.p,e.COMPLETION_STATUS_KHR)) }
  pass(o,t,u){ target(t); if(!t) gl.viewport(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight); use(o); let n=0; const q={}; for(const k in u){ const x=u[k]; if(!o.u[k]) continue; if(x&&x.tex!==undefined){ bind(n,x.tex,x.arr?gl.TEXTURE_2D_ARRAY:gl.TEXTURE_2D); q[k]=n++ } else q[k]=x } U(o,q); full() }
  blur(src,tmp,dst,s,w,h){ const R=Math.ceil(s*2.6); this.pass(this.p.gauss,tmp,{t:T(src),uD:[1/w,0],uS:s,uR:R}); this.pass(this.p.gauss,dst,{t:T(tmp),uD:[0,1/h],uS:s,uR:R}) }
  // way 1: the texture grows with distance, -1: with nearness
  thin(src,out,way,R,more){ const w=out.w,h=out.h,k=w+'.'+h,t=(this.tm??={})[k]??=[fbo(tex(w,h,{fmt:'r16f'})),fbo(tex(w,h,{fmt:'r16f'}))]; const p=(a,b,d,m)=>this.pass(this.p.thin,b,{t:T(a),uD:d,uR:R,uM:m}); p(src,t[0],[1,0],way); p(t[0],t[1],[0,1],way); p(t[1],t[0],[1,0],-way); p(t[0],t[1],[0,1],-way); this.pass(more?this.p.pack4:this.p.pack,out,{a:T(src),b:T(t[1]),...more}); return out }
  // glow and shafts of a place, at a fixed size
  air(u,mist,near=null,low=this.p.low){ const p=this.p,b=this.b,q={uFit:[1,1],uOff:[0,0]}; gl.disable(gl.BLEND); if(low===p.flow){ this.pass(p.vis,b.v0,{...u,...q}); this.blur(b.v0,b.v1,b.vis,2.1,240,135); u={...u,tVis:T(b.vis)} } this.pass(low,near?b.low0:b.low,{...u,...q,uLod:u.uLodL||0}); if(near) this.pass(p.olow,b.low,{...near,...q,uLod:near.uLodL||0,tUnder:T(b.low0)});
    const dn=(s,d,w,h,c)=>this.pass(p.down,d,{t:T(s),uP:[1/w,1/h],uCap:c});
    if(u.uBeams>0&&mist>0){ this.pass(p.shaft,b.sh2,{...u,tLow:T(b.low),uMist:mist}); this.blur(b.sh2,b.x1,b.sh,2.6,480,270) } else { target(b.sh); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT) }
    this.pass(p.fogged,b.fg,{t:T(b.low),tShaft:T(b.sh)}); dn(b.fg,b.d1,W0,H0,60); this.pass(p.halo,b.h2,{t:T(b.fg),uP:[1/W0,1/H0]}); this.blur(b.h2,b.x1,b.h,1.6,480,270);
    this.blur(b.d1,b.x1,b.glow,.95,480,270); this.pass(p.down,b.x1,{t:T(b.glow),uP:[0,0],uCap:60}); // b1 kept in x1
    dn(b.x1,b.d2,480,270,60); this.blur(b.d2,b.x2,b.d2b??=fbo(tex(240,135,{fmt:'rgba16f'})),1.35,240,135); dn(b.d2b,b.d3,240,135,60); this.blur(b.d3,b.x3,b.d3b??=fbo(tex(120,68,{fmt:'rgba16f'})),2.3,120,68); dn(b.d3b,b.d4,120,68,60); this.blur(b.d4,b.x4,b.d4b??=fbo(tex(60,34,{fmt:'rgba16f'})),3.5,60,34);
    this.pass(p.join,b.glow,{b1:T(b.x1),b2:T(b.d2b),b3:T(b.d3b),b4:T(b.d4b),h:T(b.h)}) }
  screen(u,calm){ const b=this.b,p=this.p; if(calm){ this.pass(p.soft,b.s0,u); this.blur(b.s0,b.st,b.s1,1.15,480,270); this.blur(b.s1,b.st,b.s2,2.8,480,270) } this.pass(p.show,null,{...u,tS1:T(b.s1),tS2:T(b.s2)}) }
  place(u,out,by=this.p.final){ const b=this.b; this.pass(by,out,{...u,tGlow:T(b.glow),tShaft:T(b.sh),tVis:T(b.vis)}) }
}
export const T=f=>({tex:f.t||f}), A=t=>({tex:t,arr:1});
