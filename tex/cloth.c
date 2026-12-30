// casino cloth spun and woven fibre by fibre: 128 x 128 worsted yarns in a 2/2 twill, then a brushed nap over them.
// writes raw 8 bit: relief, and dye times light lost between the fibres.   gcc -O3 -march=native -ffast-math cloth.c -lm   (run in tex/, then python3 pack.py)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 2048
#define Y 128
#define TAU 6.28318530718f
static float Z[N][N],T[N][N],S[N][N],Q[N][N],B1[N][N],B2[N][N];
static unsigned long long s0=88172645463325252ULL; static inline float R(){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (float)((s0>>40)&0xffffff)/16777216.f;}
static float G(){float a=0;for(int i=0;i<6;i++)a+=R();return (a-3.f)*1.4142f;}
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
static inline void splat(float x,float y,float z,float r,float t){int X=(int)floorf(x),Yy=(int)floorf(y);for(int j=-1;j<=2;j++)for(int i=-1;i<=2;i++){float dx=X+i-x,dy=Yy+j-y,d=r*r-dx*dx-dy*dy;if(d<=0)continue;float h=z+sqrtf(d)*.75f;int a=(Yy+j)&(N-1),b=(X+i)&(N-1);if(h>Z[a][b]){Z[a][b]=h;T[a][b]=t;}}}
static void blur(float(*A)[N],float(*O)[N],float sg){int r=(int)(sg*3+1);float k[128],w=0;for(int i=0;i<=r;i++){k[i]=expf(-i*i/(2*sg*sg));w+=i?2*k[i]:k[i];}for(int i=0;i<=r;i++)k[i]/=w;
  #pragma omp parallel for
  for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=A[y][x]*k[0];for(int i=1;i<=r;i++)a+=k[i]*(A[y][(x+i)&(N-1)]+A[y][(x-i)&(N-1)]);Q[y][x]=a;}
  #pragma omp parallel for
  for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=Q[y][x]*k[0];for(int i=1;i<=r;i++)a+=k[i]*(Q[(y+i)&(N-1)][x]+Q[(y-i)&(N-1)][x]);O[y][x]=a;}}
int main(int c,char**v){ const float p=(float)N/Y; const int F=46; float nap=c>1?atof(v[1]):1.f;
  for(int y=0;y<N;y++)for(int x=0;x<N;x++)Z[y][x]=-99;
  for(int d=0;d<2;d++)for(int i=0;i<Y;i++){ // d 0: warp along y, 1: weft along x
    float off=G()*.045f*p,wide=1+G()*.05f,tone=1+G()*.055f,ph=R()*TAU,w1=R()*TAU,w2=R()*TAU; 
    for(int k=0;k<F;k++){ float r=sqrtf(R()),a0=R()*TAU,t=tone*(1+G()*.10f),m1=R()*TAU,m2=R()*TAU; float om=TAU/(p*3.1f)*(d?-1:1);
      for(float s=0;s<N;s+=.6f){ float u=s/p-.5f; int j=(int)floorf(u); float f=u-j; int A=(((i+j)&3)<2),C=(((i+j+1)&3)<2); if(d){A=(((j+i)&3)>=2);C=(((j+1+i)&3)>=2);} float w=ss(.12f,.88f,f); float zc=p*.40f*((A?1:-1)*(1-w)+(C?1:-1)*w);
        float rr=r*(.90f+.14f*sinf(TAU*3*s/N+m1)); float th=a0+om*s+.5f*sinf(TAU*5*s/N+m2)+ph; float side=p*.60f*wide*rr*cosf(th)+off+p*.05f*sinf(TAU*2*s/N+w1)+p*.03f*sinf(TAU*7*s/N+w2); float up=zc+p*.34f*rr*sinf(th); float q=(i+.5f)*p+side; 
        if(d)splat(s,q,up,1.22f,t);else splat(q,s,up,1.22f,t); } } }
  blur(Z,B1,2.2f); // surface the nap lies on
  int M=(int)(56000*nap); for(int k=0;k<M;k++){ float x=R()*N,y=R()*N,a=R()*TAU; if(R()<.55f)a=.9f+G()*.5f; float L=14+52*R()*R(),cv=G()*.045f,lift=p*(.05f+.42f*R()*R()),t=1.04f+G()*.13f; int n=(int)(L/.7f); for(int i=0;i<n;i++){ float q=(float)i/n; a+=cv+G()*.02f; x+=cosf(a)*.7f; y+=sinf(a)*.7f; int X=((int)floorf(x))&(N-1),Yy=((int)floorf(y))&(N-1); splat(x,y,B1[Yy][X]+lift*4*q*(1-q)+p*.02f,.95f,t); } }
  // one tile covers the table many times: no yarn may be brighter than its neighbours all the way across, no patch darker than the rest
  { static float my[N],mx[N],sy[N],sx[N]; memset(my,0,sizeof my); memset(mx,0,sizeof mx); double g=0; for(int y=0;y<N;y++)for(int x=0;x<N;x++){my[y]+=Z[y][x]/N;mx[x]+=Z[y][x]/N;g+=Z[y][x];} g/=(double)N*N; int h=(int)(p/2); for(int i=0;i<N;i++){sy[i]=sx[i]=0;for(int k=-h;k<h;k++){sy[i]+=my[(i+k)&(N-1)]/(2*h);sx[i]+=mx[(i+k)&(N-1)]/(2*h);}} for(int y=0;y<N;y++)for(int x=0;x<N;x++)Z[y][x]-=(sy[y]-g)+(sx[x]-g); blur(Z,B2,26.f); for(int y=0;y<N;y++)for(int x=0;x<N;x++)Z[y][x]-=.8f*(B2[y][x]-g); }
  // light that does not reach the bottom
  blur(Z,B1,3.2f); blur(Z,B2,9.f); double me=0,md=0; for(int y=0;y<N;y++)for(int x=0;x<N;x++)me+=Z[y][x]; me/=(double)N*N; for(int y=0;y<N;y++)for(int x=0;x<N;x++)md+=(Z[y][x]-me)*(Z[y][x]-me); md=sqrt(md/((double)N*N));
  unsigned char*o=malloc(N*N); FILE*f=fopen("tiles/cloth_h.raw","wb"); for(int y=0;y<N;y++)for(int x=0;x<N;x++){float h=.56f+.155f*(Z[y][x]-me)/md;h=h<0?0:h>1?1:h;o[y*N+x]=(unsigned char)(h*255+.5f);} fwrite(o,1,N*N,f);fclose(f);
  double ma=0; for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=(B1[y][x]-Z[y][x])/p,b=(B2[y][x]-Z[y][x])/p; float ao=expf(-1.75f*(a>0?a:0)-1.05f*(b>0?b:0)); S[y][x]=T[y][x]*ao*(1+.10f*(a<0?-a:0)); ma+=S[y][x];} ma/=(double)N*N;
  f=fopen("tiles/cloth_a.raw","wb"); for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=.55f*S[y][x]/ma;a=a<0?0:a>1?1:a;o[y*N+x]=(unsigned char)(a*255+.5f);} fwrite(o,1,N*N,f);fclose(f); printf("sd %f mean %f\n",md,ma); return 0; }
