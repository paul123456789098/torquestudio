// the projector. light counted by a path tracer is thrown back on the walls it was taken of; skin of the walls, leaves, sun, air, water and lens are worked out here
export const NUM='const float PI=3.14159265;float sq(float x){return x*x;}float lum(vec3 c){return dot(c,vec3(.2126,.7152,.0722));}\n';
// code of the frames: a log curve, 16 stops of light. a frame lies on the card with ten bits a colour: brightness, how warm, how blue
export const CODE=`uniform float uLif; // light added to the shade, in stops
uniform vec2 uChr; // how strong the warm and the cool side of the light are allowed to be
vec3 dec(vec3 v){return (exp2(v*8.5887146)-1.)/24.;}   // log2(1+16*24)=8.5887
vec3 mk(vec3 t){float y=t.r;y+=uLif*.11643*(1.-smoothstep(.10,.44,y));vec2 c=(t.gb-.5)*.5;c*=c.x>c.y?uChr.x:uChr.y;vec3 v=dec(vec3(y+c.x,y,y+c.y));return vec3(v.x,max((v.y-.2126*v.x-.0722*v.z)/.7152,0.),v.z);}
vec3 lay(sampler2DArray t,vec2 q,float l){return mk(textureLod(t,vec3(q,l),0.).rgb);}
vec3 lay(sampler2D t,vec2 q,vec4 R){vec2 e=.6/vec2(textureSize(t,0));return mk(textureLod(t,clamp(R.xy+q*R.zw,R.xy+e,R.xy+R.zw-e),0.).rgb);}
`;
// a frame as it travels: a small calm picture with sixteen bits and, on top of it, what is sharper. laid together once, on the card
export const JOIN_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX,uBs;uniform vec2 uS;void main(){vec2 h=1./vec2(textureSize(uX,0));vec2 a=vec2(uv.x,uv.y*2./3.+1./3.);a.y=max(a.y,1./3.+h.y*.5);vec2 s=vec2(uv.x*.5,uv.y/3.);vec2 l=h*.5,u=vec2(.5,1./3.)-h*.5;s=clamp(s,l,u);float d=textureLod(uX,a,0.).r*(255./254.)-(127./254.);d=sign(d)*d*d*4.;float y=textureLod(uBs,uv,0.).r+d;vec2 c=vec2(textureLod(uX,s,0.).r,textureLod(uX,vec2(s.x+.5,s.y),0.).r);c=atanh(clamp(c,.004,.996)*2.-1.)/8.;ivec2 p=ivec2(gl_FragCoord.xy)&3;float b=float((p.x^p.y)&1)*.5+float(((p.x^p.y)>>1)&1)*.125+float(p.y&1)*.25+float((p.y>>1)&1)*.0625;o=vec4(clamp(y,0.,1.)+(b-.47)/1023.,c*2.+.5,1.);}`;
export const MESH_VS=`layout(location=0) in vec3 aP;layout(location=1) in float aT;layout(location=2) in vec2 aU;uniform mat4 uVP,uM;uniform vec3 uLo,uSz;uniform vec4 uUv;uniform vec2 uSwy;out vec3 vP;out vec2 vU;out vec3 vO;flat out float vT;void main(){vU=uUv.xy+aU*uUv.zw;vec3 l=uLo+aP*uSz;if(uSwy.x>0.){float t=uSwy.y,k=exp(-pow((l.z-.62)/.26,2.));l.x+=uSwy.x*(k*.020*(sin(t*1.7+l.x*9.+l.z*4.)+.5*sin(t*2.9+l.y*7.))+.010*l.z*sin(t*.43)+.004*l.z*sin(t*1.05));l.y+=uSwy.x*(k*.018*sin(t*1.4+l.x*8.)+.006*l.z*sin(t*.61+1.));}vO=l;vec4 p=uM*vec4(l,1.);vP=p.xyz;vT=aT;gl_Position=uVP*p;}`;
// the skin of cast concrete out of a photograph: tone and relief of a real wall, cut anew for every panel; joints, tie holes and what the rain has left are drawn at the sharpness of the screen
export const FIELD_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX;float sl(vec2 q){float d=textureLod(uX,q,0.).r*2.-1.;d=abs(d)<.006?0.:d;return sign(d)*d*d*.5+.5;}void main(){vec2 h=.5/vec2(textureSize(uX,0));float y=1./3.+uv.y*2./3.;vec2 q=vec2(clamp(uv.x*.5,h.x,.5-h.x),clamp(uv.y/3.,h.y,1./3.-h.y));o=vec4(textureLod(uX,vec2(uv.x,max(y,1./3.+h.y)),0.).r,sl(q),sl(q+vec2(.5,0.)),1.);}`;
export const SKIN=`uniform sampler2D uFd;uniform vec4 uPan,uSk;uniform float uSeed; // panel: width, height, how much one differs from the next, tie holes. skin: what runs down it, relief, scale, 1 for a floor
float h21(vec2 p){p=fract(p*vec2(.1031,.1097));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
vec4 h42(vec2 p){vec4 q=fract(vec4(p.xyx,p.y)*vec4(.1031,.1030,.0973,.1099));q+=dot(q,q.wzxy+33.33);return fract((q.xxyz+q.yzzw)*q.zywx);}
vec3 fd(vec2 q,vec2 a,vec2 b){vec3 t=textureGrad(uFd,q,a,b).rgb-.5;return t*vec3(1.2,.4,.4);}
float nz(vec2 q,float l){return clamp(.5+(textureLod(uFd,q,l).r-.5)*5.2,0.,1.);}
float cvr(float d,float w,float a,float b){return (clamp(d+.5*w,a,b)-clamp(d-.5*w,a,b))/w;}
// one direction of joints: d how far, sd to which side, n how the paste has run there. gives tone and slope
vec2 joint(float d,float sd,float n,float n2,float w,float st){float J=mix(.0012,.0036,n),D=mix(.35,1.,smoothstep(.15,.6,n2)),k=cvr(d,w,-J,J),e=cvr(d,w,J,J+.007)*clamp(d/w*2.,0.,1.);float b=exp(-d/mix(.006,.045,n2*n2))*min(1.,.03/w);return vec2(log(1.-.60*D*k)-b*mix(-.012,.075,n)-e*.05*D,sd*e*.30*D+st*e);}
float skin(vec2 m,out vec2 h,out float ch){vec2 gx=dFdx(m),gy=dFdy(m),w=vec2(length(vec2(gx.x,gy.x)),length(vec2(gx.y,gy.y)))+1e-5;float W=max(w.x,w.y),K=uSk.z/4.096;h=vec2(0);vec2 c=vec2(0),f=m,P=uPan.xy,s=vec2(1);vec4 r=vec4(.37,.71,.83,.79);bool pan=P.x>0.;
 if(pan){c=floor(m/P);f=m-c*P;r=h42(c+uSeed);s=vec2(r.z<.5?-1.:1.,r.w<.5?-1.:1.);}
 vec3 A=fd((f*s)*K+r.xy*9.7,gx*s*K,gy*s*K),B=fd(m*K*.21+uSeed*.37,gx*K*.21,gy*K*.21);float t=A.x*1.12+B.x*.62;h+=(A.yz*s+B.yz*.10)*uSk.y;
 float nr=1.-smoothstep(.0005,.0016,W);if(nr>0.){vec3 D=fd(m*K*5.3+.31,gx*K*5.3,gy*K*5.3);t+=D.x*.40*nr;h+=D.yz*.55*nr*uSk.y;}
 ch=(textureLod(uFd,m*.037+uSeed*.21+.4,2.5).r-.5)*1.2;
 if(uSk.x>0.){vec2 q=vec2(K*1.7,K*.075);vec3 R=fd(m*q+uSeed*.13,gx*q,gy*q);t+=uSk.x*(R.x*1.05-.02);ch+=uSk.x*R.x*.3;}
 if(!pan)return t;
 t+=uPan.z*3.4*(r.y*2.-1.);h+=(vec2(r.z,r.x)-.5)*.0085+(f/P-.5)*(.004+.006*r.w);
 {vec2 d=min(f,P-f),i=floor(m/P+.5),sd=vec2(f.x<P.x*.5?1.:-1.,f.y<P.y*.5?1.:-1.);
  vec2 qx=vec2(m.y*.23+i.x*.371,i.x*.173+uSeed*.1),qy=vec2(m.x*.23+i.y*.271,i.y*.219+uSeed*.1+.5);
  if(d.x<.2+w.x){vec2 a=joint(d.x,sd.x,nz(qx,2.),nz(qx*.31+.4,2.),w.x,(h21(vec2(i.x,c.y)+uSeed)-.5)*.16);t+=a.x;h.x+=a.y;}
  if(d.y<.2+w.y){vec2 a=joint(d.y,sd.y,nz(qy,2.),nz(qy*.31+.4,2.),w.y,(h21(vec2(c.x,i.y)+uSeed+7.)-.5)*.16);t+=a.x;h.y+=a.y;}}
 if(uPan.w>0.){vec2 g=vec2(floor(f.x/P.x*3.),floor(f.y/P.y*2.)),q=vec2(f.x-P.x*(g.x+.5)/3.,f.y-P.y*(g.y+.5)/2.);vec4 e=h42(c*vec2(3,2)+g+uSeed+31.);float l=length(q),R=.0150+.0022*e.x,a=clamp((R-l)/W+.5,0.,1.)*min(1.,2.*R/W*2.*R/W*.785);
  t+=log(1.-uPan.w*a*mix(.40,.66,e.y)*(1.-.35*smoothstep(R*.1,R*.95,l)));h+=uPan.w*a*q/max(l,1e-4)*smoothstep(R*.45,R*.85,l)*(1.-smoothstep(R*.9,R*1.05,l))*1.3*min(1.,.012/W);
  t+=min(1.,.03/W)*(.030*e.z-.008)*exp(-sq((l-R*1.55)/(R*.55)))*step(R,l);
  if(uSk.x>0.&&q.y<0.)t-=uSk.x*.13*e.w*e.w*exp(q.y/.17)*smoothstep(.011,.002,abs(q.x+.006*(nz(vec2(m.y*.9,e.x*7.),1.)-.5)))*min(1.,.012/w.x);}
 return t;}
`;
// what lies behind an opening is drawn only where one looks through it
export const CUT=`uniform vec4 uPr;uniform float uPy,uCut;uniform vec3 uCw;void cut(vec3 p){if(uCut<.5)return;vec2 q=uCw.xz+(p.xz-uCw.xz)*(uPy-uCw.y)/(p.y-uCw.y);if(q.x<uPr.x||q.x>uPr.z||q.y<uPr.y||q.y>uPr.w)discard;}\n`;
// the set as the lens sees it: which way a surface looks, what it is, its colour; and what the relief of its skin does to the sun and to the rest of the light
export const GBUF_FS=`in vec3 vP;in vec2 vU;in vec3 vO;flat in float vT;uniform vec3 uC;uniform vec4 uClip,uTin;uniform vec2 uHide;uniform vec3 uSn,uAb;uniform vec3 uRs[24];uniform vec4 uLq;layout(location=0) out vec4 o;layout(location=1) out vec4 a;layout(location=2) out vec4 b;
${NUM}${SKIN}${CUT}
void main(){vec2 h;float ch,t=exp(skin(vU,h,ch));vec3 px=dFdx(vP),py=dFdy(vP);vec2 ux=dFdx(vU),uy=dFdy(vU);if(uTin.w<.5){t=1.;h=vec2(0);ch=0.;}cut(vP);if((uClip.w!=0.&&dot(vO,uClip.xyz)<uClip.w)||abs(vT-uHide.x)<.5||abs(vT-uHide.y)<.5)discard;vec3 n=normalize(cross(px,py));if(dot(n,uC-vP)<0.)n=-n;
 float D=ux.x*uy.y-uy.x*ux.y;vec3 q=n;if(abs(D)>1e-12){vec3 T=(px*uy.y-py*ux.y)/D,B=(py*ux.x-px*uy.x)/D;q=normalize(n-T*h.x-B*h.y);}
 vec3 S=vT>99.5?uRs[int(vT-99.5)]:uSn;if(uLq.w>0.&&abs(vT-116.)<.5)S=normalize(uLq.xyz-vP);float nl=dot(n,S),rs=nl>.02?clamp(dot(q,S)/max(nl,.10)+1.-nl/max(nl,.10),.12,1.9):1.,ra=clamp(1.+dot(q-n,uAb),.4,1.6);
 ch=ch>0.?ch*.80:ch*.42;vec3 tc=t*(1.+ch*vec3(.26,.03,-.40));o=vec4(n*.5+.5,vT/255.);a=vec4(uTin.rgb*tc,t);b=vec4(rs*.5,ra*.5,.5+ch,1.);}`;
