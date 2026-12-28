// a field of altocumulus: density from a painted layout, eroded by noise, lit by marching towards the sun
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
#define DW 1512
#define DH 756
#define NZ 48
typedef float f; typedef unsigned u32;
static f *G; static f *P; int GW=2048,GH=768;
static inline u32 h3(int x,int y,int z,u32 s){u32 h=(u32)x*374761393u+(u32)y*668265263u+(u32)z*2147483647u*3u+s*1274126177u; h=(h^(h>>13))*1274126177u; h^=h>>16; h*=2246822519u; return h^(h>>13);}
static inline f fade(f t){return t*t*t*(t*(t*6-15)+10);} static inline f lp(f a,f b,f t){return a+(b-a)*t;} static inline f cl(f x,f a,f b){return x<a?a:x>b?b:x;} static inline f ss(f a,f b,f x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline int md(int a,int n){a%=n;return a<0?a+n:a;}
static inline f gr(u32 h,f x,f y,f z){static const f g[16][3]={{1,1,0},{-1,1,0},{1,-1,0},{-1,-1,0},{1,0,1},{-1,0,1},{1,0,-1},{-1,0,-1},{0,1,1},{0,-1,1},{0,1,-1},{0,-1,-1},{1,1,0},{-1,1,0},{0,-1,1},{0,-1,-1}}; const f*q=g[h&15]; return q[0]*x+q[1]*y+q[2]*z;}
// gradient noise, periodic in x with n cells
static inline f gn(f x,f y,f z,int n,u32 s){int X=(int)floorf(x),Y=(int)floorf(y),Z=(int)floorf(z);x-=X;y-=Y;z-=Z;f u=fade(x),v=fade(y),w=fade(z);int x0=md(X,n),x1=x0+1==n?0:x0+1;
 return lp(lp(lp(gr(h3(x0,Y,Z,s),x,y,z),gr(h3(x1,Y,Z,s),x-1,y,z),u),lp(gr(h3(x0,Y+1,Z,s),x,y-1,z),gr(h3(x1,Y+1,Z,s),x-1,y-1,z),u),v),lp(lp(gr(h3(x0,Y,Z+1,s),x,y,z-1),gr(h3(x1,Y,Z+1,s),x-1,y,z-1),u),lp(gr(h3(x0,Y+1,Z+1,s),x,y-1,z-1),gr(h3(x1,Y+1,Z+1,s),x-1,y-1,z-1),u),v),w);}
static f wor(f x,f y,f z,int n,u32 s){int X=(int)floorf(x),Y=(int)floorf(y),Z=(int)floorf(z);x-=X;y-=Y;z-=Z;f b=9;for(int k=-1;k<2;k++)for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){u32 h=h3(md(X+i,n),Y+j,Z+k,s);f a=i+(h&1023)/1023.f-x,c=j+((h>>10)&1023)/1023.f-y,d=k+((h>>20)&1023)/1023.f-z;f q=a*a+c*c+d*d;if(q<b)b=q;}return sqrtf(b);}
static inline f guide(f x,f y){x=x/DW*GW-.5f;y=y/DH*GH-.5f;int X=(int)floorf(x),Y=(int)floorf(y);x-=X;y-=Y;int x0=md(X,GW),x1=md(X+1,GW),y0=Y<0?0:Y>GH-1?GH-1:Y,y1=Y+1<0?0:Y+1>GH-1?GH-1:Y+1;return lp(lp(G[y0*GW+x0],G[y0*GW+x1],x),lp(G[y1*GW+x0],G[y1*GW+x1],x),y);}
// scales must divide the width so the field repeats
#define SC(n) ((f)(n)/DW)
static inline f lowp(f x,f y,f z){ // z in units, 0 = middle of the layer
  x-=floorf(x/DW)*DW; int X=(int)x,Y=(int)floorf(y),Z; f zz=z+NZ*.5f-.5f; if(Y<0||Y>=DH-1||zz<0||zz>=NZ-1)return -1; Z=(int)zz; f a=x-X,b=y-Y,c=zz-Z; int X1=X+1==DW?0:X+1; const f*p=P+((size_t)Z*DH+Y)*DW,*q=p+DW,*r=p+(size_t)DH*DW,*s=r+DW;
  return lp(lp(lp(p[X],p[X1],a),lp(q[X],q[X1],a),b),lp(lp(r[X],r[X1],a),lp(s[X],s[X1],a),b),c);}
static inline f fine(f x,f y,f z,int oct){ // small ragged structure
  f e=.52f*gn(x*SC(216),y*SC(216),z*SC(216),216,11); if(oct>1)e+=.30f*gn(x*SC(468),y*SC(468),z*SC(468)+3.1f,468,12); if(oct>2)e+=.21f*gn(x*SC(1010),y*SC(1010),z*SC(1010)+1.7f,1010,13); if(oct>3)e+=.16f*gn(x*SC(2180),y*SC(2180),z*SC(2180)+.7f,2180,14); return e;}
