// the pour: thirteen hundred balls. each of them is drawn where it is at this very moment, with the light the camera caught on it in the two frames next to it
import {BASE,READ,TAKE,sheet,start_} from './strip.js';import {prog,use,G,tex,sub,fbo,back} from './gl.js';
const N=1300;let D=null,P=null,BX;
export async function load(url){const j=await (await fetch(url)).json(),z=Uint8Array.from(atob(j.b),c=>c.charCodeAt(0));const s=new Blob([z]).stream().pipeThrough(new DecompressionStream('deflate-raw')),u=new Uint8Array(await new Response(s).arrayBuffer()),{m,n}=j,k=m*n*3,X=new Int16Array(k);for(let i=0;i<k;i++){const v=(u[i]<<8|u[k+i])<<16>>16;X[i]=i<n*3?v:X[i-n*3]+v;}D={...j,X,born:u.subarray(2*k,2*k+n),dead:u.subarray(2*k+n)};}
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
const VM=VH+`uniform vec3 C;uniform mat3 Rm;uniform float tx,as;uniform int wh;flat out vec3 p_,m_;out vec2 t_;
void main(){vec3 p=row(1+wh).xyz,m=row(3+wh).xyz;p_=p;m_=m;vec3 l=(p-C)*Rm;if(p.z<-50.||l.z>-.6){gl_Position=vec4(2,2,2,1);t_=vec2(0);return;}vec2 c=l.xy/-l.z;float r=(R*1.16+.5*length(m))/(-l.z-R*.8)*sqrt(1.+dot(c,c))+.007;t_=c+corner()*r;gl_Position=vec4(t_.x/tx,-t_.y/tx*as,0,1);}`;
const FM=`flat in vec3 p_,m_;in vec2 t_;out vec4 o;uniform vec3 C;uniform mat3 Rm;uniform float grow;
void main(){vec3 d=normalize(Rm*vec3(t_,-1.)),e=p_-C;float l=length(e);vec3 h=e/l,r=d-h*dot(d,h),m=(m_-h*dot(m_,h))/l;float mm=dot(m,m),t=mm>1e-8?clamp(dot(r,m)/mm,-.5,.5):0.;if(length(r-m*t)>.46*grow/l+.0030)discard;o=vec4(1);}`;
// the place without them. what a ball hides in both frames comes from a third film of the same place, shot without a single ball
const own=s=>s.replace(/\b(cu|raw|D2|Df|tol|tx1|col|settle|pk|dn|nf|fq|ck|cr)\b/g,'$1K');
const FG=find=>BASE(1)+find('A','','',0)+find('B','','',0)+`uniform sampler2D MA,MB;
void main(){vec3 d=normalize(ray(q));vec4 a=findA(A,Ca,Ra,ta,d),b=a;bool ca=texture(MA,a.xy).r>.3,cb=false;float wa=ca?0.:(two>.5?1.-mixT*.998:1.)*exp(-min(a.z*a.z*.10,14.))+1e-8,wb=0.;if(two>.5){b=findB(B,Cb,Rb,tb,d);cb=texture(MB,b.xy).r>.3;wb=cb?0.:(.002+.998*mixT)*exp(-min(b.z*b.z*.10,14.))+1e-8;}
 bool none=ca&&(two<.5||cb);o1=vec4(a.xy-seen(Co+d*40.,Ca,Ra,ta,as),b.xy-seen(Co+d*40.,Cb,Rb,tb,as));o2=vec4(none?0.:wb/(wa+wb),a.w,2e4,none?1.:0.);}
`;
const FC=find=>BASE(0)+TAKE+'uniform sampler2D MA,MB,K;uniform vec4 pkK;uniform vec2 dnK,crK;uniform float nfK,fqK,ckK,tK,hasK;uniform vec3 CK;uniform mat3 RK;\n'+own(READ+find('K','','',0))+`
void main(){vec3 d=normalize(ray(q)),c;vec4 g;vec2 ua,ub;take(d,g,ua,ub);if(g.w>.5){vec4 k=vec4(0,0,9,0);if(hasK>.5){k=findK(K,CK,RK,tK,d);c=colK(K,k.xy);}
  // or else the nearest place that is not hidden
  if(k.z>5.){vec2 p=ua;bool inB=false,ok=false;for(int r=1;r<=7&&!ok;r++)for(int j=0;j<6;j++){float an=(float(j)+.5*float(r&1))*1.0472;vec2 s=vec2(cos(an),sin(an)*as)*float(r)*.0055,u=ua+s,w=ub+s;if(texture(MA,u).r<.3){p=u;ok=true;break;}if(two>.5&&texture(MB,w).r<.3){p=w;ok=inB=true;break;}}
   c=inB?cB(p):cA(p);}}
 else c=join(g.x,ua,ub);
 c=look(c,q)*dim;o=vec4(grain(c+flash,gl_FragCoord.xy),1);}
`;
// the balls themselves, the far ones first
const VS=VH+`uniform vec4 vw;uniform vec3 Co;uniform mat3 Ro;uniform float mixT;out vec2 q;flat out vec3 p_,a_,b_,m_;flat out float big;flat out vec2 vis;uniform vec2 px;
void main(){p_=row(0).xyz;a_=row(1).xyz;b_=row(2).xyz;vis=vec2(row(1).w,row(2).w);m_=mix(row(3).xyz,row(4).xyz,mixT);vec3 l=(p_-Co)*Ro;if(l.z>-.6){gl_Position=vec4(2,2,2,1);q=vec2(0);return;}vec2 c=l.xy/-l.z;float r=(R*1.04+.5*length(m_))/(-l.z-R*.8)*sqrt(1.+dot(c,c))+.002;vec2 t=c+corner()*r;big=R/-l.z/vw.z*px.x*.5;q=(t-vw.xy)/vw.zw*.5+.5;gl_Position=vec4(q*2.-1.,0,1);}`;
const FP=()=>BASE(0)+`flat in vec3 p_,a_,b_,m_;flat in float big;flat in vec2 vis;const float R=.46;
// its light in a frame, and whether another one stood before it
vec4 lit(sampler2D s,vec3 C,mat3 Rm,float tx,vec3 p,vec3 e,float v){if(p.z<-50.)return vec4(0);vec2 uv=seen(p+e,C,Rm,tx,as);float x=cu(uv).x;if(x<0.||x>1.||uv.y<0.||uv.y>1.)return vec4(0);float ok=.03+.97*v;vec2 e2=cu(uv);return vec4(big>46.?col(s,uv):tx1(s,e2.x,e2.y*ck),ok);}
void main(){vec3 d=normalize(ray(q)),e=p_-Co;float b=dot(e,d),l=length(e);if(b<.3)discard;vec3 h=e/l,u=d*b-e,m=m_-h*dot(m_,h);float L=length(m);vec3 w=L>1e-4?m/L:normalize(cross(h,vec3(.12,.31,.94)));float x=dot(u,w);vec3 v=u-w*x;float y=length(v),px1=b*2.*vw.z/px.x,cc=dof.x*abs(b-dof.y)/dof.y,s=sqrt(L*L+px1*px1+cc*cc);if(y>=R)discard;float c=sqrt(R*R-y*y);
 // the part of the open shutter during which it stood on this line
 float k=clamp((x+c)/s,-.5,.5)-clamp((x-c)/s,-.5,.5),top=min(1.,2.*c/s);if(k<.004)discard;float in_=max(c-.5*s,0.)*.97;vec3 g=w*clamp(x,-in_,in_)+v*.975;
 cr=crA;vec4 A_=lit(A,Ca,Ra,ta,a_,g,vis.x),B_=A_;if(two>.5){cr=crB;B_=lit(B,Cb,Rb,tb,b_,g,vis.y);}float ka=A_.a*(1.-mixT)+1e-5*step(.001,A_.a),kb=B_.a*mixT+1e-5*step(.001,B_.a);if(ka+kb<=0.)discard;vec3 z=(A_.rgb*ka+B_.rgb*kb)/(ka+kb);
 o=vec4(grain(look(z,q)*dim+flash,gl_FragCoord.xy),min(1.,k/top));}
`;
// words that stand among them
const VW=`#version 300 es
precision highp float;precision highp int;uniform vec4 vw;uniform vec3 Co;uniform mat3 Ro;uniform vec3 Tp,Tx,Ty;out vec2 q,t_;
void main(){int v=gl_VertexID;t_=vec2(v==1||v==2||v==4?1.:0.,v==2||v==4||v==5?1.:0.);vec3 l=(Tp+Tx*t_.x+Ty*t_.y-Co)*Ro;q=(l.xy/-l.z-vw.xy)/vw.zw*.5+.5;gl_Position=vec4(q*2.-1.,0,1);}`;
const FW=()=>BASE(0)+`in vec2 t_;void main(){float k=texture(txt,vec2(t_.x,1.-t_.y)).a*Tn;o=vec4(grain(Tc.rgb,gl_FragCoord.xy),k);}`;
export const programs=()=>P;
export const build=find=>P={mask:prog(FM,'',VM),geo:prog(FG(find)),back:prog(FC(find)),ball:prog(FP(),'',VS),word:prog(FW(),'',VW)};
const T=new Float32Array(N*20),now=new Float32Array(N*3),A=new Float32Array(N*3),B=new Float32Array(N*3),MA=new Float32Array(N*3),MB=new Float32Array(N*3),far=new Float32Array(N),HOLD=new Map(),SHOT=new Map(),seenI=new Uint8Array(N);let ord=[];
const inst=n=>G().drawArraysInstanced(G().TRIANGLES,0,6,n);
// the places in a frame that was shot are worked out once
function frame(f){let x=SHOT.get(f);if(x){SHOT.delete(f);SHOT.set(f,x);return x;}if(SHOT.size>=6){const k=SHOT.keys().next().value;x=SHOT.get(k);SHOT.delete(k);}x||={P:new Float32Array(N*3),M:new Float32Array(N*3)};x.V=null;for(let i=0;i<D.n;i++)shot(f,i,x.P,i*3,x.M);SHOT.set(f,x);return x;}
// how much of every ball the camera of a frame really saw: 1 in the open, 0 behind other ones. a small map of the nearest balls answers it
const GW=344,GH=212,GC=.0075,ZB=new Float32Array(GW*GH),US=new Float32Array(N*4);
function over(i,f){const u=US[i*4],v=US[i*4+1],r=US[i*4+3],x0=Math.max(0,Math.ceil(u-r)),x1=Math.min(GW-1,Math.floor(u+r)),y0=Math.max(0,Math.ceil(v-r)),y1=Math.min(GH-1,Math.floor(v+r));let c=0;for(let y=y0;y<=y1;y++){const e=y-v,w=r*r-e*e;for(let x=x0;x<=x1;x++){const g=x-u;if(g*g<=w){f(y*GW+x);c++;}}}if(!c){const x=Math.round(u),y=Math.round(v);if(x>=0&&x<GW&&y>=0&&y<GH)f(y*GW+x);}}
let zd=0,hits=0,all=0;const near_=k=>{if(zd<ZB[k])ZB[k]=zd;},look_=k=>{all++;if(ZB[k]>zd-.3)hits++;};
function seenBy(x,C,R){if(x.V)return x.V;const n=D.n,V=x.V=x.Vb||=new Float32Array(N);V.fill(0);ZB.fill(1e9);for(let i=0;i<n;i++){const p=i*3,q=i*4,X=x.P[p]-C[0],Y=x.P[p+1]-C[1],Z=x.P[p+2]-C[2],d=x.P[p+2]<-50?-1:-(X*R[6]+Y*R[7]+Z*R[8]);US[q+2]=d;if(d<.6)continue;US[q]=(X*R[0]+Y*R[1]+Z*R[2])/d/GC+GW/2;US[q+1]=(X*R[3]+Y*R[4]+Z*R[5])/d/GC+GH/2;US[q+3]=.44/d/GC;zd=d;over(i,near_);}
 for(let i=0;i<n;i++){zd=US[i*4+2];if(zd<.6)continue;hits=all=0;over(i,look_);V[i]=all?hits/all:1;}return V;}
