// signed-distance glass: leaves (2D distance texture + thickness), stem rod
export const GLASS=`
precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D uLA,uLB,uLC,uEnv;
uniform vec4 uShape;            // thickness, dome, chamfer top, chamfer bottom (R units)
uniform vec4 uIc[5];uniform vec4 uIq[5];uniform int uNI;uniform int uMask;  // xyz+scale, quaternion ; 0..3 leaves, 4 stem
uniform vec3 uSig;              // absorption per px
const vec4 LB=vec4(-.04,1.08,-.62,.62);
const float K1=.010,K2=.012;
const vec3 IOR=vec3(1.506,1.520,1.538);
vec3 qr(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
vec3 qi(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)-q.w*v);}
vec2 luv(vec2 p){return vec2((p.x-LB.x)/(LB.y-LB.x),(p.y-LB.z)/(LB.w-LB.z));}
float smx(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return max(a,b)+h*h*k*.25;}
vec4 smg(vec4 a,vec4 b,float k){float h=max(k-abs(a.x-b.x),0.)/k;float w=clamp(.5+.5*(a.x-b.x)/k,0.,1.);return vec4(max(a.x,b.x)+h*h*k*.25,mix(b.yzw,a.yzw,w));}
float sdLeaf(vec3 p){vec2 uv=luv(p.xy),cu=clamp(uv,.002,.998);vec4 t=textureLod(uLA,cu,0.);float a=t.x+length((uv-cu)*vec2(1.12,1.24));
  float b=p.z-(uShape.x+uShape.y*t.w),c=-p.z;float s=smx(a,b,K1);s=smx(s,(a+b+uShape.z)*.70711,K2);s=smx(s,c,K1);return smx(s,(a+c+uShape.w)*.70711,K2);}
vec4 gdLeaf(vec3 p){vec2 uv=clamp(luv(p.xy),.002,.998);vec4 t=textureLod(uLA,uv,0.);vec2 du=textureLod(uLB,uv,0.).xy;
  vec4 a=vec4(t.x,normalize(t.yz+1e-6),0.),b=vec4(p.z-(uShape.x+uShape.y*t.w),-uShape.y*du,1.),c=vec4(-p.z,0.,0.,-1.);
  vec4 s=smg(a,b,K1);s=smg(s,vec4((a.x+b.x+uShape.z)*.70711,(a.yzw+b.yzw)*.70711),K2);s=smg(s,c,K1);return smg(s,vec4((a.x+c.x+uShape.w)*.70711,(a.yzw+c.yzw)*.70711),K2);}
// stem: circular arc in plane, tapered
const vec3 ST=vec3(1.92,.70,.0); // arc radius , half angle , -
float sdStem(vec3 p){ // starts at origin going +x, bends
  vec2 q=p.xy-vec2(0.,ST.x);float r=length(q);float an=atan(q.x,-q.y);float s=clamp(an,.03,ST.y);vec2 c=vec2(sin(s),-cos(s))*ST.x;float rad=mix(.020,.052,smoothstep(0.,1.,s/ST.y));
  vec3 d=vec3(q-c,p.z-.075);return length(d)-rad;}
vec4 gdStem(vec3 p){vec2 e=vec2(.001,0.);float s=sdStem(p);return vec4(s,(vec3(sdStem(p+e.xyy),sdStem(p+e.yxy),sdStem(p+e.yyx))-s)/e.x);}
float sdI(int i,vec3 p){return i<4?sdLeaf(p):sdStem(p);}
vec4 gdI(int i,vec3 p){return i<4?gdLeaf(p):gdStem(p);}
vec2 box(vec3 ro,vec3 rd,vec3 a,vec3 b){vec3 i=1./rd,t0=(a-ro)*i,t1=(b-ro)*i,mn=min(t0,t1),mx=max(t0,t1);return vec2(max(max(mn.x,mn.y),mn.z),min(min(mx.x,mx.y),mx.z));}
void bnd(int i,out vec3 a,out vec3 b){if(i<4){a=vec3(.06,-.57,-.004);b=vec3(1.03,.57,uShape.x+uShape.y+.004);}else{a=vec3(-.05,-.08,-.01);b=vec3(1.32,.56,.16);}}
// outside -> surface of instance i ; returns t or -1 ; md = min dist (for coverage)
float hitOut(int i,vec3 ro,vec3 rd,out vec3 n,inout float md){
  float sc=uIc[i].w;vec3 o=qi(uIq[i],ro-uIc[i].xyz)/sc,d=qi(uIq[i],rd);vec3 a,b;bnd(i,a,b);vec2 t=box(o,d,a-.02,b+.02);if(t.x>t.y||t.y<0.)return -1.;
  float s=max(t.x,0.);float h=1.;for(int k=0;k<48;k++){h=sdI(i,o+d*s);md=min(md,h*sc);if(h<.0004)break;s+=h*.96;if(s>t.y)return -1.;}
  if(h>.004)return -1.;n=qr(uIq[i],normalize(gdI(i,o+d*s).yzw));return s*sc;}
float hitIn(int i,vec3 ro,vec3 rd,out vec3 n,out vec3 lp){
  float sc=uIc[i].w;vec3 o=qi(uIq[i],ro-uIc[i].xyz)/sc,d=qi(uIq[i],rd);float s=.0012,h=0.,ph=0.,ps=0.;
  for(int k=0;k<40;k++){h=-sdI(i,o+d*s);if(h<.0003){if(h<0.&&ph>0.)s=mix(ps,s,ph/(ph-h));break;}ph=h;ps=s;s+=h*1.02+.0002;}
  lp=o+d*s;vec4 g=gdI(i,lp);n=qr(uIq[i],normalize(g.yzw));return s*sc;}
float hitAll(vec3 ro,vec3 rd,int skip,out int id,out vec3 n,inout float md){float b=-1.;id=-1;for(int i=0;i<uNI;i++){if(i==skip||((uMask>>i)&1)==0)continue;vec3 m;float t=hitOut(i,ro,rd,m,md);if(t>=0.&&(b<0.||t<b)){b=t;id=i;n=m;}}return b;}
float fres(float ci,float e1,float e2){ci=clamp(ci,.0005,1.);float s2=(e1*e1)/(e2*e2)*(1.-ci*ci);if(s2>=1.)return 1.;float ct=sqrt(1.-s2);float a=(e1*ci-e2*ct)/(e1*ci+e2*ct),b=(e1*ct-e2*ci)/(e1*ct+e2*ci);return .5*(a*a+b*b);}
uniform float uFz; // receiving plane height (px)
uniform vec4 uEnvR; // rotation cos,sin ; gain ; max lod
vec3 env(vec3 d,float l){float a=atan(d.x,-d.y);vec2 uv=vec2(a*.15915494+.5,acos(clamp(d.z,-1.,1.))*.31830989);vec3 c=textureLod(uEnv,uv,l).rgb*uEnvR.z;return c+vec3(.17,.23,.33)*exp(-c*5.);}
`;
