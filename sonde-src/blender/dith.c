// Floyd-Steinberg to 8 bits, three planes; in: float32 rgb 0..1, out: u8 rgb. usage: dith in w h out
#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){ int w=atoi(v[2]),h=atoi(v[3]); long n=(long)w*h*3; float*a=malloc(n*4); FILE*f=fopen(v[1],"rb"); if(fread(a,4,n,f)!=n)return 1; fclose(f); unsigned char*o=malloc(n);
 for(int y=0;y<h;y++){ int d=y&1?-1:1,x=d>0?0:w-1; for(int i=0;i<w;i++,x+=d)for(int k=0;k<3;k++){ long p=((long)y*w+x)*3+k; float s=a[p]*255.f; if(s<=.02f){o[p]=0;continue;} float r=s<0?0:s>255?255:s; int q=(int)(r+.5f); o[p]=q; float e=(s-q)/255.f; if(e>.004f)e=.004f; if(e<-.004f)e=-.004f; int xn=x+d,xp=x-d; if(xn>=0&&xn<w)a[p+d*3]+=e*.4375f; if(y+1<h){ if(xp>=0&&xp<w)a[p+w*3-d*3]+=e*.1875f; a[p+w*3]+=e*.3125f; if(xn>=0&&xn<w)a[p+w*3+d*3]+=e*.0625f; } } }
 f=fopen(v[4],"wb"); fwrite(o,1,n,f); fclose(f); return 0; }
