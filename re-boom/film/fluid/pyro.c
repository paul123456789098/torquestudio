// smoke and fire on a staggered grid. x fastest, z up.  gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define I(i,j,k) ((size_t)(i)+(size_t)nx*((size_t)(j)+(size_t)ny*(size_t)(k)))
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float tri(const float*a,int nx,int ny,int nz,float x,float y,float z){
  x=cl(x,0,nx-1.001f);y=cl(y,0,ny-1.001f);z=cl(z,0,nz-1.001f);int i=x,j=y,k=z;float fx=x-i,fy=y-j,fz=z-k;size_t c=I(i,j,k),dy=nx,dz=(size_t)nx*ny;
  float a0=a[c]+(a[c+1]-a[c])*fx,a1=a[c+dy]+(a[c+dy+1]-a[c+dy])*fx,b0=a[c+dz]+(a[c+dz+1]-a[c+dz])*fx,b1=a[c+dz+dy]+(a[c+dz+dy+1]-a[c+dz+dy])*fx;
  float p=a0+(a1-a0)*fy,q=b0+(b1-b0)*fy;return p+(q-p)*fz;}
static inline void trimm(const float*a,int nx,int ny,int nz,float x,float y,float z,float*lo,float*hi){
  x=cl(x,0,nx-1.001f);y=cl(y,0,ny-1.001f);z=cl(z,0,nz-1.001f);int i=x,j=y,k=z;size_t c=I(i,j,k),dy=nx,dz=(size_t)nx*ny;float m=1e30f,M=-1e30f;
  for(int q=0;q<8;q++){float v=a[c+(q&1)+((q>>1)&1)*dy+((q>>2)&1)*dz];if(v<m)m=v;if(v>M)M=v;}*lo=m;*hi=M;}
// all fields cell centred; velocities stored at centres for advection simplicity, projection uses faces
void trace_scalar(const float*restrict a,float*restrict o,float*restrict t1,float*restrict t2,const float*restrict u,const float*restrict v,const float*restrict w,int nx,int ny,int nz,float dt,int mac){
  #pragma omp parallel for schedule(dynamic,2)
  for(int k=0;k<nz;k++)for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){size_t c=I(i,j,k);
    // midpoint back trace
    float x=i-.5f*dt*u[c],y=j-.5f*dt*v[c],z=k-.5f*dt*w[c];float um=tri(u,nx,ny,nz,x,y,z),vm=tri(v,nx,ny,nz,x,y,z),wm=tri(w,nx,ny,nz,x,y,z);
    t1[c]=tri(a,nx,ny,nz,i-dt*um,j-dt*vm,k-dt*wm);}
  if(!mac){memcpy(o,t1,sizeof(float)*(size_t)nx*ny*nz);return;}
  #pragma omp parallel for schedule(dynamic,2)
  for(int k=0;k<nz;k++)for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){size_t c=I(i,j,k);
    float x=i+.5f*dt*u[c],y=j+.5f*dt*v[c],z=k+.5f*dt*w[c];float um=tri(u,nx,ny,nz,x,y,z),vm=tri(v,nx,ny,nz,x,y,z),wm=tri(w,nx,ny,nz,x,y,z);
    t2[c]=tri(t1,nx,ny,nz,i+dt*um,j+dt*vm,k+dt*wm);}
  #pragma omp parallel for schedule(dynamic,2)
  for(int k=0;k<nz;k++)for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){size_t c=I(i,j,k);
    float x=i-.5f*dt*u[c],y=j-.5f*dt*v[c],z=k-.5f*dt*w[c];float um=tri(u,nx,ny,nz,x,y,z),vm=tri(v,nx,ny,nz,x,y,z),wm=tri(w,nx,ny,nz,x,y,z);float lo,hi;trimm(a,nx,ny,nz,i-dt*um,j-dt*vm,k-dt*wm,&lo,&hi);
    float r=t1[c]+.5f*(a[c]-t2[c]);o[c]=(r<lo||r>hi)?t1[c]:r;}}
void divergence(const float*u,const float*v,const float*w,const float*src,const float*sol,float*d,int nx,int ny,int nz){
  // faces are averages of the two centres; walls: ground closed, the rest open
  #pragma omp parallel for
  for(int k=0;k<nz;k++)for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){size_t c=I(i,j,k);
    float a=i>0?.5f*(u[c]+u[c-1]):u[c],b=i<nx-1?.5f*(u[c]+u[c+1]):u[c],e=j>0?.5f*(v[c]+v[c-nx]):v[c],f=j<ny-1?.5f*(v[c]+v[c+nx]):v[c];size_t Z=(size_t)nx*ny;float g=k>0?.5f*(w[c]+w[c-Z]):0.f,h=k<nz-1?.5f*(w[c]+w[c+Z]):w[c];
    d[c]=b-a+f-e+h-g-src[c];}}
