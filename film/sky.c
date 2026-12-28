// clouds lit by a low sun: a slab of broken altocumulus and thin cirrus above it, marched ray by ray
#include <math.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#define N 128
static float *V[3];
static inline float h3(int x,int y,int z,int s){unsigned n=(unsigned)(x*374761393u+y*668265263u+z*2147483647u+s*1274126177u);n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffffff)/16777215.f;}
static void grad(int x,int y,int z,int s,float*g){float a=h3(x,y,z,s)*6.2831853f,b=h3(x,y,z,s+7)*2-1,c=sqrtf(1-b*b);g[0]=cosf(a)*c;g[1]=sinf(a)*c;g[2]=b;}
static float perlin(float x,float y,float z,int per,int s){int X=floorf(x),Y=floorf(y),Z=floorf(z);float fx=x-X,fy=y-Y,fz=z-Z;float u=fx*fx*fx*(fx*(fx*6-15)+10),v=fy*fy*fy*(fy*(fy*6-15)+10),w=fz*fz*fz*(fz*(fz*6-15)+10);float r=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<2;k++){float g[3];grad((X+i+per*8)%per,(Y+j+per*8)%per,(Z+k+per*8)%per,s,g);float d=g[0]*(fx-i)+g[1]*(fy-j)+g[2]*(fz-k);r+=d*(i?u:1-u)*(j?v:1-v)*(k?w:1-w);}return r;}
static float worley(float x,float y,float z,int per,int s){int X=floorf(x),Y=floorf(y),Z=floorf(z);float m=9;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)for(int k=-1;k<2;k++){int a=(X+i+per*8)%per,b=(Y+j+per*8)%per,c=(Z+k+per*8)%per;float dx=X+i+h3(a,b,c,s)-x,dy=Y+j+h3(a,b,c,s+3)-y,dz=Z+k+h3(a,b,c,s+5)-z;float d=dx*dx+dy*dy+dz*dz;if(d<m)m=d;}return sqrtf(m);}
void init(int seed){for(int c=0;c<3;c++){V[c]=malloc(N*N*N*4);}
 #pragma omp parallel for schedule(dynamic)
 for(int k=0;k<N;k++)for(int j=0;j<N;j++)for(int i=0;i<N;i++){float x=(i+.5f)/N,y=(j+.5f)/N,z=(k+.5f)/N;float p=0,a=1,t=0;for(int o=0;o<5;o++){int f=4<<o;p+=a*perlin(x*f,y*f,z*f,f,seed+o);t+=a;a*=.55f;}p=p/t*1.55f*.5f+.5f;float w=0;a=1;t=0;for(int o=0;o<3;o++){int f=6<<o;w+=a*(1-worley(x*f,y*f,z*f,f,seed+20+o));t+=a;a*=.5f;}w/=t;float d=0;a=1;t=0;for(int o=0;o<3;o++){int f=8<<o;d+=a*(1-worley(x*f,y*f,z*f,f,seed+40+o));t+=a;a*=.55f;}d/=t;int q=(k*N+j)*N+i;V[0][q]=p;V[1][q]=w;V[2][q]=d;}}
static inline float samp(const float*v,float x,float y,float z){x=(x-floorf(x))*N;y=(y-floorf(y))*N;z=(z-floorf(z))*N;int i=(int)x&127,j=(int)y&127,k=(int)z&127;float a=x-(int)x,b=y-(int)y,c=z-(int)z;int i1=(i+1)&127,j1=(j+1)&127,k1=(k+1)&127;
 #define G(p,q,r) v[((r)*N+(q))*N+(p)]
 return ((G(i,j,k)*(1-a)+G(i1,j,k)*a)*(1-b)+(G(i,j1,k)*(1-a)+G(i1,j1,k)*a)*b)*(1-c)+((G(i,j,k1)*(1-a)+G(i1,j,k1)*a)*(1-b)+(G(i,j1,k1)*(1-a)+G(i1,j1,k1)*a)*b)*c;}
