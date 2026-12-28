// chrome balls coming down the stand: every seat back is a round bar, every bar throws the ball a little left or right
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{float x,y,z,vx,vy,vz;int on;float born;} B;
static unsigned s=7; static float rnd(){s=s*1664525u+1013904223u;return (s>>8)/16777216.f;} static float nrm(){float a=0;for(int i=0;i<6;i++)a+=rnd();return (a-3)/.707f;}
// out: frames x n x 4 (x,y,z,alive) ; hits: events (t, ball, row, col)
int sim(int n,const float*init,int frames,float fps,float slow,float R,int rows,float R0,float TR,float RI,float Z0,float SP,int ncol,const float*colx,float g,float rest,float spread,float floorz,float ywall,unsigned seed,float*out,float*ev,int evmax,int collide){
 s=seed; B*b=calloc(n,sizeof(B)); for(int i=0;i<n;i++){b[i]=(B){init[i*7],init[i*7+1],init[i*7+2],init[i*7+3],init[i*7+4],init[i*7+5],0,init[i*7+6]};}
 int ne=0; float dt=1.f/(fps*8); float t=0; int*last=malloc(n*sizeof(int)); memset(last,-1,n*sizeof(int));
 // buckets for ball against ball
 for(int f=0;f<frames;f++){ for(int i=0;i<n;i++){float*o=out+(f*n+i)*4;o[0]=b[i].x;o[1]=b[i].y;o[2]=b[i].z;o[3]=b[i].on;}
  for(int q=0;q<8;q++){ t+=dt; float h=dt*slow; for(int i=0;i<n;i++){B*p=b+i; if(!p->on){if(t>=p->born)p->on=1;else continue;}
    p->vz-=g*h; p->x+=p->vx*h;p->y+=p->vy*h;p->z+=p->vz*h;
    int r0=(int)floorf((p->y-R-R0-.73f)/TR)-1; for(int r=r0;r<r0+5;r++){ if(r<0||r>=rows)continue; float by=R0+r*TR+.725f,bz=Z0+r*RI+.835f,br=.035f; float dy=p->y-by,dz=p->z-bz; float d=sqrtf(dy*dy+dz*dz); if(d<R+br&&d>1e-5){
       // which seat, how far from its middle: the shoulders of the back are round and push sideways
       int c=0;float best=9; int lo=0,hi=ncol-1; while(lo<hi){int m=(lo+hi)/2;if(colx[m]<p->x)lo=m+1;else hi=m;} c=lo; if(c>0&&fabsf(colx[c-1]-p->x)<fabsf(colx[c]-p->x))c--; best=p->x-colx[c];
       float nx=0,ny=dy/d,nz=dz/d; float k=(fabsf(best)>.13f?(best>0?1:-1)*(fabsf(best)-.13f)*.7f:0)+spread*nrm(); nx=k; float l=sqrtf(nx*nx+ny*ny+nz*nz);nx/=l;ny/=l;nz/=l;
       float vn=p->vx*nx+p->vy*ny+p->vz*nz; float pen=R+br-d; p->y+=dy/d*pen;p->z+=dz/d*pen; if(vn<0){float e=rest*(.75f+.5f*rnd()); if(vn>-.6f)e=.1f; float tx=p->vx-vn*nx,ty=p->vy-vn*ny,tz=p->vz-vn*nz; float mu=vn<-.6f?.74f:.99f; p->vx=tx*mu-e*vn*nx;p->vy=ty*mu-e*vn*ny;p->vz=tz*mu-e*vn*nz; if(p->vy>-2.4f){p->vy-=1.1f+.5f*rnd();if(p->vz<1.6f)p->vz+=1.1f*rnd()+.4f;} int id=r*ncol+c; if(id!=last[i]&&ne<evmax&&vn<-.5f){last[i]=id;float*e_=ev+ne*4;e_[0]=t*fps;e_[1]=i;e_[2]=r;e_[3]=c;ne++;}}}}
    float fz=p->y<R0?floorz:-99; if(p->z<fz+R){p->z=fz+R;if(p->vz<0){p->vz*=-.45f;if(fabsf(p->vz)<.5f)p->vz=0;p->vx*=.985f;p->vy*=.985f;}}
    if(fabsf(p->vx)>9)p->vx*=.9f; }
   if(collide){ // simple grid
     #define HN 65536
     static int head[HN]; int*nx_=malloc(n*sizeof(int)); memset(head,-1,sizeof head); float cs=2*R; for(int i=0;i<n;i++){if(!b[i].on)continue;int a=(int)floorf(b[i].x/cs),c=(int)floorf(b[i].y/cs);unsigned h_=((unsigned)(a*73856093)^(unsigned)(c*19349663))%HN;nx_[i]=head[h_];head[h_]=i;}
     for(int i=0;i<n;i++){if(!b[i].on)continue;int a=(int)floorf(b[i].x/cs),c=(int)floorf(b[i].y/cs);for(int u=-1;u<2;u++)for(int v=-1;v<2;v++){unsigned h_=((unsigned)((a+u)*73856093)^(unsigned)((c+v)*19349663))%HN;for(int j=head[h_];j>=0;j=nx_[j]){if(j<=i)continue;float dx=b[j].x-b[i].x,dy=b[j].y-b[i].y,dz=b[j].z-b[i].z,d2=dx*dx+dy*dy+dz*dz;if(d2<cs*cs&&d2>1e-6){float d=sqrtf(d2),p=(cs-d)/2/d;b[i].x-=dx*p;b[i].y-=dy*p;b[i].z-=dz*p;b[j].x+=dx*p;b[j].y+=dy*p;b[j].z+=dz*p;float vn=((b[j].vx-b[i].vx)*dx+(b[j].vy-b[i].vy)*dy+(b[j].vz-b[i].vz)*dz)/d2;if(vn<0){float m=vn*.5f*1.6f;b[i].vx+=dx*m;b[i].vy+=dy*m;b[i].vz+=dz*m;b[j].vx-=dx*m;b[j].vy-=dy*m;b[j].vz-=dz*m;}}}}}
     free(nx_);} } }
 free(b);free(last);return ne;}
