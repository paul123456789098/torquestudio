// shared shader code: light of the room, sun through the shop window, glaze, tone curve
export const COMMON = /* glsl */`
#define PI 3.14159265359
uniform vec3 uCam; uniform sampler2D tEnvA, tEnvB; uniform vec3 uEnvA, uEnvB; uniform vec3 uSH[9];
uniform vec3 uSunDir, uSunCol; uniform sampler2D tGobo, tLeaves; uniform float uLeaf, uFloorY, uTime; uniform vec2 uGob; uniform vec3 uWallRad;
float sat(float x){return clamp(x,0.,1.);}
vec3 sat3(vec3 x){return clamp(x,0.,1.);}
float hash12(vec2 p){vec3 p3=fract(vec3(p.xyx)*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}
vec3 hash32(vec2 p){vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));p3+=dot(p3,p3.yxz+33.33);return fract((p3.xxy+p3.yzz)*p3.zyx);}
float envLod(float r){return r<.12?r/.12:r<.22?1.+(r-.12)*10.:r<.36?2.+(r-.22)*7.143:r<.52?3.+(r-.36)*6.25:r<.74?4.+(r-.52)*4.545:5.+(r-.74)*3.846;}
vec3 envSpec(vec3 R,float rough){
  float az=atan(-R.x,R.z), el=asin(clamp(R.y,-1.,1.)); vec2 uv=vec2(clamp(az/PI+.5,.002,.998),.5-el/PI); float lod=envLod(rough);
  vec3 c=vec3(0.); if(uEnvA.x>.0005) c+=textureLod(tEnvA,uv,lod).rgb*uEnvA; if(uEnvB.x>.0005) c+=textureLod(tEnvB,uv,lod).rgb*uEnvB;
  float w=max(.04,rough*1.15), k=smoothstep(-w,w,R.z); 
  return c*smoothstep(-w*2.-.02,0.,R.z)+uWallRad*(1.-k);
}
vec3 shIrr(vec3 n){
  const float c1=.429043,c2=.511664,c3=.743125,c4=.886227,c5=.247708;
  vec3 e=c4*uSH[0]-c5*uSH[6]+c3*uSH[6]*n.z*n.z+c1*uSH[8]*(n.x*n.x-n.y*n.y)+2.*c1*(uSH[4]*n.x*n.y+uSH[7]*n.x*n.z+uSH[5]*n.y*n.z)+2.*c2*(uSH[3]*n.x+uSH[1]*n.y+uSH[2]*n.z);
  return max(e,0.)+uWallRad*PI*(.5-.5*n.z);
}
// the side windows: plane x=-380
float sunMask(vec3 p){
  vec3 L=uSunDir; if(L.x>-.02) return 0.; float t=(-380.-p.x)/L.x; vec3 q=p+L*t; 
  vec2 uv=(vec2(q.z-10.,364.-(q.y-uFloorY))+uGob)/vec2(470.,300.); if(uv.x<=0.||uv.y<=0.||uv.x>=1.||uv.y>=1.) return 0.;
  vec2 g=texture(tGobo,uv).rg; float m=mix(g.r,g.g,sat((t-120.)/480.));
  vec3 o=q+L*330.; vec2 lu=o.zy/190.+vec2(uTime*.0021,sin(uTime*.23)*.006); float lf=texture(tLeaves,lu).r*.75+texture(tLeaves,lu*1.9+vec2(sin(uTime*.31)*.007,.3)).r*.25;
  return m*mix(1.,smoothstep(.12,.82,lf),uLeaf);
}
float ggx(float nh,float a){float d=nh*nh*(a*a-1.)+1.;return a*a/(PI*d*d);}
float smithV(float nv,float nl,float a){float k=a*.5+.02;return .25/((nv*(1.-k)+k)*(nl*(1.-k)+k));}
float p5(float x){x=max(x,0.);float y=x*x;return y*y*x;}
vec3 fresnel(vec3 f0,float c){return f0+(1.-f0)*p5(1.-c);}
vec3 fresnelR(vec3 f0,float c,float r){return f0+(max(vec3(1.-r),f0)-f0)*p5(1.-c);}
`;
export const TONE = /* glsl */`
uniform float uExpo;
vec3 agxC(vec3 x){vec3 x2=x*x,x4=x2*x2;return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232;}
vec3 agx(vec3 c,vec3 look){
  const mat3 I=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859);
  const mat3 O=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);
  const mat3 A=mat3(.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956), B=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187);
  c=A*(c*uExpo); c=max(I*c,1e-10); c=clamp((log2(c)+12.47393)/16.5,0.,1.); c=agxC(c);
  float l=dot(c,vec3(.2126,.7152,.0722)); c=pow(max(c*look.x,0.),vec3(look.y)); l=dot(c,vec3(.2126,.7152,.0722)); c=l+look.z*(c-l);
  c=O*c; c=pow(max(c,0.),vec3(2.2)); return clamp(B*c,0.,1.);
}
vec3 toSRGB(vec3 c){return mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));}
`;
