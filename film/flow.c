// what stands at every point of a film frame and where it goes in the next one. z-buffer over all triangles
// gcc -O3 -march=native -ffast-math -shared -fPIC flow.c -o flow.so -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef float F;
// V: world positions at this frame (n*3), cam: 12 numbers (right,up,back,pos), fx: focal in pixels
static void proj(const F*v,const F*c,F fx,F cx,F cy,F*o){F x=v[0]-c[9],y=v[1]-c[10],z=v[2]-c[11];F a=x*c[0]+y*c[1]+z*c[2],b=x*c[3]+y*c[4]+z*c[5],d=-(x*c[6]+y*c[7]+z*c[8]);o[2]=d;F k=fx/(d>1e-4f?d:1e-4f);o[0]=cx+a*k;o[1]=cy-b*k;}
void raster(const F*V,int nv,const int*T,int nt,const int*ob,const F*cam,F fx,int W,int H,F zn,F*Z,int*ID,F*B){
  F*P=malloc(sizeof(F)*3*nv);F cx=W*.5f,cy=H*.5f; for(int i=0;i<nv;i++)proj(V+3*i,cam,fx,cx,cy,P+3*i);
  for(int i=0;i<W*H;i++){Z[i]=1e30f;ID[i]=-1;}
  for(int t=0;t<nt;t++){const F*a=P+3*T[3*t],*b=P+3*T[3*t+1],*c=P+3*T[3*t+2]; if(a[2]<zn||b[2]<zn||c[2]<zn)continue;
    F x0=fminf(a[0],fminf(b[0],c[0])),x1=fmaxf(a[0],fmaxf(b[0],c[0])),y0=fminf(a[1],fminf(b[1],c[1])),y1=fmaxf(a[1],fmaxf(b[1],c[1])); if(x1<0||y1<0||x0>W||y0>H)continue;
    int X0=(int)ceilf(fmaxf(x0-.5f,0)),X1=(int)floorf(fminf(x1-.5f,W-1)),Y0=(int)ceilf(fmaxf(y0-.5f,0)),Y1=(int)floorf(fminf(y1-.5f,H-1)); if(X0>X1||Y0>Y1)continue;
    F d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); if(fabsf(d)<1e-9f)continue; F id=1.f/d,ia=1.f/a[2],ib=1.f/b[2],ic=1.f/c[2];
    for(int y=Y0;y<=Y1;y++)for(int x=X0;x<=X1;x++){F px=x+.5f,py=y+.5f;F wb=((px-a[0])*(c[1]-a[1])-(py-a[1])*(c[0]-a[0]))*id,wc=((b[0]-a[0])*(py-a[1])-(b[1]-a[1])*(px-a[0]))*id,wa=1-wb-wc; if(wa<-1e-5f||wb<-1e-5f||wc<-1e-5f)continue;
      F iz=wa*ia+wb*ib+wc*ic,z=1.f/iz;int k=y*W+x; if(z<Z[k]){Z[k]=z;ID[k]=t;B[2*k]=wb*ib*z;B[2*k+1]=wc*ic*z;}}
  } free(P);}
// where the same matter is with positions V2 and camera cam2, in pixels of this buffer
void move(const F*V2,const int*T,const int*ID,const F*B,const F*cam2,F fx2,int W,int H,F*O){
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int k=y*W+x,t=ID[k];if(t<0){O[3*k]=O[3*k+1]=0;O[3*k+2]=1e9;continue;}F b=B[2*k],c=B[2*k+1],a=1-b-c,p[3],q[3];const F*A=V2+3*T[3*t],*Bv=V2+3*T[3*t+1],*C=V2+3*T[3*t+2];for(int i=0;i<3;i++)p[i]=a*A[i]+b*Bv[i]+c*C[i];proj(p,cam2,fx2,W*.5f,H*.5f,q);O[3*k]=q[0]-(x+.5f);O[3*k+1]=q[1]-(y+.5f);O[3*k+2]=q[2];}}
void xform(const F*L,const int*vo,int nv,const F*M,F*O){ // local vertices, object of each vertex, 3x4 matrices
  for(int i=0;i<nv;i++){const F*m=M+12*vo[i],*l=L+3*i;for(int r=0;r<3;r++)O[3*i+r]=m[4*r]*l[0]+m[4*r+1]*l[1]+m[4*r+2]*l[2]+m[4*r+3];}}