export const NONE_FS='void main(){}';
export const NEAR_FS='uniform float uNr;void main(){if(1./gl_FragCoord.w<uNr)discard;}'; // what stands nearer than that is not there for this frame
export const UNDER_FS='in vec3 vP;void main(){if(vP.z>34.6)discard;}';
// what stands in front is taken one point wider: the mixed colours along its outline never land on what is behind it
export const WIDE_FS='uniform highp sampler2D uD;void main(){ivec2 p=ivec2(gl_FragCoord.xy),e=textureSize(uD,0)-1;float m=1.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++)m=min(m,texelFetch(uD,clamp(p+ivec2(x,y),ivec2(0),e),0).r);gl_FragDepth=m;}';
// light through the lettering: how much of the sun a point sees past a wall 0<y<D with openings F (metres, positive inside)
export const WALL=`uniform sampler2D uF;uniform vec4 uFr;uniform float uFk,uD;uniform vec3 uS;uniform vec4 uMan;
float sdf(vec2 q){vec2 u=(q-uFr.xy)/uFr.zw;if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)return -1.;return (textureLod(uF,u,0.).r-.5)*uFk;}
float manS(vec3 p){if(uMan.w<=0.)return 1.;float q=dot(uS.xy,uS.xy),t=dot(uMan.xy-p.xy,uS.xy)/q;if(t<=0.)return 1.;vec2 d=p.xy+uS.xy*t-uMan.xy;float z=p.z+uS.z*t,b=.004*t+.012,r=mix(.20,.135,smoothstep(1.32,1.48,z));return 1.-smoothstep(b,-b,length(d)-r)*smoothstep(uMan.w+b,uMan.w-b,z);}
// between the pillars at the sides of the hall the next pillar stands in the sun's way
float finV(vec3 p){float h=abs(p.x)-13.87;if(h<=0.||p.y>=0.)return 1.;float sx=-sign(p.x)*uS.x,t1=sx>1e-4?h/sx:1e3,u=(p.y+2.6)/4.9,n=ceil(u+.043);return n<=0.&&(n-.049-u)*4.9<uS.y*t1?0.:1.;}
float sunV(vec3 p){if(p.y>=uD)return 1.;if(finV(p)<=0.)return 0.;float t0=max(0.,-p.y/uS.y),t1=(uD-p.y)/uS.y,r=1e3,w=.0046*(t0+.35*(t1-t0))+.007,s=0.;vec2 a=p.xz+uS.xz*t0,d=uS.xz*(t1-t0);float L=max(length(d),1e-4);d/=L;for(int k=0;k<16;k++){float q=sdf(a+d*s);r=min(r,q);if(q<-w||s>=L)break;s=min(L,s+max(q*.92,L*.055));}return smoothstep(-w,w,r)*manS(p);}
// the same for the air: a few steps through the wall are enough
float sunA(vec3 p){if(p.y>=uD)return 1.;float t0=max(0.,-p.y/uS.y),t1=(uD-p.y)/uS.y,r=1e3;for(int k=0;k<4;k++){float t=mix(t0,t1,float(k)/3.);r=min(r,sdf(p.xz+uS.xz*t));}float w=.0046*(t0+.35*(t1-t0))+.007;return smoothstep(-w,w,r)*manS(p);}
`;
// a lid with seven round holes, 35 m up: which of the sun gets through it. the edge of a disc of light is as soft as the way it has come is long
export const LID=`uniform float uSw;
float lid(vec3 p){if(p.z>35.)return 1.;float v=0.,t0=(35.-p.z)/uS.z,t1=(35.75-p.z)/uS.z,w=.0046*t0+.008;vec2 a=p.xy+uS.xy*t0,b=p.xy+uS.xy*t1;for(int k=0;k<7;k++){float q=1.0471976*float(k)+.26;vec3 h=k==0?vec3(0,0,1.95):vec3(5.6*cos(q),-5.6*sin(q),2.2);v=max(v,smoothstep(-w,w,h.z-max(length(a-h.xy),length(b-h.xy))));}return v;}
`;
export const SHAD=`uniform highp sampler2DShadow uSh;uniform mat4 uShM;float shad(vec3 p){vec4 q=uShM*vec4(p,1.);vec3 s=q.xyz*.5+.5;if(s.x<0.||s.y<0.||s.x>1.||s.y>1.)return 0.;return textureLod(uSh,vec3(s.xy,s.z-.0004),0.);}\n`;
// shade of the trees where the sun moves: seen from the sun, softer the longer the way
export const TREE=`uniform highp sampler2DShadow uPs;uniform mat4 uPsM;uniform vec2 uPsK; // on, softness in points of the map
float treeS(vec3 p,float bias){if(uPsK.x<=0.)return 1.;vec4 q=uPsM*vec4(p,1.);vec3 s=q.xyz*.5+.5;if(s.x<=0.||s.y<=0.||s.x>=1.||s.y>=1.)return 1.;float a=0.,e=uPsK.y/float(textureSize(uPs,0).x);for(int i=0;i<8;i++){float r=sqrt((float(i)+.5)/8.),t=float(i)*2.3999632;a+=textureLod(uPs,vec3(s.xy+e*r*vec2(cos(t),sin(t)),s.z-bias),0.);}return a/8.;}
float treeA(vec3 p){if(uPsK.x<=0.)return 1.;vec4 q=uPsM*vec4(p,1.);vec3 s=q.xyz*.5+.5;if(s.x<=0.||s.y<=0.||s.x>=1.||s.y>=1.)return 1.;return textureLod(uPs,vec3(s.xy,s.z-.003),0.);}
`;
// leaves: blades with a fold and a bend of their own, each with the light its two sides have been given. what the sun adds where it moves is counted here
export const LEAF_VS=`layout(location=0) in vec3 aB;layout(location=1) in vec4 aI;layout(location=2) in vec4 aJ;layout(location=3) in vec4 aF;layout(location=4) in vec4 aG;layout(location=5) in vec4 aH;layout(location=6) in vec2 aK;uniform mat4 uVP;uniform vec3 uLo,uSz,uOff,uC,uR0,uR1,uB0,uB1,uT0,uT1,uSun;uniform vec4 uLn; // longest leaf, width, gain of the light, size
uniform vec3 uWi;uniform vec4 uShr;uniform float uLive;uniform vec4 uPf,uDup;uniform vec2 uBd;flat out vec3 vL,vF,vR;out vec3 vP,vN;out vec2 vB; // uPf: how wide the blade is at four places, uBd: how far it bends
${NUM}${WALL}${LID}${TREE}
vec3 oct(vec2 e){e=e*2.-1.;vec3 v=vec3(e,1.-abs(e.x)-abs(e.y));float t=max(-v.z,0.);v.xy+=vec2(v.x>=0.?-t:t,v.y>=0.?-t:t);return normalize(v);}
vec3 sway(vec3 p,float f){float t=uWi.x;return uWi.y*f*vec3(sin(t*.62+p.x*.31+p.z*.17)*.62+sin(t*1.33+p.x*.7+p.y*.4)*.26,sin(t*.51+p.y*.35+1.)*.50+sin(t*1.17+p.x*.5)*.20,sin(t*.93+p.x*.8+p.y*.6)*.12);}
vec3 dl(vec3 v){return (exp2(v*6.)-1.)/63.*uLn.z;}
void main(){vec3 P0=uLo+aI.xyz*uSz;float w16=floor(aI.w*65535.+.5),an=floor(w16/256.),ln=(w16-an*256.)/255.*uLn.x;vec3 D=oct(aJ.xy),a=abs(D.z)<.9?vec3(0,0,1):vec3(1,0,0),s0=normalize(cross(D,a)),n0=cross(s0,D);float A=an/256.*6.2831853;vec3 N=cos(A)*n0+sin(A)*s0;float cg=1.;if(uDup.y<.99){vec3 q=fract(sin(vec3(dot(P0,vec3(127.1,311.7,74.7)),dot(P0,vec3(269.5,183.3,246.1)),dot(P0,vec3(113.5,271.9,124.6)))+uDup.x*vec3(17.3,31.7,47.1))*43758.5453)*2.-1.;P0+=q*ln*uDup.z;D=normalize(D+q.yzx*.42);N+=q.zxy*.5;N=normalize(N-D*dot(N,D));ln*=uDup.y*(1.+.32*q.x);cg=(1.+uDup.w*.8*dot(N,uS))*(1.+uDup.w*(sin(P0.x*8.3+P0.z*1.1)*sin(P0.y*8.3-P0.z*.9)+.45*sin(P0.x*19.+P0.z*1.7+2.)*sin(P0.y*17.-P0.z*2.3)));} // one counted leaf stands for a twig of small ones
 float ph=fract(P0.x*7.13+P0.y*3.71+P0.z*5.37),fl=uWi.z*aJ.z*(sin(uWi.x*(1.9+ph*2.2)+ph*43.)+.5*sin(uWi.x*(4.1+ph)+ph*17.));vec3 D1=normalize(D+N*fl*.22),N1=normalize(N-D1*dot(N,D1)),S=cross(D1,N1);float W=ln*uLn.y*.5;float hw=aB.z<-.5?0.:uPf[int(aB.z+.5)],bd=mix(uBd.x,uBd.y,fract(ph*7.31))*(N1.z<0.?-1.:1.),fo=.30+.22*fract(ph*13.7);vec3 P=P0+sway(P0,aJ.z)+D1*ln*aB.x*(1.-.16*bd*bd*aB.x)+S*W*hw*aB.y+N1*(W*fo*hw*abs(aB.y)-bd*ln*.5*aB.x*aB.x);P=P0+(P-P0)*uLn.w;vN=N1-S*aB.y*fo+D1*bd*aB.x;vF=N1;vec3 Pm=P;float u=aB.x,sf=0.,su=0.;
 // a blade of a reed is a chain of pieces: here they are drawn as one ribbon that narrows from the water to its tip
 float Q=floor(aG.z*255.+.5),sn=mod(floor(Q/8.),16.);if(sn>.5){float sj=mod(Q,8.),w0=1.-.72*sj/sn,w1=sj+1.5>sn?(Q>127.5?.30:.05):1.-.72*(sj+1.)/sn,l1=ln/1.1;u=aB.z<-.5?aB.x:aB.z/3.;hw=aB.z<-.5?0.:mix(w0,w1,u)/.72;ph=fract(aJ.w*157.31);S=cross(D,N);vec3 q=P0+D*l1*u;P=q+sway(q,mix(aJ.z,aG.w,u))+S*W*hw*aB.y+N*(W*.34*hw*abs(aB.y)-l1*.13*u*(1.-u));N1=N;vN=N-S*aB.y*.34;vF=N;Pm=P0+D*l1*.5;su=u;u=(sj+u)/sn;sf=.25;}
 vR=vec3(uDup.y<.99?.225+.55*ph:ph,fract(ph*5.17),fract(ph*11.3));
 vec3 F=dl(aF.rgb),B=dl(vec3(aF.a,aG.rg));if(sn>.5){F=mix(F,dl(aH.rgb),su);B=mix(B,dl(vec3(aH.a,aK)),su);}bool f=dot(N1,uC-Pm)>0.;vec3 c=f?mix(F,B,sf):mix(B,F,sf);
 if(uLive>0.){float nl=dot(N1,uS);nl=f?nl:-nl;vec3 r=f?mix(uR0,uR1,aJ.w):mix(uB0,uB1,aJ.w),tr=mix(uT0,uT1,aJ.w);if(abs(nl)>.02){float v=(uSw>.5?lid(P0):sunV(P0))*treeS(P0,.0045);vec3 V=normalize(uC-P),H=normalize(V+uS);c+=uSun*v*((nl>0.?r*nl:tr*-nl)/PI+(nl>0.?.05*pow(max(dot(f?N1:-N1,H),0.),24.):0.));}}
 if(!f){vN=-vN;vF=-vF;}vL=c*max(cg,.30);vB=vec2(u,aB.y);P.xz=(P.xz-vec2(0,1.77))*uShr.w+vec2(0,1.77)+uShr.xy*(P.y+uShr.z);vP=P+uOff;gl_Position=uVP*vec4(vP,1.);}`;
