/* Light on the ground around a stack of three tyres, by group: white rig, red (kickers and the lit shutter), five lamps.
   Same units as the Cycles bake used by the page: irradiance over pi. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double x,y,z;}V; static V v(double a,double b,double c){V r={a,b,c};return r;} static V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);} static V mul(V a,double k){return v(a.x*k,a.y*k,a.z*k);} static double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} static V norm(V a){return mul(a,1/sqrt(dot(a,a)));}
typedef struct{V c,x,y,n;double L;}Re;
static Re rect(const double*q){ /* c3 t3 w h W */ Re r;r.c=v(q[0],q[1],q[2]);V d=norm(sub(v(q[3],q[4],q[5]),r.c)),z=mul(d,-1),x=norm(cross(v(0,0,1),z)),y=cross(z,x);r.x=mul(x,q[6]/2);r.y=mul(y,q[7]/2);r.n=d;r.L=q[8]/(M_PI*q[6]*q[7]);return r;}
#define NS 45
static double Z0[NS],Z1[NS],R2[NS];
static int hit(double px,double py,V q){ /* from the ground to q */ double dx=q.x-px,dy=q.y-py,A=dx*dx+dy*dy,B=px*dx+py*dy,C=px*px+py*py;
  for(int i=0;i<NS;i++){double a=Z0[i]/q.z,b=Z1[i]/q.z;if(a>=1)break;if(b>1)b=1;double t=A>0?-B/A:a;if(t<a)t=a;if(t>b)t=b;if(A*t*t+2*B*t+C<R2[i])return 1;}return 0;}
int main(int c,char**a){ /* params file, wall raw, out */
  FILE*f=fopen(a[1],"r");int W,H,nw,nr,N;double x0,x1,y0,y1,amb;double q[9];Re L[16];double lampP,lampH,lc,ls;V lp[5];
  if(fscanf(f,"%d %d %lf %lf %lf %lf %lf %d",&W,&H,&x0,&x1,&y0,&y1,&amb,&N)!=8)return 1; if(fscanf(f,"%d %d",&nw,&nr)!=2)return 1;
  for(int i=0;i<nw+nr;i++){for(int k=0;k<9;k++)if(fscanf(f,"%lf",q+k)!=1)return 1;L[i]=rect(q);}
  if(fscanf(f,"%lf %lf %lf %lf",&lampP,&lampH,&lc,&ls)!=4)return 1; for(int j=0;j<5;j++)if(fscanf(f,"%lf %lf %lf",&lp[j].x,&lp[j].y,&lp[j].z)!=3)return 1;
  int np;static double px[64],pr[64];if(fscanf(f,"%d",&np)!=1)return 1;for(int i=0;i<np;i++)if(fscanf(f,"%lf %lf",px+i,pr+i)!=2)return 1;double pitch;if(fscanf(f,"%lf",&pitch)!=1)return 1;fclose(f);
  int m=0;for(int k=0;k<3;k++)for(int i=0;i+1<np;i++){Z0[m]=pitch*(k+.5)+px[i];Z1[m]=pitch*(k+.5)+px[i+1];double r=(pr[i]+pr[i+1])/2;R2[m]=r*r;m++;}for(;m<NS;m++){Z0[m]=Z1[m]=99;R2[m]=0;}
  int ww,wh;double wX,wZ,wY;f=fopen(a[2],"rb");double hd[5];if(fread(hd,8,5,f)!=5)return 1;ww=hd[0];wh=hd[1];wX=hd[2];wZ=hd[3];wY=hd[4];float*wl=malloc(4*ww*wh);if(fread(wl,4,ww*wh,f)!=(size_t)(ww*wh))return 1;fclose(f);
  float*o=calloc(W*H*7,4);
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){double x=x0+(i+.5)/W*(x1-x0),y=y0+(j+.5)/H*(y1-y0),w=0,r=0;double rr=sqrt(x*x+y*y);
    for(int g=0;g<nw+nr;g++){Re*l=L+g;double s=0,dA=4*sqrt(dot(l->x,l->x))*sqrt(dot(l->y,l->y))/(N*N);for(int u=0;u<N;u++)for(int t=0;t<N;t++){V p=add(l->c,add(mul(l->x,2*(u+.5)/N-1),mul(l->y,2*(t+.5)/N-1)));if(p.z<=.01)continue;V d=v(p.x-x,p.y-y,p.z);double d2=dot(d,d),cl=-dot(l->n,d);if(cl<=0)continue;double k=d.z*cl/(d2*d2)*dA/M_PI;if(!hit(x,y,p))s+=k;}if(g<nw)w+=s*l->L;else r+=s*l->L;}
    /* ambient with what the stack hides */
    double ao=0;for(int k=0;k<96;k++){double e=(k+.5)/96,ph=2*M_PI*fmod(k*.6180339887,1.),st=sqrt(e),ct=sqrt(1-e);V p=v(x+st*cos(ph)*6,y+st*sin(ph)*6,ct*6);if(!hit(x,y,p))ao+=1;}ao/=96;w+=amb*ao;
    if(((i&1)==0)&&((j&1)==0)){double s=0,dA=2*wX/ww*wZ/wh;for(int b=0;b<wh;b++)for(int q2=0;q2<ww;q2++){V p=v(-wX+(q2+.5)/ww*2*wX,wY,(b+.5)/wh*wZ);V d=v(p.x-x,p.y-y,p.z);double d2=dot(d,d);double k=d.z*d.y/(d2*d2)*dA/M_PI;if(k<=0)continue;if(hit(x,y,p))continue;s+=k*wl[b*ww+q2];}r+=s;o[W*H+j*W+i]=r;}
    else o[W*H+j*W+i]=-1-r;
    o[j*W+i]=w; double hA=4*lampH*lampH;V nn=v(0,-lc,-ls);for(int g=0;g<5;g++){double s=0;for(int u=0;u<4;u++)for(int t=0;t<4;t++){double U=(2*(u+.5)/4-1)*lampH,T=(2*(t+.5)/4-1)*lampH;V p=v(lp[g].x+U,lp[g].y+T*ls,lp[g].z-T*lc);V d=v(p.x-x,p.y-y,p.z);double d2=dot(d,d),cl=-dot(nn,d);if(cl<=0)continue;if(!hit(x,y,p))s+=d.z*cl/(d2*d2)*hA/16/M_PI;}o[(2+g)*W*H+j*W+i]=s*lampP;}}
  /* the shutter's share was worked out for every fourth point */
  float*R=o+W*H;for(int j=0;j<H;j+=2)for(int i=0;i<W;i+=2){float s=R[j*W+i];for(int b=0;b<2&&j+b<H;b++)for(int q2=0;q2<2&&i+q2<W;q2++)if(b||q2)R[(j+b)*W+i+q2]=s;}
  f=fopen(a[3],"wb");fwrite(o,4,W*H*7,f);fclose(f);return 0;}
