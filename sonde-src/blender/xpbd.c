// small cloth solver (XPBD) for the duvet: gcc -O3 -march=native -ffast-math -o xpbd xpbd.c -lm
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
static V add(V a,V b){return(V){a.x+b.x,a.y+b.y,a.z+b.z};} static V sub(V a,V b){return(V){a.x-b.x,a.y-b.y,a.z-b.z};} static V mul(V a,float s){return(V){a.x*s,a.y*s,a.z*s};}
static float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static float len(V a){return sqrtf(dot(a,a));}
#define TZ .34f
typedef struct{V c,r;float rz;}El;
static El BODY[]={{{-.62f,.03f,TZ+.17f},{.13f,.105f,.105f},0},{{-.36f,.04f,TZ+.155f},{.19f,.19f,.165f},0},{{-.08f,.06f,TZ+.12f},{.27f,.16f,.115f},0},{{.17f,.05f,TZ+.135f},{.20f,.17f,.145f},0},{{.31f,-.10f,TZ+.10f},{.27f,.09f,.095f},-.80f},{{.64f,-.22f,TZ+.075f},{.27f,.062f,.072f},.10f},{{-.24f,-.20f,TZ+.085f},{.20f,.065f,.07f},.9f}};
static float sdEl(V p,El*e){V q=sub(p,e->c);float c=cosf(-e->rz),s=sinf(-e->rz);V k={q.x*c-q.y*s,q.x*s+q.y*c,q.z};float a=len((V){k.x/e->r.x,k.y/e->r.y,k.z/e->r.z});float b=len((V){k.x/(e->r.x*e->r.x),k.y/(e->r.y*e->r.y),k.z/(e->r.z*e->r.z)});return a<1e-4f?-.1f:a*(a-1)/b;}
static float smin(float a,float b,float k){float h=fmaxf(k-fabsf(a-b),0)/k;return fminf(a,b)-h*h*k*.25f;}
static float sdBox(V p,V c,V h,float r){V q={fabsf(p.x-c.x)-h.x+r,fabsf(p.y-c.y)-h.y+r,fabsf(p.z-c.z)-h.z+r};V m={fmaxf(q.x,0),fmaxf(q.y,0),fmaxf(q.z,0)};return len(m)+fminf(fmaxf(q.x,fmaxf(q.y,q.z)),0)-r;}
static int MORN=0;
static float sd(V p){
  float d=fminf(p.z,sdBox(p,(V){0,0,TZ-.15f},(V){1.0f,.60f,.15f},.05f));
  d=fminf(d,sdBox(p,(V){0,0,.10f},(V){1.06f,.64f,.05f},.01f));
  El pil={{-.66f,.06f,TZ+.05f},{.27f,.38f,.085f},0}; d=smin(d,sdEl(p,&pil),.02f);
  d=fminf(d,.60f+.0f-p.y+0.0f); // wall behind the bed at y=.60
  if(!MORN){float b=1e9f;for(int i=0;i<7;i++)b=i?smin(b,sdEl(p,&BODY[i]),.09f):sdEl(p,&BODY[i]);d=fminf(d,b);}
  return d;}