export const LEAF_FS=`flat in vec3 vL,vF,vR;in vec3 vP,vN;in vec2 vB;uniform vec4 uAx;uniform vec4 uVn;uniform vec3 uTi;layout(location=0) out vec4 o;layout(location=1) out vec4 a;layout(location=2) out vec4 b; // uAx: the strongest light and how much a curved blade answers to it. uVn: side veins, their slant, notches of the edge, gloss
${CUT}void main(){vec3 n=normalize(cross(dFdx(vP),dFdy(vP)));if(dot(n,uCw-vP)<0.)n=-n;cut(vP);float r=abs(vB.y),u=vB.x,w=fwidth(vB.y);if(uVn.x<0.){float hq=(vB.y*.5+.5)*-uVn.x,hr=fract(sin(floor(hq)*12.9+vR.x*78.2)*437.5),fz=fwidth(hq);if(fz<.8&&(abs(fract(hq)-.5)>.36-.20*u||u>.70+.30*hr))discard;} // a plume is a tuft of hairs
 float sp=1.;vec3 sc=vec3(1);if(uVn.z<0.){float fw=(fwidth(u)+w*uVn.y)*uVn.x,k=(u-r*uVn.y)*uVn.x+step(0.,vB.y)*.5+vR.x*3.,e=abs(fract(k)-.5),tw=(.42-.17*r)*(.84+.16*sin(r*31.+vR.y*9.)),near=clamp(1.7-fw*2.,0.,1.);if(near>.0&&r>.12?e>tw+.5-.5*near:r>.70)discard;sp=mix(1.,(.70+.52*fract(sin(floor(k)*7.7+vR.z*41.)*91.7))*(1.12-.42*smoothstep(0.,.42,e)),near);sc=mix(vec3(.56,.60,.66),vec3(1.20,1.14,.92),smoothstep(.0,.95,u));} // a spray of a cypress: side twigs along a stem, dark at the foot, young at the tip
 if(uVn.z>0.&&r>1.-uVn.z*(exp(-((u-.33)*(u-.33))/.0042)+.72*exp(-((u-.63)*(u-.63))/.0055)))discard;
 b=vec4(.5,.5,.5,1.);o=vec4(n*.5+.5,30./255.);float near=clamp(1.35-w*1.5,0.,1.),rib=smoothstep(.09+w,.015,r),q=(u-r*uVn.y)*uVn.x,qw=fwidth(q),ve=smoothstep(.34-qw,.5,abs(fract(q)-.5))*smoothstep(1.,.5,r)*clamp(1.3-qw*2.6,0.,1.);vec3 m=normalize(vN),V=normalize(uCw-vP);float l=clamp(1.+uAx.w*dot(m-vF,uAx.xyz),.45,1.7);
 vec3 c=vL*l*(.76+.48*vR.x)*(1.+(vR.y-.5)*vec3(.18,.05,-.24));c*=sp*sc;c*=1.+near*(uVn.z<0.?0.:.30*rib+.13*ve-.13*r*r+.12*(u-.45));c*=1.-near*.20*smoothstep(.16,.09,r)*smoothstep(.03,.09,r)*(1.-rib);
 float L=dot(vL,vec3(.2126,.7152,.0722));c=mix(vec3(dot(c,vec3(.2126,.7152,.0722))),c,.86)*vec3(1.01,.95,.99);c+=L*uVn.w*pow(max(dot(reflect(-V,m),uAx.xyz),0.),7.)*vec3(1.,.98,.92);a=vec4(max(c*uTi,0.),1.);}`;
