// every shader of the projector
export const V0=`in vec2 p;out vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
const DEC=`const float A=.002,M=12.;vec3 dec(vec3 e){return A*(exp2(e*log2(1.+M/A))-1.);}
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}`;
// the plate, lifted into space: one vertex per distance sample. Parts with a number can slide on their own rail
export const VW=`uniform sampler2D uZ;uniform ivec2 G;uniform vec4 K;uniform mat4 KW,VP;uniform vec4 L;uniform vec2 crop;uniform vec3 rail;uniform float off[12];uniform float fill;uniform vec3 bre;uniform int lay,row0;out vec2 uv;out float ez,vz,zk,of,bad;flat out float ofF,id;out vec3 wp;
void main(){int i=gl_VertexID/2,j=gl_InstanceID+row0+(gl_VertexID&1);vec2 t=(vec2(i,j)+.5)/vec2(G);if(i==0)t.x=0.;if(i==G.x-1)t.x=1.;if(j==0)t.y=0.;if(j==G.y-1)t.y=1.;
 vec2 zz=texelFetch(uZ,ivec2(i,j),0).rg;bad=0.;bool mix_=zz.g>63.;if(mix_)zz.g-=64.;if(lay>=0&&int(zz.g+.001)!=lay&&!mix_)bad=1.;else if(lay>=0&&int(zz.g+.001)!=lay){vec2 k=vec2(0.);float bd=99.;for(int b=-2;b<3;b++)for(int a=-2;a<3;a++){ivec2 q=ivec2(i+a,j+b);if(q.x<0||q.y<0||q.x>=G.x||q.y>=G.y)continue;vec2 w=texelFetch(uZ,q,0).rg;if(w.g>63.)w.g-=64.;float d=float(a*a+b*b);if(int(w.g+.001)==lay&&d<bd){bd=d;k=w;}}if(bd<99.)zz=k;else bad=1.;}float iz=max(zz.r,1e-5),z=1./iz;id=floor(zz.g+.001);ez=(zz.g-id)/.9;of=ofF=off[int(id)];uv=t;zk=z;
 vec3 q=vec3((t.x-.5+K.z)/K.x,((.5-t.y)*K.y+K.w)/K.x,-1.)*z;vec4 w=KW*vec4(q,1.);wp=w.xyz;w.xyz+=rail*of;
 if(bre.z>.5&&w.z>.45&&w.z<1.3){vec2 c=vec2(-.05,12.02);float ph=0.;if(bre.z>1.5){vec2 g=clamp(floor((w.xy-vec2(-8.84,2.62))/vec2(3.35,2.9)+.5),vec2(0.),vec2(5.,15.));c=vec2(-8.84,2.62)+g*vec2(3.35,2.9);ph=fract(sin(dot(g,vec2(12.9898,78.233)))*43758.5)*6.283;}vec2 r=(w.xy-c)/vec2(.66,.44);float b=.5+.5*sin(bre.y*1.38+ph);w.z+=bre.x*b*b*(3.-2.*b)*exp(-dot(r,r))*smoothstep(.45,.62,w.z);}vec4 e=VP*w;vz=-e.z;
 vec2 n=vec2(L.x*e.x/-e.z-L.z,(L.x*e.y/-e.z-L.w)/L.y)*2.*crop;float nr=NEAR;gl_Position=vec4(n*vz,fill>0.?vz*.99999:vz*(1.-2.*nr/max(vz,nr+1e-4)),vz);if(vz<nr)gl_Position=vec4(2.,2.,2.,1.);}`;
const HEAD=DEC+`uniform sampler2D t0,t1,t2,t3,z0,z1,fog,st;uniform sampler2DArray pa;uniform vec4 W;uniform float zw[6];uniform vec3 zt;uniform vec4 wave,C,X0,X1;uniform float T,hasfog,fill;uniform sampler2D mt,pA;uniform float minor;uniform int lay;in vec2 uv;in float ez,vz,zk,of,bad;flat in float ofF,id;in vec3 wp;layout(location=0)out vec4 o;layout(location=1)out vec2 oz;
vec3 I(sampler2D s){return dec(texture(s,uv).rgb);}
`;
const TAIL=`
void main(){if(minor>0.&&texelFetch(pA,ivec2(gl_FragCoord.xy),0).a>.5)discard;bool tear=abs(of-ofF)>.0005;if(fill<1.5&&tear!=(fill>0.))discard;float cv=1.;if(lay>=0){if(bad>.001)discard;vec2 p=uv*vec2(textureSize(mt,0))-.5;ivec2 q=ivec2(floor(p)),l=textureSize(mt,0)-1;vec2 f=p-vec2(q);cv=0.;for(int i=0;i<4;i++){ivec2 k=ivec2(i&1,i>>1);if(int(texelFetch(mt,clamp(q+k,ivec2(0),l),0).r*12.75+.5)==lay)cv+=(k.x>0?f.x:1.-f.x)*(k.y>0?f.y:1.-f.y);}if(lay>0)cv*=1.-smoothstep(.05,.16,of);if(cv<.04)discard;}vec3 c=shade();float hz=vz;if(hasfog>0.){float f=min(texture(fog,uv).r,.9985);hz=max(vz-zk-log(1.-f)*14.,.1);}o=vec4(c,fill>1.5?.0004:fill>0.?.004:cv*(1.-.998*smoothstep(0.,1.,ez)));oz=vec2(vz,hz);}`;
export const SHADE={
// night in the hall: the alarm rolls along the aisle, every rack catches it a little earlier or later, small lights blink
hall:`vec3 shade(){vec3 c=I(t0)*W.x;if(W.y>0.)c+=I(t1)*W.y;float cell=floor(wp.y/.606),ny=wp.y+(h2(vec2(cell,wp.x>0.?1.:2.))-.5)*wave.y*1.6,w=smoothstep(wave.x-wave.y*.5,wave.x+wave.y*.5,ny)*wave.z;
 vec3 l=I(t2);float k=h2(floor(vec2(wp.y*9.+wp.x*3.,wp.z*22.497))+7.),b=mix(1.,step(.32,fract(k*17.+T*(.25+k*2.2))),step(.45,k));l=mix(l,vec3(1.,.10,.01)*dot(l,vec3(.6)),min(w,1.));c+=l*W.z*b;
 if(w>0.){float f=.88+.12*sin(T*7.+cell*2.1)*sin(T*4.3+cell);c+=I(t3)*W.w*w*f;}
 if(zw[0]+zw[1]+zw[2]>0.){vec3 a=I(z0);c+=(a.r*zw[0]+a.g*zw[1]+a.b*zw[2])*zt;}if(zw[3]+zw[4]+zw[5]>0.){vec3 a=I(z1);c+=(a.r*zw[3]+a.g*zw[4]+a.b*zw[5])*zt;}return c;}`,
// up to four plain layers
sum:`vec3 shade(){vec3 c=I(t0)*W.x;if(W.y>0.)c+=I(t1)*W.y;if(W.z>0.)c+=I(t2)*W.z;if(W.w>0.)c+=I(t3)*W.w;return c;}`,
// a run of frames inside a window of the plate
clip:`uniform float ck,cf;vec3 shade(){vec3 c=I(t0)*W.x;if(ck>0.){vec2 q=(uv-C.xy)/(C.zw-C.xy);if(q.x>0.&&q.x<1.&&q.y>=0.&&q.y<=1.){vec3 a=mix(I2(t1,q),I2(t2,q),cf);vec2 e=smoothstep(vec2(0.),vec2(.05,.0001),q)*smoothstep(vec2(0.),vec2(.05,.0001),1.-q);c=mix(c,a*W.y,e.x*e.y*ck);}}return c;}`,
// flip dots: every disc has its own moment of the turn
board:`vec3 shade(){vec3 c=I(t0)*W.x;vec2 q=(wp.xz-vec2(0.,X0.x))/.15+vec2(28.,8.);if(q.x>0.&&q.x<56.&&q.y>0.&&q.y<16.&&abs(wp.y-15.2)<.3){float s=texelFetch(st,ivec2(q),0).r;if(s>0.){vec2 u=(uv-C.xy)/(C.zw-C.xy);float p=s*6.;float a=min(floor(p),6.),f=p-a;vec3 A=a<.5?c:dec(texture(pa,vec3(u,a-1.)).rgb)*W.x,B=a>5.5?A:dec(texture(pa,vec3(u,a)).rgb)*W.x;c=mix(A,B,f);}}return c;}`,
// the wall of servers as a display
wall:`uniform float so[5],po[5];vec3 shade(){vec3 c=I(t0)*W.x;vec3 g=I(t1);if(g.r>.02){float u=(wp.z*1000.-70.)/44.45;float n=floor((u-3.5)/7.);float y=(u-(4.+n*7.))/6.;if(n>=0.&&n<5.){int i=int(n);float x=wp.y/X0.x+so[i];float m=texture(st,vec2(fract(x),(n+1.-clamp(y,.01,.99))/5.)).r;if(i==0)m*=1.-smoothstep(X0.y,X0.z,gl_FragCoord.x);float f=.9+.1*sin(T*3.+floor(wp.y/.606)*4.);c+=g*m*W.y*f*po[i];}}return c;}`,
// the desk: each key and switch picks its own frame
desk:`vec3 shade(){vec3 c=I(t0)*W.x;vec3 d=wp-vec3(0.,6.9,.985);float x=d.x*1000.,z=dot(d,vec3(0.,.6428,.766))*1000.;float k=-1.;if(z>26.&&z<112.&&x>-412.&&x<412.)k=clamp(floor((x+408.)/34.),0.,23.);else if(z>-118.&&z<-10.&&x<219.&&x>-412.)k=24.+clamp(floor((x+400.)/66.),0.,8.);else if(z>-190.&&z<8.&&x>236.&&x<412.)k=33.;
 if(k>=0.){float s=texelFetch(st,ivec2(int(k),0),0).r;if(s>0.){vec2 u=(uv-C.xy)/(C.zw-C.xy);float p=s*3.,a=min(floor(p),3.),f=p-a;vec3 A=a<.5?c:dec(texture(pa,vec3(u,a-1.)).rgb)*W.x,B=a>2.5?A:dec(texture(pa,vec3(u,a)).rgb)*W.x;c=mix(A,B,f);}}return c;}`,
// a lit screen behind real glass
screen:`uniform float em;vec3 shade(){vec3 c=I(t0)*W.x;if(id>.5){vec2 q=vec2((wp.x-X0.x)/X0.z+.5,.5-(wp.z-X0.y)/X0.w);if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){vec3 s=texture(st,q).rgb;s*=s;c+=s*em+vec3(.0016,.0018,.0022)*em;}}return c;}`,
units:`uniform float lit[4],own[4];vec3 shade(){int i=int(id+.5);vec3 c=I(t0)*W.x+I(t1)*W.y*(i>0&&i<4?lit[i]:lit[0]);if(i>0&&i<4&&wp.z>1.043&&own[i]>.05){vec2 q=vec2((wp.y-X0.x-X0.y*float(i-1))/.44+.5,(own[i]-2.35-wp.x)/.57);if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){vec4 k=texture(st,vec2((q.x+float(i-1))/3.,1.-q.y));vec3 q3=k.rgb*k.rgb*(.7+.3*k.rgb);float Y=dot(c,vec3(.25,.65,.1));c=mix(c,(c*.25+Y*.75)*(q3*1.55+.010)+max(k.r-k.b*1.4,0.)*q3*.10,k.a);}}return c;}`,
// a hundred lamps, each with its own switch
lamps:`vec3 shade(){vec3 c=I(t0)*W.x;vec2 g=(wp.xy-X0.xy)/X0.zw;vec2 b=floor(g+.5);float s=0.,n=0.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 k=b+vec2(x,y);vec2 d=(g-k)*X0.zw;float w=1./pow(dot(d,d)+max(0.,wp.z-.4)*.02+.10,1.6);if(k.x<0.||k.y<0.||k.x>5.||k.y>15.)w*=.0;s+=w*texelFetch(st,ivec2(clamp(k,vec2(0.),vec2(5.,15.))),0).r;n+=w;}float m=n>0.?s/n:X1.x;if(wp.y>52.||wp.z>2.2||abs(wp.x)>10.6)m=X1.x;c+=I(t1)*W.y*m;return c;}`};
export const FW=n=>HEAD+(n==='clip'?'vec3 I2(sampler2D s,vec2 q){return dec(texture(s,q).rgb);}\n':'')+SHADE[n]+TAIL;
export const FC=`uniform sampler2D a,b,za,zb;uniform float k;in vec2 v;layout(location=0)out vec4 o;layout(location=1)out vec2 z;
void main(){vec4 A=texture(a,v),B=texture(b,v);float x=A.a*(1.-k),y=B.a*k;vec2 p=texelFetch(za,ivec2(gl_FragCoord.xy),0).rg,q=texelFetch(zb,ivec2(gl_FragCoord.xy),0).rg;float d=(p.r-q.r)/min(p.r,q.r);if(q.r<59.&&d>0.)x=mix(x,A.a*k*(1.-B.a),smoothstep(.015,.06,d)*smoothstep(0.,.12,k));if(p.r<59.&&d<0.)y=mix(y,B.a*(1.-k)*(1.-A.a),smoothstep(.015,.06,-d)*smoothstep(0.,.12,1.-k));if(k<=0.)y=0.;if(k>=1.)x=0.;float s=x+y;if(s<1e-5){o=vec4(A.rgb,1.);z=p;return;}o=vec4((A.rgb*x+B.rgb*y)/s,1.);z=x>y?p:q;}`;
// the air: light through real window shapes, drifting smoke, the glow of lamps
export const FH=`uniform sampler2D zt;uniform sampler3D nz;uniform mat4 IV;uniform vec4 L;uniform vec2 crop;uniform vec3 C;uniform float T;uniform float dens;uniform vec3 sd,sc;uniform float g,pen;uniform vec4 win;uniform vec2 win2;uniform int mode;uniform vec3 amb,amb2;uniform vec4 lamp[4];uniform vec3 lampc[4];uniform vec4 cloud;uniform vec4 wave;uniform vec3 wcol;in vec2 v;layout(location=0)out vec4 o;layout(location=1)out vec4 o1;layout(location=2)out vec2 o2;
// one arch: half width, sill, spring height; m = metres on the wall plane, s = blur in metres
float arch(vec2 m,float hw,float sill,float spr,float s){float side=smoothstep(-s,s,hw-abs(m.x)),bot=smoothstep(-s,s,m.y-sill);float r=length(vec2(m.x,max(m.y-spr,0.)));return bot*side*smoothstep(-s,s,hw-r);}
float bar(float x,float p,float w,float s){float d=abs(fract(x/p+.5)-.5)*p;return 1.-smoothstep(w*.5-s,w*.5+s,d);}
float light(vec3 X){
 if(mode==0){float t=(win2.x-X.y)/-sd.y;if(t<0.)return 0.;vec3 P=X-sd*t;float s=.03+t*pen;vec2 m=P.xz;float a=arch(m,win.x,win.y,win.z,s);if(a<=0.)return 0.;
  float k=min(1.,.34/(2.*s)),k2=min(1.,.11/(2.*s));float b1=bar(m.x,win.w*4.,.34,s),b2=bar(m.x,win.w,.11,s*.8),b3=bar(m.y-win.y,3.6,.26,s);a*=1.-k*b1;a*=1.-k2*b2*.8;a*=1.-min(1.,.26/(2.*s))*b3;return a;}
 float sx=win2.x,t=(sx-X.x)/-sd.x;if(t<0.)return 0.;vec3 P=X-sd*t;float s=.03+t*pen;float id=floor(P.y/win2.y+.5);vec2 m=vec2(P.y-id*win2.y,P.z);float a=arch(m,win.x,win.y,win.z,s);if(a<=0.)return 0.;
 a*=1.-min(1.,.10/(2.*s))*bar(m.x,win.w*4.,.10,s);a*=1.-min(1.,.08/(2.*s))*bar(m.y-win.y,2.08,.08,s);float cl=1.-cloud.x*smoothstep(-.2,.9,sin(id*2.4+cloud.y));return a*cl;}
