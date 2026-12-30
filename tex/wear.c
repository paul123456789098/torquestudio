// what years of hands do to lacquer, brass and glass, 200 x 200 mm. Three 8 bit maps: hairline scratches, smears with fingerprints, dust with lint.
// gcc -O3 -march=native -ffast-math wear.c -lm   (run in tex/, then python3 pack.py)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 2048
#define TAU 6.28318530718f
static float S[N][N],M[N][N],D[N][N],Q[N][N],V[N][N],U[N][N];
static unsigned long long s0=0x9E3779B97F4A7C15ULL; static inline float R(){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (float)((s0>>40)&0xffffff)/16777216.f;}
static float G(){float a=0;for(int i=0;i<6;i++)a+=R();return (a-3.f)*1.4142f;}
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
static inline void dot_(float(*A)[N],float x,float y,float w,float v,int mx){int r=(int)(w*2.2f)+1,X=(int)floorf(x),Y=(int)floorf(y);for(int j=-r;j<=r+1;j++)for(int i=-r;i<=r+1;i++){float dx=X+i-x,dy=Y+j-y,q=v*expf(-(dx*dx+dy*dy)/(w*w));float*p=&A[(Y+j)&(N-1)][(X+i)&(N-1)];if(mx){if(q>*p)*p=q;}else *p+=q;}}
static void blur(float(*A)[N],float(*O)[N],float sg){int r=(int)(sg*3+1);float*k=malloc(sizeof(float)*(r+1)),w=0;for(int i=0;i<=r;i++){k[i]=expf(-i*i/(2*sg*sg));w+=i?2*k[i]:k[i];}for(int i=0;i<=r;i++)k[i]/=w;
  for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=A[y][x]*k[0];for(int i=1;i<=r;i++)a+=k[i]*(A[y][(x+i)&(N-1)]+A[y][(x-i)&(N-1)]);Q[y][x]=a;}
  for(int y=0;y<N;y++)for(int x=0;x<N;x++){float a=Q[y][x]*k[0];for(int i=1;i<=r;i++)a+=k[i]*(Q[(y+i)&(N-1)][x]+Q[(y-i)&(N-1)][x]);O[y][x]=a;} free(k);}
static void noise(float(*O)[N],float sg){for(int y=0;y<N;y++)for(int x=0;x<N;x++)V[y][x]=G();blur(V,O,sg);double m=0,v=0;for(int y=0;y<N;y++)for(int x=0;x<N;x++)m+=O[y][x];m/=(double)N*N;for(int y=0;y<N;y++)for(int x=0;x<N;x++)v+=(O[y][x]-m)*(O[y][x]-m);v=sqrt(v/((double)N*N));for(int y=0;y<N;y++)for(int x=0;x<N;x++)O[y][x]=(O[y][x]-m)/v;}
static void line(float x,float y,float a,float L,float cv,float w,float v){int n=(int)(L/.45f);float br=R()*TAU;for(int i=0;i<n;i++){float t=(float)i/n;float f=v*ss(0,.12f,t)*ss(1,.80f,t)*(.72f+.28f*sinf(br+t*17.f));x+=cosf(a)*.45f;y+=sinf(a)*.45f;a+=cv;dot_(S,x,y,w,f,1);}}
// one finger: ridges follow a loop, half a millimetre apart, broken by dry skin and uneven pressure. W1 bends them, W2 is where the skin did not touch
static float W1[N][N],W2[N][N],W3[N][N];
static void finger(float cx,float cy,float an,float str){ const float pm=N/200.f; float rx=7.0f*pm*(1+G()*.07f),ry=9.8f*pm*(1+G()*.08f),ca=cosf(an),sa=sinf(an),h=(R()<.5f?1:-1)*(.25f+.5f*R()),pr=(.50f+.07f*R())*pm; int r=(int)(ry*1.35f); float n1=R()*TAU,sx=G()*.30f,sy=G()*.30f,slide=G()*.5f;
  for(int j=-r;j<=r;j++)for(int i=-r;i<=r;i++){ int py=((int)cy+j)&(N-1),px=((int)cx+i)&(N-1); float w1=W1[py][px],w2=W2[py][px],w3=W3[py][px]; float u=(ca*i+sa*j)/rx,v=(-sa*i+ca*j)/ry,e=u*u+v*v+.16f*w2; if(e>1.5f)continue;
    float X=u*rx+w1*3.1f,Y=v*ry+w2*4.2f; float y1=Y-.10f*ry,x1=X-h*(y1<0?0:y1)*.6f-h*3.f; float d=y1<0?sqrtf(x1*x1+y1*y1*(1.1f+.35f*sinf(n1))+9.f):sqrtf(x1*x1+9.f); d+=.0045f*Y*Y*sinf(n1)+1.6f*w1; float rd=.5f+.5f*cosf(TAU*d/pr);
    float cut=.42f+.20f*w3; rd=ss(cut-.22f,cut+.34f,rd); rd*=ss(-1.5f,-.2f,w3)*.55f+.45f; // pores and breaks along the ridge
    float press=ss(1.35f,.25f,(u-sx)*(u-sx)+(v-sy)*(v-sy)+.30f*w2); float edge=ss(1.28f,.70f,e); float*p=&M[py][px]; float q=str*edge*press*(.88f*rd+.14f+.05f*slide); if(q>*p)*p=*p*.25f+q*.75f; } }
