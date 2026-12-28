// Shared GLSL: view transform, area lights (LTC), prefiltered 360 light, helpers.
// Blender's own AgX view, sampled into a 40^3 table over log2 of the light
export const AGX=/* glsl */`
uniform sampler3D tLut;
vec3 agx(vec3 c){return texture(tLut,clamp((log2(max(c,vec3(1e-9)))+11.)/17.5,0.,1.)*(39./40.)+.5/40.).rgb;}`;
export const LIB=/* glsl */`
precision highp float; precision highp int; precision highp sampler2DArray; precision highp sampler3D;
#define PI 3.14159265
#define ss smoothstep
#define sat(x) clamp(x,0.,1.)
struct Rect{vec3 c;vec3 x;vec3 y;vec3 L;};
uniform vec3 uCam; uniform float uExp;
uniform Rect uK[6];                 // key,left,right,back (white), wash,wash2 (red)
uniform vec4 uLamp[5]; uniform vec2 uLampN; uniform vec3 uLampC;
uniform sampler2D tL1,tL2,tEnvW,tEnvR,tEnvL,tNoise; uniform vec3 uG;   // group levels: white, red, lamps
${AGX}
float lum(vec3 c){return dot(c,vec3(.2126,.7152,.0722));}
float h12(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
// asphalt without a visible repeat: two cuts of the same slab, joined along the stones
vec4 slab(sampler2D t,sampler2D c,vec2 u,out float a){vec2 v=vec2(u.y,-u.x)*.93+vec2(.37,.71);vec4 A=texture(t,u),B=texture(t,v);float n=texture(tNoise,u*.21+.13).r*.8+texture(tNoise,u*.9).r*.2,k=ss(.47,.53,n+(B.b-A.b)*.09);B.rg=vec2(-B.g,B.r);a=mix(texture(c,u).r,texture(c,v).r,k);return mix(A,B,k);}
vec3 edgeV(vec3 a,vec3 b){float x=dot(a,b),y=abs(x),n=.8543985+(.4965155+.0145206*y)*y,d=3.4175940+(4.1616724+y)*y,v=n/d,t=x>0.?v:.5*inversesqrt(max(1.-x*x,1e-7))-v;return cross(a,b)*t;}
float quad(mat3 m,vec3 a,vec3 b,vec3 c,vec3 d){a=normalize(m*a);b=normalize(m*b);c=normalize(m*c);d=normalize(m*d);vec3 f=edgeV(a,b)+edgeV(b,c)+edgeV(c,d)+edgeV(d,a);float l=length(f);return max((l*l+f.z)/(l+1.),0.);}
float rect(mat3 m,vec3 P,Rect r){vec3 c=r.c-P;if(dot(cross(r.x,r.y),c)<0.)return 0.;return quad(m,c+r.x-r.y,c-r.x-r.y,c-r.x+r.y,c+r.x+r.y);}
mat3 basis(vec3 N,vec3 V){vec3 T=normalize(V-N*dot(V,N)+vec3(1e-5,0,0));return transpose(mat3(T,-cross(N,T),N));}
struct Ltc{mat3 m;vec2 f;};
Ltc ltc(mat3 B,float nv,float r){vec2 uv=vec2(r,sqrt(1.-nv))*(63./64.)+.5/64.;vec4 t=textureLod(tL1,uv,0.);Ltc o;o.m=mat3(t.x,0,t.y,0,1,0,t.z,0,t.w)*B;o.f=textureLod(tL2,uv,0.).xy;return o;}
vec3 fres(Ltc l,vec3 f0){return f0*l.f.x+(1.-f0)*l.f.y;}
vec2 eq(vec3 d){return vec2(atan(d.x,-d.y)/(2.*PI)+.5,asin(clamp(d.z,-1.,1.))/PI+.5);}      // seen from the wheel face, looking along +y at the centre
vec3 env(vec3 d,float r){vec2 u=eq(d);float l=r*5.;vec3 c=textureLod(tEnvW,u,l).rgb*uG.x+textureLod(tEnvR,u,l).rgb*uG.y;
#ifndef SELF
 c+=textureLod(tEnvL,u,l).rgb*uG.z;
#endif
 return c;}
vec2 dfg(float nv,float r){vec4 c0=vec4(-1,-.0275,-.572,.022),c1=vec4(1,.0425,1.04,-.04);vec4 q=r*c0+c1;float a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y;return vec2(-1.04,1.04)*a+q.zw;}
`;
export const OUT=/* glsl */`
layout(location=0) out vec4 o;
void put(vec3 c){
#ifdef HDR
  o=vec4(min(c,vec3(60.)),1.);
#else
  o=vec4(agx(c*uExp),1.);
#endif
}`;
export const GEOV=/* glsl */`
in vec4 position; in vec2 normal; in vec4 ao;
uniform mat4 modelMatrix,viewMatrix,projectionMatrix; uniform vec4 uQ;     // offset, scale
out vec3 vP,vN,vO,vOn; out vec4 vA;
vec3 unoct(vec2 e){vec3 n=vec3(e,1.-abs(e.x)-abs(e.y));float t=max(-n.z,0.);n.xy+=vec2(n.x>=0.?-t:t,n.y>=0.?-t:t);return normalize(n);}
void main(){vec3 p=uQ.xyz+position.xyz*uQ.w;vO=p;vec3 n=unoct(normal/1023.);vOn=n;vec4 w=modelMatrix*vec4(p,1.);vP=w.xyz;vN=mat3(modelMatrix)*n;vA=vec4(position.w/63.,ao.xy/63.,0.);
#ifdef MIRROR
 w.z=-w.z;
#endif
 gl_Position=projectionMatrix*viewMatrix*w;}`;
