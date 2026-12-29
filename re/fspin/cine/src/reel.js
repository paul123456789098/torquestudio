import {gl,Prog,mesh,tex,rt,into,quad} from './gl.js'; import {bitmap,json} from './assets.js';
/* The tyres. Their light comes from the set (white, soft gloss, sharp gloss), their skin turns under it. */
const VS=`layout(location=0) in vec3 a;layout(location=1) in vec2 n;uniform mat4 pv;uniform vec4 pl,vw;uniform vec4 par;uniform vec3 at;uniform vec2 win;out vec3 vT;out vec3 vP;
void main(){float t=a.z*6.28318531,s=sin(t),c=cos(t);float r=a.y+n.y*.0012,x=a.x+n.x*.0012;
#ifdef STACK
  vec3 P=vec3(at.x-r*c,at.y+r*s,at.z+x);
#else
  vec3 P=vec3(at.x+x,at.y+r*s,at.z+r*c);
#endif
vec4 q=pv*vec4(P,1.);vT=a;vP=vec3(q.xy,q.w);
  vec2 d=pl.xy+vec2(q.x/q.w*.5+.5,.5-q.y/q.w*.5)*(pl.zw-pl.xy);d+=par.xy*(1./q.w-par.z);vec2 w=win*.5+(d-vw.xy)*vw.z;vec2 e=vec2(w.x/win.x*2.-1.,1.-w.y/win.y*2.);gl_Position=vec4(e*q.w,q.z,q.w);}`;
