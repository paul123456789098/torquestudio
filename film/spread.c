// the blurred edge of a near thing moves with the thing, not with what is behind it: its motion is carried outwards as far as the lens spreads it
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define AB(a) ((a)<0?-(a):(a))
// only what stands at a real step in depth is carried out: a slanting surface is no edge. close to the edge the motion is that of the near thing,
// further out it eases into the motion of what lies behind, so that nothing is cut along the way
void spread(const float*Z,const float*F,const float*R,int W,int H,int M,float gap,float*OZ,float*OF){
  char*E=calloc(W*H,1); memcpy(OZ,Z,sizeof(float)*W*H); memcpy(OF,F,sizeof(float)*2*W*H);
  for(int y=1;y<H-1;y++) for(int x=1;x<W-1;x++){ int q=y*W+x; static const int DX[4]={1,-1,0,0},DY[4]={0,0,1,-1};
    for(int k=0;k<4;k++){ int n=(y+DY[k])*W+x+DX[k],o=(y-DY[k])*W+x-DX[k]; float up=Z[n]-Z[q],in=AB(Z[q]-Z[o]); if(up>Z[q]*gap && (up>3.f*in+1e-6f || up>Z[q]*.04f)){ E[q]=1; break; } } }
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++) for(int x=0;x<W;x++){ int q=y*W+x; float best=1.f; int bi=-1;
    int y0=y-M<0?0:y-M,y1=y+M>=H?H-1:y+M,x0=x-M<0?0:x-M,x1=x+M>=W?W-1:x+M;
    for(int j=y0;j<=y1;j++) for(int i=x0;i<=x1;i++){ int p=j*W+i; if(!E[p]||Z[p]>=Z[q]*(1.f-gap)) continue; float dx=i-x,dy=j-y,d=sqrtf(dx*dx+dy*dy)/(R[p]*1.35f); if(d<best){ best=d; bi=p; } }
    if(bi>=0){ float t=(best-.35f)/.65f; t=t<0?0:t; float w=1.f-t*t*(3.f-2.f*t); OZ[q]=Z[bi]*w+Z[q]*(1-w); OF[2*q]=F[2*bi]*w+F[2*q]*(1-w); OF[2*q+1]=F[2*bi+1]*w+F[2*q+1]*(1-w); } }
  free(E);
}
// a narrow gap between two near things opens and closes with them: what is seen in it is stretched between its two sides
void bridge(const float*Z,const float*F,int W,int H,int R,float gap,float same,float*OZ,float*OF){
  static const float D[8][2]={{1,0},{.9239f,.3827f},{.7071f,.7071f},{.3827f,.9239f},{0,1},{-.3827f,.9239f},{-.7071f,.7071f},{-.9239f,.3827f}};
  memcpy(OZ,Z,sizeof(float)*W*H); memcpy(OF,F,sizeof(float)*2*W*H);
  #pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++) for(int x=0;x<W;x++){ int q=y*W+x; float lim=Z[q]*(1.f-gap),best=2.f*R+.5f; int b0=-1,b1=-1; float w=0;
    for(int k=0;k<8;k++){ int f[2]={-1,-1}; float d[2]={0,0};
      for(int s=0;s<2;s++){ float sx=s?-D[k][0]:D[k][0],sy=s?-D[k][1]:D[k][1]; for(int t=1;t<=2*R;t++){ int i=(int)lroundf(x+sx*t),j=(int)lroundf(y+sy*t); if(i<0||j<0||i>=W||j>=H) break; if(Z[j*W+i]<lim){ f[s]=j*W+i; d[s]=t; break; } } if(f[s]<0) break; }
      if(f[0]<0||f[1]<0||d[0]+d[1]>=best) continue; float a=Z[f[0]],b=Z[f[1]]; if((a>b?a/b:b/a)>same) continue; best=d[0]+d[1]; b0=f[0]; b1=f[1]; w=d[0]/(d[0]+d[1]); }
    if(b0>=0){ OZ[q]=Z[b0]*(1-w)+Z[b1]*w; OF[2*q]=F[2*b0]*(1-w)+F[2*b1]*w; OF[2*q+1]=F[2*b0+1]*(1-w)+F[2*b1+1]*w; } }
}
