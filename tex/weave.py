# baize tile, 40 x 40 mm: twill weave under a brushed nap. R relief, G ink wear, B sparkle of single fibres
import numpy as np, cv2, os
from numba import njit
N=1024; rng=np.random.default_rng(5)
@njit(cache=True)
def fibres(N,n,seed,L0,L1,sp,w):
    np.random.seed(seed); H=np.zeros((N,N),np.float32)
    for k in range(n):
        x=np.random.random()*N; y=np.random.random()*N; a=np.random.normal(1.57,sp); L=L0+(L1-L0)*np.random.random(); c=np.random.normal(0,.018); v=.4+.6*np.random.random()
        m=int(L*1.5)
        for i in range(m):
            t=i/m; x+=np.cos(a)*L/m; y+=np.sin(a)*L/m; a+=c; f=v*4*t*(1-t); x0=int(np.floor(x)); y0=int(np.floor(y)); fx=x-x0; fy=y-y0
            for dy in range(2):
                for dx in range(2):
                    H[(y0+dy)%N,(x0+dx)%N]+=f*w*(fx if dx else 1-fx)*(fy if dy else 1-fy)
    return H
T=112; y,x=np.mgrid[0:N,0:N].astype(np.float32); u=x/N*T; v=y/N*T
i=np.floor(u).astype(int); j=np.floor(v).astype(int); fu=u-i-.5; fv=v-j-.5; over=((i+j)%3)<2
warp=np.sqrt(np.clip(1-(fu*2)**2,0,1))*(1-.35*(fv*2)**2); weft=np.sqrt(np.clip(1-(fv*2)**2,0,1))*(1-.35*(fu*2)**2); tw=np.where(over,warp,weft*.82)
tw=cv2.GaussianBlur(np.tile(tw.astype(np.float32),(3,3)),(0,0),1.3)[N:2*N,N:2*N]
nap=fibres(N,52000,3,18,70,.55,.34); fine=fibres(N,9000,7,30,110,.8,.8)
def nz(a): return (a-a.mean())/a.std()
def lp(a,s): return cv2.GaussianBlur(np.tile(a.astype(np.float32),(3,3)),(0,0),s)[N:2*N,N:2*N]
nap=nz(lp(nap,.7)-lp(nap,14)); fine=nz(lp(fine,.6)-lp(fine,10)); tw=nz(tw); cl=nz(lp(rng.normal(size=(N,N)),9))
R=.5+.075*tw+.105*nap+.03*cl; G=.5+.16*nz(lp(rng.normal(size=(N,N)),1.6))+.08*nap; B=.5+.17*fine
o=np.clip(np.stack([B,G,R],-1)*255,0,255).astype(np.uint8); cv2.imwrite('web/data/tex/weave.png',o); cv2.imwrite('web/data/tex/weave.webp',o,[cv2.IMWRITE_WEBP_QUALITY,82]); print(os.path.getsize('web/data/tex/weave.png')//1024,os.path.getsize('web/data/tex/weave.webp')//1024)
cv2.imwrite('/home/claude/w/weave.png',np.hstack([o[:420,:420],cv2.resize(cv2.cvtColor(o[...,2],cv2.COLOR_GRAY2BGR),(420,420),interpolation=cv2.INTER_AREA)]))