export const WOOD_VS=`layout(location=0) in vec4 aP;layout(location=1) in vec4 aL;layout(location=2) in vec2 aN;uniform mat4 uVP;uniform vec3 uLo,uSz,uOff,uC,uSun,uR0;uniform vec4 uLn;uniform vec3 uWi;uniform vec4 uShr;uniform float uLive;out vec3 vL;out vec3 vP;
${NUM}${WALL}${LID}${TREE}
vec3 oct(vec2 e){e=e*2.-1.;vec3 v=vec3(e,1.-abs(e.x)-abs(e.y));float t=max(-v.z,0.);v.xy+=vec2(v.x>=0.?-t:t,v.y>=0.?-t:t);return normalize(v);}
vec3 sway(vec3 p,float f){float t=uWi.x;return uWi.y*f*vec3(sin(t*.62+p.x*.31+p.z*.17)*.62+sin(t*1.33+p.x*.7+p.y*.4)*.26,sin(t*.51+p.y*.35+1.)*.50+sin(t*1.17+p.x*.5)*.20,sin(t*.93+p.x*.8+p.y*.6)*.12);}
void main(){vec3 P0=uLo+aP.xyz*uSz;vec3 N=oct(aN);vec3 c=(exp2(aL.rgb*6.)-1.)/63.*uLn.z;if(uLive>0.){float nl=dot(N,uS);if(nl>0.)c+=uSun*uR0*aL.a*2.*nl/PI*(uSw>.5?lid(P0):sunV(P0))*treeS(P0,.0075);}vL=c;vP=P0+sway(P0,aP.w);vP.xz=(vP.xz-vec2(0,1.77))*uShr.w+vec2(0,1.77)+uShr.xy*(vP.y+uShr.z);vP+=uOff;gl_Position=uVP*vec4(vP,1.);}`;
// bark: long furrows that part and meet again, plates between them, and the light that lies on their sides; gone where the lens could not tell them apart
export const WOOD_FS=`in vec3 vL;in vec3 vP;uniform vec4 uAx;layout(location=0) out vec4 o;layout(location=1) out vec4 a;layout(location=2) out vec4 b;
${CUT}float h31(vec3 p){p=fract(p*vec3(.1031,.1097,.1137));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float vn3(vec3 p){vec3 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float rd(vec3 p){return 1.-abs(2.*vn3(p)-1.);}
void main(){vec3 n=normalize(cross(dFdx(vP),dFdy(vP)));if(dot(n,uCw-vP)<0.)n=-n;b=vec4(.5,.5,.5,1.);float w=length(fwidth(vP));cut(vP);vec3 q=vP+.045*vec3(vn3(vP*vec3(5,5,1.6)),vn3(vP*vec3(5,5,1.6)+9.),0.)+.012*vec3(vn3(vP*vec3(21,21,6)),vn3(vP*vec3(21,21,6)+5.),0.);
 float k1=clamp(1.5-w*30.,0.,1.),k2=clamp(1.4-w*70.,0.,1.),k3=clamp(1.4-w*190.,0.,1.),f1=rd(q*vec3(19,19,1.9)),f2=rd(q*vec3(43,43,5.5)+f1*.7),f3=vn3(vP*vec3(150,150,46)),cut_=smoothstep(.72,.97,f1)*k1,cr=smoothstep(.70,.96,f2)*k2;
 float h=-.0085*cut_-.0040*cr+.0012*f3*k3+.0030*vn3(vP*vec3(9,9,4));vec3 px=dFdx(vP),py=dFdy(vP),r1=cross(py,n),r2=cross(n,px);float D=dot(px,r1);vec3 g=sign(D)*(dFdx(h)*r1+dFdy(h)*r2);vec3 m=normalize(abs(D)*n-g*1.0);float l=clamp(1.+uAx.w*1.7*dot(m-n,uAx.xyz),.35,1.8);o=vec4(n*.5+.5,30./255.);
 float t=1.10*(1.-.62*cut_)*(1.-.34*cr)*(.88+.24*mix(.5,f3,k3))*(.86+.28*vn3(vP*vec3(3.1,3.1,1.3)+4.));vec3 c=vL*t*l;c=mix(c,vL*vec3(.90,1.02,.78),.30*smoothstep(.52,.75,vn3(vP*vec3(4,4,2.3)+17.)));a=vec4(c,1.);}`;