// u: what the reel would draw with, f: film time, fa and fb: the frames at hand
export const moving={on:0};const off=new Float32Array(N*3),vel=new Float32Array(N*3);
export function draw(u,f,fa,fb,key,clean,title,hand){const gl=G(),c=u.Ro,o=u.Co,vw=u.vw,a=frame(fa),b=u.two?frame(fb):a,n0=D.n;let n=0;ord.length=0;seenI.fill(0);
 // time stands still, but the balls can be moved: they make way for the hand and for the words
 const g=hand,dt=Math.min(.033,g?g.dt:0),tk=title?(title.mk??title.k??1):0;let live=0;
 for(let i=0;i<n0;i++){const p=i*3;if(!at(f,i,now,p)){off[p]=off[p+1]=off[p+2]=vel[p]=vel[p+1]=vel[p+2]=0;continue;}
  if(g){let x=now[p]-o[0],y=now[p+1]-o[1],z=now[p+2]-o[2],tx=0,ty=0,tz=0;const s=Math.hypot(x,y,z);if(s>.7){if(g.ray&&g.amp>.01){const r=g.ray,b=x*r[0]+y*r[1]+z*r[2],ux=x-r[0]*b,uy=y-r[1]*b,uz=z-r[2]*b,q=Math.hypot(ux,uy,uz)+1e-4,Q=.45+.15*b;if(b>0&&q<Q){const k=Math.pow(1-q/Q,1.2)*Q*.85*g.amp/q;tx=ux*k;ty=uy*k;tz=uz*k;}}
   if(tk>0){const d=-(x*c[6]+y*c[7]+z*c[8]),e=.55/d;if(d>.6&&d<title.d+.7){const sx=(x*c[0]+y*c[1]+z*c[2])/d,sy=(x*c[3]+y*c[4]+z*c[5])/d,R=title.box;if(sx>R[0]-e*.6&&sx<R[2]+e*.6&&sy>R[1]-e*.6&&sy<R[3]+e*.6){const k=((title.d+1+((i*37)%17)*.12)/d-1)*tk;tx+=x*k;ty+=y*k;tz+=z*k;}}}}
   for(let j=0;j<3;j++){const T_=j?j===1?ty:tz:tx,e=T_-off[p+j];if(Math.abs(e)+Math.abs(vel[p+j])<.002)continue;live=1;vel[p+j]+=(e*70-vel[p+j]*12.5)*dt;off[p+j]+=vel[p+j]*dt;}
   now[p]+=off[p];now[p+1]+=off[p+1];now[p+2]+=off[p+2];}
  const x=now[p]-o[0],y=now[p+1]-o[1],z=now[p+2]-o[2],d=-(x*c[6]+y*c[7]+z*c[8]);if(d<.6)continue;const r=1.2/d;if(Math.abs((x*c[0]+y*c[1]+z*c[2])/d-vw[0])>vw[2]+r||Math.abs((x*c[3]+y*c[4]+z*c[5])/d-vw[1])>vw[3]+r)continue;far[i]=d;ord.push(i);seenI[i]=1;}
 moving.on=live;ord.sort((p,q)=>far[q]-far[p]);n=ord.length;
 // the table: first the ones on the screen, far to near, then everything the two frames saw, for the masks
 const row=(r,Q,j,p)=>{const k=(r*N+j)*4;T[k]=Q[p];T[k+1]=Q[p+1];T[k+2]=Q[p+2];};const va=seenBy(a,u.Ca,u.Ra),vb=u.two?seenBy(b,u.Cb,u.Rb):va,put=(j,i)=>{const p=i*3;row(0,now,j,p);row(1,a.P,j,p);row(2,b.P,j,p);row(3,a.M,j,p);row(4,b.M,j,p);T[(N+j)*4+3]=va[i];T[(2*N+j)*4+3]=vb[i];};let m=0;for(;m<n;m++)put(m,ord[m]);
 const mk=(w,F)=>HOLD.has(key+F);if(!mk(0,fa)||!mk(1,fb))for(let i=0;i<n0;i++)if(!seenI[i]&&(a.P[i*3+2]>-50||b.P[i*3+2]>-50))put(m++,i);
 BX||=tex(N,5,{near:1,fmt:[gl.RGBA32F,gl.RGBA,gl.FLOAT],data:null});sub(BX,N,5,T);u.bt=BX;
 let went=false;const mask=(w,F,C,R,tx)=>{const k=key+F;let x=HOLD.get(k);if(x){HOLD.delete(k);HOLD.set(k,x);return x;}if(HOLD.size>=6){const o=HOLD.keys().next().value;x=HOLD.get(o);HOLD.delete(o);}x||=fbo(1024,560,[gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE]);went=true;gl.disable(gl.SCISSOR_TEST);gl.bindFramebuffer(gl.FRAMEBUFFER,x.f);gl.viewport(0,0,1024,560);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);use(P.mask,{bt:BX,C,Rm:R,tx,as:u.as,wh:w,grow:1.06,first:0});inst(m);HOLD.set(k,x);return x;};
 u.MA=mask(0,fa,u.Ca,u.Ra,u.ta);u.MB=u.two?mask(1,fb,u.Cb,u.Rb,u.tb):u.MA;
 if(clean)Object.assign(u,clean);u.hasK=clean?1:0;const x=sheet(u.px[0],u.px[1]);start_(x);use(P.geo,u);gl.drawArrays(gl.TRIANGLES,0,3);back();u.G1=x.a;u.G2=x.b;u.gz=[x.w,x.h];use(P.back,u);gl.drawArrays(gl.TRIANGLES,0,3);gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE);let cut=n;if(title){cut=0;while(cut<n&&far[ord[cut]]>title.d)cut++;}
 const part=(p,q)=>{if(q<=p)return;u.first=p;use(P.ball,u);inst(q-p);};
 if(title){part(0,cut);use(P.word,{...u,Tp:title.p,Tx:title.x,Ty:title.y,Tc:[...title.c,1],Tn:title.k??1,txt:title.tex});gl.drawArrays(gl.TRIANGLES,0,6);part(cut,n);}else part(0,n);gl.disable(gl.BLEND);return true;}
