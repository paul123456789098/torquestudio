# one block, six shadows: keep only the concrete that all six elevations allow, then look at what each of them really gets
import sys; sys.path[:0]=['/home/claude/og/film/geo']
import numpy as np, math, cv2
from numba import njit, prange
import elev
L=np.array([-3.9,-1.75,1.2]); O=np.array([-2.2,0.,0.]); YW=4.2; SC=3.25; PX=560
# where the axis lands on the wall
t=(YW-L[1])/(O[1]-L[1]); XC=L[0]+t*(O[0]-L[0]); ZB=1.02; Z0=L[2]+t*(ZB-L[2])   # top of the stand on the wall = ground line
STEP=30.; ORDER=[0,3,1,4,2,5]
def sheets(): return [elev.sheet(elev.E6[k],PX) for k in range(6)]
@njit(parallel=True)
def carve(S,n,h,zb,L,O,YW,XC,Z0,SC,PX,A):
    V=np.zeros((n,n,int(n*1.12)),np.uint8); m=len(A); H,W=S.shape[1:]
    for i in prange(n):
        x=(i+.5-n/2)*h
        for j in range(n):
            y=(j+.5-n/2)*h
            if x*x+y*y>(n*h/2)**2: continue
            for k in range(V.shape[2]):
                z=zb+(k+.5)*h; ok=1
                for a in range(m):
                    c,s=math.cos(A[a]),math.sin(A[a]); px=O[0]+c*x-s*y; py=O[1]+s*x+c*y; t=(YW-L[1])/(py-L[1]); X=L[0]+t*(px-L[0]); Z=L[2]+t*(z-L[2]); u=int(((X-XC)/SC+.66)*PX); v=int(((Z-Z0)/SC+.04)*PX)
                    if u<0 or v<0 or u>=W or v>=H or S[a,v,u]<128: ok=0; break
                V[i,j,k]=ok
    return V
@njit(parallel=True)
def shadow(V,h,zb,L,O,YW,XC,Z0,SC,PX,A,H,W):
    m=len(A); out=np.zeros((m,H,W),np.uint8); n=V.shape[0]
    for a in prange(m):
        c,s=math.cos(A[a]),math.sin(A[a])
        for i in range(n):
            x=(i+.5-n/2)*h
            for j in range(n):
                y=(j+.5-n/2)*h; px=O[0]+c*x-s*y; py=O[1]+s*x+c*y; t=(YW-L[1])/(py-L[1]); X=L[0]+t*(px-L[0]); r=t*h/SC*PX*.62
                for k in range(V.shape[2]):
                    if V[i,j,k]:
                        Z=L[2]+t*(zb+(k+.5)*h-L[2]); u=((X-XC)/SC+.66)*PX; v=((Z-Z0)/SC+.04)*PX
                        for vv in range(max(0,int(v-r)),min(H,int(v+r)+1)):
                            for uu in range(max(0,int(u-r)),min(W,int(u+r)+1)): out[a,vv,uu]=255
    return out
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 200; S=np.stack(sheets()); A=np.radians([STEP*ORDER.index(k) for k in range(6)]); h=1.24/n
    V=carve(S,n,h,ZB,L,O,YW,XC,Z0,SC,PX,A); print('kept',V.mean(),V.shape); T=shadow(V,h,ZB,L,O,YW,XC,Z0,SC,PX,A,S.shape[1],S.shape[2])
    from scipy.ndimage import label
    lb,c=label(V,np.ones((3,3,3))); sz=np.bincount(lb.ravel())[1:]; print('pieces',c,sorted(sz)[::-1][:6])
    im=[]
    for a in range(6): miss=(S[a]>128)&(T[a]<128); print(elev.NAMES[a],'missing %.1f%%'%(100*miss.sum()/(S[a]>128).sum())); q=np.full(S[a].shape+(3,),235,np.uint8); q[T[a]>128]=(40,40,40); q[miss]=(60,60,230); im.append(q[::-1])
    cv2.imwrite('/home/claude/og/film/out/hull.png',cv2.resize(np.vstack([np.hstack(im[:3]),np.hstack(im[3:])]),None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA)); np.save('/home/claude/og/film/out/hull.npy',V)