// the lamp of ten in the evening: six sheets in a ring, coloured glass in their windows
export const LANT=`uniform sampler2DArray uLs,uLk;uniform vec4 uLp;uniform vec2 uLr;const float AP=.4572614,UN=.40;
float lampV(vec3 p,out float r2,out vec3 gl){gl=vec3(1);vec3 d=p-uLp.xyz;r2=dot(d,d);float a=atan(d.x,d.y)+uLr.x,k=floor(a/(PI/3.)+.5),b=a-k*PI/3.,h=length(d.xy);float s=AP/(h*cos(b));if(s>1.)return d.z<-.04?0.:1.;float u=tan(b)*AP/UN,v=(d.z*s+.13)/UN;vec2 q=vec2(-u/1.32+.5,(v+.05)/1.09);if(q.y<0.)return 0.;if(q.y>1.)return 1.;if(q.x<0.||q.x>1.)return 0.;float l=mod(k+60.,6.);float f=(textureLod(uLs,vec3(q,l),0.).r-.5)*.24*UN,w=uLr.y*(1.-s)+.0008;vec4 g=textureLod(uLk,vec3(q,l),0.);gl=mix(vec3(1),pow(g.rgb,vec3(2.8))*1.7,g.a);return smoothstep(-w,w,f);}
`;
export const FILM_FS=`in vec2 uv;layout(location=0) out vec4 o;
uniform sampler2D uDep,uG,uPap,uRel;uniform float uLa,uBq[24];uniform mat4 uIVP,uVP;uniform vec3 uC;uniform int uMode;uniform float uE;
uniform sampler2DArray uKey,uLo;uniform highp sampler2DArrayShadow uKd;uniform mat4 uKm[4];uniform vec4 uKi[4];uniform int uKn; // layer or -1, index in lo, 1/exposure, weight
uniform sampler2D uA0,uIa;uniform mat4 uAm;uniform vec4 uAe;uniform vec4 uIw;uniform vec4 uIo[4];uniform vec3 uSun;uniform vec3 uIe;
uniform sampler2D uRef;uniform vec4 uWat;uniform float uT;uniform vec3 uSkyC;
uniform mat4 uBm;uniform vec4 uBay[24];uniform vec4 uBex[24];uniform vec2 uBeh[24];uniform float uYo[25];uniform sampler2DArray uMask;uniform vec4 uBv;uniform sampler2DArray uPaint;uniform vec4 uPo[10],uPu[10],uPv[10],uPc[10];uniform int uPn;uniform vec4 uOg;uniform vec4 uSkP;uniform vec3 uSkA,uSkB,uSkG,uSkS;uniform float uTy,uA0k,uRev;
uniform float uSr;uniform vec4 uSq; // uF holds the openings of the wall, or that line, or the creeper of ten years: they never meet, and a Mac reads sixteen pictures at a time, not more. a line written in the sky: on, how high it stands, width, height
uniform vec3 uOff,uTint;uniform vec4 uPr;uniform float uPy,uDr;uniform vec4 uShr;uniform int uPart; // an opening through which the next scene is seen: its rectangle on the plane y
${NUM}${CODE}${WALL}${LID}${LANT}${TREE}
// a frame holds the light only; the skin of the wall is laid back on by the page
vec3 key(int i,vec2 q){vec4 k=uKi[i];return (k.x>=0.?lay(uKey,q,k.x):lay(uLo,q,k.y))*k.z;}
const vec4 ALL=vec4(0,0,1,1);
float wave(vec2 p,float t){float a=0.;a+=sin(dot(p,vec2(1.7,.6))+t*1.1);a+=.7*sin(dot(p,vec2(-1.1,2.3))+t*1.5+1.);a+=.5*sin(dot(p,vec2(3.9,-1.6))+t*2.1+2.);a+=.35*sin(dot(p,vec2(-4.6,-5.2))+t*2.7);a+=.22*sin(dot(p,vec2(9.3,4.1))-t*3.6);return a;}
vec2 waveN(vec2 p,float t){float e=.02,h=wave(p,t);return vec2(wave(p+vec2(e,0),t)-h,wave(p+vec2(0,e),t)-h)/e;}
// the place in the old frame where this very surface is seen: at an outline step aside to the side that belongs to it. the comparison is soft, so the outline is not a staircase
vec3 gN=vec3(0,0,1);
float dz(float l){return 900.*(1.-.08/max(l,.081))/(900.-.08);}
// how the distance changes on this plane across the old picture; one over the distance is a straight line there. gD: how squarely that camera saw the wall, below nothing it stood behind it
float gD=1.;uniform float uGz,uRv;
vec2 slope(mat4 M,vec4 q){vec3 r0=vec3(M[0][0],M[1][0],M[2][0]),r1=vec3(M[0][1],M[1][1],M[2][1]),r3=vec3(M[0][3],M[1][3],M[2][3]),t1=normalize(cross(gN,abs(gN.z)<.9?vec3(0,0,1):vec3(1,0,0))),t2=cross(gN,t1);vec2 n=q.xy/q.w,a=(vec2(dot(r0,t1),dot(r1,t1))-n*dot(r3,t1))*.5/q.w,b=(vec2(dot(r0,t2),dot(r1,t2))-n*dot(r3,t2))*.5/q.w;float la=dot(r3,t1),lb=dot(r3,t2),D=a.x*b.y-a.y*b.x;gD=D*4.*q.w*q.w/(length(r0)*length(r1));D=abs(D)<1e-9?1e-9:D;return vec2(la*b.y-lb*a.y,lb*a.x-la*b.x)/D;}
float cov(vec2 s,vec2 o,float l,float w,vec2 h,float tl){float d=1./max(1./w+dot(h,o),1e-3);return texture(uKd,vec4(s+o,l,dz(d-tl)))-texture(uKd,vec4(s+o,l,dz(d+tl)));}
vec2 snap(vec2 s,float l,mat4 M,vec4 q,out float v){vec2 g=slope(M,q),px=1./vec2(textureSize(uKd,0).xy),h=-g/(q.w*q.w);if(gD<=0.){v=0.;return s;}float sq_=uGz>0.?smoothstep(.04,.22,gD)+1e-6:1.;float tl=clamp(.03+.004*q.w+2.*dot(abs(g),px),.03,3.);bool mv=uSw>.5;v=sq_;if(cov(s,vec2(0),l,q.w,h,tl)>.97){ // right at its own outline a surface carries a little of what is behind it: the light is taken from a point further in, but never further than the surface itself reaches
  vec2 m=vec2(0);for(int r=1;r<4;r++){float R=2.3*float(r);m+=vec2(cov(s,vec2(px.x,0)*R,l,q.w,h,tl)-cov(s,vec2(-px.x,0)*R,l,q.w,h,tl),cov(s,vec2(0,px.y)*R,l,q.w,h,tl)-cov(s,vec2(0,-px.y)*R,l,q.w,h,tl));if(!mv)break;}float n=length(m);if(n<=.2)return s;if(!mv)return s+m/n*px*min(2.3,3.2*n);m*=px*2.3*min(n,3.)/n;for(int j=0;j<3;j++){if(cov(s,m,l,q.w,h,tl)>.97)return s+m;m*=.45;}return s;}
 // a neighbour stands in. where the sun stands still any other frame that has seen the place itself knows better; where it moves the light of the other frame is of another hour, so the neighbour fades out with the distance and there is no step
 float R=1.3;int nr=mv?2:5;for(int r=0;r<nr;r++){vec2 m=vec2(0);for(int k=0;k<12;k++){float a=float(k)*.5235988;vec2 u=vec2(cos(a),sin(a));m+=u*cov(s,u*px*R,l,q.w,h,tl);}
  if(dot(m,m)>.03){m=normalize(m);float lo=0.,hi=R*1.7;for(int j=0;j<6;j++){float e=.5*(lo+hi);if(cov(s,m*px*e,l,q.w,h,tl)>.97)hi=e;else lo=e;}v=mv?sq_*exp2(-hi/14.):1e-5;return s+m*px*hi;}R*=1.62;}
 // farther from an outline it is looked for on the right side of the thing that stood in front: the camera has moved, so the wall comes out from behind it towards the place where the camera is now
 if(mv){vec4 E=M*vec4(uC,1.);vec2 d=(E.xy-(s*2.-1.)*E.w)/px;float n=length(d);if(n>1e-6){d/=n;float p=2.;for(int r=0;r<14;r++){if(cov(s,d*px*R,l,q.w,h,tl)>.97){float lo=p,hi=R;for(int j=0;j<5;j++){float e=.5*(lo+hi);if(cov(s,d*px*e,l,q.w,h,tl)>.97)hi=e;else lo=e;}v=sq_*exp2(-hi/14.)+1e-5;return s+d*px*(hi+1.5);}p=R;R*=1.36;}}}
 v=0.;return s;}
vec3 skyAt(vec3 rd){vec3 c=mix(uSkA,uSkB,1.-exp(-max(rd.z,0.)*uSkP.y));float g=max(dot(rd,uSkS),0.);return (c+uSkG*(uSkP.z*pow(g,uSkP.w)+.25*uSkP.z*pow(g,3.)))*uSkP.x;}
// frames lie over each other: the nearest on top, under it the ones that see more; where one ends it melts into the one below
vec3 film(vec3 P,out float ok){vec3 c=vec3(0);float A=0.,L=1.,bo=-9.;vec2 bs=vec2(.5);int bi=0;ok=0.;
 for(int j=0;j<4;j++){int i=uKn-1-j;if(i<0)break;vec4 q=uKm[i]*vec4(P,1.);if(q.w<=0.)continue;vec2 s=q.xy/q.w*.5+.5;vec2 e=min(s,1.-s);float m=min(e.x,e.y*1.4);if(m>bo){bo=m;bs=s;bi=i;}if(m<0.)continue;float v=1.;
  if(uKi[i].x>=0.)s=snap(s,uKi[i].x,uKm[i],q,v);float t=uKi[i].w*smoothstep(0.,.20,m+.004)*(v+1e-8);if(t<=0.)continue;c+=key(i,s)*t*L;A+=t*L;L*=1.-t;ok=max(ok,v);if(L<.004)break;} // the uppermost first: what is quite covered is not read at all
 if(bo<=-9.)return key(uKn-1,vec2(.5,.985)); // over the head of every camera: as bright as the last that was seen of the ceiling
 vec3 r=A>0.?c/A:vec3(0);if(bo<.025){vec3 f=vec3(0),g=vec3(0);float fa=smoothstep(.05,.15,-bo);vec2 b0=clamp(bs,.05,.95),b1=1.-abs(1.-abs(bs));
  if(fa>0.)for(int i=0;i<12;i++){float a=float(i)*2.39996,d=sqrt((float(i)+.5)/12.);f+=key(bi,clamp(b0+vec2(cos(a),sin(a)*1.6)*d*.07,.004,.996));}
  if(fa<1.)for(int i=0;i<5;i++){float a=float(i)*1.5708;g+=key(bi,clamp(b1+(i==0?vec2(0):vec2(cos(a),sin(a)*1.8)*(.002+.10*max(-bo,0.))),.003,.997));}
  r=mix(mix(g/5.,f/12.,fa),r,A>0.?clamp(bo/.025,0.,1.):0.);} // beyond the edge of every frame: a little way out the light goes on as in a mirror, farther it is the light of the neighbourhood. never the last row of points drawn out into stripes
 return r;}
void paint(inout vec3 c,vec3 P,vec3 N,vec3 dx,vec3 dy,float tn){for(int i=0;i<10;i++){if(i>=uPn)break;vec2 q,gx,gy;if(uPu[i].w>0.){float r=uPu[i].w;if(abs(length(P.xy)-r)>.2)continue;float a=atan(P.x,P.y)-uPo[i].x;a-=6.2831853*floor(a/6.2831853+.5);vec3 t=vec3(cos(a+uPo[i].x),-sin(a+uPo[i].x),0.)/uPu[i].x;q=vec2(a*r/uPu[i].x+.5,(P.z-uPo[i].z-uPv[i].x*a*r)/uPv[i].z);gx=vec2(dot(dx,t),dx.z/uPv[i].z);gy=vec2(dot(dy,t),dy.z/uPv[i].z);}else{vec3 d=P-uPo[i].xyz,U=uPu[i].xyz/dot(uPu[i].xyz,uPu[i].xyz),W=uPv[i].xyz/dot(uPv[i].xyz,uPv[i].xyz);if(abs(dot(d,cross(normalize(U),normalize(W))))>.03)continue;q=vec2(dot(d,U),dot(d,W));gx=vec2(dot(dx,U),dot(dx,W));gy=vec2(dot(dy,U),dot(dy,W));}if(q.x<0.||q.y<0.||q.x>1.||q.y>1.)continue;float a=textureGrad(uPaint,vec3(q,uPo[i].w),gx,gy).r*uPc[i].a*(1.-.45*smoothstep(.90,.74,tn));c=uPv[i].w>.5?mix(c,uPc[i].rgb/uE*mix(1.,tn,.75),a):c*mix(vec3(1.),uPc[i].rgb*mix(1.,tn,.5),a);}}
// the light of a frame can be moved while the wall it lies on stays: sheets in the wind, a swing, two people dancing
uniform ivec2 uMi;uniform vec4 uMv[12];uniform vec2 uMg;
// the swing: two ropes and a board. only they move, and the wall behind them is closed from the side
float swg(vec2 p){float a=mix(.6363,.5995,(p.y-.3037)/.5363),b=mix(.6730,.6312,(p.y-.3049)/.5331),r=p.y>.300&&p.y<.843?min(abs(p.x-a),abs(p.x-b)):1.;return max(smoothstep(.0021,.0014,r),smoothstep(0.,.0012,min(.0245-abs(p.x-.6547),.0135-abs(p.y-.3065))));}
// two flags hang before the ropes and stay where they are
bool flg(vec2 p){float k=(p.y-.7429)/.0357,j=(p.y-.7380)/.0357;return k>-.02&&k<1.02&&p.x>.6369-.0095*k&&p.x<.6379+.0072*k||j>-.02&&j<1.02&&p.x>.6116-.0089*j&&p.x<.6126+.0077*j;}
vec2 life(int i,vec2 s){int r=i==uMi.x?0:i==uMi.y?1:-1;if(r<0)return s;for(int e=0;e<2;e++){vec4 A=uMv[r*6+e*3],B=uMv[r*6+e*3+1],C=uMv[r*6+e*3+2];if(A.z<=0.)continue;vec2 q=abs(s-A.xy)/A.zw;if(B.z>2.5){if(max(q.x,q.y)>1.)continue;vec2 o=vec2(s.x-C.y*(B.y-s.y)/1.828,s.y);if(flg(s))return s;if(swg(o)>.5)return flg(o)?o+vec2(.0029,-.040):o;if(swg(s)>.02)return s+vec2(s.y<.323?-.053:s.x>mix(.6547,.6153,(s.y-.304)/.535)?.0056:-.0056,0.);return s;}float m=smoothstep(1.,.6,q.x)*smoothstep(1.,.6,q.y);if(m<=0.)continue;vec2 v=s-B.xy,d;
 if(B.z<.5)d=vec2(C.y*v.y-C.x*v.y/1.828+C.z,C.x*v.x*1.828+C.w);else if(B.z<1.5){float h=max(-v.y,0.);d=C.y*h*vec2(sin(uT*1.25+s.x*10.)+.45*sin(uT*2.3+s.x*24.+1.),.30*sin(uT*1.9+s.x*15.));}else d=vec2(0.,C.y*v.y);s-=d*m;}return s;}
// what the relief of the skin does to a counted light: where the sun lies on it it follows the sun, elsewhere the open side
float rel(vec3 c,vec4 re,float la){return mix(re.y,re.x,clamp(1.-la/max(lum(c),1e-5),0.,1.));}
// one room as its frame shows it: the light, and which part of the point is concrete
vec4 bayAt(int i,vec2 s){vec4 b=uBay[i],x=uBex[i];s=life(i,clamp(s,.001,.999));vec4 c=vec4((i==uMi.x?uMg.x:i==uMi.y?uMg.y:1.)*(b.z>=0.&&x.w<=0.?lay(uKey,s,b.z):lay(uLo,s,b.w))*x.x,textureLod(uMask,vec3(s,uBeh[i].x),0.).r);if(x.w>0.)c=mix(c,vec4(lay(uLo,s,x.z)*x.y,textureLod(uMask,vec3(s,uBeh[i].y),0.).r),x.w);return c;}
vec2 bayUv(int i,vec3 P){vec4 q=uBm*vec4(P-vec3(uBay[i].x,0.,uBay[i].y),1.);return q.w>0.?q.xy/q.w*.5+.5:vec2(-9.);}
vec4 bayC(int i,vec3 P,out float ok){ok=0.;vec2 s=bayUv(i,P);if(s.x<-8.)return vec4(0,0,0,1);vec2 e=min(s,1.-s);ok=smoothstep(-.001,.02,min(e.x,e.y));return bayAt(i,s);}
// ten in the evening: the room round the lamp
vec3 lampC(float id,vec3 P,vec3 N,vec3 al,vec3 T,vec4 re){float r2;vec3 gl;if(id==12.){vec3 L=uLp.xyz-P;r2=dot(L,L);L/=sqrt(r2);return al*(uSkyC+uLp.w*vec3(1.,.74,.48)*max(dot(N,L),0.)/r2*.085);}
 vec4 q=uAm*vec4(P,1.);vec2 s=clamp(q.xy/q.w*.5+.5,.0005,.9995);vec3 n=N,c=lay(uA0,s,ALL)*uAe.x*T*.42*re.y;float V=lampV(P,r2,gl);vec3 L=normalize(uLp.xyz-P);if(abs(P.x-uLp.x)<.30&&abs(P.y-uLp.y)<.30&&P.z<uLp.z&&P.z>uBay[16].y+.014){float g=smoothstep(uLp.z-.95,uLp.z-.15,P.z);return al*uLp.w*vec3(1.,.66,.40)*(.0075+.004*max(-N.y,0.)+.012*abs(N.x))*(1.-.72*g);}return c+al*(lay(uIa,s,ALL)*uAe.y*.40*re.y+uLp.w*vec3(1.,.80,.58)*gl*max(dot(n,L),0.)*re.x*V/r2/PI);}
// the pool as it is seen from outside, through the door: what it mirrors is looked up on the wall round it
vec3 mirror(vec3 P,vec3 rd){vec2 w=waveN(P.xy,uT)*.008;vec3 r=normalize(vec3(rd.xy+w*vec2(1.,2.2),-rd.z));float A=dot(r.xy,r.xy),B=dot(P.xy,r.xy);vec3 Q=P+r*(-B+sqrt(max(B*B-A*(dot(P.xy,P.xy)-81.),0.)))/A;gN=vec3(-normalize(Q.xy),0.);float k;return film(Q,k);}
void main(){float z=textureLod(uDep,uv,0.).r;vec4 g=textureLod(uG,uv,0.);float id=floor(g.a*255.+.5);vec4 h=uIVP*vec4(uv*2.-1.,z*2.-1.,1.);vec3 P=h.xyz/h.w,P0=P,rd=normalize(P-uC),C=uC;bool sky=z>=.99999;
 if(uPart>0){float t=(uPy-uC.y)/rd.y;vec2 q=uC.xz+rd.xz*t;bool in_=t>0.&&q.x>uPr.x&&q.x<uPr.z&&q.y>uPr.y&&q.y<uPr.w&&(sky||P.y>uPy-.002);if(in_!=(uPart==2))discard;P-=uOff;C-=uOff;if(uPart==2){vec2 h=vec2(0,1.77);P.xz=(P.xz-uShr.xy*(P.y+uShr.z)-h)/uShr.w+h;C.xz=(C.xz-uShr.xy*(C.y+uShr.z)-h)/uShr.w+h;rd=normalize(vec3((rd.xz-uShr.xy*rd.y)/uShr.w,rd.y).xzy);}}
 vec3 dPx=dFdx(P),dPy=dFdy(P);vec3 N=normalize(g.xyz*2.-1.);gN=N;vec3 c=vec3(0);float ok=1.;vec4 pa=textureLod(uPap,uv,0.),re=textureLod(uRel,uv,0.)*2.;vec3 T=sky?vec3(1):pa.a*(1.+(re.z-1.)*.5*vec3(.26,.03,-.40)),al=pa.rgb;if(sky)re=vec4(1);vec4 F=vec4(0,0,0,1);float leaf=0.;bool green=id==30.&&!sky;
 if(green)c=pa.rgb;
 else if(sky){c=skyAt(rd);if(uTy>.5&&uMode==1)c=lay(uA0,vec2(.5,.98),ALL)*uAe.x;if(uDr>0.){float t=(uDr-C.y)/rd.y;vec2 q=C.xz+rd.xz*t;if(t>0.&&abs(q.x)<1.3&&q.y<5.25)c=mix(vec3(.20,.175,.14),mix(vec3(.62,.555,.455),vec3(.40,.355,.285),smoothstep(2.4,4.6,q.y)),smoothstep(.75,1.0,q.y))*1.45/uE;}if(uSq.x>0.){vec3 r=vec3(rd.xy*uSr,rd.z);vec2 a=vec2(cos(uSq.y),sin(uSq.y));float d=max(dot(r.yz,a),.05);vec2 q=vec2(r.x,r.z*a.x-r.y*a.y)/d/uSq.zw+.5;float m=texture(uF,q).r*step(0.,min(min(q.x,q.y),min(1.-q.x,1.-q.y)));c=mix(c,vec3(3.4,3.35,3.25)*uSkP.x,m*uSq.x);}}
 else if(id==20.){ // somebody in a long camel coat, seen from the back: heavy wool that falls in folds from the belt, a seam down the middle, open at the bottom
   vec3 L=P-vec3(uMan.xy,0.);float z=P.z,an=atan(L.x,-L.y),sk=smoothstep(1.02,.62,z)*step(.41,z),fo=sin(an*7.+1.6*sin(z*4.+an*2.)+.6)+.5*sin(an*13.-z*5.),up=smoothstep(.98,1.12,z)*step(z,1.46);N=normalize(N+vec3(cos(an),sin(an),0.)*fo*.30*sk+vec3(.16*sin(L.x*34.+z*21.),0.,.22*sin(z*38.+L.x*19.+2.*sin(L.x*16.)))*up*.55);
   vec3 b=mix(vec3(.022,.018,.016),vec3(.030,.034,.050),smoothstep(.06,.08,z));b=mix(b,vec3(.315,.212,.128),smoothstep(.405,.425,z));b=mix(b,vec3(.34,.20,.14),smoothstep(1.475,1.49,z));b=mix(b,vec3(.045,.028,.019),smoothstep(1.535,1.555,z));float coat=step(.42,z)*step(z,1.475),bk=step(.02,-L.y+.06);
   b*=1.+coat*(.05*sin(L.x*410.+z*37.)*sin(z*530.)+.10*sin(z*11.+an*3.)*sin(an*5.+z*6.)*.6);b*=1.-coat*bk*(.50*smoothstep(.0055,.0018,abs(L.x+.004*sin(z*9.)))*mix(.55,1.,step(z,.80))+.34*smoothstep(.0045,.0015,abs(abs(z-1.035)-.026))*step(.98,z)*step(z,1.09));b*=1.-.30*coat*smoothstep(.030,.0,abs(abs(L.x)-.175))*step(.85,z)*step(z,1.33);
   c=b*(vec3(.62,.60,.57)*(.58+.42*N.z)*(.80+.20*fo*sk*.6+.20*(1.-sk))+uSun*sunV(P)*max(dot(N,uS),0.)/PI);c+=vec3(1.,.93,.84)*pow(1.-max(dot(N,-rd),0.),3.)*(.03+.10*max(N.z,0.));}
 else if(uMode==0){vec3 Q=P;float dm=1.;if(id==17.){float rr=length(P.xy);Q.xy*=7.505/rr;dm=1.10-.24*clamp((rr-7.45)/.11,0.,1.);}else if(uSw>.5&&id==7.&&P.z<0.){Q=vec3(P.xy*1.03,0.);gN=vec3(0,0,1);dm=.52;} // the side of a pressed letter is a strip a few points wide in the old frame: its light is read along the middle of that strip. the rim of the pool is a hand high: it has the light of the floor beside it, less of it
  c=film(Q,ok)*dm;c.g-=.6*max(0.,c.g-max(c.r,c.b));c*=T*uTint*(uSw>.5?re.y:rel(c,re,uLa));if(uSw>.5&&id!=4.){float V=max(dot(N,uS),0.);if(V>0.){vec3 q=P+N*.07;V*=lid(q);if(V>0.)V*=treeS(q,.0006);}c+=al*uSun*V*re.x/PI;}}
 else if(uMode==1){vec4 q=uAm*vec4(P,1.);vec2 s=clamp(q.xy/q.w*.5+.5,.0005,.9995);
   if(uTy>.5&&abs(P.y)<.05&&sdf(P.xz)>0.){ // an opening that was typed a moment ago: look through the thickness of the wall
     float tE=uD/max(rd.y,.02);vec2 a0=P.xz,dv=rd.xz*tE;float t=1.;for(int i=1;i<=20;i++){float u=float(i)/20.;if(sdf(a0+dv*u)<0.){float lo=u-.05,hi=u;for(int j=0;j<5;j++){float m=.5*(lo+hi);if(sdf(a0+dv*m)<0.)hi=m;else lo=m;}t=lo;break;}}
     if(t>=1.)c=skyAt(rd);else{vec3 R=P+rd*tE*t;float e=.05;vec2 gd=vec2(sdf(R.xz+vec2(e,0))-sdf(R.xz-vec2(e,0)),sdf(R.xz+vec2(0,e))-sdf(R.xz-vec2(0,e)));vec3 n=normalize(vec3(gd.x,0.,gd.y)+vec3(1e-5,0,0));vec3 a=vec3(.60,.592,.575);{vec2 q2=R.xz-n.xz*R.y;vec4 w4=uVP*vec4(q2.x,0.,q2.y,1.);vec2 wu=clamp(w4.xy/w4.w*.5+.5,.002,.998);bool own=abs(textureLod(uG,wu,0.).a-g.a)<.002;a*=clamp(own?textureLod(uPap,wu,0.).a:pa.a,.45,1.5);} // the skin of the wall goes on round the corner into the depth of the letter
      float w=R.y/uD;vec3 E=skyAt(vec3(0,.8,.6))*(.16+.70*w*w)*(.6+.4*max(n.z,-.2))+uSun*.045;c=a*(E+uSun*max(dot(n,uS),0.)*sunV(R+n*.02)/PI*.6);}}
   else{float v=1.;vec2 s0=q.xy/q.w*.5+.5;float far=smoothstep(0.,.05,max(max(-s0.y,s0.y-1.),max(-s0.x,s0.x-1.)));if(uA0k>=0.&&far<=0.)s=snap(s,uA0k,uAm,q,v);vec3 n=N;c=lay(uA0,s,ALL);if(far>0.){vec3 a=vec3(0);for(int i=0;i<9;i++){float k=(float(i)-4.)*.035;a+=lay(uA0,clamp(s+vec2(k,-abs(k)*.25),.004,.996),ALL);}c=mix(c,a/9.,far);}c*=uAe.x*T*uTint*re.y;
   vec3 I=vec3(0);for(int i=0;i<4;i++)I+=lay(uIa,s,uIo[i])*uIw[i];float V=max(dot(n,uS),0.);V=V>0.?V*sunV(P):0.;if(V>0.)V*=treeS(P,.0030);c+=al*(I*uAe.y*uIe*re.y+uSun*V*re.x/PI);}}
 else if(uMode==2){if(uLp.w>0.&&(id==116.||id==12.||id==13.||(id==10.&&P.y>.015&&abs(P.x-uBay[16].x)<4.03&&P.z>uBay[16].y-.03&&P.z<uBay[16].y+4.63))){c=lampC(id,P,N,al,T,re)*uAe.w;}else{float k,la=uLa;if(id>=100.){int i=int(id-100.);F=bayC(i,P,k);la=uBq[i];}else{F.rgb=film(P,ok);if(uBv.x>0.&&id==10.){ // each frame of the strip has the light of its own hour on the concrete round it
     float X=clamp(floor((P.x+27.)/9.),0.,5.),R=clamp(3.-floor((P.z-.36)/5.6),0.,3.);int i=int(R*6.+(mod(R,2.)<.5?X:5.-X));F=mix(F,bayC(i,P,k),uBv.x);la=mix(la,uBq[i],uBv.x);}}c=F.rgb*mix(vec3(1.),T*rel(F.rgb,re,la),F.a);}
   if(uOg.x>=0.){ // ten years on: the front grows pale and the creeper takes it, leaf by leaf
     vec3 Q=P;if(C.y<-.1&&rd.y>.02&&P.y>-.05)Q=C+rd*((-.04-C.y)/rd.y);vec4 q=uAm*vec4(Q,1.);vec2 s=q.xy/q.w*.5+.5;if(q.w>0.&&s.x>0.&&s.y>0.&&s.x<1.&&s.y<1.){vec3 t=textureLod(uF,s,0.).rgb;float iv=id>=100.?smoothstep(.34,.80,t.g):smoothstep(.04,.45,t.g),gr=smoothstep(-.012,.012,uOg.x*1.04-(t.r-.1)/.9);vec3 e=lay(uA0,s,ALL)*uAe.x;e*=mix(vec3(1.),T*rel(e,re,uLa),t.b);float wd=t.g;if(id<100.&&wd<.3)for(int k=0;k<8;k++){float a=float(k)*.7853982;wd=max(wd,textureLod(uF,s+vec2(cos(a),sin(a)*1.828)*(k%2==0?.0011:.0021),0.).g);} // round a leaf that is not there yet the wall is still the young one
     leaf=iv*gr;c=mix(c,e,id>=100.?leaf:mix(uOg.y,gr,smoothstep(.01,.16,wd)));}}}
 if(id==2.&&uRv<1.){c*=uRv*mix(1.,pa.a,1.2*(1.-uRv)); // concrete in full sun behind a dark hall: the film is exposed so that its skin can still be seen
  vec4 h1=uIVP*vec4((uv+vec2(1.,0.)/vec2(textureSize(uG,0)))*2.-1.,z*2.-1.,1.);float ws=uD*abs(dot(N,rd))/max(abs(rd.y),.2)/max(length(h1.xyz/h1.w-P),1e-5);c=mix(skyAt(rd),c,smoothstep(.4,2.2,ws));} // the side of a letter that is seen edge on is thinner than a point of the screen: it would come out as a row of dashes
 if(!green&&!sky){
 if(id!=20.&&id!=4.&&leaf<=0.){vec2 px=1./vec2(textureSize(uG,0));float wp=max(max(length(dPx),length(dPy)),1e-5),e=clamp(.0065/wp,.75,4.),bv=0.,du=0.;for(int i=0;i<4;i++){vec2 q=(i==0?vec2(1,0):i==1?vec2(-1,0):i==2?vec2(0,1):vec2(0,-1))*px*e;vec4 g2=textureLod(uG,uv+q,0.);if(abs(g2.a-30./255.)<.001||g2.a<.001)continue;vec3 N2=normalize(g2.xyz*2.-1.);float dn=1.-dot(N,N2);if(dn>.12){vec4 h2=uIVP*vec4((uv+q)*2.-1.,textureLod(uDep,uv+q,0.).r*2.-1.,1.);vec3 d=h2.xyz/h2.w-(uPart==2?P0:P);if(length(d)<wp*e*9.+.03){float k=min(dn*1.4,1.);if(dot(N2-N,d)>0.)bv=max(bv,k);else du=max(du,k);}}}
  if(bv+du>0.){float k=min(1.,.011/wp)*F.a,m=.55+.45*sin(P.x*23.+P.z*31.+P.y*17.+3.*sin(P.y*7.3+P.z*5.1+P.x*4.7));c*=1.+k*(bv*.26*m-du*.20);}}
 if(uMode==0&&id==3.&&uMan.w>0.)c*=mix(.34,1.,manS(P));
 if(id==10.&&P.y<.03){float x=abs(fract((P.x+27.)/9.+.5)-.5)*9.,z=abs(fract((P.z-.36)/5.6+.5)-.5)*5.6,f=length(dPx)+length(dPy);c*=1.-.62*(1.-leaf)*(1.-smoothstep(.008,.010+f*.7,min(x,z)))*min(1.,.03/f);} // a joint between one hour and the next
 if(uPn>0)paint(c,P,N,dPx,dPy,clamp(pa.a,.4,1.3));
 // still water: what is above it, seen again from below
 if(uWat.x>0.&&(id==4.||id==3.&&uWat.x>1.5)){vec2 w=waveN(P.xy*uWat.y,uT)*uWat.z;float D=length(P-C),cz=max(-rd.z,.001),F=(.02+.98*pow(1.-cz,5.))*uWat.w;vec2 off=w*vec2(1.,2.2)*min(1.,6./D);vec3 r=textureLod(uRef,clamp(uv+off*.02,.001,.999),0.).rgb/max(uE,1e-4);if(uSw>.5&&uWat.x<1.)r=mix(mirror(P,rd),r,uWat.x);c=c*(1.-F)+r*F;}
 else if(uSw>.5&&(uPart==2||uWat.x>0.&&uWat.x<1.)&&(id==4.||id==3.)){float F=.02+.98*pow(1.-max(-rd.z,.001),5.);vec3 m=c*(1.-F)+mirror(P,rd)*F;c=uPart==2?m:mix(m,c,uWat.x);}}
 o=vec4(max(c*uE,0.),1.);}`;
