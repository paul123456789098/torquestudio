// rubber strips of the curtain: every strip is two thin rods (its left and right edge) held together, dragged over a moving profile
// usage: strips in.bin out.bin     all lengths mm, time s
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float F;
int main(int c,char**v){
  FILE*f=fopen(v[1],"rb"); int h[8]; F p[16]; fread(h,4,8,f); fread(p,4,16,f);
  int S=h[0],N=h[1],T=h[2],SUB=h[3],GZ=h[4],GY=h[5],K=h[6]; // strips, nodes, frames, substeps per frame, sdf grid z,y, trays
  F L=p[0],Y0=p[1],dt=p[2],thk=p[3],res=p[4],z0g=p[5],y0g=p[6],pitch=p[7],mu=p[8],cb=p[9],damp=p[10],EDGE=p[11];
  F*anch=malloc(4*S),*sz=malloc(4*(T+1)),*jit=malloc(4*S*2); fread(anch,4,S,f); fread(jit,4,S*2,f); fread(sz,4,T+1,f);
  F*sdf=malloc((size_t)4*K*S*2*GZ*GY); fread(sdf,4,(size_t)K*S*2*GZ*GY,f); fclose(f);
  int M=S*2; F l=L/(N-1); F*y=calloc(M*N,4),*z=calloc(M*N,4),*py=calloc(M*N,4),*pz=calloc(M*N,4);
  for(int i=0;i<M;i++)for(int j=0;j<N;j++){y[i*N+j]=py[i*N+j]=Y0-j*l;z[i*N+j]=pz[i*N+j]=anch[i/2]+jit[i]*powf((F)j/(N-1),2);}
  F ds=dt/SUB,g=9810*ds*ds; FILE*o=fopen(v[2],"wb");
  for(int t=0;t<T;t++){
    for(int q=0;q<SUB;q++){
      F s0=sz[t]+(sz[t+1]-sz[t])*q/SUB, dv=(sz[t+1]-sz[t])/SUB;
      for(int i=0;i<M;i++){ F*Y=y+i*N,*Z=z+i*N,*PY=py+i*N,*PZ=pz+i*N;
        for(int j=2;j<N;j++){F vy=(Y[j]-PY[j])*damp,vz=(Z[j]-PZ[j])*damp;PY[j]=Y[j];PZ[j]=Z[j];Y[j]+=vy-g;Z[j]+=vz;}
        Y[0]=PY[0]=Y0;Z[0]=PZ[0]=anch[i/2];Y[1]=PY[1]=Y0-l;Z[1]=PZ[1]=anch[i/2];
      }
      for(int it=0;it<14;it++){
        for(int i=0;i<M;i++){ F*Y=y+i*N,*Z=z+i*N;
          for(int j=1;j<N-1;j++){ // bending: pull the middle towards the chord (rest curve: slight set per strip)
            F my=(Y[j-1]+Y[j+1])*.5-Y[j],mz=(Z[j-1]+Z[j+1])*.5-Z[j]; my*=cb;mz*=cb; Y[j]+=my*(j>1);Z[j]+=mz*(j>1);Y[j+1]-=my*.5;Z[j+1]-=mz*.5; if(j>2){Y[j-1]-=my*.5;Z[j-1]-=mz*.5;} }
          for(int j=0;j<N-1;j++){F ay=Y[j+1]-Y[j],az=Z[j+1]-Z[j],d=sqrtf(ay*ay+az*az)+1e-6,e=(d-l)/d; F w=j<1?1.f:.5f; if(j>1||j==1){} F a=(j<=1)?0.f:e*.5f,b=(j<=1)?e:e*.5f; Y[j]+=ay*a;Z[j]+=az*a;Y[j+1]-=ay*b;Z[j+1]-=az*b;}
        }
        for(int i=0;i<S;i++)for(int j=2;j<N;j++){ int a=(2*i)*N+j,b=a+N; F ey=(y[b]-y[a])*.5f*EDGE,ez=(z[b]-z[a])*.5f*EDGE; y[a]+=ey;z[a]+=ez;y[b]-=ey;z[b]-=ez; }
        for(int i=0;i<M;i++){ F*Y=y+i*N,*Z=z+i*N,*PY=py+i*N,*PZ=pz+i*N;
          for(int j=2;j<N;j++){
            for(int k=0;k<K;k++){ F rz=Z[j]-(s0-pitch*k); F gz=(rz-z0g)/res,gy=(Y[j]-y0g)/res; int iz=(int)gz,iy=(int)gy; if(iz<1||iy<1||iz>=GZ-2||iy>=GY-2)continue;
              F*G=sdf+((size_t)k*M+i)*GZ*GY; F fz=gz-iz,fy=gy-iy; 
              #define A(a,b) G[(iy+(b))*GZ+iz+(a)]
              F d=(A(0,0)*(1-fz)+A(1,0)*fz)*(1-fy)+(A(0,1)*(1-fz)+A(1,1)*fz)*fy; if(d>=thk)continue;
              F nz=((A(1,0)-A(0,0))*(1-fy)+(A(1,1)-A(0,1))*fy),ny=((A(0,1)-A(0,0))*(1-fz)+(A(1,1)-A(1,0))*fz); F m=sqrtf(nz*nz+ny*ny); if(m<1e-4)continue; nz/=m;ny/=m; F pen=thk-d; if(pen>3)pen=3; Z[j]+=nz*pen;Y[j]+=ny*pen;
              F tz=(Z[j]-PZ[j]-dv),ty=(Y[j]-PY[j]); F tn=tz*nz+ty*ny; tz-=tn*nz;ty-=tn*ny; F tl=sqrtf(tz*tz+ty*ty)+1e-6,fr=mu*pen; if(fr>tl)fr=tl; Z[j]-=tz/tl*fr;Y[j]-=ty/tl*fr; }
            if(Y[j]<thk){F pen=thk-Y[j];Y[j]=thk; F tz=Z[j]-PZ[j]-dv,tl=fabsf(tz)+1e-6,fr=mu*pen; if(fr>tl)fr=tl; Z[j]-=tz/tl*fr;}
          } }
      }
    }
    fwrite(y,4,M*N,o);fwrite(z,4,M*N,o);
  }
  fclose(o);return 0;}
