// the tablecloth trick: small-step XPBD cloth, dragged from under the things standing on it
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float f; typedef struct {f x,y,z;} V;
#define NX 111
#define NY 301
#define H .012f
static V p[NX*NY],q[NX*NY],v[NX*NY]; static f w[NX*NY]; static f press[NX*NY];
#ifndef LIFT
#define LIFT .14f
#endif
#ifndef HA
#define HA .36f
#define HB .60f
#endif
#ifndef LAG
#define LAG .04f
#endif
#ifndef MUP
#define MUP .8f
#endif
#ifndef BD
#define BD 6.f
#endif
#ifndef VS
#define VS .05f
#endif
#define I(i,j) ((j)*NX+(i))
typedef struct {f x,y,r,hx,hy;} Ob; static Ob ob[32]; static int no=0;
static inline void con(int a,int b,f L,f k){ f dx=q[b].x-q[a].x,dy=q[b].y-q[a].y,dz=q[b].z-q[a].z; f d=sqrtf(dx*dx+dy*dy+dz*dz); f W=w[a]+w[b]; if(W==0||d<1e-9f)return; f s=(d-L)/d/(W+k); q[a].x+=dx*s*w[a];q[a].y+=dy*s*w[a];q[a].z+=dz*s*w[a];q[b].x-=dx*s*w[b];q[b].y-=dy*s*w[b];q[b].z-=dz*s*w[b]; }
static f R(f a,f b,f x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
int main(int c,char**a){
  FILE*g=fopen(a[1],"r"); while(no<32&&fscanf(g,"%f %f %f %f %f",&ob[no].x,&ob[no].y,&ob[no].r,&ob[no].hx,&ob[no].hy)==5)no++; fclose(g); FILE*o=fopen(a[2],"wb"); int FR=atoi(a[3]); f T=atof(a[4]); f y0=.62f; int st=2; 
  srand(3); for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){int k=I(i,j);p[k]=(V){(i-(NX-1)*.5f)*H,y0-j*H,.0008f+.0008f*sinf(i*.31f+j*.17f)*sinf(j*.23f-i*.11f)};v[k]=(V){0,0,0};w[k]=1;}
  f dt=1.f/4800; static V u[NX*NY]; int N=(int)(T/dt+.5f),out=0; int hj=NY-1; int hands[2]={(int)(NX*HA),(int)(NX*HB)};
  for(int n=0;n<=N;n++){ f t=n*dt; if(n*(FR-1)>=out*N){ for(int j=0;j<NY;j+=st)for(int i=0;i<NX;i+=st)fwrite(&p[I(i,j)],4,3,o); out++; }
    // two hands: take up the slack, then one fast pull
    f A=24.f,t0=.10f,vm=4.4f,tv=t0+vm/A; f s=.012f*R(0,t0,t); if(t>t0)s+=t<tv?.5f*A*(t-t0)*(t-t0):.5f*A*(tv-t0)*(tv-t0)+vm*(t-tv); f s2h; { f tt=t+LAG; f a=.012f*R(0,t0,tt); if(tt>t0)a+=tt<tv?.5f*A*(tt-t0)*(tt-t0):.5f*A*(tv-t0)*(tv-t0)+vm*(tt-tv); s2h=a-(.012f*R(0,t0,LAG)+(LAG>t0?.5f*A*(LAG-t0)*(LAG-t0):0))*(1.f-R(0,.3f,t)); } f lift=LIFT*(R(.0f,.10f,t)-.55f*R(.12f,.26f,t));
    for(int k=0;k<NX*NY;k++){ f ax=0,az=-9.81f; f sp=sqrtf(v[k].x*v[k].x+v[k].y*v[k].y+v[k].z*v[k].z); f dr=1.f-dt*(.8f+.5f*sp); v[k].x*=dr;v[k].y*=dr;v[k].z=v[k].z*(1.f-dt*(2.2f))+az*dt; q[k].x=p[k].x+v[k].x*dt;q[k].y=p[k].y+v[k].y*dt;q[k].z=p[k].z+v[k].z*dt; }
    for(int h=0;h<2;h++)for(int d=-4;d<=4;d++)for(int e=0;e<3;e++){int k=I(hands[h]+d,hj-e);w[k]=0;q[k].x=(hands[h]+d-(NX-1)*.5f)*H*(1.f-.10f*R(0,.2f,t));q[k].y=y0-(hj-e)*H-(h?s:s2h);q[k].z=lift+.012f*cosf(d*.8f)*R(0,.05f,t);}
    // stretch, shear, bend; order swept both ways
    for(int it=0;it<3;it++){int rev=(n+it)&1; for(int jj=0;jj<NY;jj++){int j=rev?NY-1-jj:jj; for(int i=0;i<NX;i++){int k=I(i,j); if(i+1<NX)con(k,k+1,H,.02f); if(j+1<NY){con(k,k+NX,H,.02f); if(i+1<NX){con(k,k+NX+1,H*1.41421f,.9f);con(k+1,k+NX,H*1.41421f,.9f);}} if(i+2<NX)con(k,k+2,H*2,BD); if(j+2<NY)con(k,k+2*NX,H*2,BD); if(i+5<NX)con(k,k+5,H*5,BD*6); if(j+5<NY)con(k,k+5*NX,H*5,BD*6); }}}
    for(int k=0;k<NX*NY;k++){ // table with friction, and the weight of whatever stands here
      f mu=.32f; f x=q[k].x,y=q[k].y; int inT=fabsf(x)<.665f&&y<.625f; f pr=0; for(int b=0;b<no;b++){f d; if(ob[b].r>0)d=hypotf(x-ob[b].x,y-ob[b].y)-ob[b].r; else {f ex=fabsf(x-ob[b].x)-ob[b].hx,ey=fabsf(y-ob[b].y)-ob[b].hy; d=ex>ey?ex:ey;} if(d<.006f)pr=1;}
      if(pr){ if(q[k].z>.0004f)q[k].z=.0004f; mu=MUP; }
      /*WALL*/ if(q[k].z<.05f&&fabsf(q[k].x)>.6625f&&fabsf(p[k].x)<.70f)q[k].x=q[k].x>0?.6625f:-.6625f;
      if(inT&&q[k].z<0){ f pen=-q[k].z; q[k].z=0; f dx=q[k].x-p[k].x,dy=q[k].y-p[k].y,d=hypotf(dx,dy); f m=mu*(pen+(pr?2.5e-6f:0)); if(d>1e-12f){f s2=m>=d?1:m/d; if(w[k]>0){q[k].x-=dx*s2;q[k].y-=dy*s2;}} }
      v[k].x=(q[k].x-p[k].x)/dt;v[k].y=(q[k].y-p[k].y)/dt;v[k].z=(q[k].z-p[k].z)/dt; p[k]=q[k]; }
    { f b=VS; for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){int k=I(i,j);f sx=0,sy=0,sz=0;int m=0; if(i){sx+=v[k-1].x;sy+=v[k-1].y;sz+=v[k-1].z;m++;} if(i+1<NX){sx+=v[k+1].x;sy+=v[k+1].y;sz+=v[k+1].z;m++;} if(j){sx+=v[k-NX].x;sy+=v[k-NX].y;sz+=v[k-NX].z;m++;} if(j+1<NY){sx+=v[k+NX].x;sy+=v[k+NX].y;sz+=v[k+NX].z;m++;} u[k]=(V){v[k].x+b*(sx/m-v[k].x),v[k].y+b*(sy/m-v[k].y),v[k].z+b*(sz/m-v[k].z)};} memcpy(v,u,sizeof v);} 
  }
  fclose(o); printf("frames %d grid %d %d\n",out,(NX+st-1)/st,(NY+st-1)/st); return 0; }
