// a linen sheet settling into wrinkles. XPBD, plane below, gcc -O3 -march=native -ffast-math -o sheet sheet.c -lm
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
static inline V add(V a,V b){return(V){a.x+b.x,a.y+b.y,a.z+b.z};} static inline V sub(V a,V b){return(V){a.x-b.x,a.y-b.y,a.z-b.z};} static inline V mul(V a,float s){return(V){a.x*s,a.y*s,a.z*s};} static inline float len(V a){return sqrtf(a.x*a.x+a.y*a.y+a.z*a.z);}
static float h1(int x,int y,int s){unsigned n=x*374761393u+y*668265263u+s*2147483647u;n=(n^(n>>13))*1274126177u;return((n^(n>>16))&0xffff)/65535.f*2-1;}
static float ns(float x,float y,int s){int i=floorf(x),j=floorf(y);float f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return(h1(i,j,s)*(1-f)+h1(i+1,j,s)*f)*(1-g)+(h1(i,j+1,s)*(1-f)+h1(i+1,j+1,s)*f)*g;}
#define TOP .262f
// mattress and board as one rounded block: y from FR to far behind, z below TOP
static float sdq(float y,float z,float*ny,float*nz){const float R=.045f,FR=-.012f;float qy=(FR+R)-y,qz=z-(TOP-R);float a=fmaxf(qy,0),b=fmaxf(qz,0),l=sqrtf(a*a+b*b);if(l>1e-7f){*ny=-a/l;*nz=b/l;return l-R;}if(qy>qz){*ny=-1;*nz=0;return qy-R;}*ny=0;*nz=1;return qz-R;}
int main(int c,char**v){
  const char*out=v[1];int NX=atoi(v[2]),NY=atoi(v[3]);float W=atof(v[4]),H=atof(v[5]),amp=atof(v[6]),bend=atof(v[7]),th=atof(v[8]);int frames=atoi(v[9]),seed=atoi(v[10]);float sq=atof(v[11]);
  int N=NX*NY;V*p=malloc(N*sizeof(V)),*q=malloc(N*sizeof(V)),*vel=calloc(N,sizeof(V));float dx=W/(NX-1),dy=H/(NY-1),dg=sqrtf(dx*dx+dy*dy);
  // start: lying over the edge, pushed together along the bed in soft waves
  for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){float x=i*dx-W/2,y=j*dy;float X=x*(1-sq)+amp*(ns(x*1.7f+3,y*1.1f,seed)+.45f*ns(x*4.1f,y*2.0f+7,seed+1));float Y=.36f-y+.03f*ns(x*2.3f+9,y*2.f,seed+2)+.040f*sinf(x*2.1f+.6f)+x*.045f;float w=ns(x*5.2f+17,y*.9f,seed+4)+.5f*ns(x*11.f,y*1.6f,seed+5);
    p[j*NX+i]=(V){X,Y,TOP+.030f+.016f*w};}
  typedef struct{int a,b;float l,al;}C;C*cs=malloc(sizeof(C)*N*9);int nc=0;
  #define K(i,j) ((j)*NX+(i))
  #define ADD(A,B,L,AL) {cs[nc++]=(C){A,B,L,AL};}
  for(int s=0;s<2;s++)for(int j=0;j<NY;j++)for(int i=s;i+1<NX;i+=2)ADD(K(i,j),K(i+1,j),dx,2e-8f)
  for(int s=0;s<2;s++)for(int j=s;j+1<NY;j+=2)for(int i=0;i<NX;i++)ADD(K(i,j),K(i,j+1),dy,2e-8f)
  for(int j=0;j+1<NY;j++)for(int i=0;i+1<NX;i++){ADD(K(i,j),K(i+1,j+1),dg,3e-6f)ADD(K(i+1,j),K(i,j+1),dg,3e-6f)}
  for(int s=2;s<=6;s+=4){float b=bend*(s==2?1:2.f);for(int j=0;j<NY;j++)for(int i=0;i+s<NX;i++)ADD(K(i,j),K(i+s,j),dx*s,b) for(int j=0;j+s<NY;j++)for(int i=0;i<NX;i++)ADD(K(i,j),K(i,j+s),dy*s,b)}
  float*lam=malloc(nc*4);int nsub=10;float dt=1/60.f/nsub;int HS=1<<18;int*head=malloc(HS*4),*next=malloc(N*4);float cell=th;
  for(int f=0;f<frames;f++){for(int s=0;s<nsub;s++){
      for(int k=0;k<N;k++){vel[k].z-=9.8f*dt;vel[k]=mul(vel[k],1-dt*3.f);q[k]=p[k];p[k]=add(p[k],mul(vel[k],dt));}
      memset(lam,0,nc*4);float i2=1/(dt*dt);
      for(int it=0;it<3;it++)for(int k=0;k<nc;k++){C*e=&cs[k];V d=sub(p[e->a],p[e->b]);float l=len(d);if(l<1e-9f)continue;float al=e->al*i2;float dl=(-(l-e->l)-al*lam[k])/(2+al);lam[k]+=dl;V n=mul(d,dl/l);p[e->a]=add(p[e->a],n);p[e->b]=sub(p[e->b],n);}
      if(s%3==0){memset(head,-1,HS*4);
        #define HK(X,Y,Z) (((X)*73856093u^(Y)*19349663u^(Z)*83492791u)&(HS-1))
        for(int k=0;k<N;k++){int x=floorf(p[k].x/cell),y=floorf(p[k].y/cell),z=floorf(p[k].z/cell);unsigned h=HK((unsigned)x,(unsigned)y,(unsigned)z);next[k]=head[h];head[h]=k;}
        for(int k=0;k<N;k++){int x=floorf(p[k].x/cell),y=floorf(p[k].y/cell),z=floorf(p[k].z/cell),ki=k%NX,kj=k/NX;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int e=-1;e<2;e++)for(int m=head[HK((unsigned)(x+a),(unsigned)(y+b),(unsigned)(z+e))];m>=0;m=next[m]){if(m<=k)continue;int mi=m%NX,mj=m/NX;if(abs(mi-ki)<3&&abs(mj-kj)<3)continue;V d=sub(p[k],p[m]);float l=len(d);if(l<th&&l>1e-7f){V n=mul(d,.5f*(th-l)/l*.8f);p[k]=add(p[k],n);p[m]=sub(p[m],n);}}}}
      for(int k=0;k<N;k++){float ny,nz,d=sdq(p[k].y,p[k].z,&ny,&nz)-.004f;if(d<0){p[k].y-=ny*d;p[k].z-=nz*d;V t={p[k].x-q[k].x,p[k].y-q[k].y,p[k].z-q[k].z};float dn=t.y*ny+t.z*nz;t.y-=dn*ny;t.z-=dn*nz;float l=len(t),m=.62f*-d+1.5e-5f;if(l<m){p[k]=sub(p[k],t);}else p[k]=sub(p[k],mul(t,m/l));}
        vel[k]=mul(sub(p[k],q[k]),1/dt);float l=len(vel[k]);if(l>2.5f)vel[k]=mul(vel[k],2.5f/l);}
    }}
  float mz=0,az=0,lo=1;for(int k=0;k<N;k++)lo=fminf(lo,p[k].z);printf("low %.3f\n",lo);for(int k=0;k<N;k++){mz=fmaxf(mz,p[k].z);az+=p[k].z;}printf("max z %.4f mean %.4f\n",mz,az/N);FILE*o=fopen(out,"wb");fwrite(&NX,4,1,o);fwrite(&NY,4,1,o);fwrite(p,sizeof(V),N,o);fclose(o);return 0;}