// picture after picture lies on the one before: every edge is drawn from many positions, so it neither crawls nor steps
export const TAA_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX,uH,uDep,uG;uniform mat4 uRe,uCu;uniform vec4 uA; // share of the new picture, how far the old one may differ, on
${NUM}
vec3 tm(vec3 c){return c/(1.+lum(c));}vec3 im(vec3 c){return c/max(1.-lum(c),1e-3);}
vec3 cr(vec2 q){vec2 s=vec2(textureSize(uH,0)),p=q*s,c=floor(p-.5)+.5,f=p-c,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w=w1+w2,a=(c-1.)/s,b=(c+w2/w)/s,d=(c+2.)/s;vec3 r=textureLod(uH,vec2(b.x,a.y),0.).rgb*(w.x*w0.y)+textureLod(uH,vec2(a.x,b.y),0.).rgb*(w0.x*w.y)+textureLod(uH,b,0.).rgb*(w.x*w.y)+textureLod(uH,vec2(d.x,b.y),0.).rgb*(w3.x*w.y)+textureLod(uH,vec2(b.x,d.y),0.).rgb*(w.x*w3.y);float k=w.x*w0.y+w0.x*w.y+w.x*w.y+w3.x*w.y+w.x*w3.y;return max(r/k,0.);}
void main(){ivec2 p=ivec2(gl_FragCoord.xy),S=textureSize(uX,0)-1;vec3 c=texelFetch(uX,p,0).rgb;if(uA.z<.5){o=vec4(c,1.);return;}
 float zm=2.;ivec2 b=p;vec3 a=vec3(0),v=vec3(0),lo=vec3(1e9),hi=vec3(-1e9);for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){ivec2 q=clamp(p+ivec2(x,y),ivec2(0),S);float z=texelFetch(uDep,q,0).r;if(z<zm){zm=z;b=q;}vec3 t=tm(texelFetch(uX,q,0).rgb);a+=t;v+=t*t;lo=min(lo,t);hi=max(hi,t);}
 a/=9.;v=sqrt(max(v/9.-a*a,0.));vec2 q=(vec2(b)+.5)/vec2(S+1);vec4 h=vec4(q*2.-1.,zm*2.-1.,1.),r=uRe*h,k=uCu*h;vec2 w=uv-(k.xy/k.w-r.xy/r.w)*.5;if(w.x<0.||w.y<0.||w.x>1.||w.y>1.||r.w<=0.){o=vec4(c,1.);return;}
 vec3 H=tm(cr(w)),n=tm(c);float s=uA.x;if(uA.y<9.){float y=uA.y;if(abs(texelFetch(uG,b,0).a*255.-30.)<.5){y*=1.5;s*=.72;} /* leaves are remembered a little longer: a crown is calm while the lens moves */ H=clamp(H,max(lo,a-v*y),min(hi,a+v*y));}o=vec4(im(mix(H,n,s)),1.);}`;
export const HAZE_FS=`in vec2 uv;out vec4 o;uniform sampler2D uDep;uniform mat4 uIVP;uniform vec3 uC;uniform int uMode;uniform vec4 uHz;uniform vec3 uHc;uniform float uJ;uniform vec4 uBox;
${NUM}${WALL}${LID}${SHAD}${LANT}${TREE}
float hg(float c,float g){return (1.-g*g)/(4.*PI*pow(1.+g*g-2.*g*c,1.5));}
void main(){float z=textureLod(uDep,uv,0.).r;vec4 h=uIVP*vec4(uv*2.-1.,z*2.-1.,1.);vec3 P=h.xyz/h.w,rd=P-uC;float L=length(rd);rd/=L;L=min(L,uHz.y);
 if(uMode==1&&rd.y>1e-4)L=min(L,(uD-uC.y)/rd.y);
 ivec2 p=ivec2(gl_FragCoord.xy)&3;float b=float((p.x^p.y)&1)*.5+float(((p.x^p.y)>>1)&1)*.125+float(p.y&1)*.25+float((p.y>>1)&1)*.0625; // sixteen depths in a square of four: the square is averaged afterwards, nothing is left to chance
 int NS=int(uBox.y);float st=L/float(NS),j=fract(b+uJ),a=0.;vec3 A=vec3(0);
 float ph=uMode==3?1.:hg(dot(rd,uS),uHz.z)*.8+hg(dot(rd,uS),-.15)*.2;
 for(int i=0;i<40;i++){if(i>=NS)break;float t=(float(i)+j)*st;vec3 p=uC+rd*t;if(p.z<uBox.x)break;float v,r2;vec3 gl=vec3(1);if(uMode==1){v=sunA(p);if(v>0.)v*=treeA(p);}else if(uMode==4){v=lid(p);if(v>0.)v*=treeA(p);}else if(uMode==3){v=lampV(p,r2,gl);float c=dot(rd,normalize(p-uLp.xyz));v*=hg(-c,.35)*1.6/max(r2,.02);}else v=shad(p);
  A+=gl*(v*exp(-uHz.w*t));}
 o=vec4(uHc*A*(st*ph*uHz.x*(z>=.99999?.22:1.)),1.);}`;
export const BOX_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX,uDep;void main(){ivec2 p=ivec2(gl_FragCoord.xy),S=textureSize(uX,0)-1;vec2 px=1./vec2(S+1);float z=textureLod(uDep,uv,0.).r;z=1./(1.0001-z);vec3 c=vec3(0);float W=0.;for(int y=-2;y<2;y++)for(int x=-2;x<2;x++){ivec2 q=clamp(p+ivec2(x,y),ivec2(0),S);float d=textureLod(uDep,(vec2(q)+.5)*px,0.).r;d=1./(1.0001-d);float w=exp(-abs(d-z)/z*9.)+1e-3;c+=texelFetch(uX,q,0).rgb*w;W+=w;}o=vec4(c/W,1.);}`;
export const BLUR_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX,uDep;uniform vec2 uD2;void main(){float z=textureLod(uDep,uv,0.).r;z=1./(1.0001-z);vec3 c=vec3(0);float W=0.;for(int i=-3;i<=3;i++){vec2 q=uv+uD2*float(i);float y=textureLod(uDep,q,0.).r;y=1./(1.0001-y);float w=exp(-float(i*i)*.16)*exp(-abs(y-z)/z*9.);c+=textureLod(uX,q,0.).rgb*w;W+=w;}o=vec4(c/W,1.);}`;
export const DOWN_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX;uniform vec2 uPx;void main(){vec3 c=textureLod(uX,uv,0.).rgb*4.;c+=textureLod(uX,uv+uPx*vec2(1,1),0.).rgb+textureLod(uX,uv+uPx*vec2(-1,1),0.).rgb+textureLod(uX,uv+uPx*vec2(1,-1),0.).rgb+textureLod(uX,uv+uPx*vec2(-1,-1),0.).rgb;c/=8.;c=min(c,vec3(24.));o=vec4(c,1.);}`;
export const UP_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX,uY;uniform vec2 uPx;uniform float uK;void main(){vec3 c=vec3(0);for(int i=0;i<9;i++){vec2 d=vec2(float(i%3)-1.,float(i/3)-1.);float w=(d.x==0.?2.:1.)*(d.y==0.?2.:1.);c+=textureLod(uX,uv+d*uPx,0.).rgb*w;}o=vec4(c/16.*uK+textureLod(uY,uv,0.).rgb,1.);}`;
export const LENS_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX,uB0,uB1,uB2,uDep;uniform vec2 uR;uniform float uVig,uSat,uBl;uniform mat4 uRe,uCu;uniform float uShut;uniform vec3 uWarm,uDof;uniform vec4 uFade;uniform float uCon;
${NUM}
vec3 curve(vec3 x){return clamp((x*(2.51*x+.06))/(x*(2.43*x+.60)+.14),0.,1.);}
vec3 at(vec2 q){return textureLod(uX,q,0.).rgb;}
vec3 soft(vec2 q){vec2 h=1./vec2(textureSize(uX,0)),k=(q-.5)*.00042;vec3 a=vec3(at(q+k).r,at(q).g,at(q-k).b),b=at(q+h*vec2(.9,.35))+at(q+h*vec2(-.35,.9))+at(q+h*vec2(-.9,-.35))+at(q+h*vec2(.35,-.9));return mix(a,b*.25,.38);}
// what comes closer to the lens than it can focus grows soft: how wide a point there is spread
float coc(vec2 q){float z=textureLod(uDep,q,0.).r;return clamp(uDof.y*((900.08-(2.*z-1.)*899.92)/144.-1./uDof.x),0.,uDof.z);}
void main(){vec3 c;if(uShut>0.){float z=textureLod(uDep,uv,0.).r;vec4 h=vec4(uv*2.-1.,z*2.-1.,1.),p=uRe*h,k=uCu*h;vec2 v=(k.xy/k.w-p.xy/p.w)*.5*uShut;float l=length(v*uR);v*=min(1.,uR.x*.016/max(l,1e-3));l=min(l,uR.x*.016);if(l>1.5){c=vec3(0);for(int i=0;i<16;i++)c+=at(uv+v*((float(i)+.5)/16.-.5));c/=16.;}else c=soft(uv);}else c=soft(uv);
 if(uDof.y>0.){float r0=coc(uv),W=1.;vec3 a=c;for(int i=0;i<28;i++){float r=sqrt((float(i)+.5)/28.)*uDof.z,t=float(i)*2.3999632;vec2 q=uv+r*vec2(cos(t),sin(t))/uR;float ri=coc(q),w=max(smoothstep(r-1.6,r+.8,ri),smoothstep(r-1.,r+1.,r0)*.9);a+=at(q)*w;W+=w;}c=a/W;}
 vec3 b0=textureLod(uB0,uv,0.).rgb/1.9,b1=textureLod(uB1,uv,0.).rgb/2.,b2=textureLod(uB2,uv,0.).rgb/2.4;
 c+=uBl*(.050*(b0-c*.7)+.030*(b1-c*.4)+.018*(b2-c*.3));c=max(c,0.);
 vec2 d=(uv-.5)*2.;d.y*=uR.y/uR.x;c/=sq(1.+uVig*dot(d,d));c*=uWarm;
 c=c*mat3(.930,.052,.018,.032,.935,.033,.014,.060,.926);float l=lum(c);c=max(l+(c-l)*uSat*1.08,0.);c=curve(c*.88);c=mix(c,c*c*(3.-2.*c),uCon);
 c=mix(c,uFade.rgb,uFade.a);
 ivec2 p=ivec2(gl_FragCoord.xy)&7;int q=p.x^p.y,m=0;for(int i=0;i<3;i++)m|=((q>>i)&1)<<(5-2*i)|((p.y>>i)&1)<<(4-2*i);o=vec4(clamp(c+((float(m)+.5)/64.-.5)/255.,0.,1.),1.);}`; // the last step to eight bits is spread in a still pattern finer than the eye: no bands, no grain
export const COPY_FS=`in vec2 uv;out vec4 o;uniform sampler2D uX;uniform float uA;void main(){o=vec4(textureLod(uX,uv,0.).rgb,uA);}`;
export const BULB_VS=`uniform mat4 uVP;uniform vec4 uLp;uniform vec2 uAs;out vec2 q;void main(){q=vec2(gl_VertexID&1,(gl_VertexID>>1)&1)*2.-1.;vec4 p=uVP*vec4(uLp.xyz,1.);gl_Position=p+vec4(q*uAs*1.9,0.,0.);}`;
export const BULB_FS=`in vec2 q;out vec4 o;uniform vec3 uBc;void main(){float d=length(q);if(d>1.)discard;o=vec4(uBc*(d<.5?1.:exp(-(d-.5)*14.)),1.);}`;
