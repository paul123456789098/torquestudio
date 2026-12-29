// the projector: path traced frames stay as they were shot, this turns them into a take you can steer.
// colour comes as 10 bit av1 in a log curve, next to it the depth of every key. between two keys the picture is moved, not faded:
// every pixel is found again in both neighbours through its depth, so time and the camera are continuous and the mouse can lean out of the path
const A=120,M=8,LG=Math.log2(1+A*M);
const VS=`#version 300 es
in vec2 a;out vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0.,1.);}`;
const HEAD=`#version 300 es
precision highp float;precision highp sampler2D;in vec2 v;out vec4 o;
uniform vec4 uFit;uniform vec2 uPx;uniform float uGain,uExp,uVig,uTime,uSat,uAlpha;uniform vec3 uWb,uLift;uniform vec2 uG0,uG1;uniform float uGm;uniform sampler2D uGrain;
const float LG=${LG.toFixed(6)};
// where inside a step a point is asked: another place every frame, so that the eye adds them up
float nz(){return fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))+uTime)-.5;}
vec3 lin(vec3 e){return (exp2(e*LG)-1.)/${A.toFixed(1)};}
// the frames are a little smaller than the screen: enlarge them the way a good printer does
vec3 cub(sampler2D c,vec2 t){vec2 S=vec2(textureSize(c,0)),p=t*S,a=floor(p-.5)+.5,f=p-a,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w=w1+w2,t0=(a-1.)/S,t3=(a+2.)/S,tm=(a+w2/w)/S;
  vec4 r=vec4(texture(c,tm).rgb,1.)*w.x*w.y+vec4(texture(c,vec2(tm.x,t0.y)).rgb,1.)*w.x*w0.y+vec4(texture(c,vec2(t0.x,tm.y)).rgb,1.)*w0.x*w.y+vec4(texture(c,vec2(t3.x,tm.y)).rgb,1.)*w3.x*w.y+vec4(texture(c,vec2(tm.x,t3.y)).rgb,1.)*w.x*w3.y;return max(r.rgb/r.a,0.);}
// print film: open toe, soft shoulder, highlights lose colour
vec3 film(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec3 srgb(vec3 c){return mix(c*12.92,1.055*pow(max(c,1e-6),vec3(1./2.4))-.055,step(.0031308,c));}
vec3 finish(vec3 L){
  vec2 q=(v-.5)*vec2(1.,uPx.y/uPx.x);float r=dot(q,q)*4.;L*=uExp*uWb;L*=1./((1.+uVig*r)*(1.+uVig*r));float y=dot(L,vec3(.3333));L=max(vec3(0.),y+(L-y)*uSat);
  vec3 P=srgb(film(L*.85));P=uLift+P*(1.-uLift);
  vec2 g=gl_FragCoord.xy/512.;vec3 n=mix(texture(uGrain,g+uG0).rgb,texture(uGrain,g*1.013+uG1).rgb,uGm)-.5;n=n*1.1+dot(n,vec3(.3333))*1.5;float l=dot(P,vec3(.3333));P+=n*uGain*(.30+1.25*sqrt(clamp(l*(1.-l)*4.,0.,1.)));
  return P;}
`;
// where every pixel of the wanted view stands in both neighbours. found at half the size of the screen: depth is coarser than that anyway
const GHEAD=`#version 300 es
precision highp float;precision highp sampler2D;in vec2 v;uniform vec4 uFit;uniform vec2 uPx;
`;
const GEO=`layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;
uniform sampler2D zA,zB;uniform mat3 aA,aB,pA;uniform vec3 bA,bB,eA;uniform vec4 uW;uniform float uT,uBlur,uAs;uniform vec2 uZ;
// find a pixel of the wanted view again in a key: walk its depth line from near to far until the surface is met.
// ok says how far the find can be trusted: next to an edge of depth the other key knows better
float dep(sampler2D z,vec2 q){return mix(uW.x,uW.y,texture(z,vec2(q.x,uW.z*clamp(1.-q.y,.0015,.9985))).r);}
vec2 back(sampler2D z,mat3 H,vec3 b,vec2 p,out float w,out float ok){vec3 a=H*vec3(p,1.);vec2 al=a.xy/a.z,d=al*b.z-b.xy;float R=uW.y-uW.x,n=clamp(ceil(length(d*uZ)*R*(uW.w>30.?.8:uW.w>15.?.6:.3)),1.,uW.w),w0=uW.y,g0=1e-4,s,c=-1.;w=-1.;
  for(float i=0.;i<=n;i++){float x=mix(uW.y,uW.x,i/n);s=dep(z,al+x*d);if(s>=x&&g0>0.){float y=i<.5?x:mix(w0,x,g0/(g0+s-x)),t=dep(z,al+y*d);if(abs(t-y)<.5*(w0-x)+.012*R){w=y;break;}/* the line went behind an edge: what it was looking for is further on */if(c<0.)c=y;}w0=x;g0=x-s;}
  if(w<0.)w=c<0.?uW.x:c;
  s=dep(z,al+w*d);w=mix(w,s,step(abs(s-w),.12*(uW.y-uW.x)));vec2 q=al+w*d,e=1.6/uZ,E=2.3/uZ;s=dep(z,q);float m=max(max(abs(dep(z,q+vec2(e.x,0.))-s),abs(dep(z,q-vec2(e.x,0.))-s)),max(abs(dep(z,q+vec2(0.,e.y))-s),abs(dep(z,q-vec2(0.,e.y))-s))),
    /* the blur of the lens carries the colour of an edge further than the edge itself */M=max(max(abs(dep(z,q+E)-s),abs(dep(z,q-E)-s)),max(abs(dep(z,q+vec2(E.x,-E.y))-s),abs(dep(z,q+vec2(-E.x,E.y))-s)));float L=length(d*vec2(1.,1./uAs))/.0011,e1=L*max(m*.7,M*.5),e2=L*abs(s-w)*1.5;e1*=e1;e2*=e2;/* near an edge the answer may be a little off; behind something it is somebody else's */ok=(1./(1.+e1*e1)+2e-3)*(1./(1.+e2*e2)+1e-4);
  vec2 r=max(-q,q-1.);ok*=exp(-max(0.,max(r.x,r.y))*400.);return q;}
#ifdef FLOW
uniform float uS,uDk;uniform mat3 hA,hB;uniform vec3 eAo,eBo;
// rows under the depth: where things go until the next key (1,2) and came from (3,4), told along their whole way; 5: what moves by itself
vec2 fl(sampler2D z,vec2 q,float r){vec2 t=vec2(q.x,(1.-clamp(q.y,.0015,.9985)+r)/6.);return vec2(texture(z,t).r-.5,texture(z,t+vec2(0.,1./6.)).r-.5)*2.*uS*vec2(1.,uAs);}
float own(sampler2D z,vec2 q){return step(.5,texture(z,vec2(q.x,(6.-clamp(q.y,.0015,.9985))/6.)).r);}
// p seen at this moment; tau: how far from the key; r: which rows; hint: what the other key says passes here. what stands still is done at once
void follow(sampler2D z,mat3 H,vec3 b,mat3 h,vec3 e,vec2 p,float tau,float r,vec2 hint,inout vec2 q0,inout float w,inout float ok){vec2 s1=fl(z,q0,r)*tau;if(dot(s1,s1)+dot(hint,hint)<4e-8)return;float bs=-1e9;vec2 best=q0,q=q0;float bw=w,bo=.002,ww=w,oo=ok;
  for(int c=0;c<3;c++){vec2 s=c==1?s1:hint;if(c==2&&dot(s-s1,s-s1)<4e-7)break;if(c>0){q=back(z,H,b,p-s,ww,oo);vec2 k=fl(z,q,r)*tau*own(z,q);if(dot(k-s,k-s)>1e-8)q=back(z,H,b,p-k,ww,oo);}
    vec2 f=fl(z,q,r)*tau*own(z,q);vec3 g=h*vec3(q,1.)+e*ww;float er=length((g.xy/g.z+f-p)*vec2(1.,1./uAs)),sc=ww/(uW.y-uW.x)*2.-min(er,.05)*220.+log(oo)*.05;if(sc>bs){bs=sc;best=q;bw=ww;bo=oo*exp(-er*er*6e4)+.002;}}
  q0=best;w=bw;ok=bo;}
#endif
#ifdef LEAF
uniform sampler2D iA,iB;uniform vec4 uLf[168];
float num(sampler2D s,vec2 q){return floor(texture(s,vec2(q.x,1.-q.y)).r*255.+.5);}
bool rim(sampler2D s,vec2 q){vec2 e=1.4/vec2(textureSize(s,0));return max(max(num(s,q+vec2(e.x,0.)),num(s,q-vec2(e.x,0.))),max(num(s,q+vec2(0.,e.y)),num(s,q-vec2(0.,e.y))))>.5;}
// a leaf that slides: where its point p stood in a key, how near it is (w) and how far it went since the last frame (g) are smooth functions laid for this very moment. n: its number
bool leaf(sampler2D s,int o,vec2 p,float n,out vec2 q,out float w,out vec2 g){vec4 c=uLf[o];vec2 u=(p-c.xy)*c.zw;if(max(abs(u.x),abs(u.y))>1.12)return false;vec3 m=vec3(1.,u),k=vec3(u.x*u.x,u.x*u.y,u.y*u.y);vec4 a=uLf[o+1],b=uLf[o+2],d=uLf[o+3];
  q=vec2(dot(a.xyz,m)+dot(vec3(a.w,b.xy),k),dot(vec3(b.zw,d.x),m)+dot(d.yzw,k));if(max(abs(q.x-.5),abs(q.y-.5))>.5||abs(num(s,q)-n)>.5)return false;vec4 e=uLf[o+4],h=uLf[o+5],i=uLf[o+6];w=dot(e.xyz,m)+dot(vec3(e.w,h.xy),k);g=vec2(dot(vec3(h.zw,i.x),m),dot(i.yzw,m));return true;}
#endif
// a key gives way softly towards its own border
float brd(vec2 q){vec2 m=min(q,1.-q);return smoothstep(-.004,.09,min(m.x,m.y))+1e-4;}
void main(){vec2 p=(v-.5)*uFit.xy+.5+uFit.zw;float wa,wb,va,vb;
#ifdef FLOW
  vec2 qa=back(zA,aA,bA,p,wa,va),qb=back(zB,aB,bB,p,wb,vb);/* asked where each key would have this point if nothing moved: the lens itself has gone on since */vec2 ha=-fl(zB,qb,3.)*uT,hb=-fl(zA,qa,1.)*(1.-uT);if(uT>.002&&uT<.998){follow(zA,aA,bA,hA,eAo,p,uT,1.,ha,qa,wa,va);follow(zB,aB,bB,hB,eBo,p,1.-uT,3.,hb,qb,wb,vb);}
#else
  vec2 qa=back(zA,aA,bA,p,wa,va),qb=back(zB,aB,bB,p,wb,vb);
#endif
  // how far this point went since the last frame: the shutter was open that long
  vec3 h=pA*vec3(qa,1.)+eA*wa;vec2 d=(p-h.xy/h.z)*uBlur;float near=-1.;
#ifdef FLOW
  d+=fl(zA,qa,1.)*own(zA,qa)*uDk*uBlur;
#endif
#ifdef LEAF
  /* what a leaf covers in a key, that key does not know */if(num(iA,qa)>.5)va=0.;if(num(iB,qb)>.5)vb=0.;/* a sight line that ran behind an edge has found nothing */float W=max(va>1.5e-4?wa:-1.,vb>1.5e-4?wb:-1.),best=-1.,ha=0.,hb=0.;vec2 la=p,lb=p,ld=vec2(0.);
  for(int j=0;j<12;j++){vec2 x,y,f,g;float n=float(j+1),w1=0.,w2=0.;bool a=leaf(iA,j*7,p,n,x,w1,f),b=leaf(iB,84+j*7,p,n,y,w2,g);/* close to a key only what that key shows itself counts */if(!a&&(!b||uT<.06)||!b&&uT>.94)continue;float w=a&&b?mix(w1,w2,uT):a?w1:w2;if(w<best)continue;best=w;ha=a?1.:0.;hb=b?1.:0.;la=a?x:y;lb=b?y:x;ld=a?f:g;}
  /* right beside a leaf its light rim is still in the colour */if(va>0.&&rim(iA,qa))va*=.02;if(vb>0.&&rim(iB,qb))vb*=.02;
  if(best>W-5e-5&&best>0.){qa=la;qb=lb;va=ha;vb=hb;d=ld*uBlur;near=best;}
#endif
  float ba=brd(qa),bb=brd(qb),A=(1.-uT)*va*ba+1e-9,B=uT*vb*bb+1e-9;/* where neither is sure all of them ask the nearer key, not each a different one */float T=mix(smoothstep(.40,.60,uT),B/(A+B),max(smoothstep(.01,.12,max(va*ba,vb*bb)),smoothstep(.85,.98,abs(A-B)/(A+B))));
#ifdef LEAF
  if(va<=0.&&vb>0.)T=1.;else if(vb<=0.&&va>0.)T=0.;if(near<0.&&max(va,vb)<=1.5e-4)near=min(wa,wb);
#endif
  if(near<0.)near=T<.5?wa:wb;
  o0=vec4(qa-p,qb-p);o1=vec4(uT<.002?0.:uT>.998?1.:T,d,near);}
`;
const PICK=`  // between the half size samples: smooth where the surface goes on, the nearer one at an edge
  ivec2 N=textureSize(g0,0)-1;vec2 t=v*vec2(N+1)-.5,f=fract(t);ivec2 i=ivec2(floor(t)),j=min(i+1,N);i=max(i,ivec2(0));vec4 a=texelFetch(g0,i,0),b=texelFetch(g0,ivec2(j.x,i.y),0),c=texelFetch(g0,ivec2(i.x,j.y),0),e=texelFetch(g0,j,0),r=max(max(a,b),max(c,e))-min(min(a,b),min(c,e));vec4 G,K;float edge=0.;
  if(max(max(r.x,r.y),max(r.z,r.w))<.0009){G=mix(mix(a,b,f.x),mix(c,e,f.x),f.y);K=mix(mix(texelFetch(g1,i,0),texelFetch(g1,ivec2(j.x,i.y),0),f.x),mix(texelFetch(g1,ivec2(i.x,j.y),0),texelFetch(g1,j,0),f.x),f.y);}
  else{ivec2 n=ivec2(f.x<.5?i.x:j.x,f.y<.5?i.y:j.y);G=texelFetch(g0,n,0);K=texelFetch(g1,n,0);edge=1.;}
`;
const WARP=`uniform sampler2D cA,cB,g0,g1;uniform float uMid;
vec3 tap(sampler2D c,vec2 q){return texture(c,vec2(q.x,1.-q.y)).rgb;}
// what stands in front of the lamp ring: at its outline the glare of the ring has eaten into the picture. seen from the other key the same point is often clean, and no paper is as bright as the lamp
// and behind it: where the ring runs is known, so of two keys that disagree about it the brighter one is right
uniform vec4 uPl;uniform mat3 uHp;uniform float uPk;/* grows from nothing at a key to all between two */uniform sampler2D zA,zB;uniform vec2 uDz;uniform mat3 rA,rB;uniform vec3 oA,oB;uniform float uKt;
// the wall and the ring as they stand in the wanted view, taken from whichever key has them free there
bool room(vec3 X,out vec3 c){vec3 u=rA*(X-oA),h=rB*(X-oB);vec2 s=u.xy/u.z,t=h.xy/h.z,k=abs(s-.5),l=abs(t-.5);float f=max(k.x,k.y)<.5&&mix(uDz.x,uDz.y,texture(zA,vec2(s.x,1.-s.y)).r)*u.z<1.05?1.-uKt:0.,g=max(l.x,l.y)<.5&&mix(uDz.x,uDz.y,texture(zB,vec2(t.x,1.-t.y)).r)*h.z<1.05?uKt:0.;if(f+g<1e-3)return false;c=(tap(cA,s)*f+tap(cB,t)*g)/(f+g);return true;}
float top3(vec3 c){return max(c.r,max(c.g,c.b));}
vec3 paper(vec3 a,vec3 b,float T,vec2 p,float w){vec3 c=mix(a,b,T);if(uPl.w<.5)return c;float x=top3(a),y=top3(b);vec3 q=uHp*vec3(p,1.);q.xy/=q.z;float e=abs(length(q.xy-vec2(0.,11.4))-10.6);
  if(w<dot(uPl.xyz,vec3(p,1.))*1.06){float D=smoothstep(.03,.09,abs(x-y))*uPk;return mix(c,x>y?a:b,(1.-smoothstep(.22,.45,e))*D);}
  /* round the outline of what stands before the wall the lens has mixed both. paper is the same in both keys; if they disagree, neither is surely right and one of them looks like the room, the room it is, as it is seen from here */
  float d=top3(abs(a-b));vec3 r;if(d>.04&&room(vec3(q.x,22.,q.y),r))return mix(c,r,smoothstep(0.,.05,d-min(top3(abs(a-r)),top3(abs(b-r))))*smoothstep(.04,.09,d)*(1.-smoothstep(.6,.95,abs(T*2.-1.)))*uPk);
  float I=1.-smoothstep(uPl.w-1.1,uPl.w-.85,e);c=mix(c,(x<y)==(I<.5)?a:b,smoothstep(.79,.83,max(x,y))*smoothstep(.04,.1,abs(x-y))*uPk);return c-max(top3(c)-.815,0.)*(1.-I)*uPk;}
#ifdef CARDS
uniform sampler2D mA,mB;uniform mat3 uRay;uniform vec3 uEye;uniform vec4 uBx;uniform vec3 uBz;uniform vec2 uCt[5];uniform float uX[5];uniform vec3 uTa,uTb,uTc;
float ink(vec2 a,vec2 b,float T){float x=T>.996?0.:texture(mA,vec2(a.x,1.-a.y)).r,y=T<.004?0.:texture(mB,vec2(b.x,1.-b.y)).r;return mix(x,y,T<.004?0.:T>.996?1.:T);}
// m: how much of a card is in this point
// what is behind a soft edge: the picture a little further out, where the outline has ended
vec3 behind(sampler2D c,sampler2D k,vec2 q,vec3 L){vec2 e=2./vec2(textureSize(k,0)),t=vec2(q.x,1.-q.y);vec2 g=vec2(texture(k,t+vec2(e.x,0.)).r-texture(k,t-vec2(e.x,0.)).r,texture(k,t+vec2(0.,e.y)).r-texture(k,t-vec2(0.,e.y)).r);float n=length(g);return n<.03?L:lin(texture(c,t-g/n*e*mix(6.,2.,smoothstep(.2,.8,n))).rgb);}
vec3 cards(vec2 p,vec3 L,float m,vec2 qa,vec2 qb,float T){if(m<.01)return L;vec3 d=uRay*vec3(p,1.),iv=1./d;float best=1e9;vec2 ct=vec2(0.);float z=0.;
  for(int i=0;i<5;i++){vec3 lo=vec3(uX[i]-uBx.x,uBx.y,uBz.x),hi=vec3(uX[i]+uBx.x,uBx.z,uBz.y),a=(lo-uEye)*iv,b=(hi-uEye)*iv,m=min(a,b),M=max(a,b);float n=max(max(m.x,m.y),m.z),f=min(min(M.x,M.y),M.z);if(n<f&&n>0.&&n<best){best=n;ct=uCt[i];z=uEye.z+d.z*n;}}
  if(best>1e8)return L;float i=min((z-uBz.x)/uBz.z,99.99),w=fwidth(z)/uBz.z*.7;vec3 t=mix(uTa,uTb,smoothstep(-w,w,i-ct.x));t=mix(t,uTc,smoothstep(-w,w,i-ct.y));vec3 W=m>.985?L:T<.5?behind(cA,mA,qa,L):behind(cB,mB,qb,L);return L*t+(1.-m)*(1.-t)*min(W,L*3.+.02);}
#endif
#ifdef GLASS
// a bell jar on its way down. what shines on the glass is taken off the picture of each key and travels with the glass; everything behind it stays where it stands
uniform sampler2D c0,z0;uniform vec4 uGl;uniform vec3 uDp,uEye,eA,eB,bA,bB;uniform vec2 uGo;uniform mat3 uRay,hA,hB,iA,iB;
float dp0(vec2 q){return mix(uDp.x,uDp.y,texture(z0,vec2(q.x,uDp.z*clamp(1.-q.y,.0015,.9985))).r);}
vec3 bare(vec2 q){return lin(texture(c0,vec2(q.x,max(1.-q.y,.032))).rgb);}
float mx(vec3 c){return max(c.r,max(c.g,c.b));}
/* an upright wall of glass may slide up and down and nothing on it changes: only its foot, the line of its far edge and the vault with the letters travel */
float foot(float z){return smoothstep(-.7,-.35,z)*(1.-smoothstep(1.,1.5,z));}
float goes(float z,float h){float t=max(.163*(27.-h),0.)+.9;return 1.-smoothstep(t,t+.8,z)*(1.-smoothstep(14.4,15.4,z));}
/* near something bright the glass is left alone: there it only shifts what is behind it */
float calm(vec2 q){vec2 e=vec2(.0075,.0133);return 1.-smoothstep(.035,.12,max(max(mx(bare(q+vec2(e.x,0.))),mx(bare(q-vec2(e.x,0.)))),max(mx(bare(q+vec2(0.,e.y))),mx(bare(q-vec2(0.,e.y))))));}
/* the letters are matt white: they come off everything but the ring itself */
float word(vec3 X,float z){return smoothstep(16.6,17.,z)*(1.-smoothstep(21.8,22.2,z))*step(X.y,-6.);}
vec3 shine(vec3 A,vec3 P,float k,float l){return max(A-P*1.10-.002,0.)*mix(k,1.-smoothstep(.3,.9,mx(P)),l);}
/* a point of the glass in a key: its light alone */
vec3 move(sampler2D c,mat3 r,vec3 o,mat3 I,vec3 b,vec3 X,vec2 q0,vec2 qk,float l){vec3 u=r*(X-o);vec2 s=u.xy/u.z;if(s.y>.9995||s.y<.0005)return vec3(0.);vec3 a=I*vec3(s,1.);vec2 al=a.xy/a.z,q=al+dp0(q0+s-qk)*(al*b.z-b.xy);return shine(lin(tap(c,s)),bare(q),calm(q),l);}
/* the thick foot: how much it darkens and what shines on it are carried over, the things behind it stay where they are. right beside a key it is simply that key */
vec3 rim(sampler2D c,mat3 r,vec3 o,mat3 I,vec3 b,vec3 X,vec2 q0,vec2 qk,vec3 S,float D){vec3 u=r*(X-o);vec2 s=u.xy/u.z;if(s.y>.9995||s.y<.0005)return S;vec3 A=lin(tap(c,s)),a=I*vec3(s,1.);vec2 al=a.xy/a.z,q=al+dp0(q0+s-qk)*(al*b.z-b.xy);vec3 P=bare(q);float m=mx(P)+.004;return mix(S*clamp((mx(A)+.004)/m,.25,1.)+max(A-P*1.08-.002,0.)*(1.-smoothstep(.35,1.1,m)),A,exp(-D*D*14.));}
vec3 still(sampler2D c,vec2 q,vec3 P,float k,float h,vec3 X){float z=X.z-h;vec3 A=lin(tap(c,q));return A-shine(A,P,k,word(X,z))*goes(z,h)*smoothstep(-1.,-.4,z);}
vec3 glass(vec2 p,vec2 q0,float w0,float T){vec3 a=hA*vec3(q0,1.)+eA*w0,b=hB*vec3(q0,1.)+eB*w0,P=bare(q0),d=uRay*vec3(p,1.);vec2 qa=a.xy/a.z,qb=b.xy/b.z;float A=dot(d.xy,d.xy),B=dot(uEye.xy,d.xy)/A,E=dot(uEye.xy,uEye.xy),off=E-B*B*A;if(off>15.4*15.4)return mix(lin(tap(cA,qa)),lin(tap(cB,qb)),T);
  float R=14.5,t=0.,z=0.;for(int i=0;i<3;i++){t=-B-sqrt(max(B*B-(E-R*R)/A,0.));z=uEye.z+d.z*t;float s=clamp((z-uGl.x-15.2)/12.47,0.,.998);R=max(14.5*sqrt(1.-s*s),1.4);}
  vec3 X=uEye+d*t;float k=calm(q0),n=nz(),za=z-uGl.y,zb=z-uGl.z;vec3 sa=still(cA,qa,P,k,uGl.y,X),sb=still(cB,qb,P,k,uGl.z,X),C=vec3(0.);int N=clamp(int(abs(uGl.w)*4.+1.5),1,8);if(abs(uGl.w)<.02)N=1;
  for(int i=0;i<N;i++){float h=uGl.x+(N>1?uGl.w*((float(i)+.5+n)/float(N)-.5):0.),y=z-h,f=foot(y)*(1.-smoothstep(14.72,14.95,sqrt(max(off,0.)))),l=word(X,y),m=goes(y,h)*smoothstep(-.7,-.3,y);
    /* a key knows what is behind here only if its own glass stands here as it does now, or as little */float in_=smoothstep(-.6,-.2,y),va=mix(1.-smoothstep(-.8,-.4,za),smoothstep(1.2,1.7,za),in_)+1e-3,vb=mix(1.-smoothstep(-.8,-.4,zb),smoothstep(1.2,1.7,zb),in_)+1e-3,Q=T*vb/(T*vb+(1.-T)*va);
    vec3 S=mix(sa,sb,Q),c=S,XA=X+vec3(0.,0.,uGl.y-h),XB=X+vec3(0.,0.,uGl.z-h);if(f<.99&&m>.01)c+=m*mix(move(cA,rA,oA,iA,bA,XA,q0,qa,l),move(cB,rB,oB,iB,bB,XB,q0,qb,l),T);
    if(f>.01)c=mix(c,mix(rim(cA,rA,oA,iA,bA,XA,q0,qa,S,uGl.y-h),rim(cB,rB,oB,iB,bB,XB,q0,qb,S,uGl.z-h),T),f);C+=c;}
  return max(C/float(N),0.);}
#endif
#ifdef ORBIT
// round the closed jar. three things in one picture, each with its own way: the room behind the glass, the letters on it, and its outline, which looks the same from every side
uniform sampler2D uE;uniform vec3 uEye;uniform mat3 uRay,dA,dB;uniform vec3 uOb;/* height of the glass, how far the lens has to turn to each key */uniform float uOt;
vec3 meet(vec3 e,vec3 d,out float o,out float in_){float A=dot(d.xy,d.xy),B=dot(e.xy,d.xy)/A,E=dot(e.xy,e.xy),R=14.5,t=0.,z=0.;for(int i=0;i<4;i++){t=-B-sqrt(max(B*B-(E-R*R)/A,0.));z=e.z+d.z*t-uOb.x;float s=clamp((z-15.2)/12.47,0.,.998);R=max(14.5*sqrt(1.-s*s),1.4);}
  vec3 X=e+d*t,N=normalize(vec3(X.xy/210.25,max(z-15.2,0.)/155.5));float g=abs(dot(N,normalize(d))),l=length(X.xy)-R;o=max(max(1.-smoothstep(.24,.42,g),smoothstep(26.6,27.4,z)),1.-smoothstep(1.1,1.7,z))*(1.-smoothstep(.35,.9,l))*smoothstep(-1.4,-.7,z);in_=(1.-smoothstep(.02,.3,l))*smoothstep(0.,1.,z);return X;}
vec2 ltr(vec3 X){vec2 q=(vec2(fract(atan(X.y,X.x)/6.2831853+.75),1.-(X.z-uOb.x-17.2)/4.4)-vec2(.432126,.106061))/vec2(.136114,.708333);if(min(q.x,q.y)<.01||max(q.x,q.y)>.99)return vec2(0.);return textureLod(uE,q,0.).rg;}
vec3 turn(vec3 X,float a){float c=cos(a),s=sin(a);return vec3(X.x*c-X.y*s,X.x*s+X.y*c,X.z);}
vec2 at(mat3 r,vec3 o,vec3 X){vec3 u=r*(X-o);return u.xy/u.z;}
vec3 see(sampler2D k,mat3 r,vec3 o,vec3 X){return lin(tap(k,at(r,o,X)));}
/* the empty wall: nothing in front of it and not the ring */
float wall(vec3 P){return smoothstep(16.,19.,P.y)*smoothstep(2.,4.,P.z)*smoothstep(1.5,2.6,abs(length(P.xz-vec2(0.,11.4))-10.6));}
/* how far a point of the glass shows a key the plain wall: no letter, no outline, nothing behind */
float free(sampler2D z,mat3 r,mat3 D,vec3 o,vec3 X,float o0){vec2 q=at(r,o,X);vec3 N=normalize(vec3(X.xy/210.25,max(X.z-uOb.x-15.2,0.)/155.5));float g=abs(dot(N,normalize(X-o))),e=(1.-smoothstep(.24,.42,g))*(1.-o0),w=mix(uDz.x,uDz.y,texture(z,vec2(q.x,clamp(1.-q.y,.0015,.9985))).r);return wall(o+D*vec3(q,1.)/max(w,1e-4))*(1.-ltr(X).g)*(1.-e);}
vec3 round_(vec2 p,vec2 qa,vec2 qb,float T,float uT,float w){float o,n,x,y,x1,y1;vec3 d=uRay*vec3(p,1.),X=meet(uEye,d,o,n),XA=meet(oA,dA*vec3(qa,1.),x,y),XB=meet(oB,dB*vec3(qb,1.),x1,y1);
  /* a letter or the outline in the way hides the room: then the other key is asked, and if it is no better, the same spot of the screen or the place right above and below */
  /* beside a key the glass and the room have hardly moved against each other: then nothing hides anything */float ga=smoothstep(.0004,.0025,length(at(rA,oA,X)-qa)),gb=smoothstep(.0004,.0025,length(at(rB,oB,X)-qb)),la=ltr(XA).g*ga,lb=ltr(XB).g*gb,ha=(1.-la)*(1.-x*(1.-o)*ga),hb=(1.-lb)*(1.-x1*(1.-o)*gb),wa=((1.-T)+1e-4)*ha*ha+1e-6,wb=(T+1e-4)*hb*hb+1e-6;vec3 C=lin(paper(tap(cA,qa),tap(cB,qb),wb/(wa+wb),p,w));float hid=max(ha,hb);
  if(hid<.6){vec3 F=vec3(0.);if(max(la,lb)>.1){/* the ring looks the same a little further along itself */vec3 P0=uEye+d*(22.-uEye.y)/d.y;float W=0.;for(int i=0;i<4;i++){float a_=i<2?.17:.30,c=cos(a_),s_=(i&1)==0?sin(a_):-sin(a_);vec2 z=P0.xz-vec2(0.,11.4);vec3 Q=vec3(z.x*c-z.y*s_,22.,z.x*s_+z.y*c+11.4);float u0,u1;vec2 g=at(rA,oA,Q),h=at(rB,oB,Q);float m=(1.-uT)*pow(1.-ltr(meet(oA,dA*vec3(g,1.),u0,u1)).g,2.)+1e-4,k_=uT*pow(1.-ltr(meet(oB,dB*vec3(h,1.),u0,u1)).g,2.)+1e-4;F+=lin(tap(cA,g))*m+lin(tap(cB,h))*k_;W+=m+k_;}F/=W;}else F=mix(lin(tap(cA,p)),lin(tap(cB,p)),uT);C=mix(F,C,smoothstep(.1,.6,hid));}
  /* in front of the empty wall there is nothing to see but what the glass mirrors, and a mirrored light goes half as fast as the lens */
  float k=n*wall(uEye+d/max(w,1e-4))*(1.-o);
  if(k>.01){vec3 Xa=turn(X,uOb.y*.5),Xb=turn(X,uOb.z*.5);float ta=free(zA,rA,dA,oA,Xa,o),tb=free(zB,rB,dB,oB,Xb,o),va=((1.-uT)+1e-3)*ta*ta+1e-6,vb=(uT+1e-3)*tb*tb+1e-6;C=mix(C,(see(cA,rA,oA,Xa)*va+see(cB,rB,oB,Xb)*vb)/(va+vb),k*smoothstep(.1,.45,mix(ta,tb,uT)));}
  if(o>.01)C=mix(C,mix(see(cA,rA,oA,turn(X,uOb.y)),see(cB,rB,oB,turn(X,uOb.z)),uT),o);
  float l=ltr(X).r;if(l>.01)C=mix(C,mix(see(cA,rA,oA,X),see(cB,rB,oB,X),uT),l);return C;}
#endif
void main(){vec2 p=(v-.5)*uFit.xy+.5+uFit.zw;/* while things move, the steps of the coarse grid are dissolved */vec2 jt=uMid*(vec2(fract(52.9829189*fract(dot(gl_FragCoord.xy+17.3,vec2(.00583715,.06711056)))+uTime),fract(52.9829189*fract(dot(gl_FragCoord.yx+5.7,vec2(.06711056,.00583715)))+uTime))-.5);
${PICK.replace('-.5,f=','-.5+jt,f=')}  vec2 qa=p+G.xy,qb=p+G.zw,d=K.yz;float T=K.x,l=length(d*uPx/uFit.xy),L=uMid>.5?0.:l;vec3 C;
  if(edge>.5&&L<4.){/* on an edge every one of the four answers is asked, so the outline stays soft */vec4 k0=texelFetch(g1,i,0),k1=texelFetch(g1,ivec2(j.x,i.y),0),k2=texelFetch(g1,ivec2(i.x,j.y),0),k3=texelFetch(g1,j,0);
    C=mix(mix(paper(tap(cA,p+a.xy),tap(cB,p+a.zw),k0.x,p,k0.w),paper(tap(cA,p+b.xy),tap(cB,p+b.zw),k1.x,p,k1.w),f.x),mix(paper(tap(cA,p+c.xy),tap(cB,p+c.zw),k2.x,p,k2.w),paper(tap(cA,p+e.xy),tap(cB,p+e.zw),k3.x,p,k3.w),f.x),f.y);}
  else if(L<1.2&&l>3.)C=uPl.w>.5?paper(tap(cA,qa),tap(cB,qb),T,p,K.w):T<.004?tap(cA,qa):T>.996?tap(cB,qb):mix(tap(cA,qa),tap(cB,qb),T);
  else if(L<1.2){vec2 fy=vec2(1.,-1.),oy=vec2(0.,1.);C=T<.004?cub(cA,qa*fy+oy):T>.996?cub(cB,qb*fy+oy):mix(cub(cA,qa*fy+oy),cub(cB,qb*fy+oy),T);if(uPl.w>.5&&max(C.r,max(C.g,C.b))>.79)C=paper(tap(cA,qa),tap(cB,qb),T,p,K.w);}
  else{d*=min(1.,90./L);C=vec3(0.);float z=nz();for(int k=0;k<8;k++){vec2 q=d*((float(k)+.5+z)/8.-.5);C+=lin(T<.02?tap(cA,qa+q):T>.98?tap(cB,qb+q):mix(tap(cA,qa+q),tap(cB,qb+q),T));}C=log2(1.+${A.toFixed(1)}*C/8.)/LG;}
  vec3 S=lin(C);
#ifdef CARDS
  float m;if(edge>.5&&L<4.)m=mix(mix(ink(p+a.xy,p+a.zw,texelFetch(g1,i,0).x),ink(p+b.xy,p+b.zw,texelFetch(g1,ivec2(j.x,i.y),0).x),f.x),mix(ink(p+c.xy,p+c.zw,texelFetch(g1,ivec2(i.x,j.y),0).x),ink(p+e.xy,p+e.zw,texelFetch(g1,j,0).x),f.x),f.y);else if(L<1.2)m=ink(qa,qb,T);else{m=0.;for(int k=0;k<4;k++){vec2 q=d*((float(k)+.5)/4.-.5);m+=ink(qa+q,qb+q,T)*.25;}}
  S=cards(p,S,m,qa,qb,T);
#endif
#ifdef GLASS
  S=glass(p,qa,K.w,uGo.x);
#endif
#ifdef ORBIT
  S=round_(p,qa,qb,T,uOt,K.w);
#endif
  o=uMid>.5?vec4(log2(1.+${A.toFixed(1)}*S)/LG,1.):vec4(finish(S),1.)*uAlpha;}
`;
// a line or a dot of the coarse grid that agrees with neither side is a mistake: it takes the answer of its neighbours
const CLEAN=`#version 300 es
precision highp float;precision highp sampler2D;in vec2 v;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;uniform sampler2D g0,g1;
ivec2 N;float far(vec4 a,vec4 b,float s,float t){vec2 p=mix(a.xy,a.zw,step(.5,s)),q=mix(b.xy,b.zw,step(.5,t));vec4 d=abs(a-b);return max(max(max(d.x,d.y),max(d.z,d.w)),max(abs(p.x-q.x),abs(p.y-q.y)))+abs(step(.5,s)-step(.5,t))*.02;}
bool lone(ivec2 i,ivec2 e,vec4 c,float t,int m,int n,out ivec2 w){ivec2 a=clamp(i+e*m,ivec2(0),N),b=clamp(i-e*n,ivec2(0),N);vec4 A=texelFetch(g0,a,0),B=texelFetch(g0,b,0);float ta=texelFetch(g1,a,0).x,tb=texelFetch(g1,b,0).x;w=a;return far(A,B,ta,tb)<.006&&far(c,A,t,ta)>.011;}
void main(){N=textureSize(g0,0)-1;ivec2 i=ivec2(gl_FragCoord.xy),w=i,k;vec4 c=texelFetch(g0,i,0);float t=texelFetch(g1,i,0).x;ivec2 Y=ivec2(0,1),X=ivec2(1,0);
  if(lone(i,Y,c,t,1,1,k)||lone(i,Y,c,t,1,2,k)||lone(i,Y,c,t,2,1,k)||lone(i,X,c,t,1,1,k)||lone(i,X,c,t,1,2,k)||lone(i,X,c,t,2,1,k))w=k;o0=texelFetch(g0,w,0);o1=texelFetch(g1,w,0);}
`;
// next to an outline the two keys argue about what is behind it, and single points believe the wrong one: whoever stands almost alone among twelve neighbours joins the largest party
const VOTE=`#version 300 es
precision highp float;precision highp sampler2D;in vec2 v;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;uniform sampler2D g0,g1;
const ivec2 D[13]=ivec2[13](ivec2(1,0),ivec2(-1,0),ivec2(0,1),ivec2(0,-1),ivec2(2,0),ivec2(-2,0),ivec2(0,2),ivec2(0,-2),ivec2(1,1),ivec2(-1,1),ivec2(1,-1),ivec2(-1,-1),ivec2(0));vec4 G[13];float T[13];
/* only the key that is believed counts */bool same(int i,int j){vec4 d=abs(G[i]-G[j]);float s=T[i],t=T[j];return abs(s-t)<.35&&max(max(d.x,d.y)*(1.-min(s,t)),max(d.z,d.w)*max(s,t))<.005;}
void main(){ivec2 N=textureSize(g0,0)-1,c=ivec2(gl_FragCoord.xy),w=c;int mine=0;G[12]=texelFetch(g0,c,0);T[12]=texelFetch(g1,c,0).x;for(int k=0;k<12;k++){ivec2 q=clamp(c+D[k],ivec2(0),N);G[k]=texelFetch(g0,q,0);T[k]=texelFetch(g1,q,0).x;if(same(12,k))mine++;}
  if(mine<4){int top=max(mine,4);for(int j=0;j<12;j++){int n=0;for(int k=0;k<12;k++)if(k!=j&&same(j,k))n++;if(n>top){top=n;w=clamp(c+D[j],ivec2(0),N);}}}o0=texelFetch(g0,w,0);o1=texelFetch(g1,w,0);}
`;
// the largest motion round every tile of the picture: whoever stands still has to know what flies past
const TILE=`#version 300 es
precision highp float;precision highp sampler2D;in vec2 v;out vec4 o;uniform sampler2D g1;uniform vec2 uB,uS;
void main(){ivec2 c=ivec2(gl_FragCoord.xy)*16+8,N=textureSize(g1,0)-1;vec2 m=vec2(0.);float l=0.;for(int y=-22;y<=22;y+=4)for(int x=-22;x<=22;x+=4){vec2 d=texelFetch(g1,clamp(c+ivec2(x,y),ivec2(0,int(uB.x)),ivec2(N.x,int(uB.y))),0).yz;float q=dot(d*uS,d*uS);if(q>l){l=q;m=d;}}o=vec4(m,0.,1.);}
`;
// the open shutter: every point is smeared along its own way and along the way of what passes in front of it, outlines included
const SHUT=`uniform sampler2D cM,g1,gN;uniform vec2 uB;uniform float uZs;
void main(){vec2 G=vec2(textureSize(g1,0)),f=1./uFit.xy,j=vec2(fract(52.9829189*fract(dot(gl_FragCoord.xy+17.3,vec2(.00583715,.06711056)))+uTime),fract(52.9829189*fract(dot(gl_FragCoord.yx+5.7,vec2(.06711056,.00583715)))+uTime))-.5;/* the coarse grid is asked a little beside the point, so its steps dissolve in the grain */vec4 c=texelFetch(g1,ivec2(clamp(v*G+j,vec2(0.),G-1.)),0);vec2 a=c.yz*f,b=texture(gN,v).xy*f;float la=length(a*uPx),lb=length(b*uPx);vec3 C=lin(texture(cM,v).rgb);
  if(lb>1.){b*=min(1.,110./lb);a*=min(1.,110./max(la,1e-3));la=min(la,110.);float ra=la*.5,z=nz();vec3 I=C;C=vec3(0.);
    for(int k=0;k<12;k++){/* what stood in this point at one moment of the exposure: something in front that came this far, else what the moving thing had just left free, else the surface itself, a little earlier or later */float t=(float(k)+.5+z)/12.-.5;vec2 q=clamp(v+b*t,vec2(.0005,uB.x),vec2(.9995,uB.y));vec4 s=texelFetch(g1,ivec2(clamp(q*G+j,vec2(0.),G-1.)),0);float D=length((q-v)*uPx),rs=length(s.yz*f*uPx)*.5,n=clamp(1.+(s.w-c.w)*uZs,0.,1.),F=max(n*clamp(rs-D+1.5,0.,1.),(1.-n)*clamp(ra-D+1.5,0.,1.));vec3 e=I;if(F<.99&&la>1.)e=lin(textureLod(cM,clamp(v+a*t,vec2(.0005,uB.x),vec2(.9995,uB.y)),0.).rgb);C+=F>.01?mix(e,lin(textureLod(cM,q,0.).rgb),F):e;}C/=12.;}
  o=vec4(finish(C),1.)*uAlpha;}
`;
const PLATE=`uniform sampler2D cA,c1,uGobo;uniform vec4 uQ,uD,uPool,uSway;uniform vec2 uL;uniform float uLeaf,uPr;
// what is printed and drawn on the paper takes the light of the paper: covers of journals, photographs, the marker
#define NI 16
uniform int uN;uniform vec4 uR[NI],uK[NI],uM[NI];uniform vec3 uO[NI];uniform vec2 uA[NI];uniform sampler2D p0,p1,p2,p3;
vec3 ink(vec2 d,vec3 L){for(int i=0;i<uN;i++){vec2 q=d-uR[i].xy,h=uR[i].zw;q=vec2(q.x*uA[i].x+q.y*uA[i].y,q.y*uA[i].x-q.x*uA[i].y);vec2 e=h-abs(q);float m=min(e.x,e.y);if(m<-3.)continue;float a=smoothstep(-uPr,uPr,m),k=uK[i].w;vec3 c=uK[i].rgb;
    if(k<.5){/* the ring of the house, printed in a second ink */c=mix(uO[i],c,smoothstep(-uPr,uPr,abs(length(q-uM[i].xy)-uM[i].z)-uM[i].w));float n=textureLod(uGrain,q/260.,0.).r-.5;c*=1.+n*.14;float y=q.x+h.x-13.;c*=1.-.20*exp(-y*y*.16)+.07*exp(-(y-4.)*(y-4.)*.12);}
    else if(k<1.5){float n=textureLod(uGrain,vec2(q.x/1400.,(q.y+uR[i].y)/60.),0.).g-.5,w=textureLod(uGrain,vec2(q.x/90.,uR[i].y/7.),0.).b-.5;a=smoothstep(-uPr,uPr,m+w*2.2*step(e.y,e.x));c=mix(vec3(1.),c,.93+n*.5);c*=1.-.09*exp(-m*m*.35);}
    else{vec2 t=q/h*.5*uK[i].yz+.5;c=k<2.5?textureLod(p0,t,uK[i].x).rgb:k<3.5?textureLod(p1,t,uK[i].x).rgb:k<4.5?textureLod(p2,t,uK[i].x).rgb:textureLod(p3,t,uK[i].x).rgb;c=pow(c,vec3(1.85))*1.16+.008;}
    L*=mix(vec3(1.),c,a);}return L;}
void main(){vec2 q=v*uQ.xy+uQ.zw;if(q.x<0.||q.x>1.||q.y<0.||q.y>1.)discard;vec2 t=vec2(q.x,1.-q.y),d=uD.xy+t*uD.zw;float g=1.;
  if(uLeaf>0.){vec2 a=d/1500.;float l=texture(uGobo,a*vec2(.9,.9)+uSway.xy).r*texture(uGobo,a.yx*vec2(.62,-.62)+uSway.zw+.37).g;g=mix(1.,l,uLeaf);}
  if(uPool.z>0.){vec2 e=(d-uPool.xy)/uPool.z;e.y*=1.12;float r=dot(e,e);g*=mix(uPool.w,1.,1./(1.+r*r*1.6+r*.35));}
  vec3 L=lin(cub(cA,t))*uL.x+lin(cub(c1,t))*uL.y*g;if(uN>0)L=ink(d,L);o=vec4(finish(L),1.);}
`;
const SHADE=`uniform vec4 uC,uE;void main(){float k=mix(uC.a,uE.a,smoothstep(0.,1.,v.y));o=vec4(uC.rgb*k,k);}
`;
const LAMPS=`uniform sampler2D g0,g1,a0,a1,a2,a3,b0,b1,b2,b3;uniform float uL[4];
vec3 tap(sampler2D c,vec2 q){return lin(texture(c,vec2(q.x,1.-q.y)).rgb);}
vec3 two(sampler2D A,sampler2D B,vec2 qa,vec2 qb,float T){vec2 fy=vec2(1.,-1.),oy=vec2(0.,1.);if(T<.004)return lin(cub(A,qa*fy+oy));if(T>.996)return lin(cub(B,qb*fy+oy));return T<.5?mix(lin(cub(A,qa*fy+oy)),tap(B,qb),T):mix(tap(A,qa),lin(cub(B,qb*fy+oy)),T);}
void main(){vec2 p=(v-.5)*uFit.xy+.5+uFit.zw;
${PICK}  vec3 L=vec3(0.);
  if(edge>.5){float k0=texelFetch(g1,i,0).x,k1=texelFetch(g1,ivec2(j.x,i.y),0).x,k2=texelFetch(g1,ivec2(i.x,j.y),0).x,k3=texelFetch(g1,j,0).x;vec4 W=vec4((1.-f.x)*(1.-f.y),f.x*(1.-f.y),(1.-f.x)*f.y,f.x*f.y);
#define EDGE(A,B,n) if(uL[n]>0.)L+=uL[n]*(W.x*mix(tap(A,p+a.xy),tap(B,p+a.zw),k0)+W.y*mix(tap(A,p+b.xy),tap(B,p+b.zw),k1)+W.z*mix(tap(A,p+c.xy),tap(B,p+c.zw),k2)+W.w*mix(tap(A,p+e.xy),tap(B,p+e.zw),k3));
    EDGE(a0,b0,0) EDGE(a1,b1,1) EDGE(a2,b2,2) EDGE(a3,b3,3)}
  else{vec2 qa=p+G.xy,qb=p+G.zw;float T=K.x;L=two(a0,b0,qa,qb,T)*uL[0];if(uL[1]>0.)L+=two(a1,b1,qa,qb,T)*uL[1];if(uL[2]>0.)L+=two(a2,b2,qa,qb,T)*uL[2];if(uL[3]>0.)L+=two(a3,b3,qa,qb,T)*uL[3];}
  o=vec4(finish(L),1.)*uAlpha;}
`;
const inv3=m=>{const[a,b,c,d,e,f,g,h,i]=m,A=e*i-f*h,B=f*g-d*i,C=d*h-e*g,D=1/(a*A+b*B+c*C);return[A*D,(c*h-b*i)*D,(b*f-c*e)*D,B*D,(a*i-c*g)*D,(c*d-a*f)*D,C*D,(b*g-a*h)*D,(a*e-b*d)*D]};
const mul=(a,b)=>{const r=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)r.push(a[i*3]*b[j]+a[i*3+1]*b[3+j]+a[i*3+2]*b[6+j]);return r},mv=(a,x)=>[0,1,2].map(i=>a[i*3]*x[0]+a[i*3+1]*x[1]+a[i*3+2]*x[2]),tr=m=>[m[0],m[3],m[6],m[1],m[4],m[7],m[2],m[5],m[8]],col=m=>tr(m);
const lerp=(a,b,t)=>a+(b-a)*t,NIGHTS={push:1,orb:1,sheets:1,dome:1};
const TABLE=`const h2=new Uint16Array(1024);{const f=new Float32Array(1),u=new Uint32Array(f.buffer);for(let i=0;i<1024;i++){f[0]=i/1023;const x=u[0],e=(x>>23&255)-112;h2[i]=i?e<=0?(x&0x7fffff|0x800000)>>(14-e):e<<10|x>>13&1023:0}}
const pull=async f=>{const b=new Uint8Array(f.allocationSize()),lay=await f.copyTo(b),six=/10|12/.test(f.format);f.close();return{b,st:lay[0].stride,o:lay[0].offset,six}},conv=({b,st,o,six,W,H})=>{const u=new Uint16Array(W*H);if(six){const v=new Uint16Array(b.buffer,o,st/2*H),q=st/2;for(let y=0,i=0;y<H;y++)for(let x=0,j=y*q;x<W;x++)u[i++]=h2[v[j++]&1023]}else for(let y=0,i=0;y<H;y++)for(let x=0,j=o+y*st;x<W;x++)u[i++]=h2[b[j++]<<2];return u};`,[pull,conv]=Function(TABLE+'return[pull,conv]')(),HAND=TABLE+`
onmessage=async e=>{const{id,k,raw,len,gop,conf,W,H}=e.data,P=[],give=(k,q)=>{const u=conv({...q,W,H});postMessage({id,k,u},[u.buffer])};if(e.data.b)return give(k,e.data);let o=0,bad=0;const no=x=>{if(!bad){bad=1;postMessage({id,bad:String(x)})}};if(typeof VideoDecoder=='undefined')return no('no decoder in the worker');try{const d=new VideoDecoder({output:f=>{const k=f.timestamp;P.push(pull(f).then(q=>give(k,q)))},error:no});d.configure(conf);len.forEach((n,k)=>{d.decode(new EncodedVideoChunk({type:k%gop?'delta':'key',timestamp:k,data:raw.subarray(o,o+n)}));o+=n});await d.flush();d.close();await Promise.all(P);if(!bad)postMessage({id,end:1})}catch(x){no(x)}};`;
export const bytes=t=>Uint8Array.fromBase64?Uint8Array.fromBase64(t):Uint8Array.from(atob(t),c=>c.charCodeAt(0));
// ---------------------------------------------------------------- camera
export function lens(k){const m=k.m,f=k.mm/36,as=16/9;return{B:[m[0],m[1],-m[2],m[4],m[5],-m[6],m[8],m[9],-m[10]],C:[m[3],m[7],m[11]],fx:f,fy:f*as,cx:.5-k.sx,cy:.5-k.sy*as,fd:k.fd,u:k.zc??k.u}}
const Kof=c=>[c.fx,0,c.cx,0,c.fy,c.cy,0,0,1];
function quat(B){const[a,b,c,d,e,f,g,h,i]=B,t=a+e+i;let q;if(t>0){const s=Math.sqrt(t+1)*2;q=[(h-f)/s,(c-g)/s,(d-b)/s,s/4]}else if(a>e&&a>i){const s=Math.sqrt(1+a-e-i)*2;q=[s/4,(b+d)/s,(c+g)/s,(h-f)/s]}else if(e>i){const s=Math.sqrt(1+e-a-i)*2;q=[(b+d)/s,s/4,(f+h)/s,(c-g)/s]}else{const s=Math.sqrt(1+i-a-e)*2;q=[(c+g)/s,(f+h)/s,s/4,(d-b)/s]}return q}
const mat=q=>{const[x,y,z,w]=q;return[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]};
// B holds right, up, forward: left handed, so quaternions are taken with forward turned round
const flip=B=>[B[0],B[1],-B[2],B[3],B[4],-B[5],B[6],B[7],-B[8]];
/** the lens between keys i and i+1, eased through its neighbours */
export function between(L,i,t){const a=L[i],b=L[Math.min(L.length-1,i+1)],p=L[Math.max(0,i-1)],n=L[Math.min(L.length-1,i+2)],D=b.u-a.u,e1=b.u-p.u,e2=n.u-a.u,w1=D&&e1?D/e1:.5,w2=D&&e2?D/e2:.5/* keys need not stand evenly */,h=(q0,q1,q2,q3)=>{const m1=(q2-q0)*w1,m2=(q3-q1)*w2,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*q1+(t3-2*t2+t)*m1+(-2*t3+3*t2)*q2+(t3-t2)*m2};
  let qa=quat(flip(a.B)),qb=quat(flip(b.B));const d=qa.reduce((s,x,j)=>s+x*qb[j],0);let q=qa.map((x,j)=>lerp(x,d<0?-qb[j]:qb[j],t));const l=Math.hypot(...q);q=q.map(x=>x/l);const g=k=>h(p[k],a[k],b[k],n[k]);return{B:flip(mat(q)),C:[0,1,2].map(j=>h(p.C[j],a.C[j],b.C[j],n.C[j])),fx:g('fx'),fy:g('fy'),cx:g('cx'),cy:g('cy'),fd:g('fd')}}
