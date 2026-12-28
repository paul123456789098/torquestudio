# periodic texture toolkit: everything wraps, so every map tiles
import numpy as np, cv2
cv2.setNumThreads(2)
def spec(n,beta,seed,ax=1.,ay=1.,lo=0,hi=1e9,ang=0.):
    r=np.random.default_rng(seed); w=np.fft.rfft2(r.standard_normal((n,n)).astype(np.float32))
    fy=np.fft.fftfreq(n)[:,None]*n; fx=np.fft.rfftfreq(n)[None,:]*n
    if ang: c,s=np.cos(ang),np.sin(ang); fx,fy=fx*c+fy*s,-fx*s+fy*c
    f=np.sqrt((fx*ax)**2+(fy*ay)**2); f0=np.where(f==0,1,f); g=f0**(-beta/2)*(f>lo)*(f<hi); g[0,0]=0
    o=np.fft.irfft2(w*g,s=(n,n)).astype(np.float32); return (o-o.mean())/o.std()
def blur(a,s): # wrapped gaussian
    if s<=0: return a
    p=int(s*3)+2; return cv2.GaussianBlur(cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_WRAP),(0,0),s)[p:-p,p:-p]
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def warp(a,dx,dy):
    n=a.shape[0]; y,x=np.mgrid[0:n,0:n].astype(np.float32); return cv2.remap(cv2.copyMakeBorder(a,64,64,64,64,cv2.BORDER_WRAP),np.mod(x+dx,n)+64,np.mod(y+dy,n)+64,cv2.INTER_CUBIC)
def q(a,p): return np.quantile(a[::4,::4],p)
def stamp(n,items,fn): # accumulate max of wrapped stamps
    out=np.zeros((n,n),np.float32)
    for it in items:
        x,y,k=fn(it); h,w=k.shape; xs=(np.arange(w)+int(x)-w//2)%n; ys=(np.arange(h)+int(y)-h//2)%n
        ix=np.ix_(ys,xs); out[ix]=np.maximum(out[ix],k)
    return out
def normal(h,scale): # h in texels, y up in v
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*scale; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*scale
    nz=1/np.sqrt(dx*dx+dy*dy+1); return np.stack([-dx*nz,dy*nz,nz],-1)
def cavity(h,rs,k): # multi scale occlusion estimate
    o=np.ones_like(h)
    for r,w in zip(rs,k): o*=1-w*np.clip((blur(h,r)-h)/(r*.6+1e-6),0,1)
    return o
def worley(n,cnt,seed,k=1):
    r=np.random.default_rng(seed); p=r.random((cnt,2))*n
    from scipy.spatial import cKDTree
    t=cKDTree(p,boxsize=n); y,x=np.mgrid[0:n,0:n]; d,i=t.query(np.stack([(x+.5).ravel()%n,(y+.5).ravel()%n],-1),k=k,workers=2)
    return d.reshape(n,n,-1).astype(np.float32) if k>1 else d.reshape(n,n).astype(np.float32), i.reshape(n,n,-1) if k>1 else i.reshape(n,n)
def save(name,a): cv2.imwrite(name,(np.clip(a,0,1)*255+.5).astype(np.uint8)[...,::-1] if a.ndim==3 else (np.clip(a,0,1)*255+.5).astype(np.uint8))
def shade(alb,h,L=(-.75,.45,.48),amb=.42,scale=1.,shadow=True):
    N=normal(h,scale); L=np.array(L)/np.linalg.norm(L); d=np.clip(N@L,0,1)
    if shadow: # march toward the light
        sh=np.ones_like(h); sl=L[2]/np.hypot(L[0],L[1]); ux,uy=L[0]/np.hypot(L[0],L[1]),-L[1]/np.hypot(L[0],L[1])
        for s in (1,2,3,5,8,12,18,26):
            hs=np.roll(np.roll(h,-int(round(uy*s)),0),-int(round(ux*s)),1); sh=np.minimum(sh,1-ss(0,1.5,hs*scale-(h*scale+s*sl)))
        d=d*sh
    return np.clip(alb*(amb*cavity(h,(3,9,27),(.5,.5,.4))[...,None]*np.array([.93,.98,1.06])+d[...,None]*np.array([1.75,1.62,1.42])*.62),0,1)
