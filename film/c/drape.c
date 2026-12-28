// cloth on a table: position based, coarse to fine. pushed in from the sides so that it buckles, pressed flat under the book
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
typedef float f;
static inline void dist(f*x,const f*w,int a,int b,f L,f k,int uni){ f dx=x[3*b]-x[3*a],dy=x[3*b+1]-x[3*a+1],dz=x[3*b+2]-x[3*a+2]; f d=sqrtf(dx*dx+dy*dy+dz*dz)+1e-9f; if(uni==1&&d>=L)return; if(uni==2&&d<=L)return; f s=w[a]+w[b]; if(s<=0)return; f c=k*(d-L)/(d*s); x[3*a]+=c*w[a]*dx;x[3*a+1]+=c*w[a]*dy;x[3*a+2]+=c*w[a]*dz;x[3*b]-=c*w[b]*dx;x[3*b+1]-=c*w[b]*dy;x[3*b+2]-=c*w[b]*dz; }
// p: ny*nx*3, h rest spacing, bk: book half sizes, push: per side shift per step
void drape(f*p,int nx,int ny,f h,int steps,int iters,f g,f bend,f fric,f bx,f by,f book0,f*target,f tk,f damp){
  int n=nx*ny; f*v=calloc(3*n,4),*q=malloc(12*n),*w=malloc(4*n); for(int i=0;i<n;i++)w[i]=1;
  for(int s=0;s<steps;s++){
    f bz=book0*(1-(f)s/(steps*.6f)); if(bz<0)bz=0;
    memcpy(q,p,12*n);
    for(int i=0;i<n;i++){ v[3*i+2]-=g; for(int k=0;k<3;k++)p[3*i+k]+=v[3*i+k]; }
    for(int it=0;it<iters;it++){
      for(int c=0;c<2;c++){
        #pragma omp parallel for schedule(static)
        for(int j=0;j<ny;j++)for(int i=c;i<nx-1;i+=2)dist(p,w,j*nx+i,j*nx+i+1,h,1.f,0);
        #pragma omp parallel for schedule(static)
        for(int j=c;j<ny-1;j+=2)for(int i=0;i<nx;i++)dist(p,w,j*nx+i,j*nx+i+nx,h,1.f,0);
        #pragma omp parallel for schedule(static)
        for(int j=c;j<ny-1;j+=2){for(int i=0;i<nx-1;i++)dist(p,w,j*nx+i,j*nx+i+nx+1,h*1.41421f,.35f,0);for(int i=1;i<nx;i++)dist(p,w,j*nx+i,j*nx+i+nx-1,h*1.41421f,.35f,0);}
      }
      // stiffness against bending: far neighbours may not come closer than a smooth arc allows
      for(int m=2;m<=6;m+=2){ f L=h*m*(1-.012f*m*m*.25f),k=bend;
        for(int c=0;c<2*m;c++){
          #pragma omp parallel for schedule(static)
          for(int j=0;j<ny;j++)for(int i=c;i<nx-m;i+=2*m)dist(p,w,j*nx+i,j*nx+i+m,L,k,1);
        }
        for(int c=0;c<2*m;c++){
          #pragma omp parallel for schedule(static)
          for(int i=0;i<nx;i++)for(int j=c;j<ny-m;j+=2*m)dist(p,w,j*nx+i,(j+m)*nx+i,L,k,1);
        }}
      #pragma omp parallel for schedule(static)
      for(int i=0;i<n;i++){ f*x=p+3*i; if(target&&target[3*i+2]>-9){ x[0]+=(target[3*i]-x[0])*tk; x[1]+=(target[3*i+1]-x[1])*tk; }
        if(fabsf(x[0])<bx&&fabsf(x[1])<by&&x[2]>bz)x[2]=bz; if(x[2]<0){ x[2]=0; f dx=x[0]-q[3*i],dy=x[1]-q[3*i+1]; x[0]-=dx*fric; x[1]-=dy*fric; } }
    }
    #pragma omp parallel for schedule(static)
    for(int i=0;i<3*n;i++)v[i]=(p[i]-q[i])*damp;
  }
  free(v);free(q);free(w);
}
