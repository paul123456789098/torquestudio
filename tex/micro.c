// the small tiles: fibres and pores of the veneer (64 mm), gold leaf (30 mm), powder coat (30 mm), suede (40 mm). 8 bit reliefs.
// gcc -O3 -march=native -ffast-math micro.c -lm   (run in tex/, then python3 pack.py)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define M 2048
#define TAU 6.28318530718f
static float A[M*M],B[M*M],C_[M*M],D[M*M],Q[M*M],V[M*M]; static int N,K;
#define P(a,y,x) a[((y)&K)*N+((x)&K)]
static unsigned long long s0=0xA0761D6478BD642FULL; static inline float R(){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (float)((s0>>40)&0xffffff)/16777216.f;}
static float G(){float a=0;for(int i=0;i<6;i++)a+=R();return (a-3.f)*1.4142f;}
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
static void blur(float*I,float*O,float sx,float sy){for(int p=0;p<2;p++){float sg=p?sy:sx;if(sg<.05f){if(!p)memcpy(Q,I,sizeof(float)*N*N);else memcpy(O,Q,sizeof(float)*N*N);continue;}int r=(int)(sg*3+1);float*k=malloc(sizeof(float)*(r+1)),w=0;for(int i=0;i<=r;i++){k[i]=expf(-i*i/(2*sg*sg));w+=i?2*k[i]:k[i];}for(int i=0;i<=r;i++)k[i]/=w;
  if(!p)for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=P(I,y,x)*k[0];for(int i=1;i<=r;i++)a+=k[i]*(P(I,y,x+i)+P(I,y,x-i));P(Q,y,x)=a;}
  else for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=P(Q,y,x)*k[0];for(int i=1;i<=r;i++)a+=k[i]*(P(Q,y+i,x)+P(Q,y-i,x));P(O,y,x)=a;} free(k);}}
static void norm(float*O){double m=0,v=0;for(int i=0;i<N*N;i++)m+=O[i];m/=(double)N*N;for(int i=0;i<N*N;i++)v+=(O[i]-m)*(O[i]-m);v=sqrt(v/((double)N*N));for(int i=0;i<N*N;i++)O[i]=(O[i]-m)/v;}
static void noise(float*O,float sx,float sy){for(int i=0;i<N*N;i++)V[i]=G();blur(V,O,sx,sy);norm(O);}
static void save(float*H,const char*n,float mid,float amp){norm(H);unsigned char*o=malloc(N*N);for(int i=0;i<N*N;i++){float h=mid+amp*H[i];h=h<0?0:h>1?1:h;o[i]=(unsigned char)(h*255+.5f);}char f[99];sprintf(f,"tiles/%s.raw",n);FILE*F=fopen(f,"wb");fwrite(o,1,N*N,F);fclose(F);free(o);}
static void veneer(){ N=2048;K=N-1; const float pm=N/64.f; float*F=A;
  noise(B,110,.75f);for(int i=0;i<N*N;i++)F[i]=.50f*B[i]; noise(B,46,.55f);for(int i=0;i<N*N;i++)F[i]+=.34f*B[i]; noise(B,260,2.2f);for(int i=0;i<N*N;i++)F[i]+=.42f*B[i]; noise(B,300,7.f);for(int i=0;i<N*N;i++)F[i]+=.30f*B[i]; noise(B,14,.5f);for(int i=0;i<N*N;i++)F[i]+=.16f*B[i];
  noise(C_,400,14.f); memset(D,0,sizeof(D)); // where the vessels sit
  for(int k=0;k<17000;k++){ float cx=R()*N,cy=R()*N; if(R()>.42f+.36f*P(C_,(int)cy,(int)cx))continue; float q=R(),L=(.75f+4.4f*q*q)*pm,w=(.028f+.050f*R())*pm,a=G()*.012f,dep=.45f+.55f*R(); int n=(int)(L*1.4f)+2; float ph=R()*TAU; for(int s=0;s<n;s++){ float t=(float)s/n-.5f,tp=1-powf(fabsf(t*2),3.f); float x=cx+t*L,y=cy+t*L*a+.35f*sinf(t*9+ph); int Y=(int)floorf(y),r=(int)(w*2.6f)+1; for(int j=-r;j<=r+1;j++){ float d=(Y+j-y)/w,v=dep*tp*(.86f+.14f*sinf(s*.31f+ph))*expf(-d*d*1.3f); float*p=&P(D,Y+j,(int)floorf(x)); if(v>*p)*p=v; float e=(d-1.75f); v=-.16f*dep*tp*tp*tp*expf(-e*e*2.2f); if(*p<=0&&v<*p)*p=v; } } }
  unsigned char*o=malloc(N*N); norm(F); for(int i=0;i<N*N;i++){ float v=.56f+.094f*F[i]-.47f*D[i]; v=v<0?0:v>1?1:v; o[i]=(unsigned char)(v*255+.5f);} FILE*f=fopen("tiles/veneer_h.raw","wb");fwrite(o,1,N*N,f);fclose(f);free(o); }