void gradient(float*u,float*v,float*w,const float*p,int nx,int ny,int nz){
  #pragma omp parallel for
  for(int k=0;k<nz;k++)for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){size_t c=I(i,j,k),Z=(size_t)nx*ny;
    float pl=i>0?p[c-1]:-p[c],pr=i<nx-1?p[c+1]:-p[c],pd=j>0?p[c-nx]:-p[c],pu=j<ny-1?p[c+nx]:-p[c],pb=k>0?p[c-Z]:p[c],pt=k<nz-1?p[c+Z]:-p[c];
    u[c]-=.5f*(pr-pl);v[c]-=.5f*(pu-pd);w[c]-=.5f*(pt-pb);}}
void confine(float*u,float*v,float*w,float*ox,float*oy,float*oz,float*om,const float*mask,int nx,int ny,int nz,float eps,float dt){
  size_t Z=(size_t)nx*ny;
  #pragma omp parallel for
  for(int k=1;k<nz-1;k++)for(int j=1;j<ny-1;j++)for(int i=1;i<nx-1;i++){size_t c=I(i,j,k);
    ox[c]=.5f*((w[c+nx]-w[c-nx])-(v[c+Z]-v[c-Z]));oy[c]=.5f*((u[c+Z]-u[c-Z])-(w[c+1]-w[c-1]));oz[c]=.5f*((v[c+1]-v[c-1])-(u[c+nx]-u[c-nx]));om[c]=sqrtf(ox[c]*ox[c]+oy[c]*oy[c]+oz[c]*oz[c]);}
  #pragma omp parallel for
  for(int k=2;k<nz-2;k++)for(int j=2;j<ny-2;j++)for(int i=2;i<nx-2;i++){size_t c=I(i,j,k);
    float gx=om[c+1]-om[c-1],gy=om[c+nx]-om[c-nx],gz=om[c+Z]-om[c-Z],l=sqrtf(gx*gx+gy*gy+gz*gz)+1e-5f;gx/=l;gy/=l;gz/=l;float e=eps*dt*mask[c];
    u[c]+=e*(gy*oz[c]-gz*oy[c]);v[c]+=e*(gz*ox[c]-gx*oz[c]);w[c]+=e*(gx*oy[c]-gy*ox[c]);}}
// ---------------------------------------------------------------- picture
typedef struct{float o[3],r[3],u[3],f[3];float th,tw;}Cam;
// light: transmittance from every voxel of a half grid to a point light
void shadow(const float*dn,int nx,int ny,int nz,const float*lp,float sig,float*out,int qx,int qy,int qz,int steps){
  float sx=(float)nx/qx,sy=(float)ny/qy,sz=(float)nz/qz;
  #pragma omp parallel for schedule(dynamic,1)
  for(int k=0;k<qz;k++)for(int j=0;j<qy;j++)for(int i=0;i<qx;i++){float x=(i+.5f)*sx-.5f,y=(j+.5f)*sy-.5f,z=(k+.5f)*sz-.5f,dx=lp[0]-x,dy=lp[1]-y,dz=lp[2]-z,l=sqrtf(dx*dx+dy*dy+dz*dz)+1e-4f;dx/=l;dy/=l;dz/=l;
    // stop at the box
    float tm=l;for(int a=0;a<3;a++){float p=a==0?x:a==1?y:z,d=a==0?dx:a==1?dy:dz,n=a==0?nx:a==1?ny:nz;float t=d>1e-6f?(n-1-p)/d:d<-1e-6f?-p/d:1e9f;if(t<tm)tm=t;}
    float s=0,st=tm/steps;for(int q=0;q<steps;q++){float t=(q+.5f)*st;s+=tri(dn,nx,ny,nz,x+dx*t,y+dy*t,z+dz*t);}out[i+(size_t)qx*(j+(size_t)qy*k)]=expf(-s*st*sig);}}
