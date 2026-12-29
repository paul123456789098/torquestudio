// batch SDF program evaluator (rows are vectorised by the compiler)
#include <math.h>
#include <string.h>
#include <stdlib.h>
#define NB 512
#define NR 10
typedef struct { int type, op, reg, src; float k; float M[12]; float s; float p[12]; int xf; } Ins;
static inline float cl(float v,float a,float b){return v<a?a:(v>b?b:v);}
static void prim(const Ins*q,int n,const float*X,const float*Y,const float*Z,float*d){
  const float*p=q->p; float x[NB],y[NB],z[NB]; const float *xx=X,*yy=Y,*zz=Z;
  if(q->xf){const float*M=q->M; for(int i=0;i<n;i++){float a=X[i]-M[9],b=Y[i]-M[10],c=Z[i]-M[11]; x[i]=(M[0]*a+M[1]*b+M[2]*c);y[i]=(M[3]*a+M[4]*b+M[5]*c);z[i]=(M[6]*a+M[7]*b+M[8]*c);} xx=x;yy=y;zz=z;}
  switch(q->type){
  case 0:{ // round cone a(0..2) b(3..5) ra rb  (approx: capsule with lerped radius, corrected by slope)
    float bx=p[3]-p[0],by=p[4]-p[1],bz=p[5]-p[2]; float bb=bx*bx+by*by+bz*bz+1e-9f; float dr=p[7]-p[6]; float L=sqrtf(bb); float sl=cl(dr/L,-.95f,.95f); float cs=sqrtf(1-sl*sl);
    for(int i=0;i<n;i++){float ax=xx[i]-p[0],ay=yy[i]-p[1],az=zz[i]-p[2]; float t=(ax*bx+ay*by+az*bz)/bb; float px=ax-bx*t,py=ay-by*t,pz=az-bz*t; float h=sqrtf(px*px+py*py+pz*pz+1e-12f); float u=cl(t+h*sl/(cs*L),0,1); float qx=ax-bx*u,qy=ay-by*u,qz=az-bz*u; d[i]=sqrtf(qx*qx+qy*qy+qz*qz+1e-12f)-(p[6]+dr*u);} break;}
  case 1:{ // ellipsoid c(0..2) r(3..5) in local frame
    float ix=1/p[3],iy=1/p[4],iz=1/p[5];
    for(int i=0;i<n;i++){float ax=xx[i]-p[0],ay=yy[i]-p[1],az=zz[i]-p[2]; float a=ax*ix,b=ay*iy,c=az*iz; float k0=sqrtf(a*a+b*b+c*c+1e-12f); a*=ix;b*=iy;c*=iz; float k1=sqrtf(a*a+b*b+c*c+1e-12f); d[i]=k0*(k0-1)/k1;} break;}
  case 2:{ // plane n(0..2) d
    for(int i=0;i<n;i++) d[i]=xx[i]*p[0]+yy[i]*p[1]+zz[i]*p[2]-p[3]; break;}
  case 3:{ // rounded box c h r
    for(int i=0;i<n;i++){float ax=fabsf(xx[i]-p[0])-p[3]+p[6],ay=fabsf(yy[i]-p[1])-p[4]+p[6],az=fabsf(zz[i]-p[2])-p[5]+p[6]; float mx=ax>0?ax:0,my=ay>0?ay:0,mz=az>0?az:0; float in=ax>ay?ax:ay; in=in>az?in:az; in=in<0?in:0; d[i]=sqrtf(mx*mx+my*my+mz*mz+1e-12f)+in-p[6];} break;}
  case 4:{ // superellipsoid-ish: box-blend ellipsoid, power p[6]
    float e=p[6];
    for(int i=0;i<n;i++){float a=fabsf(xx[i]-p[0])/p[3],b=fabsf(yy[i]-p[1])/p[4],c=fabsf(zz[i]-p[2])/p[5]; float s=powf(powf(a,e)+powf(b,e)+powf(c,e)+1e-9f,1/e); float m=p[3]<p[4]?p[3]:p[4]; m=m<p[5]?m:p[5]; d[i]=(s-1)*m;} break;}
  }
  if(q->xf&&q->s!=1.f) for(int i=0;i<n;i++) d[i]*=q->s;
}
static inline float smin(float a,float b,float k){float h=k-fabsf(a-b); h=h>0?h/k:0; return (a<b?a:b)-h*h*k*.25f;}
void eval(const Ins*pr,int np,int n,const float*X,const float*Y,const float*Z,float*out){
  for(int s=0;s<n;s+=NB){int m=n-s<NB?n-s:NB; float R[NR][NB]; for(int r=0;r<NR;r++)for(int i=0;i<m;i++)R[r][i]=1e3f; float d[NB];
    for(int j=0;j<np;j++){const Ins*q=pr+j; float*A=R[q->reg]; 
      if(q->type==100) memcpy(d,R[q->src],sizeof(float)*m);
      else if(q->type==101){float a=q->p[0]; for(int i=0;i<m;i++)A[i]+=a; continue;}
      else if(q->type==102){float a=q->p[0]; for(int i=0;i<m;i++)A[i]=fabsf(A[i])-a; continue;}
      else prim(q,m,X+s,Y+s,Z+s,d);
      float k=q->k;
      switch(q->op){case 0: memcpy(A,d,sizeof(float)*m);break;
        case 1: for(int i=0;i<m;i++)A[i]=A[i]<d[i]?A[i]:d[i];break;
        case 2: for(int i=0;i<m;i++)A[i]=smin(A[i],d[i],k);break;
        case 3: for(int i=0;i<m;i++){float e=-d[i];A[i]=A[i]>e?A[i]:e;}break;
        case 4: for(int i=0;i<m;i++)A[i]=-smin(-A[i],d[i],k);break;
        case 5: for(int i=0;i<m;i++)A[i]=A[i]>d[i]?A[i]:d[i];break;
        case 6: for(int i=0;i<m;i++)A[i]=-smin(-A[i],-d[i],k);break;
      }}
    memcpy(out+s,R[0],sizeof(float)*m);}
}
int insize(){return sizeof(Ins);}
