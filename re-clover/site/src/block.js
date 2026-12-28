// portraits under thick polished acrylic: convex block, analytic
export const BLOCK=`precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D uG,uEnv,uPh,uSh,uCa;uniform vec2 uVp;uniform vec4 uPage;uniform vec3 uCam;uniform vec2 uJ;uniform vec4 uB; // centre xy, half size
uniform vec4 uBr; // cos, sin, thickness, bevel
uniform vec4 uCrop;uniform float uIn; // photo uv rect, clear margin
uniform float uEG;uniform vec2 uKA;uniform vec3 uL;out vec4 o;
vec3 env(vec3 d,float l){float a=atan(d.x,-d.y);vec3 c=textureLod(uEnv,vec2(a*.15915494+.5,acos(clamp(d.z,-1.,1.))*.31830989),l).rgb*uEG;return c+vec3(.17,.23,.33)*exp(-c*5.);}
vec2 lc(vec2 v){return vec2(v.x*uBr.x+v.y*uBr.y,-v.x*uBr.y+v.y*uBr.x);}vec2 wc(vec2 v){return vec2(v.x*uBr.x-v.y*uBr.y,v.x*uBr.y+v.y*uBr.x);}
float fr(float c,float a,float b){float s=(a*a)/(b*b)*(1.-c*c);if(s>=1.)return 1.;float t=sqrt(1.-s);float x=(a*c-b*t)/(a*c+b*t),y=(a*t-b*c)/(a*t+b*c);return .5*(x*x+y*y);}
vec3 tab(vec2 P){return textureLod(uG,P/uPage.xy+.5,0.).rgb;}
vec3 photo(vec2 q){vec2 in_=uB.zw-vec2(uIn);vec2 a=abs(q)-in_;float k=smoothstep(.7,-.7,max(a.x,a.y));vec3 c=vec3(0.);if(k>0.){vec2 u=clamp((q/in_)*.5+.5,.002,.998);c=textureLod(uPh,mix(uCrop.xy,uCrop.zw,u),0.).rgb*(uKA.x*.90+uKA.y*.97);}
  if(k<1.){vec2 w=uB.xy+wc(q);vec3 t=texture(uG,w/uPage.xy+.5).rgb;float e=smoothstep(10.,0.,max(a.x,a.y));t*=1.-.16*e;c=mix(t*1.32,c,k);}return c;}
// planes: 4 sides, top, bottom, 4 top bevels, 4 corner bevels
void slab(vec3 ro,vec3 rd,vec3 n,float d,inout float t0,inout float t1,inout vec3 n0,inout vec3 n1){float a=dot(n,rd),b=d-dot(n,ro);if(abs(a)<1e-6){if(b<0.)t0=1e9;return;}float t=b/a;if(a<0.){if(t>t0){t0=t;n0=n;}}else{if(t<t1){t1=t;n1=n;}}}
void hull(vec3 ro,vec3 rd,out float t0,out float t1,out vec3 n0,out vec3 n1){t0=-1e9;t1=1e9;n0=n1=vec3(0.);vec2 h=uB.zw;float H=uBr.z,b=uBr.w;const float k=.70710678;
  slab(ro,rd,vec3(1.,0.,0.),h.x,t0,t1,n0,n1);slab(ro,rd,vec3(-1.,0.,0.),h.x,t0,t1,n0,n1);slab(ro,rd,vec3(0.,1.,0.),h.y,t0,t1,n0,n1);slab(ro,rd,vec3(0.,-1.,0.),h.y,t0,t1,n0,n1);slab(ro,rd,vec3(0.,0.,1.),H,t0,t1,n0,n1);slab(ro,rd,vec3(0.,0.,-1.),0.,t0,t1,n0,n1);
  slab(ro,rd,vec3(k,0.,k),(h.x+H-b)*k,t0,t1,n0,n1);slab(ro,rd,vec3(-k,0.,k),(h.x+H-b)*k,t0,t1,n0,n1);slab(ro,rd,vec3(0.,k,k),(h.y+H-b)*k,t0,t1,n0,n1);slab(ro,rd,vec3(0.,-k,k),(h.y+H-b)*k,t0,t1,n0,n1);
  float c=b*1.25;const float c1=.92387953,s1=.38268343;float hd=(h.x-c)*c1+(h.y-c)*s1+c*1.0,he=(h.x-c)*s1+(h.y-c)*c1+c*1.0;for(int i=0;i<4;i++){vec2 g=vec2(i%2==0?1.:-1.,i<2?1.:-1.);slab(ro,rd,vec3(c1*g.x,s1*g.y,0.),hd,t0,t1,n0,n1);slab(ro,rd,vec3(s1*g.x,c1*g.y,0.),he,t0,t1,n0,n1);}c*=.5858;slab(ro,rd,vec3(k,k,0.),(h.x+h.y-c)*k,t0,t1,n0,n1);slab(ro,rd,vec3(-k,k,0.),(h.x+h.y-c)*k,t0,t1,n0,n1);slab(ro,rd,vec3(k,-k,0.),(h.x+h.y-c)*k,t0,t1,n0,n1);slab(ro,rd,vec3(-k,-k,0.),(h.x+h.y-c)*k,t0,t1,n0,n1);}
void main(){vec2 F=(gl_FragCoord.xy+uJ)/uVp;vec3 T=vec3((F-.5)*uPage.xy+vec2(.0131,.0177),0.);vec3 rw=normalize(T-uCam);vec3 ro=vec3(lc(uCam.xy-uB.xy),uCam.z),rd=vec3(lc(rw.xy),rw.z);
  float t0,t1;vec3 n0,n1;hull(ro,rd,t0,t1,n0,n1);if(t0>t1||t0<0.)discard;vec3 p=ro+rd*t0;float ci=-dot(rd,n0),F0=fr(ci,1.,1.49);vec3 rr=reflect(rd,n0);vec3 rW=vec3(wc(rr.xy),rr.z);
  vec3 col=F0*(rW.z>0.?env(rW,0.):tab(uB.xy+wc(p.xy)-rW.xy*p.z/rW.z));vec3 acc=vec3(0.);
  for(int c=0;c<3;c++){float e=c==0?1.483:c==1?1.491:1.503;vec3 d=refract(rd,n0,1./e),q=p;float w=1.,len=0.,v=0.;
    for(int k=0;k<6;k++){float a,b;vec3 m0,m1;hull(q,d,a,b,m0,m1);q+=d*b;len+=b;
      if(m1.z<-.5){float g=photo(q.xy)[c];v+=w*g;break;}
      float fc=fr(dot(d,m1),e,1.);if(fc<.99){vec3 od=refract(d,-m1,e);vec3 oW=vec3(wc(od.xy),od.z);vec3 s=oW.z<0.?tab(uB.xy+wc(q.xy)-oW.xy*q.z/oW.z):env(oW,1.);v+=w*(1.-fc)*s[c];w*=fc;if(w<.04)break;}
      d=reflect(d,m1);q-=m1*.01;}
    acc[c]=v*exp(-(c==0?.0011:c==1?.00042:.00012)*len);}
  col+=(1.-F0)*acc;o=vec4(min(col,vec3(20.)),1.);}`;
// shadow of the block (box) on the table: other-object channel
export const BSHADOW=`precision highp float;uniform vec2 uPg,uRes;uniform vec3 uL;uniform vec4 uB,uBr;out vec4 o;
vec2 lc(vec2 v){return vec2(v.x*uBr.x+v.y*uBr.y,-v.x*uBr.y+v.y*uBr.x);}
float bx(vec2 p,vec2 h){vec2 d=abs(p)-h;return length(max(d,0.))+min(max(d.x,d.y),0.);}
void main(){vec2 P=(gl_FragCoord.xy/uRes-.5)*uPg;vec2 p=lc(P-uB.xy);vec2 l=lc(-uL.xy)/-uL.z;float H=uBr.z,v=1.;for(int i=0;i<12;i++){float z=H*(float(i)+.5)/12.;v=min(v,smoothstep(-1.-z*.09,1.+z*.09,bx(p+l*z,uB.zw)));}
  float d=bx(p,uB.zw);v=mix(v,1.,.34);float ao=1.-.62*exp(-max(d,0.)/(H*.33));o=vec4(1.,1.,d<0.?.8:v,d<0.?.7:ao);}`;