static inline float hash(unsigned x){x^=x>>16;x*=0x45d9f3bu;x^=x>>16;x*=0x45d9f3bu;x^=x>>16;return (x&0xffffff)/16777216.f;}
// march: dn smoke, tp temperature 0..; lights: nl shadow grids with colours; fire: table over temperature
void march(const float*dn,const float*tp,int nx,int ny,int nz,const float*org,float vox,const float*const*sh,const float*lcol,const float*lpos,int nl,int qx,int qy,int qz,const float*amb,const Cam*C,int W,int H,const float*zbuf,float sig,const float*fire,int nf,float fmaxT,float firesig,float step,float g,float*out,unsigned seed){
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float px=(2.f*(x+.5f)/W-1)*C->tw,py=(1-2.f*(y+.5f)/H)*C->th,d[3],o[3];float l=0;for(int a=0;a<3;a++){d[a]=C->f[a]+C->r[a]*px+C->u[a]*py;l+=d[a]*d[a];}l=sqrtf(l);float zl=l;for(int a=0;a<3;a++)d[a]/=l;
    float t0=0,t1=1e9f,n[3]={nx,ny,nz};for(int a=0;a<3;a++){o[a]=(C->o[a]-org[a])/vox;float inv=1.f/(fabsf(d[a])<1e-7f?1e-7f:d[a]),ta=(0-o[a])*inv,tb=(n[a]-1-o[a])*inv;if(ta>tb){float q=ta;ta=tb;tb=q;}if(ta>t0)t0=ta;if(tb<t1)t1=tb;}
    float*q=out+4*((size_t)W*y+x);q[0]=q[1]=q[2]=0;q[3]=0;if(zbuf){float zz=zbuf[(size_t)W*y+x]*zl/vox;if(zz<t1)t1=zz;}
    if(t1<=t0)continue;float T=1,R=0,G=0,B=0;float t=t0+step*hash(x*73856093u^y*19349663u^seed*83492791u);
    for(;t<t1&&T>.004f;t+=step){float X=o[0]+d[0]*t,Y=o[1]+d[1]*t,Z=o[2]+d[2]*t,den=tri(dn,nx,ny,nz,X,Y,Z),tem=tp?tri(tp,nx,ny,nz,X,Y,Z):0;if(den<1e-4f&&tem<.02f)continue;
      float er=0,eg=0,eb=0,sf=0;if(tem>.02f){float ft=tem/fmaxT*(nf-1);if(ft>nf-1.001f)ft=nf-1.001f;int fi=ft;float ff=ft-fi;er=fire[3*fi]+(fire[3*fi+3]-fire[3*fi])*ff;eg=fire[3*fi+1]+(fire[3*fi+4]-fire[3*fi+1])*ff;eb=fire[3*fi+2]+(fire[3*fi+5]-fire[3*fi+2])*ff;sf=firesig*(tem>1?1:tem);}
      float st=den*sig,s=st+sf;float sr=amb[0],sg=amb[1],sb=amb[2];float up=(Z/nz);sr+=amb[3]*up;sg+=amb[4]*up;sb+=amb[5]*up;
      float hx=(X+.5f)*qx/nx-.5f,hy=(Y+.5f)*qy/ny-.5f,hz=(Z+.5f)*qz/nz-.5f;
      for(int m=0;m<nl;m++){float v=tri(sh[m],qx,qy,qz,hx,hy,hz);float lx=lpos[4*m]-X,ly=lpos[4*m+1]-Y,lz=lpos[4*m+2]-Z,r2=lx*lx+ly*ly+lz*lz+lpos[4*m+3];float il=1.f/sqrtf(r2),ct=(d[0]*lx+d[1]*ly+d[2]*lz)*il;float ph=.55f*(1-g*g)/powf(1+g*g-2*g*ct,1.5f)+.45f*(1-.09f)/powf(1.09f+.6f*ct,1.5f);float a=ph/(r2*vox*vox)*(.72f*v+.28f*sqrtf(v)); // the root carries light scattered more than once
        sr+=lcol[3*m]*a;sg+=lcol[3*m+1]*a;sb+=lcol[3*m+2]*a;}
      float ds=step*vox*s,tr=expf(-ds),w=T*(1-tr)/(s+1e-6f);R+=w*(st*sr+er*sf);G+=w*(st*sg+eg*sf);B+=w*(st*sb+eb*sf);T*=tr;}
    q[0]=R;q[1]=G;q[2]=B;q[3]=1-T;}}
// takes out the two-cell ripple that a centred grid lets live, leaves the rest alone
void shapiro(float*a,float*t,int nx,int ny,int nz){
  size_t Z=(size_t)nx*ny;const size_t S[3]={1,(size_t)nx,Z};const int N[3]={nx,ny,nz};
  for(int ax=0;ax<3;ax++){size_t s=S[ax];
    #pragma omp parallel for
    for(int k=0;k<nz;k++)for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){size_t c=I(i,j,k);int q=ax==0?i:ax==1?j:k;if(q<2||q>=N[ax]-2){t[c]=a[c];continue;}t[c]=(-a[c-2*s]+4*a[c-s]+10*a[c]+4*a[c+s]-a[c+2*s])*.0625f;}
    memcpy(a,t,sizeof(float)*Z*nz);}}