/** lean: the head moves, what is in focus stays where it is. x,y in cm, roll in radians, z a breath of the lens */
export function lean(c,x,y,roll=0,z=0,px=0,py=0){const B=c.B,fx=c.fx*(1+z),fy=c.fy*(1+z);let R=B;if(roll){const k=Math.cos(roll),s=Math.sin(roll);R=[B[0]*k+B[1]*s,-B[0]*s+B[1]*k,B[2],B[3]*k+B[4]*s,-B[3]*s+B[4]*k,B[5],B[6]*k+B[7]*s,-B[6]*s+B[7]*k,B[8]]}
  return{B:R,C:[0,1,2].map(i=>c.C[i]+B[i*3]*x+B[i*3+1]*y),fx,fy,cx:c.cx+fx*x/c.fd+px,cy:c.cy+fy*y/c.fd+py,fd:c.fd}}
/** maps between a key and a wanted view: p ~ H(q,1)+e*w */
export function maps(k,o){const R=mul(Kof(o),tr(o.B)),H=mul(mul(R,k.B),inv3(Kof(k))),e=mv(R,[k.C[0]-o.C[0],k.C[1]-o.C[1],k.C[2]-o.C[2]]),I=inv3(H);return{H,e,I,b:mv(I,e)}}
export const project=(o,P)=>{const d=[P[0]-o.C[0],P[1]-o.C[1],P[2]-o.C[2]],q=mv(tr(o.B),d);return[o.cx+o.fx*q[0]/q[2],o.cy+o.fy*q[1]/q[2],q[2]]};
const S={X:new Float64Array(24),Y:new Float64Array(24),U:new Float64Array(48),V:new Float64Array(48),W:new Float64Array(24),G:new Float64Array(36),J:new Float64Array(30),L:new Float32Array(672)};
/** symmetric equations, solved in place: A n x n, B n x m */
function solve(A,B,n,m){for(let i=0;i<n;i++){const d=1/A[i*n+i];for(let r=i+1;r<n;r++){const k=A[r*n+i]*d;if(!k)continue;for(let c=i;c<n;c++)A[r*n+c]-=k*A[i*n+c];for(let c=0;c<m;c++)B[r*m+c]-=k*B[i*m+c]}}for(let i=n-1;i>=0;i--)for(let c=0;c<m;c++){let t=B[i*m+c];for(let j=i+1;j<n;j++)t-=A[i*n+j]*B[j*m+c];B[i*m+c]=t/A[i*n+i]}}
// ---------------------------------------------------------------- one take
class Take{constructor(r,name,meta,get){Object.assign(this,meta);this.r=r;this.name=name;this.get=get;this.n=meta.keys.length;this.L=meta.keys.map(lens);this.sizes=meta.c;this.c=new Map;this.p=new Map;this.z=[];this.busy=new Set;let s=0;this.co=this.sizes.map(x=>(s+=x)-x);this.ao=meta.a.map(x=>(s+=x)-x);this.e=meta.e||1;if(name==='dome')this.jar=meta.keys.reduce((m,k,i)=>k.u<=1?i:m,0);if(meta.i){this.io=meta.i.map(x=>(s+=x)-x);this.lo_=s;this.id=[];s+=this.n*meta.leaf*320}if(meta.v){this.vo=meta.v.map(x=>(s+=x)-x);this.mk=[]}}
  raw(){return this._raw||(this._raw=this.get())}
  need(k,p){const g=Math.floor(k/this.gop);if(!this.az&&!this.auxAsked){this.auxAsked=1;this.r.job({s:this,aux:1,p:p+5})}if(this.c.has(k)){this.c.get(k).at=this.r.clock;return true}if(!this.busy.has(g)){this.busy.add(g);this.r.job({s:this,g,p})}else this.r.raise(this,g,p);return false}
  /** where the leaves of key k stand at this moment, as smooth functions of the place on the screen: laid through two dozen points of every leaf. m: maps of the key into this view, v: into the view before, t and t0: how far on the way to the neighbour (dir 0: the next key, 1: the one before) */
  way(k,dir,m,v,t,t0,out,at){if(!this.P){const b=this.raw().slice(this.lo_,this.lo_+this.n*this.leaf*320);this.P=new Float32Array(b.buffer)}const P=this.P,N=24,X=S.X,Y=S.Y,U=S.U,V=S.V,W=S.W,G=S.G,J=S.J,go=(m,x,y,w,fx,fy,t,i,o)=>{const H=m.H,e=m.e,z=H[6]*x+H[7]*y+H[8]+e[2]*w;o[i*2]=(H[0]*x+H[1]*y+H[2]+e[0]*w)/z+fx*t;o[i*2+1]=(H[3]*x+H[4]*y+H[5]+e[1]*w)/z+fy*t};
    for(let a=0;a<this.leaf;a++,at+=28){const q=(k*this.leaf+a)*80;if(!(P[q+30]>0)){out[at]=out[at+1]=9;out[at+2]=out[at+3]=1;continue}const d=q+(dir?18:6);let x0=9,x1=-9,y0=9,y1=-9;
      for(let i=0;i<N;i++){const x=P[q+32+i*2],y=P[q+33+i*2],f=o=>P[o]+P[o+1]*x+P[o+2]*y+P[o+3]*x*x+P[o+4]*x*y+P[o+5]*y*y,w=f(q),fx=f(d),fy=f(d+6);X[i]=x+.5;Y[i]=y+.5;W[i]=w;go(m,X[i],Y[i],w,fx,fy,t,i,U);go(v,X[i],Y[i],w,fx,fy,t0,i,V);const a=U[i*2],b=U[i*2+1];if(a<x0)x0=a;if(a>x1)x1=a;if(b<y0)y0=b;if(b>y1)y1=b}
      const cx=(x0+x1)/2,cy=(y0+y1)/2,sx=2/Math.max(.004,x1-x0),sy=2/Math.max(.004,y1-y0);G.fill(0);J.fill(0);for(let i=0;i<N;i++){const u=(U[i*2]-cx)*sx,v=(U[i*2+1]-cy)*sy,b=[1,u,v,u*u,u*v,v*v],c=[X[i],Y[i],W[i],U[i*2]-V[i*2],U[i*2+1]-V[i*2+1]];for(let r=0;r<6;r++){for(let l=0;l<6;l++)G[r*6+l]+=b[r]*b[l];for(let l=0;l<5;l++)J[r*5+l]+=b[r]*c[l]}}
      for(let r=0;r<6;r++)G[r*7]+=r>2?2e-3:1e-7;solve(G,J,6,5);out[at]=cx;out[at+1]=cy;out[at+2]=sx;out[at+3]=sy;for(let r=0;r<6;r++){out[at+4+r]=J[r*5];out[at+10+r]=J[r*5+1];out[at+16+r]=J[r*5+2]}for(let r=0;r<3;r++){out[at+22+r]=J[r*5+3];out[at+25+r]=J[r*5+4]}}}
  /** the frame itself, or its small print while the frame is on the way */
  tx(k){return this.c.get(k)||this.p.get(k)}
  /** where between the keys a moment (or a height) lies */
  at(u){const L=this.L,n=this.n-1,d=n>0&&L[n].u<L[0].u?-1:1;if(n<1||(u-L[0].u)*d<=0)return 0;if((u-L[n].u)*d>=0)return n;let a=0,b=n;while(b-a>1){const m=a+b>>1;(u-L[m].u)*d>=0?a=m:b=m}return a+(u-L[a].u)/(L[b].u-L[a].u)}
  near(k,dir){for(let d=0;d<this.n;d++){const j=k+d*dir;if(j<0||j>=this.n)break;if(this.z[j]&&(!this.id||this.id[j])&&this.tx(j))return j}return-1}
}
export class Reel{constructor(cv,{cap=30}={}){this.cv=cv;const gl=this.gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:'high-performance',preserveDrawingBuffer:false});if(!gl||typeof VideoDecoder=='undefined')throw Error('no film here');gl.getExtension('OES_texture_float_linear');
    this.gk=.36;this.takes={};this.ua=[];this.hj=new Map;this.q=[];this.clock=0;this.cap=cap;this.pool=[];this.live=[];this.up=[];const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
    if(!gl.getExtension('EXT_color_buffer_float')&&!gl.getExtension('EXT_color_buffer_half_float'))throw Error('no film here');this.kh=gl.getExtension('KHR_parallel_shader_compile');this.geo=this.prog(GHEAD+GEO);this.geof=this.prog(GHEAD.replace('precision highp float;','#define FLOW\nprecision highp float;')+GEO);this.geol=this.prog(GHEAD.replace('precision highp float;','#define LEAF\nprecision highp float;')+GEO);this.fb=gl.createFramebuffer();this.warp=this.prog(HEAD+WARP);this.lamps=this.prog(HEAD+LAMPS);this.warpc=this.prog(HEAD.replace('precision highp float;','#define CARDS\nprecision highp float;')+WARP);this.warpg=this.prog(HEAD.replace('precision highp float;','#define GLASS\nprecision highp float;')+WARP);this.warpo=this.prog(HEAD.replace('precision highp float;','#define ORBIT\nprecision highp float;')+WARP);this.plates=this.prog(HEAD+PLATE);this.shades=this.prog(HEAD+SHADE);this.tiles=this.prog(TILE);this.cleans=this.prog(CLEAN);this.votes=this.prog(VOTE);this.shut=this.prog(HEAD+SHUT);this.gobo=this.leaves();this.grain=this.noise();this.g=[0,0,0,0];this.gt=-1;this.fk=0;gl.disable(gl.DEPTH_TEST);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA)}
  /** programs are handed over all at once and built side by side; what came of them is asked only when they are needed */
  prog(fs){const gl=this.gl,p=gl.createProgram();let f;for(const[t,s]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,fs]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(p,h);f=h}gl.bindAttribLocation(p,0,'a');gl.linkProgram(p);return{p,f}}
  built(...l){const x=this.kh;return!x||l.every(q=>q.u||this.gl.getProgramParameter(q.p,x.COMPLETION_STATUS_KHR))}
  use(q){const gl=this.gl,p=q.p;if(!q.u){if(!gl.getProgramParameter(p,gl.LINK_STATUS)){console.warn('reel',gl.getProgramInfoLog(p),gl.getShaderInfoLog(q.f));this.dead&&this.dead();throw Error('no film here')}const u=q.u={};for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(p,i),k=a.name.replace(/\[0\]$/,'');u[k]=gl.getUniformLocation(p,a.name)}}gl.useProgram(p);return q.u}
  // silver: soft clumps of two sizes, a little different in each layer of colour
  noise(){const N=512,gl=this.gl,f=[0,1,2].map(()=>{const a=new Float32Array(N*N),b=new Float32Array(N*N);let s=0;for(let i=0;i<N*N;i++)a[i]=Math.sqrt(-2*Math.log(Math.random()+1e-9))*Math.cos(6.2832*Math.random());const K=[.06,.24,.4,.24,.06];for(let y=0;y<N;y++)for(let x=0;x<N;x++){let t=0;for(let k=-2;k<3;k++)t+=a[y*N+(x+k&N-1)]*K[k+2];b[y*N+x]=t}for(let y=0;y<N;y++)for(let x=0;x<N;x++){let t=0;for(let k=-2;k<3;k++)t+=b[(y+k&N-1)*N+x]*K[k+2];a[y*N+x]=t;s+=t*t}s=Math.sqrt(s/N/N);for(let i=0;i<N*N;i++)a[i]/=s;return a}),d=new Uint8Array(N*N*4);for(let i=0;i<N*N;i++)for(let c=0;c<4;c++)d[i*4+c]=c<3?Math.max(0,Math.min(255,128+f[c][i]*36)):255;const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,N,N,0,gl.RGBA,gl.UNSIGNED_BYTE,d);for(const[k,x]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.REPEAT],[gl.TEXTURE_WRAP_T,gl.REPEAT]])gl.texParameteri(gl.TEXTURE_2D,k,x);return t}
  add(name,meta,get){return this.takes[name]=new Take(this,name,meta,get)}
  tex(w,h,f){const gl=this.gl,t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texStorage2D(gl.TEXTURE_2D,1,f,w,h);for(const[k,x]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,x);return t}
  // ---- loading: whole groups of frames, the most wanted first
  job(j){j.at=this.clock;this.q.push(j);this.pump()}
  raise(s,g,p){for(const j of this.q)if(j.s===s&&j.g===g){j.p=p;j.at=this.clock}}
  async pump(){if(this.run)return;this.run=1;try{while(this.q.length){/* wishes nobody has repeated for a while are dropped */
        this.q=this.q.filter(j=>{if(j.aux||this.clock-j.at<40||j.keep)return true;j.s.busy.delete(j.g);return false});if(!this.q.length)break;this.q.sort((a,b)=>b.p-a.p);const j=this.q.shift();try{await(j.aux?this.aux(j.s):this.group(j.s,j.g,j.px))}catch(e){console.warn('reel',j.s.name,j.g,e);j.s.busy.delete(j.g);if((this.bad=(this.bad||0)+1)>8){this.q.length=0;this.dead&&this.dead();return}}}}finally{this.run=0}}
  conf(w,h,soft){return{codec:'av01.0.12M.10',codedWidth:w,codedHeight:h,optimizeForLatency:false,/* numbers are read back on the processor: the card keeps its frames to itself */hardwareAcceleration:soft?'prefer-software':'no-preference',colorSpace:{primaries:'bt709',transfer:'iec61966-2-1',matrix:'bt709',fullRange:!!soft}}}
  decode(s,ks,off,len,w,h,cb,soft){const raw=s.raw(),feed=(d,t0)=>ks.forEach(k=>d.decode(new EncodedVideoChunk({type:k%s.gop?'delta':'key',timestamp:t0+k,data:raw.subarray(off[k],off[k]+len[k])})));
    if(soft)return new Promise((ok,no)=>{const d=new VideoDecoder({output:f=>cb(f,f.timestamp),error:no});d.configure(this.conf(w,h,1));feed(d,0);d.flush().then(()=>{d.close();ok()},no)});
    const id=(this.ids=(this.ids||0)+1)*1e4,K=w+'x'+h;return new Promise((ok,no)=>{this.want=f=>{const k=f.timestamp-id;k>=0&&k<1e4?cb(f,k):f.close()};this.fail=no;if(!this.dec||this.dec.state!=='configured'||this.dk!==K){if(this.dec&&this.dec.state!=='closed')this.dec.close();this.dec=new VideoDecoder({output:f=>this.want(f),error:e=>{this.dec=null;this.fail(e)}});this.dec.configure(this.conf(w,h));this.dk=K}feed(this.dec,id);this.dec.flush().then(ok,no)})}
  async group(s,g,px){const ks=[];for(let k=g*s.gop;k<Math.min(s.n,(g+1)*s.gop);k++)ks.push(k);const wait=[];await this.decode(s,ks,s.co,s.c_||(s.c_=s.sizes),s.w,s.h,(f,k)=>{if(px&&(!this.small(s,k)||s.p.has(k))){f.close();return}wait.push(new Promise(r=>this.up.push({s,k,f,r,px})));this.wake&&this.wake()});await Promise.all(wait);s.busy.delete(g)}
  small(s,k){return s.n<20||k%2===0||k===s.n-1}
  /** when nothing is wanted: a small print of every second frame, so that however fast the page is pulled there is always a picture */
  idle(){if(!this.still)return;for(const n in this.takes){const s=this.takes[n];if(!s.auxAsked){s.auxAsked=1;this.job({s,aux:1,p:-1});return}for(let k=0;k<s.n;k++)if(this.small(s,k)&&!s.p.has(k)){const g=Math.floor(k/s.gop);if(s.busy.has(g))return;s.busy.add(g);this.job({s,g,p:-1,keep:1,px:1});return}}this.full=1}
  print(s,k,t){if(!this.small(s,k)||s.p.has(k))return;const gl=this.gl,w=s.w>>1,h=s.h>>1;if(!this.half||this.half.w!==w){this.half={w,t:this.tex(w,h,gl.RGBA8)};this.fr=this.fr||gl.createFramebuffer();this.fw=this.fw||gl.createFramebuffer()}const o=this.tex(w>>1,h>>1,gl.RGBA8),sc=gl.isEnabled(gl.SCISSOR_TEST);if(sc)gl.disable(gl.SCISSOR_TEST);const go=(a,b,aw,ah)=>{gl.bindFramebuffer(gl.READ_FRAMEBUFFER,this.fr);gl.framebufferTexture2D(gl.READ_FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,a,0);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,this.fw);gl.framebufferTexture2D(gl.DRAW_FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,b,0);gl.blitFramebuffer(0,0,aw,ah,0,0,aw>>1,ah>>1,gl.COLOR_BUFFER_BIT,gl.LINEAR)};go(t,this.half.t,s.w,s.h);go(this.half.t,o,w,h);gl.bindFramebuffer(gl.FRAMEBUFFER,null);if(sc)gl.enable(gl.SCISSOR_TEST);s.p.set(k,{t:o,at:0})}
  /** depth and motion of a whole take, unpacked by another pair of hands, so the projector never waits for it */
  aux(s){/* keys that differ only in their lamps share one depth: every e-th is there */if(s.leaf)this.numbers(s,s.io,s.i,'i');if(s.v)this.numbers(s,s.vo,s.v,'m');const w=this.hand();if(!w||this.nodec)return this.slow(s);const raw=s.raw(),n=s.a.length-1,b=raw.slice(s.ao[0],s.ao[n]+s.a[n]),id=this.hn=(this.hn||0)+1,W=s.aw,H=s.ah*(s.flow?6:1);this.hj.set(id,s);w.postMessage({id,raw:b,len:s.a,gop:s.gop,conf:this.conf(W,H,1),W,H},[b.buffer])}
  /** the numbers of the leaves and the outlines of the cards come packed, the browser unpacks them aside */
  async numbers(s,off,len,as){this.ip=(this.ip||0)+1;try{for(let k=0;k<s.n;k++){if(!len[k])continue;const b=s.raw().slice(off[k],off[k]+len[k]),u=new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());this.ua.push({s,k,[as]:u});this.wake&&this.wake()}}finally{this.ip--}}
  hand(){if(this.hw!==undefined)return this.hw;const lost=()=>{this.hw=null;for(const s of this.hj.values())if(!s.az)this.slow(s);this.hj.clear()};try{const w=this.hw=new Worker(URL.createObjectURL(new Blob([HAND],{type:'text/javascript'})));w.onmessage=({data:m})=>{const s=this.hj.get(m.id);if(!s)return;if(m.u){this.ua.push({s,k:m.k*s.e,u:m.u});if(s.got!=null&&++s.got>=s.a.length)this.hj.delete(m.id)}else{this.hj.delete(m.id);if(m.bad){this.nodec=1;this.slow(s)}}this.wake&&this.wake()};w.onerror=lost}catch(e){this.hw=null}return this.hw}
  grey(w,h,u){const gl=this.gl,t=this.tex(w,h,gl.R8);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,w,h,gl.RED,gl.UNSIGNED_BYTE,u);gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);return t}
  number(s,k,u){const gl=this.gl,t=this.tex(s.aw,s.ah,gl.R8);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,s.aw,s.ah,gl.RED,gl.UNSIGNED_BYTE,u);gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);s.id[k]=t}
  depth(s,k,u){const gl=this.gl,W=s.aw,H=s.ah*(s.flow?6:1),t=this.tex(W,H,gl.R16F);gl.pixelStorei(gl.UNPACK_ALIGNMENT,2);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,W,H,gl.RED,gl.HALF_FLOAT,u);gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);s.z[k]=t;if((s.zn=(s.zn||0)+1)>=s.a.length)s.az=1}
  /** in a locked frame the other hands have no decoder: then it is decoded here and only unpacked there, or here too, a little at a time */
  async slow(s){const ks=[...s.a.keys()],H=s.ah*(s.flow?6:1),W=s.aw,P=[],w=this.hand(),id=this.hn=(this.hn||0)+1;s.got=0;this.hj.set(id,s);const end=()=>{if(!w&&++s.got>=s.a.length)this.hj.delete(id)};await this.decode(s,ks,s.ao,s.a,W,H,(f,k)=>P.push(pull(f).then(q=>{if(w)return w.postMessage({id,k,...q,W,H},[q.b.buffer]);return this.line=(this.line||Promise.resolve()).then(()=>new Promise(r=>setTimeout(r,8))).then(()=>{this.ua.push({s,k:k*s.e,u:conv({...q,W,H})});end();this.wake&&this.wake()})})),true);await Promise.all(P);this.wake&&this.wake()}
  get still(){return!this.ip&&!this.run&&!this.q.length&&!this.up.length&&!this.ua.length&&!this.hj.size}
  /** a few pictures per frame go to the card, so that scrolling never waits */
  upload(max=2){const gl=this.gl;let n=0;for(let i=0;i<3&&this.ua.length;i++,n+=.1){const a=this.ua.shift();if(a.i)this.number(a.s,a.k,a.i);else if(a.m)a.s.mk[a.k]=this.grey(a.s.w,a.s.h,a.m);else if(!a.s.z[a.k])this.depth(a.s,a.k,a.u)}while(this.up.length&&n<max){const j=this.up.splice(Math.max(0,this.up.findIndex(x=>!x.px)),1)[0],{s,k,f}=j;if(j.px){if(!this.scr||this.scr.w!==s.w)this.scr={w:s.w,t:this.tex(s.w,s.h,gl.RGBA8)};gl.bindTexture(gl.TEXTURE_2D,this.scr.t);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,f);f.close();this.print(s,k,this.scr.t);j.r();n+=2;continue}let c=s.c.get(k);if(!c){let t=this.pool.find(p=>p.w===s.w);if(t)this.pool.splice(this.pool.indexOf(t),1);else if(this.live.length>=this.cap){let old=null;for(const x of this.live)if(!x.pin&&x.w===s.w&&this.clock-x.at>2&&(!old||x.at<old.at))old=x;if(old){old.s.c.delete(old.k);this.live.splice(this.live.indexOf(old),1);t=old}}
        c={t:t?t.t:this.tex(s.w,s.h,gl.RGBA8),w:s.w,s,k,at:this.clock};s.c.set(k,c);this.live.push(c)}
      gl.bindTexture(gl.TEXTURE_2D,c.t);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,f);f.close();this.print(s,k,c.t);j.r();n++}return n}
  // ---- drawing
  size(w,h){if(this.cv.width!==w||this.cv.height!==h){this.cv.width=w;this.cv.height=h}const gl=this.gl,x=Math.round(w*this.gk),y=Math.round(h*this.gk);if(this.gx!==x||this.gy!==y){this.gx=x;this.gy=y;for(const t of this.gt_||[])gl.deleteTexture(t);this.gt_=[0,1,2,3].map(()=>{const t=this.tex(x,y,gl.RGBA16F);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);return t});this.fc=this.fc||gl.createFramebuffer();[this.fb,this.fc].forEach((b,j)=>{gl.bindFramebuffer(gl.FRAMEBUFFER,b);for(const i of[0,1])gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0+i,gl.TEXTURE_2D,this.gt_[j*2+i],0);gl.drawBuffers([gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1])});if(this.mid){gl.deleteTexture(this.mid);gl.deleteTexture(this.til)}else{this.fm=gl.createFramebuffer();this.ft=gl.createFramebuffer()}this.mid=this.tex(w,h,gl.RGB10_A2);this.til=this.tex(this.tx_=Math.ceil(x/16),this.ty_=Math.ceil(y/16),gl.RGBA16F);for(const[b,t]of[[this.fm,this.mid],[this.ft,this.til]]){gl.bindFramebuffer(gl.FRAMEBUFFER,b);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0)}gl.bindFramebuffer(gl.FRAMEBUFFER,null)}gl.viewport(0,0,w,h);this.W=w;this.H=h;}
  /** true once every program is built and has been run */
  ready(){if(this.hot)return true;if(!this.W||!this.built(this.geo,this.geof,this.geol,this.warp,this.lamps,this.warpc,this.warpg,this.warpo,this.plates,this.shades,this.tiles,this.cleans,this.votes,this.shut))return false;this.hot=1;this.warm();return true}
  /** every program is run once on a single pixel while the still picture is on: the card builds them then and not in the middle of a move */
  warm(){const gl=this.gl;gl.enable(gl.SCISSOR_TEST);gl.scissor(0,0,1,1);for(let i=0;i<14;i++){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,this.grain)}const go=(q,b)=>{this.use(q);b?gl.enable(gl.BLEND):gl.disable(gl.BLEND);gl.drawArrays(gl.TRIANGLES,0,3)};gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb);gl.viewport(0,0,this.gx,this.gy);go(this.geo);go(this.geof);go(this.geol);gl.bindFramebuffer(gl.FRAMEBUFFER,this.fc);go(this.cleans);go(this.votes);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,this.W,this.H);for(const q of[this.warp,this.lamps,this.warpc,this.warpg,this.warpo,this.plates,this.shut])go(q);gl.bindFramebuffer(gl.FRAMEBUFFER,this.fm);go(this.warp);go(this.warpc);go(this.warpo);gl.bindFramebuffer(gl.FRAMEBUFFER,this.ft);go(this.tiles);gl.bindFramebuffer(gl.FRAMEBUFFER,null);for(const q of[this.shades,this.lamps])go(q,1);gl.disable(gl.BLEND);gl.disable(gl.SCISSOR_TEST)}
  tick(now){this.clock++;const f=now/41.667|0;if(f!==this.gt){this.gt=f;const r=Math.random;this.g=[this.g[2],this.g[3],r(),r()];this.fk=(this.fk||0)*.35+(r()-.5)*.65}this.gm=1}
  bind(p,l){const gl=this.gl;let i=0;for(const[n,t]of l){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);gl.uniform1i(p.u[n],i++)}}
  look(p,s,g){const gl=this.gl,u=p.u,W=this.W,H=this.H,ov=g.over||1.03,as=s.w/s.h,wa=W/H;const sx=wa>as?1/ov:wa/as/ov,sy=wa>as?as/wa/ov:1/ov;const ox=(g.x||0)*(1-sx),oy=(g.y||0)*(1-sy)-(g.dy||0)*sy;gl.uniform4f(u.uFit,sx,sy,ox,oy);gl.uniform2f(u.uPx,W,H);gl.uniform1f(u.uGain,g.grain??.034);gl.uniform1f(u.uExp,(g.exp??1)*(1+(g.flick||0)*this.fk));gl.uniform1f(u.uVig,g.vig??.3);gl.uniform1f(u.uSat,g.sat??.95);gl.uniform1f(u.uAlpha,g.a??1);gl.uniform3fv(u.uWb,g.wb||[1,1,1]);gl.uniform3fv(u.uLift,g.lift||[.012,.016,.022]);gl.uniform2f(u.uG0,this.g[0],this.g[1]);gl.uniform2f(u.uG1,this.g[2],this.g[3]);gl.uniform1f(u.uGm,this.gm);gl.uniform1f(u.uTime,this.clock*.61803%1);return[sx,sy,ox,oy]}
  find(s,a,b,T,o,ma,mb,pv,dk,g){const gl=this.gl;const q=g.plain?this.geo:s.leaf?this.geol:s.flow?this.geof:this.geo,w=this.use(q);this.fit=this.look(q,s,g);this.bind(q,[['zA',s.z[a]],['zB',s.z[b]],...(s.leaf?[['iA',s.id[a]],['iB',s.id[b]]]:[])]);if(s.leaf){const f=b>a?1:0,v2=b>a?maps(s.L[b],g.po||o):pv;s.way(a,0,ma,pv,T*f,(T-dk)*f,S.L,0);s.way(b,b>a?1:0,mb,v2,(1-T)*f,(1-T+dk)*f,S.L,336);gl.uniform4fv(w.uLf,S.L)}gl.uniformMatrix3fv(w.aA,false,col(ma.I));gl.uniformMatrix3fv(w.aB,false,col(mb.I));gl.uniformMatrix3fv(w.pA,false,col(pv.H));gl.uniform3fv(w.bA,ma.b);gl.uniform3fv(w.bB,mb.b);gl.uniform3fv(w.eA,pv.e);gl.uniform4f(w.uW,s.lo,s.hi,s.flow?1/6:1,g.fine?40:s.flow?12:24);gl.uniform1f(w.uT,T);gl.uniform1f(w.uBlur,g.blur??1.5);gl.uniform2f(w.uZ,s.aw,s.ah);gl.uniform1f(w.uAs,s.w/s.h);if(s.flow&&!g.plain){gl.uniform1f(w.uS,s.flow);gl.uniform1f(w.uDk,dk);gl.uniformMatrix3fv(w.hA,false,col(ma.H));gl.uniformMatrix3fv(w.hB,false,col(mb.H));gl.uniform3fv(w.eAo,ma.e);gl.uniform3fv(w.eBo,mb.e)}
    const B=this.bnd;gl.bindFramebuffer(gl.FRAMEBUFFER,this.fb);gl.viewport(0,0,this.gx,this.gy);if(B)gl.scissor(0,Math.max(0,Math.floor(B[0]*this.gk)-2),this.gx,Math.ceil(B[1]*this.gk)+5);gl.invalidateFramebuffer(gl.FRAMEBUFFER,[gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1]);gl.drawArrays(gl.TRIANGLES,0,3);this.gq=[this.gt_[0],this.gt_[1]];if(T>.002&&T<.998&&this.fc)for(const p of s.leaf?[this.cleans,this.votes]:s.flow?[]:[this.votes]){const f=this.gq[0]===this.gt_[0];gl.bindFramebuffer(gl.FRAMEBUFFER,f?this.fc:this.fb);gl.invalidateFramebuffer(gl.FRAMEBUFFER,[gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1]);this.use(p);this.bind(p,[['g0',this.gq[0]],['g1',this.gq[1]]]);gl.drawArrays(gl.TRIANGLES,0,3);this.gq=f?[this.gt_[2],this.gt_[3]]:[this.gt_[0],this.gt_[1]]}gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,this.W,this.H);if(B)gl.scissor(0,B[0],this.W,B[1]);}
  /** play a take at u (0..n-1 in keys), seen through the lens `mod(lens)`; returns the lens or null while nothing is there */
  play(name,k,mod,g={}){const s=this.takes[name],gl=this.gl;if(!s)return null;k=Math.max(0,Math.min(s.n-1,k));let i=Math.min(s.n-2,Math.floor(k)),t=k-i;if(s.n===1){i=0;t=0}i=Math.max(0,i);const dk=s.pc&&this.clock-s.pc<3?k-(s.pk??k):0,dir=Math.sign(dk)||s.dir||1;s.dir=dir;s.pk=k;s.need(i,10);if(s.n>1)s.need(i+1,10);for(let d=2;d<=s.gop*1.6;d++){const j=i+(dir>0?d:1-d);if(j>=0&&j<s.n)s.need(j,9-d*.4)}for(let d=1;d<=s.gop*.7;d++){const j=i-dir*d;if(j>=0&&j<s.n)s.need(j,4)}
    let a=s.near(i,-1),b=s.near(Math.min(s.n-1,i+1),1);if(a<0&&b<0)return null;if(a<0)a=b;if(b<0)b=a;let o=between(s.L,i,t);if(mod)o=mod(o)||o;if(s.jar&&b<=s.jar&&s.z[0]){const r=this.jar(s,a,b,k,dk,o,g);if(r)return r}const T=b>a?Math.max(0,Math.min(1,(k-a)/(b-a))):0,ma=maps(s.L[a],o),mb=maps(s.L[b],o),po=s.po&&this.clock-s.pc<3?s.po:o,pv=maps(s.L[a],po);s.po=o;s.pc=this.clock;const tA=s.tx(a),tB=s.tx(b);tA.at=tB.at=this.clock;this.find(s,a,b,T,o,ma,mb,pv,b>a?dk/(b-a):0,{...g,po});const mid=this.moves(s,o,po,g)>1||(s.leaf||s.flow)&&Math.abs(dk)>2e-3;if(mid)this.open_();
    const ob=s.jar&&this.etch&&this.etch.t,p=ob?this.warpo:g.cards?this.warpc:this.warp,u=this.use(p);this.look(p,s,g);this.bind(p,[['cA',tA.t],['cB',tB.t],['g0',this.gq[0]],['g1',this.gq[1]],['uGrain',this.grain],['zA',s.z[a]],['zB',s.z[b]],...(ob?[['uE',this.etch.t]]:[]),...(g.cards?[['mA',this.cut(s,a)],['mB',this.cut(s,b)]]:[])]);if(g.cards){const K=g.cards,R=mul(o.B,inv3(Kof(o)));gl.uniformMatrix3fv(u.uRay,false,col(R));gl.uniform3fv(u.uEye,o.C);gl.uniform4f(u.uBx,K.hw,K.y0,K.y1,0);gl.uniform3f(u.uBz,K.z,K.z+K.t*100+.3,K.t);gl.uniform1fv(u.uX,K.x);gl.uniform2fv(u.uCt,K.ct.flat());gl.uniform3fv(u.uTa,K.a);gl.uniform3fv(u.uTb,K.b);gl.uniform3fv(u.uTc,K.c)}if(ob){const az=l=>Math.atan2(l.C[0],-l.C[1]),A=s.L[a],B=s.L[b],ray=l=>mul(l.B,inv3(Kof(l)));gl.uniformMatrix3fv(u.uRay,false,col(ray(o)));gl.uniform3fv(u.uEye,o.C);gl.uniform3f(u.uOb,.1,az(A)-az(o),az(B)-az(o));gl.uniform1f(u.uOt,T);gl.uniform2f(u.uDz,s.lo,s.hi);for(const[n,l]of[['A',A],['B',B]]){gl.uniformMatrix3fv(u['r'+n],false,col(mul(Kof(l),tr(l.B))));gl.uniformMatrix3fv(u['d'+n],false,col(ray(l)));gl.uniform3fv(u['o'+n],l.C)}}gl.uniform1f(u.uMid,mid?1:0);if(NIGHTS[name]){gl.uniform2f(u.uDz,s.lo,s.hi);gl.uniform1f(u.uKt,T);for(const[n,l]of[['A',s.L[a]],['B',s.L[b]]]){gl.uniformMatrix3fv(u['r'+n],false,col(mul(Kof(l),tr(l.B))));gl.uniform3fv(u['o'+n],l.C)}}{const R=mul(o.B,inv3(Kof(o))),k=1/(22-o.C[1]);const C=o.C,h=22-C[1],/* how wide the lens draws the ring, in cm */zr=(0-C[0])*o.B[2]+h*o.B[5]+(11.4-C[2])*o.B[8],wd=.4+.5*Math.min(1,Math.max(0,zr/(o.fd||zr)-1));gl.uniform4f(u.uPl,R[3]*k,R[4]*k,R[5]*k,NIGHTS[name]&&T>.002&&T<.998?1+wd:0);{const q=Math.min(1,Math.min(T,1-T)/.16);gl.uniform1f(u.uPk,q*q*(3-2*q))}gl.uniformMatrix3fv(u.uHp,false,col([0,1,2].map(j=>C[0]*R[3+j]+h*R[j]).concat([0,1,2].map(j=>C[2]*R[3+j]+h*R[6+j]),[R[3],R[4],R[5]])))}if(!mid)this.quad(g);else{gl.drawArrays(gl.TRIANGLES,0,3);this.close_(s,g)}s.o=o;return o}
  /** the glass on its way down: the first key is the room without it */
  jar(s,a,b,k,dk,o,g){const gl=this.gl;s.need(0,10);const c=s.tx(0);if(!c)return null;const T=b>a?Math.max(0,Math.min(1,(k-a)/(b-a))):0,h=i=>33*(1-Math.min(1,s.L[i].u))+.1,m0=maps(s.L[0],o),ma=maps(s.L[0],s.L[a]),mb=maps(s.L[0],s.L[b]),tA=s.tx(a),tB=s.tx(b),i=Math.min(s.n-2,Math.floor(k)),hn=j=>{const i=Math.max(0,Math.min(s.n-2,Math.floor(j)));return lerp(h(i),h(i+1),j-i)};for(const x of[c,tA,tB])x.at=this.clock;s.po=o;s.pc=this.clock;this.find(s,0,0,0,o,m0,m0,m0,0,{...g,blur:0,plain:1,fine:1});
    const p=this.warpg,u=this.use(p),R=mul(o.B,inv3(Kof(o)));this.look(p,s,g);this.bind(p,[['cA',tA.t],['cB',tB.t],['g0',this.gq[0]],['g1',this.gq[1]],['uGrain',this.grain],['c0',c.t],['z0',s.z[0]]]);gl.uniform1f(u.uMid,0);gl.uniform4f(u.uGl,hn(k),h(a),h(b),Math.max(-5,Math.min(5,(hn(k)-hn(k-dk))*(g.blur||0))));gl.uniform2f(u.uGo,T,0);gl.uniform3f(u.uDp,s.lo,s.hi,s.flow?1/6:1);gl.uniform3fv(u.uEye,o.C);gl.uniformMatrix3fv(u.uRay,false,col(R));for(const[n,m,q]of[['A',ma,s.L[a]],['B',mb,s.L[b]]]){gl.uniformMatrix3fv(u['h'+n],false,col(m.H));gl.uniform3fv(u['e'+n],m.e);gl.uniformMatrix3fv(u['i'+n],false,col(m.I));gl.uniform3fv(u['b'+n],m.b);gl.uniformMatrix3fv(u['r'+n],false,col(mul(Kof(q),tr(q.B))));gl.uniform3fv(u['o'+n],q.C)}this.quad(g);s.o=o;return o}
  /** how many pixels the picture has gone since the last frame, at most */
  moves(s,o,po,g){if(!g.blur||po===o)return 0;let m=0;for(const d of[s.lo,s.hi])for(const[x,y]of[[0,0],[1,0],[0,1],[1,1],[.5,.5]]){const z=1/Math.max(d,1e-4),P=mv(o.B,[(x-o.cx)/o.fx*z,(y-o.cy)/o.fy*z,z]).map((c,i)=>c+o.C[i]),q=project(po,P);m=Math.max(m,Math.hypot((q[0]-x)*this.W,(q[1]-y)*this.H))}return m*g.blur/this.fit[0]}
  /** the picture goes to a sheet of its own first */
  open_(){const gl=this.gl,B=this.bnd,k=this.gk,p=this.tiles,u=this.use(p),[sx,sy]=this.fit,on=gl.isEnabled(gl.SCISSOR_TEST);this.gb=B?[Math.max(0,Math.floor(B[0]*k)),Math.min(this.gy-1,Math.ceil((B[0]+B[1])*k))]:[0,this.gy-1];gl.bindFramebuffer(gl.FRAMEBUFFER,this.ft);gl.viewport(0,0,this.tx_,this.ty_);if(on)gl.disable(gl.SCISSOR_TEST);this.bind(p,[['g1',this.gq[1]]]);gl.uniform2f(u.uB,this.gb[0],this.gb[1]);gl.uniform2f(u.uS,this.W/sx,this.H/sy);gl.drawArrays(gl.TRIANGLES,0,3);if(on)gl.enable(gl.SCISSOR_TEST);gl.bindFramebuffer(gl.FRAMEBUFFER,this.fm);gl.viewport(0,0,this.W,this.H);if(!B)gl.invalidateFramebuffer(gl.FRAMEBUFFER,[gl.COLOR_ATTACHMENT0])}
  close_(s,g){const gl=this.gl,p=this.shut,B=this.bnd;gl.bindFramebuffer(gl.FRAMEBUFFER,null);const u=this.use(p);this.look(p,s,g);this.bind(p,[['cM',this.mid],['g1',this.gq[1]],['gN',this.til],['uGrain',this.grain]]);gl.uniform2f(u.uB,B?(B[0]+.5)/this.H:0,B?(B[0]+B[1]-.5)/this.H:1);gl.uniform1f(u.uZs,1/(.03*(s.hi-s.lo)));this.quad(g)}
  /** the outline of the cards in a key: white while it is on the way, black where there are none */
  cut(s,k){const o=this.bw||(this.bw=[0,255].map(v=>this.grey(1,1,new Uint8Array([v]))));return!s.mk?o[1]:!s.v[k]?o[0]:s.mk[k]||o[1]}
  /** the same view under several lamps, each its own key. v=[first,second,t]: between two views; w: how bright the lamps are */
  lit(name,v,w,mod,g={}){const s=this.takes[name],gl=this.gl;if(!s)return null;const[a,b,t]=Array.isArray(v)?v:[v,v,0];if(!s.L[a]||!s.L[b])return null;for(let i=0;i<w.length;i++){s.need(a+i,w[i]>0||!i?9:3);if(b!==a)s.need(b+i,w[i]>0||!i?8:3)}const A=s.tx(a);if(!A||!s.z[a])return null;const two=b!==a&&t>0&&s.tx(b)&&s.z[b],B=two?b:a;let o=two?between([s.L[a],s.L[b]],0,t):s.L[a];if(mod)o=mod(o)||o;const ma=maps(s.L[a],o),mb=maps(s.L[B],o);this.find(s,a,B,two?t:0,o,ma,mb,ma,0,{...g,blur:0,fine:1});
    const p=this.lamps,u=this.use(p);this.look(p,s,g);const T=[['g0',this.gq[0]],['g1',this.gq[1]],['uGrain',this.grain]],W=[0,0,0,0];for(let i=0;i<4;i++){const x=i<w.length&&s.tx(a+i),y=i<w.length&&(two?s.tx(b+i)||x:x);T.push(['a'+i,(x||A).t],['b'+i,(y||A).t]);if(x){W[i]=w[i];x.at=y.at=this.clock}}this.bind(p,T);gl.uniform1fv(u.uL,W);this.quad(g);s.o=o;return o}
  quad(g){const gl=this.gl;if((g.a??1)<1){gl.enable(gl.BLEND);gl.drawArrays(gl.TRIANGLES,0,3);gl.disable(gl.BLEND)}else gl.drawArrays(gl.TRIANGLES,0,3)}
  /** a flat picture from above: tile rect in css px, its place on the desk in design px, two lamps */
  tile(name,key,rect,desk,g={}){const s=this.takes[name],gl=this.gl;if(!s)return false;let ok=s.need(key,9);ok=s.need(key+1,9)&&ok;const a=s.tx(key),c=s.tx(key+1);if(!a||!c)return false;const b=this.cv,W=b.clientWidth,H=b.clientHeight,p=this.plates,u=this.use(p);this.look(p,s,{...g,over:1});const[x,y,w,h]=rect;gl.uniform4f(u.uQ,W/w,H/h,-x/w,1-(H-0)/h+y/h);gl.uniform4f(u.uD,...desk);gl.uniform2f(u.uL,g.sky??1,g.sun??1);gl.uniform1f(u.uLeaf,g.leaf||0);const t=(g.t||0)/1000,w1=Math.sin(t*.47)*.006+Math.sin(t*.83+1)*.0035,w2=Math.sin(t*.39+2)*.005+Math.sin(t*.71)*.003;gl.uniform4f(u.uSway,w1,w2*.6,w2,w1*.8);gl.uniform4fv(u.uPool,g.pool||[0,0,0,0]);
    const[dx,dy,dw,dh]=desk,I=(g.ink||[]).filter(k=>{const q=Math.hypot(k.w,k.h)/2+4;return k.w>.5&&k.x+q>dx&&k.x-q<dx+dw&&k.y+q>dy&&k.y-q<dy+dh}).slice(0,16),n=I.length,den=w*this.W/W/dw;gl.uniform1i(u.uN,n);gl.uniform1f(u.uPr,.75/den);if(n){gl.uniform4fv(u.uR,I.flatMap(k=>[k.x,k.y,k.w/2,k.h/2]));gl.uniform2fv(u.uA,I.flatMap(k=>[k.ca,k.sa]));gl.uniform4fv(u.uM,I.flatMap(k=>k.ring||[0,0,0,0]));gl.uniform3fv(u.uO,I.flatMap(k=>k.c2||[1,1,1]));gl.uniform4fv(u.uK,I.flatMap(k=>{if(k.pic){const q=k.pic,A=q.w/q.h,B=k.w/k.h;return q.t?[Math.max(0,Math.log2(q.w/(k.w*den)*(A>B?B/A:1))),A>B?B/A:1,A>B?1:A/B,2+k.slot]:[0,0,0,0]}return[...k.c,k.kind]}))}
    const ph=[0,1,2,3].map(i=>{const q=I.find(k=>k.pic&&k.slot===i);return['p'+i,q&&q.pic.t||this.grain]});a.at=c.at=this.clock;this.bind(p,[['cA',a.t],['c1',c.t],['uGobo',this.gobo],['uGrain',this.grain],...ph]);gl.drawArrays(gl.TRIANGLES,0,3);return true}
  /** a photograph out of the page, to be printed on paper */
  pic(img){const o={t:null,w:4,h:3},gl=this.gl;img.decode().then(()=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,img);gl.generateMipmap(gl.TEXTURE_2D);for(const[k,x]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,x);o.w=img.naturalWidth;o.h=img.naturalHeight;o.t=t;this.wake&&this.wake()}).catch(()=>{});return o}
  /** a soft shadow band, css px */
  shade(y,h,a0,a1,c=[0,0,0]){const gl=this.gl,p=this.shades,k=this.W/this.cv.clientWidth;this.use(p);gl.uniform4f(p.u.uC,...c,a0);gl.uniform4f(p.u.uE,...c,a1);gl.viewport(0,Math.round(this.H-(y+h)*k),this.W,Math.round(h*k));gl.enable(gl.BLEND);gl.drawArrays(gl.TRIANGLES,0,3);gl.disable(gl.BLEND);gl.viewport(0,0,this.W,this.H)}
  /** everything until the next call lands between two heights, css px from the top */
  band(a,b){const gl=this.gl,k=this.W/this.cv.clientWidth,y0=Math.round(this.H-b*k),y1=Math.round(this.H-a*k);gl.enable(gl.SCISSOR_TEST);this.bnd=[Math.max(0,y0),Math.max(0,y1-Math.max(0,y0))];gl.scissor(0,this.bnd[0],this.W,this.bnd[1])}
  open(){this.gl.disable(this.gl.SCISSOR_TEST);this.bnd=null}
  // shadow of a branch in front of the window: two layers, near and far from the paper
  leaves(){const N=256,M=512,gl=this.gl,out=new Uint8Array(N*N*4).fill(255);let sd=7;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;[[12,34,30],[24,20,26]].forEach(([bl,n,sz],ch)=>{const c=document.createElement('canvas');c.width=c.height=N;const x=c.getContext('2d',{willReadFrequently:true});x.fillStyle='#fff';x.fillRect(0,0,N,N);x.scale(N/M,N/M);x.fillStyle=x.strokeStyle='#000';x.lineWidth=3;for(let b=0;b<(ch?2:3);b++){let px=R()*M,py=R()*M,a=R()*6.28;for(let i=0;i<n;i++){const ox=px,oy=py;px+=Math.cos(a)*17;py+=Math.sin(a)*17;a+=(R()-.5)*.35;const s=i%2?1:-1,la=[],L=[];for(let k=0;k<9;k++){la.push(a+s*(.7+R()*.5));L.push(sz*(1.1+R()*.9))}[-M,0,M].forEach((dx,p)=>[-M,0,M].forEach((dy,q)=>{const A=la[4],l=L[4];x.beginPath();x.moveTo(ox+dx,oy+dy);x.lineTo(px+dx,py+dy);x.stroke();x.beginPath();x.ellipse(px+dx+Math.cos(A)*l*.8,py+dy+Math.sin(A)*l*.8,l,l*.36,A,0,7);x.fill()}))}}
      /* out of focus: three running means each way, round the edges, so the picture tiles */
      const d=x.getImageData(0,0,N,N).data,r=Math.round(bl*.72*N/M);let f=new Float32Array(N*N),g=new Float32Array(N*N);for(let i=0;i<N*N;i++)f[i]=d[i*4];const run=(f,g,u,v)=>{for(let y=0;y<N;y++){let t=0;for(let k=-r;k<=r;k++)t+=f[y*v+(k&N-1)*u];for(let z=0;z<N;z++){g[y*v+z*u]=t/(2*r+1);t+=f[y*v+(z+r+1&N-1)*u]-f[y*v+(z-r&N-1)*u]}}};for(let k=0;k<3;k++){run(f,g,1,N);run(g,f,N,1)}for(let i=0;i<N*N;i++)out[i*4+ch]=f[i]});const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,N,N,0,gl.RGBA,gl.UNSIGNED_BYTE,out);for(const[k,x]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.REPEAT],[gl.TEXTURE_WRAP_T,gl.REPEAT]])gl.texParameteri(gl.TEXTURE_2D,k,x);return t}
  /** frame coordinates 0..1 to css pixels of the canvas */
  css(p){const[sx,sy,ox,oy]=this.fit,b=this.cv;return[((p[0]-.5-ox)/sx+.5)*b.clientWidth,(1-((p[1]-.5-oy)/sy+.5))*b.clientHeight]}
}
