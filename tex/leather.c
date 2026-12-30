// full grain hide, 160 x 160 mm: soft domes between creases of uneven depth, finer creases inside them, folds and pores. 8 bit relief.
// gcc -O3 -march=native -ffast-math leather.c -lm   (run in tex/, then python3 pack.py)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 2048
#define TAU 6.28318530718f
static float H[N][N],Q[N][N],V[N][N],A1[N][N],A2[N][N],B1[N][N],B2[N][N],F[N][N],P[N][N];
static unsigned long long s0=0xD1B54A32D192ED03ULL; static inline float R(){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (float)((s0>>40)&0xffffff)/16777216.f;}
static float G(){float a=0;for(int i=0;i<6;i++)a+=R();return (a-3.f)*1.4142f;}
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
static inline unsigned hh(unsigned a,unsigned b,unsigned c){unsigned n=a*374761393u+b*668265263u+c*1274126177u;n=(n^(n>>13))*1274126177u;return n^(n>>16);} static inline float h1(unsigned a,unsigned b,unsigned c){return (hh(a,b,c)&0xffffff)/16777215.f;}
static void blur2(float(*A)[N],float(*O)[N],float sx,float sy){for(int p=0;p<2;p++){float sg=p?sy:sx;int r=(int)(sg*3+1);float*k=malloc(sizeof(float)*(r+1)),w=0;for(int i=0;i<=r;i++){k[i]=expf(-i*i/(2*sg*sg));w+=i?2*k[i]:k[i];}for(int i=0;i<=r;i++)k[i]/=w;
  if(!p)for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=A[y][x]*k[0];for(int i=1;i<=r;i++)a+=k[i]*(A[y][(x+i)&(N-1)]+A[y][(x-i)&(N-1)]);Q[y][x]=a;}
  else for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=Q[y][x]*k[0];for(int i=1;i<=r;i++)a+=k[i]*(Q[(y+i)&(N-1)][x]+Q[(y-i)&(N-1)][x]);O[y][x]=a;} free(k);}}
static void noise(float(*O)[N],float sx,float sy){for(int y=0;y<N;y++)for(int x=0;x<N;x++)V[y][x]=G();blur2(V,O,sx,sy);double v=0;for(int y=0;y<N;y++)for(int x=0;x<N;x++)v+=O[y][x]*O[y][x];v=sqrt(v/((double)N*N));for(int y=0;y<N;y++)for(int x=0;x<N;x++)O[y][x]/=v;}
// returns the depth of the nearest crease; every pair of cells keeps its own depth
static float cells(float X,float Y,int g,unsigned sd,float an,float*dome){ int gx=(int)floorf(X),gy=(int)floorf(Y); float a=9,b=9; unsigned ia=0,ib=0; for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){ unsigned u=((gx+i)%g+g)%g,v=((gy+j)%g+g)%g; float dx=gx+i+.08f+.84f*h1(u,v,sd)-X,dy=(gy+j+.08f+.84f*h1(u,v,sd+1)-Y)*an,d=dx*dx+dy*dy; unsigned id=v*g+u; if(d<a){b=a;ib=ia;a=d;ia=id;}else if(d<b){b=d;ib=id;} }
  a=sqrtf(a);b=sqrtf(b); float e=b-a; unsigned lo=ia<ib?ia:ib,hi=ia<ib?ib:ia; float w=h1(lo,hi,sd+7); w=.22f+.78f*w*w; *dome=(1-a*.55f)*(.80f+.35f*h1(ia,5,sd+3)); return w*expf(-e*e*70.f*(1.4f-.8f*w)); }
int main(){ noise(A1,52,52);noise(A2,52,52);noise(B1,13,13);noise(B2,13,13); const int g1=88,g2=214; const float c1=(float)N/g1,c2=(float)N/g2;
  for(int y=0;y<N;y++)for(int x=0;x<N;x++){ float wx=A1[y][x]*6.5f+B1[y][x]*2.6f,wy=A2[y][x]*6.5f+B2[y][x]*2.6f,d1,d2; float k1=cells((x+wx)/c1,(y+wy)/c1,g1,11,1.22f,&d1),k2=cells((x+wx*.8f)/c2,(y+wy*.8f)/c2,g2,31,1.10f,&d2); H[y][x]=.62f*d1-1.05f*k1+.17f*d2-.30f*k2*(.45f+.55f*ss(-.4f,1.1f,B1[y][x])); }
  noise(F,85,20); for(int y=0;y<N;y++)for(int x=0;x<N;x++){float r=1-fabsf(F[y][x])*1.7f; H[y][x]-=.34f*(r>0?r*r:0);} noise(F,24,95); for(int y=0;y<N;y++)for(int x=0;x<N;x++){float r=1-fabsf(F[y][x])*2.2f; H[y][x]-=.20f*(r>0?r*r:0);}
  for(int k=0;k<30000;k++){ int x=(int)(R()*N),y=(int)(R()*N); if(H[y][x]>.35f&&R()<.7f)continue; float v=.25f+.5f*R(),w=.9f+.7f*R(); for(int j=-3;j<=3;j++)for(int i=-3;i<=3;i++){float q=v*expf(-(i*i+j*j)/(w*w));float*p=&P[(y+j)&(N-1)][(x+i)&(N-1)];if(q>*p)*p=q;} }
  noise(F,1.1f,1.1f); for(int y=0;y<N;y++)for(int x=0;x<N;x++)H[y][x]+=-.42f*P[y][x]+.028f*F[y][x]; blur2(H,H,.95f,.95f);
  double m=0,v=0; for(int y=0;y<N;y++)for(int x=0;x<N;x++)m+=H[y][x]; m/=(double)N*N; for(int y=0;y<N;y++)for(int x=0;x<N;x++)v+=(H[y][x]-m)*(H[y][x]-m); v=sqrt(v/((double)N*N)); unsigned char*o=malloc(N*N); for(int y=0;y<N;y++)for(int x=0;x<N;x++){float h=.60f+.165f*(H[y][x]-m)/v;h=h<0?0:h>1?1:h;o[y*N+x]=(unsigned char)(h*255+.5f);} FILE*f=fopen("tiles/leather_h.raw","wb");fwrite(o,1,N*N,f);fclose(f);return 0; }