static V nrm(V p){const float e=.004f;V n={sd((V){p.x+e,p.y,p.z})-sd((V){p.x-e,p.y,p.z}),sd((V){p.x,p.y+e,p.z})-sd((V){p.x,p.y-e,p.z}),sd((V){p.x,p.y,p.z+e})-sd((V){p.x,p.y,p.z-e})};float l=len(n);return l>1e-9f?mul(n,1/l):(V){0,0,1};}
static float h1(int x,int y,int s){unsigned n=x*374761393u+y*668265263u+s*2147483647u;n=(n^(n>>13))*1274126177u;return((n^(n>>16))&0xffff)/65535.f*2-1;}
static float ns(float x,float y,int s){int i=floorf(x),j=floorf(y);float f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return(h1(i,j,s)*(1-f)+h1(i+1,j,s)*f)*(1-g)+(h1(i,j+1,s)*(1-f)+h1(i+1,j+1,s)*f)*g;}
int main(int c,char**v){
  MORN=atoi(v[1]);const char*out=v[2];int NX=atoi(v[3]),NY=atoi(v[4]);float W=atof(v[5]),H=atof(v[6]),ox=atof(v[7]),oy=atof(v[8]);float bend=atof(v[9]),th=atof(v[10]);int frames=atoi(v[11]);
  int N=NX*NY;V*p=malloc(N*sizeof(V)),*q=malloc(N*sizeof(V)),*vel=calloc(N,sizeof(V)),*p0=malloc(N*sizeof(V));float*w=malloc(N*4);
  float dx=W/(NX-1),dy=H/(NY-1),dg=sqrtf(dx*dx+dy*dy);
  for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){int k=j*NX+i;float x=i*dx-W/2,y=j*dy-H/2,a=.03f;p[k]=(V){ox+x*cosf(a)-y*sinf(a),oy+x*sinf(a)+y*cosf(a),(MORN?TZ+.10f:TZ+.54f)+.022f*ns(x*2.3f+9,y*2.3f,1)+.010f*ns(x*7,y*7+4,2)};w[k]=1;p0[k]=p[k];}
  typedef struct{int a,b;float l,al;}C; C*cs=malloc(sizeof(C)*N*14);int nc=0;
  #define K(i,j) ((j)*NX+(i))
  #define ADD(A,B,L,AL) {cs[nc++]=(C){A,B,L,AL};}
  // coloured by construction order: parity passes keep Gauss-Seidel stable enough
  for(int pass=0;pass<2;pass++)for(int j=0;j<NY;j++)for(int i=pass;i+1<NX;i+=2)ADD(K(i,j),K(i+1,j),dx,1e-7f)
  for(int pass=0;pass<2;pass++)for(int j=pass;j+1<NY;j+=2)for(int i=0;i<NX;i++)ADD(K(i,j),K(i,j+1),dy,1e-7f)
  for(int j=0;j+1<NY;j++)for(int i=0;i+1<NX;i++){ADD(K(i,j),K(i+1,j+1),dg,4e-5f)ADD(K(i+1,j),K(i,j+1),dg,4e-5f)}
  for(int s=2;s<=5;s+=3){float b=bend*(s==2?1:2.2f);for(int j=0;j<NY;j++)for(int i=0;i+s<NX;i++)ADD(K(i,j),K(i+s,j),dx*s,b) for(int j=0;j+s<NY;j++)for(int i=0;i<NX;i++)ADD(K(i,j),K(i,j+s),dy*s,b)}
  float*lam=malloc(nc*4);
  int nsub=14;float dt=1/60.f/nsub,g=-9.8f; float cell=th*1.05f;int HS=1<<17;int*head=malloc(HS*4),*next=malloc(N*4);
  // hand for the morning throw: the corner at the head, viewer side
  float hr=.30f;V hc=p0[K(0,0)];
  for(int f=0;f<frames;f++){
    float t=f/60.f;
    for(int s=0;s<nsub;s++){
      float ts=t+s*dt; V hand={0,0,0};int hold=0;
      if(MORN){float a=fminf(fmaxf((ts-.35f)/1.55f,0),1),e=a*a*(3-2*a);hand=(V){1.16f*e,.62f*e,.55f*sinf(3.1416f*fminf(a*1.05f,1))+.05f*e};hold=ts<2.0f;}
      for(int k=0;k<N;k++){int hh=MORN&&hold&&len(sub((V){p0[k].x,p0[k].y,0},(V){hc.x,hc.y,0}))<hr; w[k]=hh?0:1;
        if(hh){q[k]=p[k];V tg=add(p0[k],hand);p[k]=tg;vel[k]=(V){0,0,0};continue;}
        vel[k].z+=g*dt;vel[k]=mul(vel[k],1-dt*(MORN?1.2f:1.6f));q[k]=p[k];p[k]=add(p[k],mul(vel[k],dt));}
      memset(lam,0,nc*4);float i2=1/(dt*dt);
      for(int it=0;it<2;it++)for(int k=0;k<nc;k++){C*e=&cs[k];float wa=w[e->a],wb=w[e->b],ws=wa+wb;if(ws==0)continue;V d=sub(p[e->a],p[e->b]);float l=len(d);if(l<1e-9f)continue;float al=e->al*i2;float dl=(-(l-e->l)-al*lam[k])/(ws+al);lam[k]+=dl;V n=mul(d,dl/l);p[e->a]=add(p[e->a],mul(n,wa));p[e->b]=sub(p[e->b],mul(n,wb));}
      if(s%2==0){ // self collision
        memset(head,-1,HS*4);
        #define HK(x,y,z) (((unsigned)((x)*73856093)^(unsigned)((y)*19349663)^(unsigned)((z)*83492791))&(HS-1))
        for(int k=0;k<N;k++){int a=floorf(p[k].x/cell),b=floorf(p[k].y/cell),c2=floorf(p[k].z/cell);unsigned h=HK(a,b,c2);next[k]=head[h];head[h]=k;}
        for(int k=0;k<N;k++){int a=floorf(p[k].x/cell),b=floorf(p[k].y/cell),c2=floorf(p[k].z/cell);
          for(int X=-1;X<2;X++)for(int Y=-1;Y<2;Y++)for(int Z=-1;Z<2;Z++)for(int m=head[HK(a+X,b+Y,c2+Z)];m>=0;m=next[m]){if(m<=k)continue;int di=abs(k%NX-m%NX),dj=abs(k/NX-m/NX);if(di<=2&&dj<=2)continue;V d=sub(p[k],p[m]);float l2=dot(d,d);if(l2>th*th||l2<1e-12f)continue;float l=sqrtf(l2),ws=w[k]+w[m];if(ws==0)continue;V n=mul(d,(th-l)/l/ws*.9f);
              V vk=sub(p[k],q[k]),vm=sub(p[m],q[m]);p[k]=add(p[k],mul(n,w[k]));p[m]=sub(p[m],mul(n,w[m]));V rel=sub(vk,vm);p[k]=sub(p[k],mul(rel,.18f*w[k]));p[m]=add(p[m],mul(rel,.18f*w[m]));}}
      }
      for(int k=0;k<N;k++)if(w[k]>0){float d=sd(p[k])-.012f;if(d<0){V n=nrm(p[k]);p[k]=sub(p[k],mul(n,d));V m=sub(p[k],q[k]);V tn=sub(m,mul(n,dot(m,n)));float tl=len(tn),mx=.75f*-d;if(tl>1e-9f)p[k]=sub(p[k],mul(tn,fminf(1,(mx+tl*.35f)/tl)));}}
      for(int k=0;k<N;k++)if(w[k]>0){vel[k]=mul(sub(p[k],q[k]),1/dt);float l=len(vel[k]);if(l>4)vel[k]=mul(vel[k],4/l);}
    }
  }
  FILE*o=fopen(out,"wb");fwrite(&NX,4,1,o);fwrite(&NY,4,1,o);fwrite(p,sizeof(V),N,o);fclose(o);
  float e=0;for(int k=0;k<N;k++)e+=dot(vel[k],vel[k]);printf("done %s rms vel %.4f\n",out,sqrtf(e/N));return 0;}
