// the pour: thirteen hundred balls. each of them is drawn where it is at this very moment, with the light the camera caught on it in the two frames next to it
import {BASE,READ,TAKE,BRIM,OVER_,OVERS,EDGE,sheet,start_} from './strip.js';import {prog,use,G,tex,put,sub,fbo,fbo2,kill2,back} from './gl.js';
const N=1300;let D=null,P=null,BX;
export async function load(url){const one=typeof url==='function',j=one?JSON.parse(new TextDecoder().decode(url('pour'))):await (await fetch(url)).json(),z=one?url('pour_b'):Uint8Array.from(atob(j.b),c=>c.charCodeAt(0));const s=new Blob([z]).stream().pipeThrough(new DecompressionStream('deflate-raw')),u=new Uint8Array(await new Response(s).arrayBuffer()),{m,n}=j,k=m*n*3,X=new Int16Array(k);for(let i=0;i<k;i++){const v=(u[i]<<8|u[k+i])<<16>>16;X[i]=i<n*3?v:X[i-n*3]+v;}D={...j,X,born:u.subarray(2*k,2*k+n),dead:u.subarray(2*k+n)};}
// what chrome sees at this place: for the parts of a ball that other balls hid from the camera
let EV=null;export async function mirror(url){let q=await url;if(typeof q==='string'){const r=await fetch(q);if(!r.ok)return;q=await r.blob();}const b=await createImageBitmap(q,{premultiplyAlpha:'none',colorSpaceConversion:'none'}),t=tex(1,1,{src:1,mip:1});put(t,b);EV=t;}
export const mirrored=()=>EV;
export const ready=f=>!!D&&f>=D.f0&&f<=D.f0+D.m-1;
// the place of ball i at film time f
function at(f,i,o,p){const t=f-D.f0,a=Math.min(D.m-1,Math.max(0,Math.floor(t))),b=Math.min(D.m-1,a+1),k=t-a;if(a<D.born[i]||a>D.dead[i])return false;const X=D.X,x=(a*D.n+i)*3,q=D.q;if(X[x+2]*q<-10)return false;let y=(b*D.n+i)*3;if(b>D.dead[i]||X[y+2]*q<-10||Math.abs(X[y]-X[x])+Math.abs(X[y+1]-X[x+1])+Math.abs(X[y+2]-X[x+2])>1600)y=x;for(let j=0;j<3;j++)o[p+j]=(X[x+j]+(X[y+j]-X[x+j])*k)*q;return true;}
// place in the middle of the open shutter and the way during it, for a frame that was shot
const o6=[0,0,0,0,0,0];
function shot(f,i,T,p,M){const o=o6;if(!at(f,i,o,0)){T[p]=T[p+1]=0;T[p+2]=-90;M[p]=M[p+1]=M[p+2]=0;return;}if(!at(f+1,i,o,3)||Math.hypot(o[3]-o[0],o[4]-o[1],o[5]-o[2])>7)for(let j=0;j<3;j++)o[3+j]=o[j];for(let j=0;j<3;j++){const d=(o[3+j]-o[j])*.5;T[p+j]=o[j]+d*.5;M[p+j]=d;}}
const VH=`#version 300 es
precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D bt;uniform int first;const float R=.46;vec4 row(int k){return texelFetch(bt,ivec2(gl_InstanceID+first,k),0);}
vec2 corner(){int v=gl_VertexID;return vec2(v==1||v==2||v==4?1.:-1.,v==2||v==4||v==5?1.:-1.);}
`;
// where the balls stand in a frame: one patch for each, in the frame's own coordinates
const VM=VH+`uniform vec3 C;uniform mat3 Rm;uniform float tx,as;uniform int wh;flat out vec3 p_,m_;flat out float id_;out vec2 t_;
void main(){id_=row(0).w;vec3 p=row(1+wh).xyz,m=row(3+wh).xyz;p_=p;m_=m;vec3 l=(p-C)*Rm;if(p.z<-50.||l.z>-.6){gl_Position=vec4(2,2,2,1);t_=vec2(0);return;}vec2 c=l.xy/-l.z;float r=(R*1.16+.5*length(m))/(-l.z-R*.8)*sqrt(1.+dot(c,c))+.007;t_=c+corner()*r;gl_Position=vec4(t_.x/tx,-t_.y/tx*as,0,1);}`;
// each cell knows which ball is the first there, and that is written down by its number
const FM=`flat in vec3 p_,m_;flat in float id_;in vec2 t_;out vec4 o;uniform vec3 C;uniform mat3 Rm;uniform float grow;
void main(){vec3 d=normalize(Rm*vec3(t_,-1.)),e=p_-C;float l=length(e);vec3 h=e/l,r=d-h*dot(d,h),m=(m_-h*dot(m_,h))/l;float mm=dot(m,m),t=mm>1e-8?clamp(dot(r,m)/mm,-.5,.5):0.;float w=length(r-m*t);if(w>.46*grow/l+.0012)discard;w*=l;/* one that was taken out of the frames goes before all that it touches: its place there is empty */bool gone=id_<0.;float n=gone?-id_:id_;gl_FragDepth=clamp((l-(gone?.46:sqrt(max(.2116-w*w,0.))))/160.,0.,1.);o=vec4(1.,mod(n,256.)/255.,floor(n/256.)/255.,1.);}`;
// the place without them. what a ball hides in both frames comes from a third film of the same place, shot without a single ball
const own=s=>s.replace(/\b(cu|raw|D2|Df|tol|tx1|col|settle|fade_|over|pk|dn|nf|fq|ck|cr)\b/g,'$1K');
const FG=find=>BASE(1)+BRIM+OVER_+find('A','','',0)+find('B','','',0)+`uniform sampler2D MA,MB;
bool by_(sampler2D M,vec2 u){float m=0.;for(int i=-2;i<3;i++)m=max(m,max(texture(M,u+vec2(float(i)*.0052,0.)).r,texture(M,u+vec2(float(i)*.0042,-.008)).r));return m>.02;}
void main(){vec3 d=normalize(ray(q));rim_(d);cr=crA;vec4 a=findA(A,Ca,Ra,ta,d);/* a ball before the rim is not the last row of seats */hid_=by_(MA,vec2(a.x,rimY(a.xy,Ca,Ra,ta)-.0055));over(a,A,Ca,Ra,ta,d);vec4 b=a;bool ca=texture(MA,a.xy).r>.3,cb=false;float za=a.z+(two>.5?fade_(a.xy):0.);float wa=ca?0.:(two>.5?1.-mixT*.998:1.)*exp(-min(za*za*.10,14.))+1e-8,wb=0.;if(two>.5){b=findB(B,Cb,Rb,tb,d);hid_=by_(MB,vec2(b.x,rimY(b.xy,Cb,Rb,tb)-.0055));over(b,B,Cb,Rb,tb,d);cb=texture(MB,b.xy).r>.3;cr=crB;float zb=b.z+fade_(b.xy);wb=cb?0.:(.002+.998*mixT)*exp(-min(zb*zb*.10,14.))+1e-8;}
 bool none=ca&&(two<.5||cb);o1=vec4(a.xy-seen(Co+d*40.,Ca,Ra,ta,as),b.xy-seen(Co+d*40.,Cb,Rb,tb,as));o2=vec4(none?0.:wb/(wa+wb),a.w,2e4,none?1.:0.);}
`;
const FC=find=>BASE(0)+BRIM+TAKE+EDGE+OVERS+'uniform sampler2D MA,MB,K;uniform vec4 pkK;uniform vec2 dnK,crK;uniform float nfK,fqK,ckK,tK,hasK;uniform vec3 CK;uniform mat3 RK;\n'+own(READ+find('K','','',0)+OVER_)+`
void main(){vec3 d=normalize(ray(q)),c;vec4 g;vec2 ua,ub;take(d,g,ua,ub);if(g.w>.5){vec4 k=vec4(0,0,9,0);rim_(d);if(hasK>.5){k=findK(K,CK,RK,tK,d);overK(k,K,CK,RK,tK,d);c=colK(K,k.xy);}
  // or else the nearest place that is not hidden
  if(k.z>5.&&!(sky_&&hasK>.5)){vec2 p=ua;bool inB=false,ok=false;for(int r=1;r<=7&&!ok;r++)for(int j=0;j<6;j++){float an=(float(j)+.5*float(r&1))*1.0472;vec2 s=vec2(cos(an),sin(an)*as)*float(r)*.0055,u=ua+s,w=ub+s;/* the sky is mended with the sky, the stand with the stand */if(texture(MA,u).r<.3&&(brim<.5||(u.y<rimY(u,Ca,Ra,ta)-(sky_?.0095:.0))==sky_)){p=u;ok=true;break;}if(two>.5&&texture(MB,w).r<.3&&(brim<.5||(w.y<rimY(w,Cb,Rb,tb)-(sky_?.0095:.0))==sky_)){p=w;ok=inB=true;break;}}
   c=inB?cB(p):cA(p);}}
 else{vec4 h;vec3 r;if(rimline(d,h,r))c=r;else c=join(g.x,ua,ub);}
 {vec3 s;float y_=min(seen(Co+d*far,Ca,Ra,ta,as).y,two>.5?seen(Co+d*far,Cb,Rb,tb,as).y:1.);if(y_<.05&&sky2(d,s))c=mix(s,c,smoothstep(.004,.045,y_));}
 c=shade(look(c,q),q,over_(d))*dim;o=vec4(grain(c+flash,gl_FragCoord.xy),1);}
`;
// the balls themselves, the far ones first
const VS=VH+`uniform vec4 vw;uniform vec3 Co;uniform mat3 Ro;uniform float mixT;out vec2 q;flat out vec3 p_,a_,b_,m_,ma_,mb_;flat out float big,id_;uniform vec2 px;
void main(){p_=row(0).xyz;id_=row(0).w;a_=row(1).xyz;b_=row(2).xyz;ma_=row(3).xyz;mb_=row(4).xyz;m_=row(5).xyz;vec3 l=(p_-Co)*Ro;if(l.z>-.6){gl_Position=vec4(2,2,2,1);q=vec2(0);return;}vec2 c=l.xy/-l.z;float r=(R*1.04+.5*length(m_))/(-l.z-R*.8)*sqrt(1.+dot(c,c))+.002;vec2 t=c+corner()*r;big=R/-l.z/vw.z*px.x*.5;q=(t-vw.xy)/vw.zw*.5+.5;gl_Position=vec4(q*2.-1.,0,1);}`;
const FP=()=>BASE(0)+`flat in vec3 p_,a_,b_,m_,ma_,mb_;flat in float big,id_;const float R=.46;uniform sampler2D MA,MB,Ev;uniform float hasE;
// is this point of the ball open to the camera of a frame, or did a nearer ball stand before it
float near_(sampler2D M,ivec2 c,ivec2 s){vec3 g=texelFetch(M,clamp(c,ivec2(0),s-1),0).rgb;return g.r<.3||abs(g.g*255.+g.b*65280.-id_)<.5?1.:0.;}
float open_(sampler2D M,vec2 uv){ivec2 s=textureSize(M,0);vec2 p=uv*vec2(s)-.5,c=floor(p),f=p-c;ivec2 i=ivec2(c);float a=0.;
 // a soft edge two cells wide: rows and columns weigh as much of themselves as the window covers
 for(int y=-1;y<3;y++){float wy=y==-1?1.-f.y:y==2?f.y:1.;for(int x=-1;x<3;x++){float wx=x==-1?1.-f.x:x==2?f.x:1.;a+=wx*wy*near_(M,i+ivec2(x,y),s);}}return smoothstep(.30,.95,a/9.);}
// its light in a frame
vec4 lit(sampler2D s,sampler2D M,vec3 C,mat3 Rm,float tx,vec3 p,vec3 e){if(p.z<-50.)return vec4(0);vec2 uv=seen(p+e,C,Rm,tx,as),c=cu(uv);float a=smoothstep(0.,.005,min(c.x,1.-c.x))*smoothstep(0.,.008,min(uv.y,1.-uv.y));if(a<=0.)return vec4(0);return vec4(big>46.?col(s,uv):tx1(s,c.x,c.y*ck),a*open_(M,uv));}
// a ball that rushes leaves a streak. between two frames it may have bounced off, so the streak of a frame is laid along the way the ball goes now
vec3 turn(vec3 g,vec3 ma,vec3 h,vec3 w,float L){vec3 a=ma-h*dot(ma,h);float l=length(a),r=smoothstep(.10,.32,min(L,l));if(r<=0.)return g;a/=l;if(dot(a,w)<0.)a=-a;a=normalize(mix(w,a,r));return a*dot(g,w)*mix(1.,(l*.5+R)/(L*.5+R),r)+cross(h,a)*dot(g,cross(h,w));}
void main(){vec3 d=normalize(ray(q)),e=p_-Co;float b=dot(e,d),l=length(e);if(b<.3)discard;vec3 h=e/l,u=d*b-e,m=m_-h*dot(m_,h);float L=length(m);vec3 w=L>1e-4?m/L:normalize(cross(h,vec3(.12,.31,.94)));float x=dot(u,w);vec3 v=u-w*x;float y=length(v),px1=b*2.*vw.z/px.x,cc=dof.x*abs(b-dof.y)/dof.y,s=sqrt(L*L+px1*px1+cc*cc);if(y>=R)discard;float c=sqrt(R*R-y*y);
 // the part of the open shutter during which it stood on this line
 float k=clamp((x+c)/s,-.5,.5)-clamp((x-c)/s,-.5,.5),top=min(1.,2.*c/s);if(k<.004)discard;float in_=max(c-.5*s,0.)*.97;vec3 g=w*clamp(x,-in_,in_)+v*.975;
 cr=crA;vec4 A_=lit(A,MA,Ca,Ra,ta,a_,turn(g,ma_,h,w,L)),B_=A_;if(two>.5){cr=crB;B_=lit(B,MB,Cb,Rb,tb,b_,turn(g,mb_,h,w,L));}float ka=A_.a*(1.-mixT),kb=B_.a*mixT,sm=ka+kb;vec3 z=A_.rgb*ka+B_.rgb*kb;
 // hidden in both frames: a mirror still knows what it looks at
 if(sm<.985){if(hasE>.5){float ke=.08*(1.-sm);vec3 n=normalize(g-h*sqrt(max(R*R-dot(g,g),0.))),r=reflect(d,n);z+=textureLod(Ev,vec2(atan(r.x,-r.y)/6.2831853+.5,.5-asin(clamp(r.z,-1.,1.))/3.1415927),max(6.*smoothstep(.05,.45,L),log2(float(textureSize(Ev,0).x)*.35/max(big,1.)/max(.10,sqrt(max(1.-dot(g,g)/(R*R),0.)))))).rgb*ke;sm+=ke;}else{float f=1e-4*step(-50.,a_.z);z+=A_.rgb*f;sm+=f;}}
 if(sm<=0.)discard;z/=sm;
 // a streak lets the place behind it through, the longer the more
 o=vec4(grain(shade(look(z,q),q,0.)*dim+flash,gl_FragCoord.xy),min(1.,k/top)*mix(1.,top*top,smoothstep(.98,.70,top)));}
`;
// words that stand among them
const VW=`#version 300 es
precision highp float;precision highp int;uniform vec4 vw;uniform vec3 Co;uniform mat3 Ro;uniform vec3 Tp,Tx,Ty;out vec2 q,t_;
void main(){int v=gl_VertexID;t_=vec2(v==1||v==2||v==4?1.:0.,v==2||v==4||v==5?1.:0.);vec3 l=(Tp+Tx*t_.x+Ty*t_.y-Co)*Ro;q=(l.xy/-l.z-vw.xy)/vw.zw*.5+.5;gl_Position=vec4(q*2.-1.,0,1);}`;
const FW=()=>BASE(0)+`in vec2 t_;void main(){float k=texture(txt,vec2(t_.x,1.-t_.y)).a*Tn;o=vec4(grain(Tc.rgb,gl_FragCoord.xy),k);}`;
// words that stand in the sky of a scene, drawn over it
export function words(u,title){const gl=G();gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE);use(P.word,{noise:u.noise,vw:u.vw,Co:u.Co,Ro:u.Ro,Tp:title.p,Tx:title.x,Ty:title.y,Tc:[...title.c,1],Tn:title.k??1,txt:title.tex});gl.drawArrays(gl.TRIANGLES,0,6);gl.disable(gl.BLEND);}
export const programs=()=>P;
// a table of balls and a mask with a depth of its own
const held=()=>{const gl=G(),x=fbo(1024,560,[gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE]),d=gl.createRenderbuffer();gl.bindRenderbuffer(gl.RENDERBUFFER,d);gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT24,1024,560);gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,d);return x;};
const soft=f=>()=>{const gl=G();gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE);f(gl);gl.disable(gl.BLEND);};
export const heat=()=>[()=>{const gl=G(),x=held();HOLD.set('heat',x);gl.viewport(0,0,2,2);use(P.mask,{});gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LESS);inst(1);gl.disable(gl.DEPTH_TEST);},()=>{const gl=G(),f=fbo2(8,8);start_(f);use(P.geo,{});gl.drawArrays(gl.TRIANGLES,0,3);back();kill2(f);},()=>{use(P.back,{});G().drawArrays(G().TRIANGLES,0,3);},soft(()=>{use(P.ball,{});inst(1);}),soft(gl=>{use(P.word,{});gl.drawArrays(gl.TRIANGLES,0,6);})];
export const build=find=>P={mask:prog(FM,'',VM),geo:prog(FG(find)),back:prog(FC(find)),ball:prog(FP(),'',VS),word:prog(FW(),'',VW)};
const T=new Float32Array(N*24),way=new Float32Array(N*3),q3=[0,0,0],now=new Float32Array(N*3),A=new Float32Array(N*3),B=new Float32Array(N*3),MA=new Float32Array(N*3),MB=new Float32Array(N*3),far=new Float32Array(N),HOLD=new Map(),SHOT=new Map(),seenI=new Uint8Array(N);let ord=[];
const inst=n=>G().drawArraysInstanced(G().TRIANGLES,0,6,n);
// the places in a frame that was shot are worked out once
function frame(f){let x=SHOT.get(f);if(x){SHOT.delete(f);SHOT.set(f,x);return x;}if(SHOT.size>=6){const k=SHOT.keys().next().value;x=SHOT.get(k);SHOT.delete(k);}x||={P:new Float32Array(N*3),M:new Float32Array(N*3)};for(let i=0;i<D.n;i++)shot(f,i,x.P,i*3,x.M);SHOT.set(f,x);return x;}
// u: what the reel would draw with, f: film time, fa and fb: the frames at hand
// only a part of the thirteen hundred is left in the frames, see pipe/fewer2.py: which ones, a bit for each
const FEW=new Uint8Array(N).fill(1);export function stay(b){const u=Uint8Array.from(atob(b),c=>c.charCodeAt(0));for(let i=0;i<N;i++)FEW[i]=u[i>>3]>>(i&7)&1;}
export const moving={on:0};let lastF=null;const off=new Float32Array(N*3),vel=new Float32Array(N*3);
export function draw(u,f,fa,fb,key,clean,title,hand){const gl=G(),c=u.Ro,o=u.Co,vw=u.vw,a=frame(fa),b=u.two?frame(fb):a,n0=D.n;let n=0;ord.length=0;seenI.fill(0);
 // time stands still, but the balls can be moved: they make way for the hand and for the words
 const g=hand,dt=Math.min(.033,g?g.dt:0),tk=title?(title.mk??title.k??1):0,ran=1-Math.exp(-.38*Math.min(30,Math.abs(f-(lastF??f))));lastF=f;let live=0;
 for(let i=0;i<n0;i++){const p=i*3;if(!FEW[i]||!at(f,i,now,p)){off[p]=off[p+1]=off[p+2]=vel[p]=vel[p+1]=vel[p+2]=0;continue;}
  // the way it makes now while the shutter is open, and its place in the middle of it, as in the frames
  way[p]=way[p+1]=way[p+2]=0;if(at(f+1,i,q3,0)){const a=(q3[0]-now[p])*.5,b=(q3[1]-now[p+1])*.5,e=(q3[2]-now[p+2])*.5;if(a*a+b*b+e*e<12){way[p]=a;way[p+1]=b;way[p+2]=e;now[p]+=a*.5;now[p+1]+=b*.5;now[p+2]+=e*.5;}}
  if(g){let x=now[p]-o[0],y=now[p+1]-o[1],z=now[p+2]-o[2],tx=0,ty=0,tz=0;const s=Math.hypot(x,y,z);if(s>.7){if(g.ray&&g.amp>.01){const r=g.ray,b=x*r[0]+y*r[1]+z*r[2],ux=x-r[0]*b,uy=y-r[1]*b,uz=z-r[2]*b,q=Math.hypot(ux,uy,uz)+1e-4,Q=.45+.15*b;if(b>0&&q<Q){const k=Math.pow(1-q/Q,1.2)*Q*.85*g.amp/q;tx=ux*k;ty=uy*k;tz=uz*k;}}
   if(tk>0){/* a ball that would touch a letter goes round behind it */const d=-(x*c[6]+y*c[7]+z*c[8]),e=.49/d;if(d>.6&&d<title.d+.7){const sx=(x*c[0]+y*c[1]+z*c[2])/d,sy=(x*c[3]+y*c[4]+z*c[5])/d,R=title.box,q=Math.hypot(Math.max(R[0]-sx,sx-R[2],0),Math.max(R[1]-sy,sy-R[3],0));if(q<e*1.6){const u=Math.min(1,(e*1.6-q)/(e*.55)),k=((title.d+1+((i*37)%17)*.12)/d-1)*tk*u*u*(3-2*u);tx+=x*k;ty+=y*k;tz+=z*k;}}}}
   for(let j=0;j<3;j++){const T_=j?j===1?ty:tz:tx;/* while the film runs a ball keeps to its bent way; when time stands it swings there like a real thing */if(ran>.02){off[p+j]+=(T_-off[p+j])*ran;vel[p+j]*=1-ran;}const e=T_-off[p+j];if(Math.abs(e)+Math.abs(vel[p+j])<.002)continue;live=1;vel[p+j]+=(e*70-vel[p+j]*12.5)*dt;off[p+j]+=vel[p+j]*dt;}
   now[p]+=off[p];now[p+1]+=off[p+1];now[p+2]+=off[p+2];}
  const x=now[p]-o[0],y=now[p+1]-o[1],z=now[p+2]-o[2],d=-(x*c[6]+y*c[7]+z*c[8]);if(d<.6)continue;const r=1.2/d;if(Math.abs((x*c[0]+y*c[1]+z*c[2])/d-vw[0])>vw[2]+r||Math.abs((x*c[3]+y*c[4]+z*c[5])/d-vw[1])>vw[3]+r)continue;far[i]=d;ord.push(i);seenI[i]=1;}
 moving.on=live;ord.sort((p,q)=>far[q]-far[p]);n=ord.length;
 // the table: first the ones on the screen, far to near, then everything the two frames saw, for the masks
 const row=(r,Q,j,p)=>{const k=(r*N+j)*4;T[k]=Q[p];T[k+1]=Q[p+1];T[k+2]=Q[p+2];};const put=(j,i)=>{const p=i*3;row(0,now,j,p);T[j*4+3]=FEW[i]?i+1:-i-1;row(1,a.P,j,p);row(2,b.P,j,p);row(3,a.M,j,p);row(4,b.M,j,p);row(5,way,j,p);};let m=0;for(;m<n;m++)put(m,ord[m]);
 // the ones that are left stand before the place, the ones that were taken out only stood before other balls
 let ms=n;const mk=F=>HOLD.has(key+F+1);if(!mk(fa)||!mk(fb))for(const s of [1,0]){for(let i=0;i<n0;i++)if(FEW[i]===s&&!seenI[i]&&(a.P[i*3+2]>-50||b.P[i*3+2]>-50))put(m++,i);if(s)ms=m;}
 BX||=tex(N,6,{near:1,fmt:[gl.RGBA32F,gl.RGBA,gl.FLOAT],data:null});sub(BX,N,6,T);u.bt=BX;
 let went=false;const mask=(w,F,C,R,tx,all)=>{const k=key+F+all;let x=HOLD.get(k);if(x){HOLD.delete(k);HOLD.set(k,x);return x;}if(HOLD.size>=10){const o=HOLD.keys().next().value;x=HOLD.get(o);HOLD.delete(o);}x||=held();went=true;gl.disable(gl.SCISSOR_TEST);gl.bindFramebuffer(gl.FRAMEBUFFER,x.f);gl.viewport(0,0,1024,560);gl.clearColor(0,0,0,0);gl.clearDepth(1);gl.depthMask(true);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);use(P.mask,{bt:BX,C,Rm:R,tx,as:u.as,wh:w,grow:1.015,first:0});gl.disable(gl.BLEND);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LESS);inst(all?m:ms);gl.disable(gl.DEPTH_TEST);HOLD.set(k,x);return x;};
 const MA_=mask(0,fa,u.Ca,u.Ra,u.ta,1),MB_=u.two?mask(1,fb,u.Cb,u.Rb,u.tb,1):MA_;u.MA=mask(0,fa,u.Ca,u.Ra,u.ta,0);u.MB=u.two?mask(1,fb,u.Cb,u.Rb,u.tb,0):u.MA;
 if(clean)Object.assign(u,clean);u.hasK=clean?1:0;u.brim=1;u.hasE=EV?1:0;if(EV)u.Ev=EV;const x=sheet(u.px[0],u.px[1]);start_(x);use(P.geo,u);gl.drawArrays(gl.TRIANGLES,0,3);back();u.G1=x.a;u.G2=x.b;u.gz=[x.w,x.h];use(P.back,u);gl.drawArrays(gl.TRIANGLES,0,3);gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE);u.MA=MA_;u.MB=MB_;let cut=n;if(title){cut=0;while(cut<n&&far[ord[cut]]>title.d)cut++;}
 const part=(p,q)=>{if(q<=p)return;u.first=p;use(P.ball,u);inst(q-p);};
 if(title){part(0,cut);use(P.word,{...u,Tp:title.p,Tx:title.x,Ty:title.y,Tc:[...title.c,1],Tn:title.k??1,txt:title.tex});gl.drawArrays(gl.TRIANGLES,0,6);part(cut,n);}else part(0,n);gl.disable(gl.BLEND);return true;}
