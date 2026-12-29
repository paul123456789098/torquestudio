# how the melt runs out in the mould: the way of a slow liquid that sticks to the walls, not a ruler. python3.13 front.py
import numpy as np, numba as nb
from scipy import ndimage as nd
Q=np.load('data/mould.npz'); n=int(Q['n']); phi=Q['phi'].astype(np.float32)/16000; gg=Q['g'].astype(np.float32)/1000; u=np.linspace(-1,1,n)*11; h=u[1]-u[0]; X,Y=np.meshgrid(u,u); R=np.hypot(X,Y)
r=np.random.default_rng(4); N=lambda s:(lambda a:a/a.std())(nd.gaussian_filter(r.normal(size=(n,n)),s/h)).astype(np.float32); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
F=(.42+.58*ss(0,.55,phi))*(1+.16*N(.42)+.09*N(.16)); F=np.clip(F,.25,1.6)
@nb.njit(cache=True)
def sweep(T,S,ins,h,it):
    ny,nx=T.shape
    for k in range(it):
        for d in range(4):
            ys=range(ny) if d in(0,1) else range(ny-1,-1,-1); xs=range(nx) if d in(0,2) else range(nx-1,-1,-1)
            for j in ys:
                for i in xs:
                    if not ins[j,i]: continue
                    a=min(T[j,i-1] if i>0 else 1e9,T[j,i+1] if i<nx-1 else 1e9); b=min(T[j-1,i] if j>0 else 1e9,T[j+1,i] if j<ny-1 else 1e9); c=h*S[j,i]
                    if a>1e8 and b>1e8: continue
                    t=min(a,b)+c if abs(a-b)>=c else .5*(a+b+(2*c*c-(a-b)**2)**.5)
                    if t<T[j,i]: T[j,i]=t
    return T
ang=np.degrees(np.arctan2(Y,X)); AX=np.array([136.4,47.3,-43.0,-131.2]); da=np.min(np.abs((ang[...,None]-AX+180)%360-180),-1); stem=((Y<0)&(ang<-43)&(ang>-131.2)&(da>30)&(R>1.0))|((R>4.3)&(Y<-3)); w=nd.gaussian_filter(stem.astype(np.float32),.14/h); F=F*(1-w)+w*(1.+.05*N(.3))
T=np.full((n,n),1e9); T[R<.22]=R[R<.22]; T=sweep(T,(1/F).astype(np.float64),phi>0,h,6); ok=T<1e8; pet=ok&~stem&(R>1.2); k=np.percentile(gg[pet],99.5)/np.percentile(T[pet],99.5); ks=np.percentile(gg[stem&ok],99.8)/np.percentile(T[stem&ok],99.8); q=w*ss(1.0,3.4,R); G=np.where(ok,T*(k*(1-q)+ks*q),30.); G=np.where(phi>0,np.minimum(G,30),30); print('scale',k,ks,'petal max',gg[pet].max(),G[pet].max(),'stem end',gg[stem&ok].max(),G[stem&ok].max())
np.savez_compressed('data/front.npz',g=np.clip(G*1000,0,32000).astype(np.int16))
import cv2; o=[]
for f in (gg,G):
    v=np.where(phi>0,(np.floor(f*3)%2)*.5+.25,0); o.append((v[::-1][300:1000,350:950]*255).astype(np.uint8))
cv2.imwrite('/tmp/v.jpg',np.hstack(o),[1,90])
