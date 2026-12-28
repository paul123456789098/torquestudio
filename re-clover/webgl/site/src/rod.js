// glass reading bar (half cylinder, flat side on the paper) : light line behind it, computed from the real cross-section
export function rodLut(L,r,out){// returns {y0,len}, fills out (n*4 floats) with rgb brightness relative to direct light
  const n=out.length/4,N=1400,sy=-L[1],sz=-L[2];const acc=[new Float32Array(n),new Float32Array(n),new Float32Array(n)];const y0=-r*1.1,len=r*4.2;
  const IOR=[1.506,1.520,1.538];
  for(let ch=0;ch<3;ch++){const e=IOR[ch];for(let i=0;i<N;i++){// parallel rays; full 3d direction, cross-section in y,z
      const h=(i+.5)/N*2-1;const dl=Math.hypot(L[1],L[2]);const dy=L[1]/dl,dz=L[2]/dl;// impact parameter h*r
      const py=-dz*h*r,pz=dy*h*r;const b=py*dy+pz*dz,c=py*py+pz*pz-r*r,D=b*b-c;if(D<=0)continue;let t=-b-Math.sqrt(D);let y=py+dy*t,z=pz+dz*t;if(z<0)continue;
      const ny=y/r,nz=z/r;const ci=-(L[1]*ny+L[2]*nz);if(ci<=0)continue;const et=1/e,k=1-et*et*(1-ci*ci),cc=et*ci-Math.sqrt(k);const ry=et*L[1]+cc*ny,rz=et*L[2]+cc*nz;if(rz>=-.02)continue;
      const F=.04+.96*Math.pow(1-ci,5);const yb=y+ry*(-z/rz);let w=1-F,Y=yb;
      if(Math.abs(yb)>r){// leaves through the curved side first
        const a=ry*ry+rz*rz,bb=y*ry+z*rz;const t2=-2*bb/a;const y2=y+ry*t2,z2=z+rz*t2;if(z2<0)continue;const n2y=y2/r,n2z=z2/r,c2=ry*n2y+rz*n2z,k2=1-e*e*(1-c2*c2);if(k2<0)continue;const q=e*c2-Math.sqrt(k2);const oy=e*ry-q*n2y,oz=e*rz-q*n2z;if(oz>=-.03)continue;Y=y2+oy*(-z2/oz);w*=.95}
      const u=(Y-y0)/len*n;const j=Math.floor(u);if(j>=0&&j<n)acc[ch][j]+=w}}
  const cell=len/n,ray=2*r/N;// flux per ray -> relative irradiance on the table
  for(let j=0;j<n;j++)for(let ch=0;ch<3;ch++){let v=0,m=0;for(let k=-3;k<=3;k++){const g=Math.exp(-k*k/4.5);m+=g;v+=g*(acc[ch][Math.min(n-1,Math.max(0,j+k))])}out[j*4+ch]=Math.min(5,v/m*ray/cell/Math.max(.2,sz/Math.hypot(sy,sz)))}
  return{y0,len}}
export const ROD=`precision highp float;precision highp int;precision highp sampler2D;
uniform sampler2D uG,uEnv;uniform vec2 uVp;uniform vec4 uPage;uniform vec3 uCam;uniform vec2 uJ;uniform vec4 uRod;uniform float uEG;out vec4 o;
vec3 env(vec3 d,float l){float a=atan(d.x,-d.y);vec3 c=textureLod(uEnv,vec2(a*.15915494+.5,acos(clamp(d.z,-1.,1.))*.31830989),l).rgb*uEG;return c+vec3(.17,.23,.33)*exp(-c*5.);}
vec3 tab(vec2 P){return textureLod(uG,P/uPage.xy+.5,0.).rgb;}
float fr(float c,float a,float b){float s=(a*a)/(b*b)*(1.-c*c);if(s>=1.)return 1.;float t=sqrt(1.-s);float x=(a*c-b*t)/(a*c+b*t),y=(a*t-b*c)/(a*t+b*c);return .5*(x*x+y*y);}
// half cylinder with bevelled ends: |x|<hl - k*(r-dist)
void main(){vec2 F=(gl_FragCoord.xy+uJ)/uVp;vec3 T=vec3((F-.5)*uPage.xy+vec2(.0131,.0177),0.);vec3 rd=normalize(T-uCam);float r=uRod.w,hl=uRod.z;vec3 ro=uCam-vec3(uRod.xy,0.);
  vec2 oc=ro.yz,dd=rd.yz;float A=dot(dd,dd),B=dot(oc,dd),C=dot(oc,oc)-r*r,D=B*B-A*C;if(D<0.)discard;float t=(-B-sqrt(D))/A;vec3 p=ro+rd*t;vec3 n=vec3(0.,p.yz/r);
  float bv=7.;float ex=abs(p.x)-(hl-bv);if(ex>0.){// bevel ring at the ends
    vec3 bn=normalize(vec3(sign(p.x)*.75,p.yz/r));float q=ex/bv;if(q>1.)discard;n=normalize(mix(n,bn,smoothstep(0.,.35,q)));p.yz*=1.-q*bv*.55/r;}
  if(p.z<0.)discard;
  float ci=-dot(rd,n),F0=fr(ci,1.,1.52);vec3 rr=reflect(rd,n);vec3 col=F0*(rr.z>0.?env(rr,0.):tab(uRod.xy+p.xy-rr.xy*p.z/rr.z));
  vec3 acc=vec3(0.);for(int c=0;c<3;c++){float e=c==0?1.508:c==1?1.52:1.536;vec3 d=refract(rd,n,1./e);vec3 q=p;float w=1.,pl=0.;vec3 v=vec3(0.);
    for(int k=0;k<4;k++){float tb=d.z<0.?-q.z/d.z:1e9;float tx=(sign(d.x)*hl-q.x)/(abs(d.x)<1e-5?1e-5:d.x);float a=dot(d.yz,d.yz),b=dot(q.yz,d.yz),cc=dot(q.yz,q.yz)-r*r;float ts=(-b+sqrt(max(b*b-a*cc,0.)))/a;float m=min(tb,min(tx,ts));q+=d*m;pl+=m;
      if(m==tb){v=tab(uRod.xy+q.xy);break;}
      vec3 nn=m==tx?vec3(sign(d.x),0.,0.):vec3(0.,q.yz/r);float fc=fr(dot(d,nn),e,1.);if(fc>.99){d=reflect(d,nn);q-=nn*.01;continue;}
      vec3 od=refract(d,-nn,e);v=od.z<0.?tab(uRod.xy+q.xy-od.xy*q.z/od.z):env(od,0.);w*=1.-fc;break;}
    acc[c]=v[c]*w*exp(-(c==0?.95:c==1?.44:.035)*pl/r);}
  col+=(1.-F0)*acc;o=vec4(min(col,vec3(30.)),1.);}`;