export const SKIN=`
#define PI 3.14159265
float ss(float a,float b,float x){return smoothstep(a,b,x);}
float h12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}`;
const FS=`in vec3 vT;in vec3 vP;out vec4 o;uniform sampler2D tD,tG,tH,tRub,tSide,tNoise;uniform sampler2DArray tTiles;uniform vec4 crop;uniform float turn,blur,wet,fr;uniform int uTile[6];uniform vec2 gk;
#ifdef DRUM
uniform sampler2D tR,tS;uniform vec4 pr,ps;       // metres across, metres along, turn at which the first line faces the lens; three sevens: start, length along, share of the width
#define TL .128
#define TN 18.
#define DIRT .30
#define CLN .14
#define RLF .50
#define CAV .35
#else
#define TL .256
#define TN 9.
#define DIRT 1.
#define CLN 1.
#define RLF 1.
#define CAV 1.
#endif

${SKIN}
float gPh=0.;
#ifdef STACK
#define TQ(u,x) vec2((.5-fract((u)*6.))*1.5325+.5,(x)/.2953+.5)
#define TH vec2(.1231,.14765)
#else
#define TQ(u,x) vec2((x)/.2953+.5,(fract((u)*6.)-.5)*1.0638+.5)
#define TH vec2(.14765,.1772)
#endif
vec4 tileAt(float u,float x,vec2 dx,vec2 dy){float k=mod(floor(u*6.),6.);vec2 q=TQ(u,x);
#ifdef STACK
  if(uTile[int(k)]>26){q.x=(q.x-.5)*.665+.5;dx.x*=.665;dy.x*=.665;}      // letters take the whole width of a notch
#endif
  if(q.x<0.||q.x>1.||q.y<0.||q.y>1.)return vec4(0.);float l=float(uTile[int(k)]);if(l<0.)return vec4(0.);vec4 c=textureGrad(tTiles,vec3(q.x,1.-q.y,l),dx,dy);if(l>=9.&&l<26.5){gPh=1.;vec2 e=abs(q-.5)*2.*TH-(TH-.020);float d=length(max(e,0.))-.020+min(max(e.x,e.y),0.);c.a=1.-ss(-.0006,.0006,d);}return c;}
void main(){float x=vT.x,rad=vT.y,an=vT.z,tn=an+turn,side=ss(.176,.181,abs(x)),sg=x<0.?-1.:1.,u=tn+1./3.;
  vec2 pu=vec2(vP.x/vP.z*.5+.5,.5-vP.y/vP.z*.5),cu=(pu-crop.xy)/(crop.zw-crop.xy);cu.y=1.-cu.y;
  // how far the picture moves when the surface turns by one unit: a bump is looked up where the light would meet it
  vec2 g1=dFdx(vec2(mix(x,rad,side),an)),g2=dFdy(vec2(mix(x,rad,side),an));if(abs(g1.y)>.4||abs(g2.y)>.4){g1.y=0.;g2.y=.001;}float det=g1.x*g2.y-g2.x*g1.y;vec2 k=abs(det)>1e-12?vec2(-g2.x,g1.x)/det:vec2(0.);vec2 J=(dFdx(cu)*k.x+dFdy(cu)*k.y);float jl=length(J);J*=min(1.,3.2/max(jl,1e-4));
  // paint
  
#ifdef STACK
  vec2 g=vec2(-an*6.*1.5325,x/.2953),dx=dFdx(g),dy=dFdy(g);if(abs(dx.x)>.5||abs(dy.x)>.5){dx.x=0.;dy.x=0.;}dx.y=-dx.y;dy.y=-dy.y;
#else
  vec2 g=vec2(x/.2953,an*6.*1.0638),dx=dFdx(g),dy=dFdy(g);if(abs(dx.y)>.5||abs(dy.y)>.5){dx.y=0.;dy.y=0.;}dx.y=-dx.y;dy.y=-dy.y;
#endif
  float j=h12(gl_FragCoord.xy+fr)-.5;vec4 t=vec4(0.);
  if(blur<.0008)t=tileAt(u,x,dx,dy);else{const float N=14.;vec2 e=vec2(0.,blur*6./N*1.1);for(float i=0.;i<N;i++){
#ifdef STACK
    vec4 c=tileAt(u+blur*((i+.5+j)/N-.5),x,vec2(max(abs(dx.x),e.y*1.5325),0.),vec2(0.,abs(dy.y)));
#else
    vec4 c=tileAt(u+blur*((i+.5+j)/N-.5),x,dx,vec2(0.,max(abs(dy.y),e.y)));
#endif
    t+=vec4(c.rgb*c.a,c.a);}t/=N;t.rgb/=max(t.a,1e-3);}
#ifdef DRUM
  // words and figures painted on the tread, white in one channel, red in the other
  {float Q=(pr.z-(an+turn))*2.2619467;vec2 r=vec2(x/pr.x+.5,Q/pr.y),rx=vec2(dFdx(x)/pr.x,-dFdx(an)*2.2619467/pr.y),ry=vec2(dFdy(x)/pr.x,-dFdy(an)*2.2619467/pr.y);if(abs(rx.y)>.2||abs(ry.y)>.2){rx.y=0.;ry.y=.001;}t=vec4(0.);if(r.y>-.02&&r.y<1.02){vec2 m=vec2(0.);float bl=blur*2.2619467/pr.y;if(blur<.0006)m=textureGrad(tR,r,rx,ry).rg;else{for(float i=0.;i<9.;i++)m+=textureGrad(tR,r+vec2(0.,bl*((i+.5+j*.8)/9.-.5)),rx,ry+vec2(0.,bl/9.)).rg;m/=9.;}t=vec4((vec3(.90,.885,.85)*m.r+vec3(.74,.012,.012)*m.g)/max(m.r+m.g,1e-3),min(1.,m.r+m.g));}
   else{vec2 e=vec2((x/pr.x/ps.z+.5)*3.,(Q-ps.x)/ps.y);if(e.x>0.&&e.x<3.&&e.y>0.&&e.y<ps.w){vec2 f=fract(e),fx=vec2(dFdx(x)/pr.x/ps.z*3.,-dFdx(an)*2.2619467/ps.y),fy=vec2(dFdy(x)/pr.x/ps.z*3.,-dFdy(an)*2.2619467/ps.y);if(abs(fx.y)>.3||abs(fy.y)>.3){fx.y=0.;fy.y=.002;}vec2 m=vec2(0.);float bl=blur*2.2619467/ps.y;if(blur<.0006)m=textureGrad(tS,f,fx,fy).rg;else{for(float i=0.;i<9.;i++)m+=textureGrad(tS,vec2(f.x,fract(f.y+bl*((i+.5+j*.8)/9.-.5))),fx,fy+vec2(0.,bl/9.)).rg;m/=9.;}t=vec4((vec3(.90,.885,.85)*m.r+vec3(.74,.012,.012)*m.g)/max(m.r+m.g,1e-3),min(1.,m.r+m.g));}}gPh=.80;}
#endif
  t.a*=1.-side;
  // worn skin: one 256 mm tile of rubber, nine round the tyre
  vec2 tu=vec2(mix(x,rad,side)/TL,tn*TN+j*blur*2.),tx=dFdx(vec2(mix(x,rad,side)/TL,an*TN)),ty=dFdy(vec2(mix(x,rad,side)/TL,an*TN));if(abs(tx.y)>1.||abs(ty.y)>1.){tx.y=.004;ty.y=.004;}ty.y+=blur*TN;
  vec4 R=textureGrad(tRub,tu,tx,ty);R.a=mix(.5,R.a,CLN);R.rg*=RLF;float H=R.b,Du=R.a,B=texture(tNoise,vec2(x/.8,tn*3.)).r,B2=texture(tNoise,vec2(x/.27+.3,tn*8.)).r;
  vec2 su=vec2(tn*sg,(.358-rad)/.118),sx=dFdx(vec2(an*sg,su.y)),sy=dFdy(vec2(an*sg,su.y));if(abs(sx.x)>.3||abs(sy.x)>.3){sx.x=.0005;sy.x=.0005;}vec4 S=side>0.?textureGrad(tSide,su,sx,sy+vec2(blur,0.)):vec4(0.);float SP=S.a*side;
  float wa=mix(1.,.34,gPh),use=H*.85+Du*.45+B*.40+.07,keep=1.-ss(.93,1.10,use)*wa,p=t.a*mix(.10,1.,keep);
  float band=ss(.3245,.3250,rad)*(1.-ss(.3345,.3350,rad))*side,dust=ss(.35,.95,Du)*mix(.35+.65*ss(.45,.75,B),.35,side)*DIRT;
  vec3 base=mix(vec3(.0062,.0060,.0060),vec3(.030,.0285,.0272),dust),pc=mix(t.rgb*.92,vec3(.07,.066,.062),ss(.45,1.,Du)*.34*wa+.10*ss(.55,.8,B2));vec3 col=mix(base,pc,p);
  col=mix(col,mix(vec3(.62,.010,.010),vec3(.13,.03,.03),dust*.6),band*.96);col=mix(col,mix(vec3(.70,.69,.66),vec3(.26,.25,.24),dust*.8),SP);
  // relief
  vec2 sl=R.rg*mix(1.,.30,side)*(1.-.75*min(1.,blur*60.));float tilt=clamp(sl.y*.30,-.16,.16)/(2.*PI)*(1.-side);vec2 cb=cu+J*tilt;
  float damp=ss(.50,.66,B*.62+B2*.38+wet*.22-.12)*(1.-.4*p);                       // the lane is wet, the rubber has taken some of it
  vec3 D=texture(tD,mix(cu,cb,.85)).rgb,G=texture(tG,mix(cu,cb,.7)).rgb,Hh=texture(tH,cb).rgb;
  float cav=mix(1.,ss(.05,.55,H)*.45+.55,.8*(1.-p*.5)*CAV);float shp=mix(.10,.42,p)+damp*.55,sft=mix(1.05,.62,p)*(1.-damp*.45);sft*=1.+(.5-Du)*.9;
  vec3 c=col*D*cav*(1.-damp*.35)+(G*sft*gk.x+Hh*shp*gk.y)*cav;o=vec4(max(c,0.),1.);}`;