static f RAMP=1.1f;
static inline f fb(f x,f y,u32 s,int o){f a=.5f,e=0;for(int i=0;i<o;i++){e+=a*gn(x,y,.37f+i*1.7f,1<<20,s+i);x=x*2.03f+11.3f;y=y*2.03f+5.1f;a*=.52f;}return e;}
static f veil1(f x,f y){ const f C=.898f,Sn=.440f; f wx=26*fb(x/230,y/230,51,3),wy=26*fb(x/230,y/230,57,3); x+=wx;y+=wy; f u=x*C-y*Sn,w=x*Sn+y*C; f patch=ss(-.10f,.34f,fb(x/330+3.1f,y/250,61,3)); f b=fb(u/170,w/26,65,4); f fi=fb(u/120+2.f*b,w/8.5f,71,3); f a=ss(-.12f,.60f,b+.34f*fi); return a*patch*(.75f+.4f*ss(-.3f,.5f,fi)); }
static f veil(f x,f y){ const f B=240; f a=veil1(x,y); if(x<B){f t=ss(0,1,x/B);a=lp(veil1(x+DW,y),a,t);} return a; }
int main(int c,char**v){
  if(getenv("RAMP"))RAMP=atof(getenv("RAMP"));
  int W=atoi(v[1]),H=W/2; f amp=c>2?atof(v[2]):.42f, sig=c>3?atof(v[3]):.34f, puff=c>4?atof(v[4]):.55f, gain=c>5?atof(v[5]):1.f; const char*out=c>6?v[6]:"cloud.f32";
  G=malloc(sizeof(f)*GW*GH); FILE*h=fopen("guide_s.f32","rb"); fread(G,4,GW*GH,h); fclose(h); P=malloc(sizeof(f)*(size_t)DW*DH*NZ);
  #pragma omp parallel for schedule(dynamic,8) collapse(2)
  for(int k=0;k<NZ;k++)for(int j=0;j<DH;j++){f z=k-NZ*.5f+.5f,y=j; for(int i=0;i<DW;i++){f x=i; f wx=7*gn(x*SC(42),y*SC(42),1.3f,42,21)+2.6f*gn(x*SC(126),y*SC(126),4.3f,126,23),wy=7*gn(x*SC(42),y*SC(42),7.7f,42,22)+2.6f*gn(x*SC(126),y*SC(126),9.3f,126,24);
    f g=guide(x+wx*.6f,y+wy*.6f)*gain; if(g<.004f){P[((size_t)k*DH+j)*DW+i]=-1;continue;}
    f per=1; f a=wor((x+wx)*SC(112),(y+wy)*SC(112)*1.12f,z*SC(112)*1.1f,112,31), b=wor((x+wx*.7f)*SC(238),(y+wy*.7f)*SC(238)*1.1f,z*SC(238),238,32); f pf=(.62f-a)*.72f+(.60f-b)*.28f;
    f zt=5.f+17.f*g; f q=z/zt; f gs=ss(.02f,.55f,g); P[((size_t)k*DH+j)*DW+i]=g*.95f-.36f+pf*puff*2.f*(.25f+.75f*gs)*ss(.0f,.22f,g)-(1-ss(0.f,.16f,g))*.6f-q*q*.45f; (void)per; }}
  f*O=malloc(sizeof(f)*(size_t)W*H*3); f s=(f)DW/W; f L[2][3]={{-.72f,-.42f,-.55f},{.72f,-.42f,-.55f}};
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){f x=(i+.5f)*s,y=(j+.5f)*s; f*o=O+((size_t)j*W+i)*3; o[0]=o[1]=o[2]=0; f vl=getenv("VEIL")?atof(getenv("VEIL"))*veil(x,y)*ss(0,140,y)*ss(DH,DH-330,y):0; o[0]=vl;o[1]=o[2]=.86f; if(guide(x,y)<.002f&&guide(x+8,y)<.002f&&guide(x-8,y)<.002f&&guide(x,y+8)<.002f&&guide(x,y-8)<.002f)continue;
    f jt=((h3(i,j,0,77)&1023)/1023.f); f T=1,S[2]={0,0}; f wx=2.2f*gn(x*SC(180),y*SC(180),2.3f,180,41),wy=2.2f*gn(x*SC(180),y*SC(180),6.1f,180,42);
    f dz=.8f; for(f z=-NZ*.5f+1+jt*dz;z<NZ*.5f-1;z+=dz){ f p=lowp(x,y,z); if(p<-amp*.8f){continue;} p+=amp*fine(x+wx,y+wy,z,4); if(p<=0)continue; f d=sig*cl(p*RAMP,0,1);
      f up=0; {f st=1.6f,t=0;for(int n=0;n<5;n++){t+=st;f e=lowp(x,y-t,z-t*.2f)+amp*.3f;up+=cl(e*RAMP,0,1)*st;st*=1.35f;}} f amb=expf(-up*sig*.42f);
      for(int k=0;k<2;k++){ f tau=0,st=.9f,t=.45f; for(int n=0;n<10;n++){f X=x+L[k][0]*t,Y=y+L[k][1]*t,Z=z+L[k][2]*t; f e=lowp(X,Y,Z); if(e>-amp*.6f){ if(n<4)e+=amp*fine(X+wx,Y+wy,Z,2); if(e>0)tau+=sig*cl(e*RAMP,0,1)*st;} t+=st*.5f; st*=1.32f; t+=st*.5f; }
        f sun=.60f*expf(-tau)+.28f*expf(-tau*.42f)+.12f*expf(-tau*.14f); f a=1-expf(-d*dz); S[k]+=T*a*(sun*.80f+amb*.20f); }
      T*=expf(-d*dz); if(T<.004f)break; }
    f a=1-T; o[0]=a+(1-a)*vl; if(o[0]>1e-4f){o[1]=(S[0]+(1-a)*vl*.86f)/o[0];o[2]=(S[1]+(1-a)*vl*.86f)/o[0];} }
  h=fopen(out,"wb"); fwrite(O,4,(size_t)W*H*3,h); fclose(h); return 0; }
