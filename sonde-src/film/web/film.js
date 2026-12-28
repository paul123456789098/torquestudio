// The projector. Path-traced plates + distance maps -> a live camera inside the shot, live air, live lens, live stock.
const V0=`#version 300 es
in vec2 p;out vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
const DEC=`const float A=.012,M=12.;vec3 dec(vec3 e){return A*(exp2(e*log2(1.+M/A))-1.);}`;
export function mk(gl){
  const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o};
  const prog=(v,f)=>{const p=gl.createProgram(),a=sh(gl.VERTEX_SHADER,v),b=sh(gl.FRAGMENT_SHADER,'#version 300 es\nprecision highp float;precision highp int;precision highp sampler2D;precision highp sampler3D;\n'+f);gl.attachShader(p,a);gl.attachShader(p,b);gl.bindAttribLocation(p,0,'p');gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw new Error((gl.getShaderInfoLog(a)||'')+(gl.getShaderInfoLog(b)||'')+gl.getProgramInfoLog(p));
    const u={},n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const q=gl.getActiveUniform(p,i);u[q.name.replace('[0]','')]=gl.getUniformLocation(p,q.name)}return{p,u}};
  const tex=(w,h,i,f,t,d=null,fl=gl.LINEAR,wr=gl.CLAMP_TO_EDGE)=>{const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,i,w,h,0,f,t,d);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,fl],[gl.TEXTURE_MAG_FILTER,fl],[gl.TEXTURE_WRAP_S,wr],[gl.TEXTURE_WRAP_T,wr]])gl.texParameteri(gl.TEXTURE_2D,k,v);return x};
  const fbo=(w,h,fm,depth)=>{const f=gl.createFramebuffer(),t=[];gl.bindFramebuffer(gl.FRAMEBUFFER,f);fm.forEach((k,i)=>{const[a,b,c,fl]=k;t[i]=tex(w,h,a,b,c,null,fl||gl.LINEAR);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0+i,gl.TEXTURE_2D,t[i],0)});gl.drawBuffers(fm.map((_,i)=>gl.COLOR_ATTACHMENT0+i));let r;if(depth){r=gl.createRenderbuffer();gl.bindRenderbuffer(gl.RENDERBUFFER,r);gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT24,w,h);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,r)}return{f,t,w,h,r,free(){t.forEach(x=>gl.deleteTexture(x));r&&gl.deleteRenderbuffer(r);gl.deleteFramebuffer(f)}}};
  const q=gl.createVertexArray();gl.bindVertexArray(q);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);const empty=gl.createVertexArray();
  const bind=(P,m)=>{let k=0;for(const n in m){if(P.u[n]===undefined)continue;gl.activeTexture(gl.TEXTURE0+k);const v=m[n];if(v&&v.d3)gl.bindTexture(gl.TEXTURE_3D,v.d3);else gl.bindTexture(gl.TEXTURE_2D,v);gl.uniform1i(P.u[n],k++)}};
  const quad=()=>{gl.bindVertexArray(q);gl.drawArrays(gl.TRIANGLES,0,3)};
  return{prog,tex,fbo,bind,quad,empty}
}
// ------- the plate, lifted into space: one vertex per distance sample. Parts with a number can slide on their own rail
const VW=`#version 300 es
precision highp float;precision highp sampler2D;uniform sampler2D uZ;uniform ivec2 G;uniform vec4 K;uniform mat4 KW,VP;uniform vec4 L;uniform vec2 crop;uniform vec3 rail;uniform float off[12];uniform float fill;out vec2 uv;out float ez,vz,zk,of;flat out float ofF;out vec3 wp;
void main(){int i=gl_VertexID/2,j=gl_InstanceID+(gl_VertexID&1);vec2 t=(vec2(i,j)+.5)/vec2(G);if(i==0)t.x=0.;if(i==G.x-1)t.x=1.;if(j==0)t.y=0.;if(j==G.y-1)t.y=1.;
 vec2 zz=texelFetch(uZ,ivec2(i,j),0).rg;float iz=max(zz.r,1e-5),z=1./iz;float fid=floor(zz.g+.001);ez=(zz.g-fid)/.9;of=ofF=off[int(fid)];uv=t;zk=z;
 vec3 q=vec3((t.x-.5+K.z)/K.x,((.5-t.y)*K.y+K.w)/K.x,-1.)*z;vec4 w=KW*vec4(q,1.);w.xyz+=rail*off[int(fid)];wp=w.xyz;vec4 e=VP*w;vz=-e.z;
 vec2 n=vec2(L.x*e.x/-e.z-L.z,(L.x*e.y/-e.z-L.w)/L.y)*2.*crop;gl_Position=vec4(n*vz,fill>0.?vz*.99999:vz*(1.-2.*.05/max(vz,.051)),vz);if(vz<.05)gl_Position=vec4(2.,2.,2.,1.);}`;
const FW=DEC+`uniform sampler2D t0,t1,t2,t3,z0,z1,fog;uniform vec4 W;uniform vec3 T0,T1,T2,T3,zt;uniform float zw[6];uniform vec4 wave;uniform float T,hasfog,fill;in vec2 uv;in float ez,vz,zk,of;flat in float ofF;in vec3 wp;layout(location=0)out vec4 o;layout(location=1)out vec2 oz;
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){bool tear=abs(of-ofF)>.0005;if(tear!=(fill>0.))discard;vec3 c=dec(texture(t0,uv).rgb)*W.x*T0;if(W.y>0.)c+=dec(texture(t1,uv).rgb)*W.y*T1;
 // the alarm rolls along the aisle; every rack catches it a little earlier or later
 float cell=floor(wp.y/.606),ny=wp.y+(h2(vec2(cell,wp.x>0.?1.:2.))-.5)*wave.y*1.6,w=smoothstep(wave.x-wave.y*.5,wave.x+wave.y*.5,ny)*wave.z;
 if(W.z>0.){vec3 l=dec(texture(t2,uv).rgb);float id=h2(floor(vec2(wp.y*9.+wp.x*3.,wp.z*22.497))+7.),b=step(.32,fract(id*17.+T*(.25+id*2.2)));b=mix(1.,b,step(.45,id));float y=dot(l,vec3(.4));l=mix(l,vec3(1.,.10,.01)*y*1.5,min(w,1.));c+=l*W.z*T2*b;}
 if(W.w>0.&&w>0.){float f=.86+.14*sin(T*7.+cell*2.1)*sin(T*4.3+cell);c+=dec(texture(t3,uv).rgb)*W.w*T3*w*f;}
 if(zw[0]+zw[1]+zw[2]>0.){vec3 a=dec(texture(z0,uv).rgb);c+=(a.r*zw[0]+a.g*zw[1]+a.b*zw[2])*zt;}if(zw[3]+zw[4]+zw[5]>0.){vec3 a=dec(texture(z1,uv).rgb);c+=(a.r*zw[3]+a.g*zw[4]+a.b*zw[5])*zt;}
 float hz=vz;if(hasfog>0.){float f=min(texture(fog,uv).r,.9985);hz=max(vz-zk-log(1.-f)*14.,.1);}
 o=vec4(c,fill>0.?.004:1.-.985*smoothstep(.0,1.,ez));oz=vec2(vz,hz);}`;
const FC=`uniform sampler2D a,b,za,zb;uniform float k;in vec2 v;layout(location=0)out vec4 o;layout(location=1)out vec2 z;
void main(){vec4 A=texture(a,v),B=texture(b,v);float x=A.a*(1.-k),y=B.a*k;vec2 p=texelFetch(za,ivec2(gl_FragCoord.xy),0).rg,q=texelFetch(zb,ivec2(gl_FragCoord.xy),0).rg;float d=(p.r-q.r)/min(p.r,q.r);if(q.r<59.&&B.a>.25)x*=1.-smoothstep(.015,.06,d)*smoothstep(0.,.12,k);if(p.r<59.&&A.a>.25)y*=1.-smoothstep(.015,.06,-d)*smoothstep(0.,.12,1.-k);if(k<=0.)y=0.;if(k>=1.)x=0.;float s=x+y;if(s<1e-5){o=vec4(A.rgb,1.);z=p;return;}o=vec4((A.rgb*x+B.rgb*y)/s,1.);z=x>y?p:q;}`;
export {V0,DEC,VW,FW,FC};
// ------- the air: moonlight or sunlight through real window shapes, drifting smoke, the glow of lamps
export const FH=`uniform sampler2D zt;uniform sampler3D nz;uniform mat4 IV;uniform vec4 L;uniform vec2 crop;uniform vec3 C;uniform float T;uniform float dens;uniform vec3 sd,sc;uniform float g,pen;uniform vec4 win;uniform vec2 win2;uniform int mode;uniform vec3 amb,amb2;uniform vec4 lamp[4];uniform vec3 lampc[4];uniform vec4 cloud;uniform vec4 wave;uniform vec3 wcol;uniform vec2 res;in vec2 v;out vec4 o;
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
void main(){vec2 n=(v*2.-1.)/crop;vec3 d=vec3((n.x*.5+L.z)/L.x,(n.y*.5*L.y+L.w)/L.x,-1.);vec3 r=mat3(IV)*d;float ln=length(r);r/=ln;float vz=texture(zt,v).g;float S=min(vz*ln,70.);
 float j=hash(gl_FragCoord.xy+fract(T*24.)*61.),ph;float ct=dot(sd,-r);ph=(1.-g*g)/pow(1.+g*g-2.*g*ct,1.5)*.0796;const int N=36;float od=0.;vec3 I=vec3(0.);
 for(int i=0;i<N;i++){float a=(float(i)+j)/float(N);float t=S*a*(.35+.65*a),dt=S/float(N)*(.35+1.3*a);vec3 X=C+r*t;float n3=smoke(X),e=exp(-dens*t);float s=light(X);float am=exp(-abs(win2.x-X.y)*.045);float al=wave.z*smoothstep(wave.x-wave.y,wave.x+wave.y,X.y)*exp(-max(X.z-1.2,0.)*.42);I+=e*n3*dt*(sc*s*ph+mix(amb,amb2,mode==0?am:.3)+wcol*al);od+=n3*dt;}
 I*=dens;
 for(int i=0;i<4;i++){if(lamp[i].w<=0.)continue;vec3 q=lamp[i].xyz-C;float b=dot(q,r),h=max(length(q-r*b),.02);I+=lampc[i]*lamp[i].w*dens*.0796*(atan((S-b)/h)-atan(-b/h))/h;}
 o=vec4(I,exp(-dens*od));}`;
export const FU=`uniform sampler2D c,h,zt,hz;uniform vec2 px;in vec2 v;out vec4 o;void main(){float z=texelFetch(zt,ivec2(gl_FragCoord.xy),0).g;vec2 p=v/px-.5,f=fract(p);p=(floor(p)+.5)*px;vec4 s=vec4(0.);float w=0.;for(int i=0;i<4;i++){vec2 k=vec2(i&1,i>>1);vec2 q=p+k*px;float b=mix(1.-f.x,f.x,k.x)*mix(1.-f.y,f.y,k.y);float zz=texture(zt,q).g;b*=1./(.0005+abs(1./zz-1./z)*8.)+.001;s+=texture(h,q)*b;w+=b;}s/=w;o=vec4(texelFetch(c,ivec2(gl_FragCoord.xy),0).rgb*s.a+s.rgb,1.);}`;
export const FD=`uniform sampler2D c;uniform vec2 px;uniform float first;in vec2 v;out vec4 o;vec3 s(float x,float y){vec3 k=texture(c,v+vec2(x,y)*px).rgb;return first>0.?min(k,vec3(24.)):k;}void main(){vec3 a=s(0.,0.)*.125+(s(-2.,2.)+s(2.,2.)+s(-2.,-2.)+s(2.,-2.))*.03125+(s(0.,2.)+s(-2.,0.)+s(2.,0.)+s(0.,-2.))*.0625+(s(-1.,1.)+s(1.,1.)+s(-1.,-1.)+s(1.,-1.))*.125;o=vec4(a,1.);}`;
export const FP=`uniform sampler2D c,d;uniform vec2 px;uniform float k;in vec2 v;out vec4 o;void main(){vec3 a=vec3(0.);for(int y=-1;y<2;y++)for(int x=-1;x<2;x++)a+=texture(d,v+vec2(x,y)*px).rgb*float((2-abs(x))*(2-abs(y)))/16.;o=vec4(texture(c,v).rgb*(1.-k)+a*k,1.);}`;
// ------- the lens and the film stock
export const FF=`uniform sampler2D c,b1,b2,b3,zt,gr;uniform mat4 PV;uniform vec4 L;uniform vec2 crop,res,weave;uniform vec2 go;uniform float ev,shut,halo,bloom,vig,ca,con,sat,grain,fade;uniform vec3 wb,tint;in vec2 v;out vec4 o;
vec3 film(vec3 x){vec3 l=log2(max(x,1e-6)/.18)*con,t=clamp((l+7.2)/12.6,0.,1.);return t*t*t*(t*(6.*t-15.)+10.)*.45+pow(t,vec3(2.35))*.55;}
vec3 S(vec2 u){vec2 q=(u-.5);return vec3(texture(c,.5+q*(1.+ca)).r,texture(c,u).g,texture(c,.5+q*(1.-ca)).b);}
void main(){vec2 u=v+weave/res;float vz=texture(zt,u).r;vec2 k=(u-.5)/crop;vec4 e=PV*vec4((k.x+L.z)/L.x*vz,(k.y*L.y+L.w)/L.x*vz,-vz,1.);vec2 n=vec2(L.x*e.x/-e.z-L.z,(L.x*e.y/-e.z-L.w)/L.y)*crop+.5;vec2 vel=(u-n)*shut;float m=length(vel*res);vel*=min(1.,90./max(m,1e-3));vec3 a;
 if(m>.6){float j=texture(gr,gl_FragCoord.xy/256.+go*.37).g-.5;a=vec3(0.);for(int i=0;i<13;i++)a+=S(u+vel*((float(i)+j)/12.-.5));a/=13.;}else a=S(u);
 vec3 B1=texture(b1,u).rgb,B2=texture(b2,u).rgb,B3=texture(b3,u).rgb;a=mix(a,B1*.4+B2*.33+B3*.27,bloom);a+=max(B1-.55,0.)*vec3(1.,.24,.05)*halo;
 a*=exp2(ev)*wb;vec2 q=(v-.5)*vec2(1.,1.);float r=dot(q*q,vec2(2.5,1.5));a/=pow(1.+vig*r,2.);float Y=dot(a,vec3(.25,.65,.1));a=max(mix(vec3(Y),a,sat),0.);vec3 f=film(a);float l=(f.r+f.g+f.b)/3.;f+=pow(1.-l,3.)*tint;f=.012+f*.988;
 vec3 g=texture(gr,gl_FragCoord.xy/256.+go).rgb-.5;float gm=(g.r+g.g+g.b)/3.;g=g*.55+gm*1.5;f+=g*grain*sqrt(clamp(l,0.,1.)*(1.-l*.8)+.02)*3.;o=vec4(clamp(f*fade,0.,1.),1.);}`;