export async function skin(small=false){const[rh,rd,nz,sh,sp]=await Promise.all(['rub_h','rub_d','noise','side_h','side_p'].map(n=>bitmap(n+'.webp')));
  const rel=new Prog(`in vec2 vU;out vec4 o;uniform sampler2D a,b;uniform vec2 px,mm;uniform float amp;void main(){vec2 u=vU;float l=textureLod(a,u-vec2(px.x,0.),0.).r,r=textureLod(a,u+vec2(px.x,0.),0.).r,d=textureLod(a,u-vec2(0.,px.y),0.).r,t=textureLod(a,u+vec2(0.,px.y),0.).r,h=textureLod(a,u,0.).r;o=vec4(vec2(r-l,t-d)*amp/(2.*px*mm),h,textureLod(b,u,0.).r);}`);
  const mk=(h,x,w,hh,mm,amp)=>{const a=tex(h,{wrap:true}),b=tex(x,{wrap:true}),o=rt(w,hh);into(o);rel.use({a,b,px:[1/w,1/hh],mm,amp});quad();gl.activeTexture(gl.TEXTURE15);gl.bindTexture(gl.TEXTURE_2D,o.t);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.REPEAT);const e=gl.getExtension('EXT_texture_filter_anisotropic');e&&gl.texParameterf(gl.TEXTURE_2D,e.TEXTURE_MAX_ANISOTROPY_EXT,12);gl.deleteTexture(a.t);gl.deleteTexture(b.t);return o};
  return{tRub:mk(rh,rd,1024,1024,[256,256],1),tSide:mk(sh,sp,small?2048:4096,small?256:512,[942,118],1.6),tNoise:tex(nz,{wrap:true,mip:true}),tAir:air()}}
