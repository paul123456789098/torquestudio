# full-grain leather tile 80 x 80 mm: normal in RG, height B
import numpy as np, cv2, os
from numba import njit
N=1024; rng=np.random.default_rng(11)
@njit(cache=True)
def cells(N,G,px,py,wx,wy,an):
    F1=np.empty((N,N),np.float32); F2=np.empty((N,N),np.float32); s=N/G
    for y in range(N):
        for x in range(N):
            X=(x+wx[y,x])/s; Y=(y+wy[y,x])/s; a=9.;b=9.; gx=int(np.floor(X)); gy=int(np.floor(Y))
            for j in range(-2,3):
                for i in range(-2,3):
                    u=(gx+i)%G; v=(gy+j)%G; dx=gx+i+px[v,u]-X; dy=(gy+j+py[v,u]-Y)*an; d=np.sqrt(dx*dx+dy*dy)
                    if d<a: b=a;a=d
                    elif d<b: b=d
            F1[y,x]=a;F2[y,x]=b
    return F1,F2
def lp(a,s): return cv2.GaussianBlur(np.tile(a.astype(np.float32),(3,3)),(0,0),s)[N:2*N,N:2*N]
def nz(a): return (a-a.mean())/a.std()
wx=nz(lp(rng.normal(size=(N,N)),16))*7; wy=nz(lp(rng.normal(size=(N,N)),16))*7
def layer(G,an): f1,f2=cells(N,G,rng.random((G,G)),rng.random((G,G)),wx.astype(np.float32),wy.astype(np.float32),an); e=f2-f1; return np.clip(e/.42,0,1)**.55, f1
a,fa=layer(62,1.25); b,fb=layer(128,1.1); big=nz(lp(rng.normal(size=(N,N)),40)); H=.72*a*(1-.35*fa)+.28*b*(1-.3*fb)
H=lp(H,1.1)+.05*lp(rng.normal(size=(N,N)),1.2)+.05*big
pores=np.zeros((N,N),np.float32); ys=rng.integers(0,N,2600); xs=rng.integers(0,N,2600); pores[ys,xs]=1; H-=lp(pores,1.3)*2.6
H=(H-H.min())/(H.max()-H.min()); gx=(np.roll(H,-1,1)-np.roll(H,1,1)); gy=(np.roll(H,-1,0)-np.roll(H,1,0)); k=3.2; o=np.stack([H,.5-gy*k,.5-gx*k],-1); o=np.clip(o*255,0,255).astype(np.uint8)
cv2.imwrite('web/data/tex/leather.webp',o,[cv2.IMWRITE_WEBP_QUALITY,80]); print(os.path.getsize('web/data/tex/leather.webp')//1024,'KB'); cv2.imwrite('/home/claude/w/lea.png',o[:512,:512,0])
