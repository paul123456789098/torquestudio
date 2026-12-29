# the few things of scipy and opencv the film needs, in numpy alone, for a Blender that has neither
import numpy as np
class Pchip:
    def __init__(s,x,y):
        x=np.asarray(x,float); y=np.asarray(y,float); h=np.diff(x); m=np.diff(y)/h; n=len(x); d=np.zeros(n)
        if n==2: d[:]=m[0]
        else:
            a,b=m[:-1],m[1:]; w1,w2=2*h[1:]+h[:-1],h[1:]+2*h[:-1]; ok=(np.sign(a)==np.sign(b))&(a!=0)&(b!=0); v=np.zeros(n-2); v[ok]=(w1[ok]+w2[ok])/(w1[ok]/a[ok]+w2[ok]/b[ok]); d[1:-1]=v
            def end(h0,h1,m0,m1):
                q=((2*h0+h1)*m0-h0*m1)/(h0+h1)
                return 0. if np.sign(q)!=np.sign(m0) else 3*m0 if np.sign(m0)!=np.sign(m1) and abs(q)>3*abs(m0) else q
            d[0]=end(h[0],h[1],m[0],m[1]); d[-1]=end(h[-1],h[-2],m[-1],m[-2])
        s.x,s.y,s.d,s.h,s.m=x,y,d,h,m
    def __call__(s,t): t=np.asarray(t,float); i=np.clip(np.searchsorted(s.x,t,side='right')-1,0,len(s.h)-1); u=t-s.x[i]; h=s.h[i]; c=(3*s.m[i]-2*s.d[i]-s.d[i+1])/h; b=(s.d[i]-2*s.m[i]+s.d[i+1])/h**2; return s.y[i]+u*(s.d[i]+u*(c+u*b))
def gaussian_filter1d(a,sig,axis=-1,mode='nearest',truncate=4.):
    a=np.asarray(a,float); r=int(truncate*sig+.5); k=np.exp(-.5*(np.arange(-r,r+1)/sig)**2); k/=k.sum(); a=np.moveaxis(a,axis,-1); n=a.shape[-1]; i=np.arange(-r,n+r); i=i%n if mode=='wrap' else np.clip(i,0,n-1); p=a[...,i]; m=1
    while m<p.shape[-1]+len(k): m*=2
    q=np.fft.irfft(np.fft.rfft(p,m,axis=-1)*np.fft.rfft(k,m),m,axis=-1)[...,2*r:2*r+n]; return np.moveaxis(q,-1,axis)
def gaussian_filter(a,sig,mode='nearest'):
    sig=(sig,)*a.ndim if np.isscalar(sig) else sig; mode=(mode,)*a.ndim if isinstance(mode,str) else mode
    for ax,(s,m) in enumerate(zip(sig,mode)): a=gaussian_filter1d(a,s,ax,m) if s>0 else a
    return a
def _slide(m,k,f):
    r=k//2
    for ax in (0,1):
        o=m.copy()
        for s in range(1,r+1):
            a=np.roll(m,s,ax); b=np.roll(m,-s,ax); fill=0 if f is np.maximum else 255
            if ax==0: a[:s]=fill; b[-s:]=fill
            else: a[:,:s]=fill; b[:,-s:]=fill
            o=f(o,f(a,b))
        m=o
    return m
class cv2:
    MORPH_CLOSE=3; DIST_L2=2
    @staticmethod
    def morphologyEx(m,op,k): return _slide(_slide(m,k.shape[0],np.maximum),k.shape[0],np.minimum)
    @staticmethod
    def fillPoly(m,polys,v):
        for p in polys:
            p=np.asarray(p,float); x0,y0=p.T; x1,y1=np.roll(x0,-1),np.roll(y0,-1); H,W=m.shape; X=np.arange(W)
            for y in range(max(0,int(y0.min())),min(H,int(y0.max())+1)):
                c=((y0<=y)&(y1>y))|((y1<=y)&(y0>y)); xs=np.sort(x0[c]+(y-y0[c])*(x1[c]-x0[c])/(y1[c]-y0[c])); m[y][np.searchsorted(xs,X)%2==1]=v
        return m
    @staticmethod
    def distanceTransform(m,kind=2,size=5,far=140):
        H,W=m.shape; big=1e6; g=np.where(m==0,0.,big)
        for y in range(1,H): g[y]=np.minimum(g[y],g[y-1]+1)
        for y in range(H-2,-1,-1): g[y]=np.minimum(g[y],g[y+1]+1)
        q=g*g; o=q.copy()
        for s in range(1,far+1):
            o[:,s:]=np.minimum(o[:,s:],q[:,:-s]+s*s); o[:,:-s]=np.minimum(o[:,:-s],q[:,s:]+s*s)
        return np.sqrt(np.minimum(o,far*far*4)).astype(np.float32)
