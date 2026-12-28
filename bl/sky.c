#include <stdlib.h>
#include <string.h>
typedef struct{int y,x,w;}S;
int pack(int n,const int*w,const int*h,int W,int H,int y0,int*ox,int*oy){ S*s=malloc(sizeof(S)*(n*2+8)); int m=1; s[0].y=y0;s[0].x=0;s[0].w=W; S*t=malloc(sizeof(S)*(n*2+8));
 for(int k=0;k<n;k++){ if(w[k]>W||h[k]>H){free(s);free(t);return 0;} int by=1<<30,bx=0,bt=0; for(int i=0;i<m;i++){ int x=s[i].x; if(x+w[k]>W)break; int y=0,r=w[k],j=i; while(r>0){ if(s[j].y>y)y=s[j].y; r-=s[j].w; j++; if(y+h[k]>=by)break; } if(r>0&&y+h[k]>=by)continue; if(y+h[k]<=H&&y+h[k]<by){by=y+h[k];bx=x;bt=y;} } if(by==(1<<30)){free(s);free(t);return 0;}
  ox[k]=bx;oy[k]=bt; int xe=bx+w[k],q=0,done=0; for(int i=0;i<m;i++){ int a=s[i].x,b=a+s[i].w; if(b<=bx){t[q++]=s[i];continue;} if(a<bx){S z={s[i].y,a,bx-a};t[q++]=z;} if(!done){S z={by,bx,w[k]};t[q++]=z;done=1;} if(a>=xe){t[q++]=s[i];} else if(b>xe){S z={s[i].y,xe,b-xe};t[q++]=z;} }
  if(!done){S z={by,bx,w[k]};t[q++]=z;} m=0; for(int i=0;i<q;i++){ if(m&&s[m-1].y==t[i].y&&s[m-1].x+s[m-1].w==t[i].x) s[m-1].w+=t[i].w; else s[m++]=t[i]; } }
 free(s);free(t);return 1; }