// ---------------------------------------------------------------- finer than the grid: smooth resampling through a small curling warp that swells with the ball
static inline void cr(float f,float*w){float f2=f*f,f3=f2*f;w[0]=-.5f*f+f2-.5f*f3;w[1]=1-2.5f*f2+1.5f*f3;w[2]=.5f*f+2*f2-1.5f*f3;w[3]=-.5f*f2+.5f*f3;}
static inline void cub2(const float*a,const float*b,int nx,int ny,int nz,float x,float y,float z,float*A,float*B){
  x=cl(x,1,nx-2.001f);y=cl(y,1,ny-2.001f);z=cl(z,1,nz-2.001f);int i=x,j=y,k=z;float wx[4],wy[4],wz[4];cr(x-i,wx);cr(y-j,wy);cr(z-k,wz);float s=0,t=0;
  if(i<1)i=1;if(j<1)j=1;if(k<1)k=1;if(i>nx-3)i=nx-3;if(j>ny-3)j=ny-3;if(k>nz-3)k=nz-3;
  for(int c=0;c<4;c++)for(int r=0;r<4;r++){size_t q=I(i-1,j-1+r,k-1+c);float w=wy[r]*wz[c];const float*p=a+q,*o=b+q;s+=w*(p[0]*wx[0]+p[1]*wx[1]+p[2]*wx[2]+p[3]*wx[3]);t+=w*(o[0]*wx[0]+o[1]*wx[1]+o[2]*wx[2]+o[3]*wx[3]);}
  *A=s>0?s:0;*B=t>0?t:0;}
static inline void tile(const float*n,int M,float x,float y,float z,float*o){
  float X=floorf(x),Y=floorf(y),Z=floorf(z);float fx=x-X,fy=y-Y,fz=z-Z;int i=((int)X)&(M-1),j=((int)Y)&(M-1),k=((int)Z)&(M-1),i1=(i+1)&(M-1),j1=(j+1)&(M-1),k1=(k+1)&(M-1);fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);fz=fz*fz*(3-2*fz);
  #define N4(a,b,c) (n+4*((size_t)(a)+(size_t)M*((size_t)(b)+(size_t)M*(size_t)(c))))
  const float*p[8]={N4(i,j,k),N4(i1,j,k),N4(i,j1,k),N4(i1,j1,k),N4(i,j,k1),N4(i1,j,k1),N4(i,j1,k1),N4(i1,j1,k1)};
  for(int c=0;c<4;c++){float a=p[0][c]+(p[1][c]-p[0][c])*fx,b=p[2][c]+(p[3][c]-p[2][c])*fx,d=p[4][c]+(p[5][c]-p[4][c])*fx,e=p[6][c]+(p[7][c]-p[6][c])*fx;a+=(b-a)*fy;d+=(e-d)*fy;o[c]=a+(d-a)*fz;}}
void upres(const float*dn,const float*tp,int nx,int ny,int nz,int q,const float*nt,int M,const float*c,float R,float lam,float amp,int oct,float tm,float*od,float*ot){
  int X=nx*q,Y=ny*q,Zz=nz*q;
  #pragma omp parallel for schedule(dynamic,2)
  for(int k=0;k<Zz;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++){size_t e=(size_t)i+(size_t)X*((size_t)j+(size_t)Y*k);float x=(i+.5f)/q-.5f,y=(j+.5f)/q-.5f,z=(k+.5f)/q-.5f;
    int a=cl(x+.5f,3,nx-4),b=cl(y+.5f,3,ny-4),d=cl(z+.5f,3,nz-4);float m=0;for(int s=-3;s<=3;s+=3)for(int r=-3;r<=3;r+=3)for(int t=-3;t<=3;t+=3){size_t f=I(a+t,b+r,d+s);m+=dn[f]+tp[f];}
    if(m<2e-3f){od[e]=ot[e]=0;continue;}
    float D[3]={0,0,0},sc=0,l=lam,w=1;for(int o=0;o<oct;o++){float v[4],f=4.f/(l*R);tile(nt,M,(x-c[0])*f+17.3f*o,(y-c[1])*f+5.1f*o,(z-c[2])*f+9.7f*o,v);float A=amp*l*R;D[0]+=A*v[0];D[1]+=A*v[1];D[2]+=A*v[2];sc+=w*v[3];l*=.5f;w*=.62f;}
    float dd,tt;cub2(dn,tp,nx,ny,nz,x+D[0],y+D[1],z+D[2],&dd,&tt);float g=1+tm*sc;if(g<.2f)g=.2f;od[e]=dd*(1+.6f*tm*sc>.2f?1+.6f*tm*sc:.2f);ot[e]=tt*g;}}