static void foil(){ N=1024;K=N-1; float*H=A; memset(A,0,sizeof(A)); float am=1; for(int o=0;o<5;o++){ float s=26.f/powf(1.9f,o); noise(B,s*1.25f,s*.85f); for(int i=0;i<N*N;i++){float r=1-fabsf(B[i])*1.35f; r=r>0?r*r:0; A[i]+=am*r;} am*=.56f; } noise(B,9,9); for(int i=0;i<N*N;i++)A[i]+=.35f*B[i]; noise(B,1.1f,1.1f); for(int i=0;i<N*N;i++)A[i]+=.10f*B[i];
  for(int k=0;k<900;k++){int x=R()*N,y=R()*N;float w=.7f+1.3f*R()*R(),v=1.3f*R();for(int j=-4;j<=4;j++)for(int i=-4;i<=4;i++)P(A,y+j,x+i)-=v*expf(-(i*i+j*j)/(w*w));} blur(A,A,.6f,.6f); save(H,"foil_h",.55f,.17f); }
static void powder(){ N=1024;K=N-1; noise(A,3.6f,3.6f); noise(B,7.5f,7.5f); noise(C_,1.5f,1.5f); for(int i=0;i<N*N;i++){ float a=A[i]; a=a>0?a:a*.55f; A[i]=a+.55f*B[i]+.16f*C_[i]; } for(int k=0;k<500;k++){int x=R()*N,y=R()*N;float w=1.5f+2.5f*R(),v=2.2f*R();for(int j=-9;j<=9;j++)for(int i=-9;i<=9;i++)P(A,y+j,x+i)+=v*expf(-(i*i+j*j)/(w*w));} save(A,"powder_h",.5f,.16f); }
static void suede(){ N=1024;K=N-1; noise(B,30,30); noise(C_,11,11); for(int i=0;i<N*N;i++)A[i]=.15f; for(int k=0;k<210000;k++){ float x=R()*N,y=R()*N; float a=-.7f+.9f*P(B,(int)y,(int)x)+.4f*P(C_,(int)y,(int)x)+G()*.38f,L=10+30*R(),cv=G()*.03f,top=.5f+1.5f*R()*R()+.22f*P(C_,(int)y,(int)x),t=1; int n=(int)(L/.6f); for(int i=0;i<n;i++){ float q=(float)i/n; a+=cv; x+=cosf(a)*.6f; y+=sinf(a)*.6f; float z=top*(.35f+.65f*q)+t*0; int X=(int)floorf(x),Y=(int)floorf(y); for(int j=0;j<2;j++)for(int l=0;l<2;l++){float dx=X+l-x,dy=Y+j-y,d=1.05f-dx*dx-dy*dy; if(d>0){float h=z+.28f*sqrtf(d); float*p=&P(A,Y+j,X+l); if(h>*p)*p=h;}} } } blur(A,A,.45f,.45f); save(A,"suede_h",.55f,.17f); }
int main(){veneer();foil();powder();suede();return 0;}