/* four sheets of soft tileable cloud */
function air(){const o=rt(512,512);into(o);new Prog(`in vec2 vU;out vec4 o;float h(vec2 p,float n,float s){p=mod(p,n);vec3 q=fract(vec3(p.xyx+s*17.13)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float v(vec2 p,float n,float s){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h(i,n,s),h(i+vec2(1,0),n,s),f.x),mix(h(i+vec2(0,1),n,s),h(i+vec2(1,1),n,s),f.x),f.y);}
float fb(vec2 u,float s){float a=0.,w=.5,n=4.;for(int i=0;i<5;i++){a+=w*v(u*n,n,s+float(i)*3.7);w*=.52;n*=2.;}return a/.97;}
float wf(vec2 u,float s){vec2 q=vec2(fb(u,s+11.),fb(u,s+23.))-.5;q=q*.16;vec2 r=vec2(fb(u+q,s+31.),fb(u+q,s+47.))-.5;return fb(u+q+r*.12,s);}
void main(){o=vec4(wf(vU,1.),wf(vU,5.),wf(vU,9.),wf(vU,13.));}`).use();quad();gl.activeTexture(gl.TEXTURE15);gl.bindTexture(gl.TEXTURE_2D,o.t);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.REPEAT);return o}
let turned=null;export const lathe=()=>turned||=lathe_();
async function lathe_(seg=300){const P=(await json('tyre.json')).ov,K=P.length,n=(seg+1)*K,A=new Float32Array(n*3),N=new Float32Array(n*2),I=new Uint32Array(seg*(K-1)*6);let o=0;
  for(let j=0;j<=seg;j++)for(let i=0;i<K;i++){const q=j*K+i,a=P[Math.max(0,i-1)],b=P[Math.min(K-1,i+1)],nx=-(b[1]-a[1]),nr=b[0]-a[0],l=Math.hypot(nx,nr)||1;A.set([P[i][0],P[i][1],j/seg-.5],q*3);N.set([nx/l,nr/l],q*2)}
  for(let j=0;j<seg;j++)for(let i=0;i<K-1;i++){const a=j*K+i,b=a+K;I.set([a,a+1,b+1,a,b+1,b],o);o+=6}return mesh([[A,3],[N,2]],I)}
let prog=null;export const reelProg=()=>prog||=new Prog(FS,VS);let pst=null;export const stackProg=()=>pst||=new Prog(FS,VS,{STACK:1});export const drumProg=()=>new Prog(FS,VS,{DRUM:1});