float hash(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float smoke(vec3 X){vec3 q=X*.052+vec3(T*.006,-T*.011,-T*.004);float a=texture(nz,q).r;a=a*.62+texture(nz,q*2.7+vec3(0.,T*.013,0.)+a*.12).r*.38;return max(0.,.15+pow(a,1.7)*2.9);}
void main(){vec2 n=(v*2.-1.)/crop;vec3 d=vec3((n.x*.5+L.z)/L.x,(n.y*.5*L.y+L.w)/L.x,-1.);vec3 r=mat3(IV)*d;float ln=length(r);r/=ln;ivec2 g0=ivec2(gl_FragCoord.xy)*2,lim=textureSize(zt,0)-1;float zn=1e4,zf=0.;for(int y=-1;y<3;y++)for(int x=-1;x<3;x++){float q=texelFetch(zt,clamp(g0+ivec2(x,y),ivec2(0),lim),0).g;zn=min(zn,q);zf=max(zf,q);}
 float Sn=min(zn*ln,70.),S=min(zf*ln,70.);float j=hash(gl_FragCoord.xy+fract(T*24.)*61.),ph;float ct=dot(sd,-r);ph=(1.-g*g)/pow(1.+g*g-2.*g*ct,1.5)*.0796;const int N=22;float od=0.,on=0.;vec3 I=vec3(0.),J=vec3(0.);
 for(int i=0;i<N;i++){float a0=float(i)/float(N),a1=float(i+1)/float(N),t0=S*a0*(.35+.65*a0),t1=S*a1*(.35+.65*a1),a=(float(i)+j)/float(N);float t=S*a*(.35+.65*a),dt=t1-t0;vec3 X=C+r*t;float n3=smoke(X),e=exp(-dens*t);float s=light(X);float am=exp(-abs(win2.x-X.y)*.045);float al=wave.z*smoothstep(wave.x-wave.y,wave.x+wave.y,X.y)*exp(-max(X.z-1.2,0.)*.42);vec3 q=e*n3*dt*(sc*s*ph+mix(amb,amb2,mode==0?am:.3)+wcol*al);float k=clamp((Sn-t0)/max(dt,1e-5),0.,1.);I+=q;J+=q*k;od+=n3*dt;on+=n3*dt*k;}
 I*=dens;J*=dens;
 for(int i=0;i<4;i++){if(lamp[i].w<=0.)continue;vec3 q=lamp[i].xyz-C;float b=dot(q,r),h=max(length(q-r*b),.02);vec3 m=lampc[i]*lamp[i].w*dens*.0796/h;float c0=atan(-b/h);I+=m*(atan((S-b)/h)-c0);J+=m*(atan((Sn-b)/h)-c0);}
 o=vec4(J,exp(-dens*on));o1=vec4(I,exp(-dens*od));o2=vec2(zn,zf);}`;
export const FU=`uniform sampler2D c,h,h1,h2,zt;uniform vec2 px;in vec2 v;out vec4 o;void main(){float z=texelFetch(zt,ivec2(gl_FragCoord.xy),0).g;vec2 p=v/px-.5,f=fract(p);ivec2 q0=ivec2(floor(p)),lim=textureSize(h,0)-1;vec4 s=vec4(0.);float w=0.;for(int i=0;i<4;i++){ivec2 k=ivec2(i&1,i>>1),q=clamp(q0+k,ivec2(0),lim);float b=mix(1.-f.x,f.x,float(k.x))*mix(1.-f.y,f.y,float(k.y))+1e-4;vec2 r=texelFetch(h2,q,0).rg;float t=clamp((z-r.x)/max(r.y-r.x,1e-3),0.,1.);b/=1.+40.*abs(1./z-1./clamp(z,r.x,r.y));s+=mix(texelFetch(h,q,0),texelFetch(h1,q,0),t)*b;w+=b;}s/=w;o=vec4(texelFetch(c,ivec2(gl_FragCoord.xy),0).rgb*s.a+s.rgb,1.);}`;
export const FD=`uniform sampler2D c;uniform vec2 px;uniform float first;in vec2 v;out vec4 o;vec3 s(float x,float y){vec3 k=texture(c,v+vec2(x,y)*px).rgb;return first>0.?min(k,vec3(24.)):k;}void main(){vec3 a=s(0.,0.)*.125+(s(-2.,2.)+s(2.,2.)+s(-2.,-2.)+s(2.,-2.))*.03125+(s(0.,2.)+s(-2.,0.)+s(2.,0.)+s(0.,-2.))*.0625+(s(-1.,1.)+s(1.,1.)+s(-1.,-1.)+s(1.,-1.))*.125;o=vec4(a,1.);}`;
export const FP=`uniform sampler2D c,d;uniform vec2 px;uniform float k;in vec2 v;out vec4 o;void main(){vec3 a=vec3(0.);for(int y=-1;y<2;y++)for(int x=-1;x<2;x++)a+=texture(d,v+vec2(x,y)*px).rgb*float((2-abs(x))*(2-abs(y)))/16.;o=vec4(texture(c,v).rgb*(1.-k)+a*k,1.);}`;
// one finished shot goes into the common gate: exposure, a graduated filter, and how fast every point moves on screen
export const FL=`uniform sampler2D c,zt;uniform mat4 PV;uniform vec4 L,nd,nd2;uniform vec2 crop;uniform vec3 mul;uniform float push,flat_;in vec2 v;layout(location=0)out vec4 o;layout(location=1)out vec2 ov;
void main(){vec3 a=texture(c,v).rgb*mul;a*=exp2(-nd.w*smoothstep(nd.z,nd.z+.55,dot(v-.5,nd.xy))-nd2.w*smoothstep(nd2.z,nd2.z+.22,dot(v-.5,nd2.xy)));o=vec4(a,1.);vec2 d=vec2(0.);if(flat_<.5){float vz=texture(zt,v).r;vec2 k=(v-.5)/crop;vec4 e=PV*vec4((k.x+L.z)/L.x*vz,(k.y*L.y+L.w)/L.x*vz,-vz,1.);vec2 n=vec2(L.x*e.x/-e.z-L.z,(L.x*e.y/-e.z-L.w)/L.y)*crop+.5;d=v-n;}ov=d+vec2(0.,push);}`;
// things that pass right in front of the lens, with their own outline
export const VO=`in vec2 p;uniform vec4 box;uniform vec4 src;out vec2 uv,q;void main(){q=p*.5+.5;uv=vec2(mix(src.x,src.z,q.x),mix(src.w,src.y,q.y));gl_Position=vec4(mix(box.x,box.z,q.x)*2.-1.,1.-2.*mix(box.w,box.y,q.y),0.,1.);}`;
export const FT=DEC+`uniform sampler2D ta,tb,al;uniform vec3 ca,cb;uniform vec2 ga,push;in vec2 uv,q;layout(location=0)out vec4 o;layout(location=1)out vec4 ov;void main(){float a=texture(al,uv).r;vec3 c=dec(texture(ta,uv).rgb)*ga.x*ca+dec(texture(tb,uv).rgb)*ga.y*cb;o=vec4(c,a);ov=vec4(push*a,0.,a);}`;
// morning linen. The window the sun comes through is drawn live, so the light can move over the cloth
export const FS=DEC+`uniform sampler2D ta,tb,al;uniform vec4 X0;uniform vec3 X1,mul;uniform vec2 ga,push,size;in vec2 uv,q;layout(location=0)out vec4 o;layout(location=1)out vec4 ov;
float bars(vec2 m){const float a=-.33;vec2 q=mat2(cos(a),-sin(a),sin(a),cos(a))*m;q.y+=q.x*.18;q+=X0.xy;vec2 P=vec2(.258,.205);vec2 d=abs(fract(q/P+.5)-.5)*P;float s=.0105;float b=smoothstep(.012-s,.012+s,d.x)*smoothstep(.010-s,.010+s,d.y);float bx=abs(q.x-X0.z),by=abs(q.y-X0.w);return b*smoothstep(-.02,.02,X1.x-bx)*smoothstep(-.02,.02,X1.y-by);}
void main(){float a=texture(al,uv).r;vec2 m=(uv-.5)*vec2(size.x,-size.y);float g=bars(m);vec3 c=(dec(texture(ta,uv).rgb)*ga.x*mix(.10,1.,g)+dec(texture(tb,uv).rgb)*ga.y*X1.z)*mul;o=vec4(c,a);ov=vec4(push*a,0.,a);}`;
// the lens and the film stock, one for the whole page
export const FF=`uniform sampler2D c,b1,b2,b3,vt,gr;uniform vec2 res,weave,go;uniform float shut,halo,bloom,vig,ca,con,sat,grain,fade;uniform vec3 tint;in vec2 v;out vec4 o;
vec3 film(vec3 x){vec3 l=log2(max(x,1e-6)/.18)*con,t=clamp((l+7.2)/12.6,0.,1.);return t*t*t*(t*(6.*t-15.)+10.)*.45+pow(t,vec3(2.35))*.55;}
vec3 S(vec2 u){vec2 q=(u-.5);return vec3(texture(c,.5+q*(1.+ca)).r,texture(c,u).g,texture(c,.5+q*(1.-ca)).b);}
void main(){vec2 u=v+weave/res;vec2 vel=texture(vt,u).xy*shut;float m=length(vel*res);vel*=min(1.,90./max(m,1e-3));vec3 a;
 if(m>.7){float j=texture(gr,gl_FragCoord.xy/256.+go*.37).g-.5;a=vec3(0.);for(int i=0;i<9;i++)a+=texture(c,u+vel*((float(i)+j)/8.-.5)).rgb;a/=9.;}else a=S(u);
 vec3 B1=texture(b1,u).rgb,B2=texture(b2,u).rgb,B3=texture(b3,u).rgb;a=mix(a,B1*.4+B2*.33+B3*.27,bloom);a+=max(B1-.55,0.)*vec3(1.,.24,.05)*halo;
 vec2 q=v-.5;a/=pow(1.+vig*dot(q*q,vec2(2.5,1.5)),2.);float Y=dot(a,vec3(.25,.65,.1));a=max(mix(vec3(Y),a,sat),0.);vec3 f=film(a);float l=(f.r+f.g+f.b)/3.;f+=pow(1.-l,3.)*tint;f=.012+f*.988;
 vec3 g=texture(gr,gl_FragCoord.xy/256.+go).rgb-.5;float gm=(g.r+g.g+g.b)/3.;g=g*.55+gm*1.5;f+=g*grain*sqrt(clamp(l,0.,1.)*(1.-l*.8)+.02)*3.;o=vec4(clamp(f*fade,0.,1.),1.);}`;