typedef struct{float z0,z1,scale,cover,dens,detail,sx,sy,ox,oy;}L;
static inline float dens(const L*l,float x,float y,float z,int det){float h=(z-l->z0)/(l->z1-l->z0);if(h<0||h>1)return 0;float s=1/l->scale;float X=x*s*l->sx+l->ox,Y=y*s*l->sy+l->oy,Z=z*s;
 float big=samp(V[0],X*.13f,Y*.13f,.37f);float c=samp(V[0],X,Y,Z)*.55f+samp(V[1],X*1.7f,Y*1.7f,Z*1.7f)*.45f;float prof=4*h*(1-h);prof=prof>1?1:prof;prof*=(h<.35f?1:1-.35f*(h-.35f)/.65f);
 float cov=l->cover+(big-.5f)*1.25f;float d=c-(1-cov);d=d*prof;if(d<=0)return 0;if(det){float e=samp(V[2],X*7.3f,Y*7.3f,Z*7.3f)*.6f+samp(V[2],X*21.f,Y*21.f,Z*21.f)*.4f;d-=(1-e)*l->detail*(1-fminf(1,d*3));if(d<=0)return 0;}return d*l->dens;}
static inline float hg(float c,float g){return (1-g*g)/(12.566f*powf(1+g*g-2*g*c,1.5f));}
// sky in, sky out: equirect upper half, W x H, row 0 = zenith
void clouds(int W,int H,float*im,const float*sun,const float*sunc,const float*amb,const float*hor,int nl,const float*lay,int steps){
 const float RE=6371000.f;
 #pragma omp parallel for schedule(dynamic,4)
 for(int j=0;j<H;j++){float el=(1-(j+.5f)/H)*1.5707963f;float ce=cosf(el),se=sinf(el);if(se<.0045f)se=.0045f;for(int i=0;i<W;i++){float az=((i+.5f)/W)*6.2831853f-3.14159265f;float d[3]={cosf(az)*ce,sinf(az)*ce,se};float ct=d[0]*sun[0]+d[1]*sun[1]+d[2]*sun[2];float T=1,C[3]={0,0,0};float ph=.62f*hg(ct,.78f)+.38f*hg(ct,-.15f);float ph2=.5f*hg(ct,.35f)+.5f*hg(ct,-.1f);
  for(int q=nl-1;q>=0;q--){int o=0;} 
  for(int q=0;q<nl;q++){L l;memcpy(&l,lay+q*10,sizeof l);
   // round earth: distance to a shell
   float b=RE*se;float t0=sqrtf(b*b+2*RE*l.z0+l.z0*l.z0)-b,t1=sqrtf(b*b+2*RE*l.z1+l.z1*l.z1)-b;if(t0>140000)continue;int ns=steps;float dt=(t1-t0)/ns;float jt=h3(i,j,q,91);
   for(int s=0;s<ns&&T>.01f;s++){float t=t0+(s+jt)*dt;float x=d[0]*t,y=d[1]*t;float r=sqrtf((RE+d[2]*t)*(RE+d[2]*t)+x*x+y*y);float z=r-RE;float dn=dens(&l,x,y,z,t<60000);if(dn<=0)continue;
     float od=0,ls=(l.z1-l.z0)*.22f;for(int k=0;k<6;k++){float u=ls*(k+.5f)*(1+k*.45f);od+=dens(&l,x+sun[0]*u,y+sun[1]*u,z+(sun[2]+.02f)*u,k<2)*ls*(1+k*.45f);}
     float h=(z-l.z0)/(l.z1-l.z0);float e=expf(-od),e2=expf(-od*.28f),pw=1-expf(-dn*dt*2.2f-.35f);float ex=expf(-dn*dt);float w=T*(1-ex);float far=1-expf(-t/62000.f);
     for(int c=0;c<3;c++){float Lc=sunc[c]*(ph*e*1.0f+ph2*e2*.55f)*12.566f*(.55f+.45f*pw)+amb[c]*(.55f+.75f*h);Lc=Lc*(1-far)+hor[c]*far;C[c]+=w*Lc;}T*=ex;}}
  float*o=im+(j*W+i)*3;for(int c=0;c<3;c++)o[c]=o[c]*T+C[c];}}}