int main(){ const float pm=N/200.f;
  // hairlines: thousands of faint ones, a few that catch the eye
  for(int k=0;k<5200;k++){ float q=R(); line(R()*N,R()*N,R()*TAU,(4+46*R()*R())*pm,G()*.0011f,.62f+.35f*R(),.07f+.55f*q*q*q*q); }
  for(int g=0;g<34;g++){ float x=R()*N,y=R()*N,a=R()*TAU,rad=(18+60*R())*pm; int n=26+(int)(40*R()); for(int k=0;k<n;k++){ float o=G()*7*pm,l=(14+38*R())*pm; line(x-sinf(a)*o+G()*9*pm*cosf(a),y+cosf(a)*o+G()*9*pm*sinf(a),a+G()*.05f,l,.45f/rad,.6f,.10f+.24f*R()*R()); } } // a cloth going round
  for(int k=0;k<420;k++){ float x=R()*N,y=R()*N,a=R()*TAU; line(x,y,a,(.6f+2.6f*R())*pm,G()*.01f,.8f+.5f*R(),.35f+.5f*R()); }
  // smears
  noise(U,95); noise(W1,34); noise(W2,13); for(int y=0;y<N;y++)for(int x=0;x<N;x++){float q=.55f*U[y][x]+.35f*W1[y][x]+.20f*W2[y][x];M[y][x]=.13f*ss(-.6f,2.2f,q);} noise(W1,24); noise(W2,46); noise(W3,1.7f);
  for(int g=0;g<9;g++){ float x=R()*N,y=R()*N,a=R()*TAU,cv=G()*.0009f; int n=(int)((40+70*R())*pm); float w=(4+7*R())*pm; float lanes[64]; for(int i=0;i<64;i++)lanes[i]=R(); for(int i=0;i<n;i+=1){ float t=(float)i/n,f=ss(0,.10f,t)*ss(1,.55f,t); x+=cosf(a);y+=sinf(a);a+=cv; for(float o=-w;o<w;o+=.7f){ float l=(o/w*.5f+.5f)*62; int li=(int)l; float lv=lanes[li]*(1-(l-li))+lanes[li+1]*(l-li); float q=.17f*f*lv*ss(1,.6f,fabsf(o)/w); int X=((int)floorf(x-sinf(a)*o))&(N-1),Y=((int)floorf(y+cosf(a)*o))&(N-1); if(q>M[Y][X])M[Y][X]=M[Y][X]*.4f+q*.6f; } } }
  float P[9][4]={{.17f,.21f,.5f,.95f},{.245f,.185f,.62f,.80f},{.32f,.20f,.75f,.62f},{.63f,.34f,-1.1f,.85f},{.70f,.40f,-.95f,.6f},{.40f,.70f,2.3f,.9f},{.84f,.80f,.2f,.55f},{.10f,.86f,1.2f,.6f},{.55f,.93f,-.4f,.42f}}; for(int i=0;i<9;i++)finger(P[i][0]*N,P[i][1]*N,P[i][2],P[i][3]);
  // dust and lint
  noise(U,120); for(int k=0;k<9000;k++){ float x=R()*N,y=R()*N; if(R()>.35f+.3f*U[(int)y][(int)x])continue; float q=R(); dot_(D,x,y,.50f+.75f*q*q*q,.35f+.65f*R(),1); }
  for(int k=0;k<210;k++){ float x=R()*N,y=R()*N,a=R()*TAU,cv=G()*.045f,L=(.6f+3.4f*R()*R())*pm,v=.35f+.5f*R(); int n=(int)(L/.4f); for(int i=0;i<n;i++){ a+=cv*.4f+G()*.03f; x+=cosf(a)*.4f;y+=sinf(a)*.4f; dot_(D,x,y,.55f,v,1); } }
  unsigned char*o=malloc(N*N); float(*A[3])[N]={S,M,D}; const char*nm[3]={"wear_s","wear_m","wear_d"}; for(int c=0;c<3;c++){ for(int y=0;y<N;y++)for(int x=0;x<N;x++){float v=A[c][y][x];if(c==0)v=.92f-.86f*v;v=v<0?0:v>1?1:v;o[y*N+x]=(unsigned char)(v*255+.5f);} char f[99];sprintf(f,"tiles/%s.raw",nm[c]);FILE*h=fopen(f,"wb");fwrite(o,1,N*N,h);fclose(h);} return 0; }
