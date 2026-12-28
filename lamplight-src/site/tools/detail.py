# tiling close-up detail: cast iron grain and rain beads
import numpy as np,cv2
from PIL import Image
RAW='/home/claude/work/site/raw/'; N=768; rng=np.random.default_rng(7)
def tnoise(f,seed):          # tiling smooth noise
    r=np.random.default_rng(seed); g=r.random((f,f)).astype(np.float32); g=np.pad(g,((2,2),(2,2)),'wrap'); s=N/f; m=np.float32([[s,0,-2*s+s/2],[0,s,-2*s+s/2]]); return cv2.warpAffine(g,m,(N,N),flags=cv2.INTER_CUBIC)
def nrm(h,k): 
    p=np.pad(h,1,'wrap'); dx=(p[1:-1,2:]-p[1:-1,:-2])*k; dy=(p[2:,1:-1]-p[:-2,1:-1])*k; l=np.sqrt(dx*dx+dy*dy+1); return -dx/l,-dy/l
h=.55*tnoise(9,1)+.30*tnoise(23,2)+.20*tnoise(61,3)+.10*tnoise(150,4)
# pits and lumps of the casting, thick paint softens them
for i in range(260):
    x,y=rng.integers(0,N,2); r=rng.uniform(2,8); d=rng.choice([-1,1],p=[.6,.4])*rng.uniform(.04,.16); R=int(r*3); yy,xx=np.mgrid[-R:R+1,-R:R+1]; k=d*np.exp(-(xx*xx+yy*yy)/(r*r)); h[np.ix_((y+yy[:,0])%N,(x+xx[0])%N)]+=k.astype(np.float32)
h=cv2.GaussianBlur(np.pad(h,8,'wrap'),(0,0),1.1)[8:-8,8:-8]; nx,ny=nrm(h,9.0); g=(h-h.min())/(h.max()-h.min()); a=np.stack([nx*.5+.5,ny*.5+.5,g],-1); Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(RAW+'det_iron.webp',quality=88,method=6)
# beads of rain: caps of many sizes, they do not overlap
H=np.zeros((N,N),np.float32); SZ=np.zeros((N,N),np.float32); occ=np.zeros((N,N),bool); cnt=0
sizes=np.concatenate([rng.uniform(9,15,34),rng.uniform(5,9,120),rng.uniform(2.6,5,520),rng.uniform(1.4,2.6,1500)])
for r in sizes:
    for t in range(12):
        x,y=rng.integers(0,N,2); R=int(r*1.35)+2; yy,xx=np.mgrid[-R:R+1,-R:R+1]; e=1+rng.uniform(-.18,.18); an=rng.uniform(0,3.14); c,s=np.cos(an),np.sin(an); u=(xx*c+yy*s)*e; v=(-xx*s+yy*c)/e; q=np.sqrt(u*u+v*v)/r+.05*np.sin(3*np.arctan2(v,u)+an*2); iy=(y+yy[:,0])%N; ix=(x+xx[0])%N; ins=q<1
        if (occ[np.ix_(iy,ix)]&(q<1.12)).any(): continue
        cap=np.sqrt(np.maximum(0,1-(q*.92)**2))-np.sqrt(1-.92**2); H[np.ix_(iy,ix)]=np.maximum(H[np.ix_(iy,ix)],np.where(ins,cap*r*.62,0)); occ[np.ix_(iy,ix)]|=ins; SZ[np.ix_(iy,ix)]=np.where(ins,min(1,.22+r/11.5),SZ[np.ix_(iy,ix)]); cnt+=1; break
nx,ny=nrm(cv2.GaussianBlur(np.pad(H,8,'wrap'),(0,0),.7)[8:-8,8:-8],.5); m=cv2.GaussianBlur(SZ,(0,0),.8); a=np.stack([nx*.5+.5,ny*.5+.5,m],-1); Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(RAW+'det_rain.webp',quality=90,method=6); print('beads',cnt)
import os; print([ (f,os.path.getsize(RAW+f)//1024) for f in ('det_iron.webp','det_rain.webp')])
