# Periodic texture synthesis helpers. Units: millimetres for height.
import numpy as np, cv2
def rng(s): return np.random.default_rng(s)
def pn(h,w,beta=2.0,lo=1.0,hi=None,seed=0,ax=1.0,ay=1.0):
    """periodic gaussian noise, power ~ 1/f^beta, frequencies in cycles per tile, ax/ay stretch"""
    r=rng(seed); fy=np.fft.fftfreq(h)*h; fx=np.fft.rfftfreq(w)*w
    f=np.sqrt((fx[None,:]*ax)**2+(fy[:,None]*ay)**2); f[0,0]=1e9
    a=f**(-beta/2.0); a[f<lo]*=0
    if hi: a*=np.exp(-(f/hi)**2)
    ph=r.normal(size=(h,w//2+1))+1j*r.normal(size=(h,w//2+1))
    n=np.fft.irfft2(ph*a,s=(h,w)).astype(np.float32)
    n-=n.mean(); n/=n.std()+1e-9; return n
def blur(a,s):
    """periodic gaussian blur"""
    if s<=0: return a
    p=int(max(4,s*4)); p=min(p,min(a.shape[:2])-1)
    b=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_WRAP); b=cv2.GaussianBlur(b,(0,0),s); return b[p:-p,p:-p]
def warp(a,dx,dy):
    h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32)
    p=256; b=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_WRAP)
    return cv2.remap(b,(x+dx)%w+p,(y+dy)%h+p,cv2.INTER_LINEAR)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def normal(height_mm,mm_per_px,k=1.0):
    dx=(np.roll(height_mm,-1,1)-np.roll(height_mm,1,1))/(2*mm_per_px)*k
    dy=(np.roll(height_mm,-1,0)-np.roll(height_mm,1,0))/(2*mm_per_px)*k
    n=np.dstack([-dx,dy,np.ones_like(dx)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return n   # y up
def cavity(h,mm,scales=(3,10,30)):
    c=np.zeros_like(h)
    for s in scales:
        d=(blur(h,s/mm)-h)/(s*0.12); c+=np.clip(d,0,1.5)
    return np.clip(1-0.42*c,0.12,1)
def pits(h,w,mm,n,dmin,dmax,seed,power=2.2,dens=None,elong=1.0):
    """bug holes: returns depth (mm, positive) and mask"""
    r=rng(seed); D=np.zeros((h,w),np.float32)
    u=r.random(n); d=(dmin**(1-power)+u*(dmax**(1-power)-dmin**(1-power)))**(1/(1-power))
    xs=r.random(n)*w; ys=r.random(n)*h; keep=np.ones(n,bool)
    if dens is not None: keep=r.random(n)<dens[ys.astype(int)%h,xs.astype(int)%w]
    for x,y,di,k,e,a in zip(xs,ys,d,keep,r.uniform(.6,1,n),r.uniform(0,np.pi,n)):
        if not k: continue
        R=di/2/mm; m=int(R*elong+2); yy,xx=np.mgrid[-m:m+1,-m:m+1].astype(np.float32)
        fx=x-int(x); fy=y-int(y); X=(xx-fx); Y=(yy-fy); ca,sa=np.cos(a),np.sin(a)
        U=(X*ca+Y*sa)/(R*elong); V=(-X*sa+Y*ca)/(R*e); q=1-(U*U+V*V)
        z=np.sqrt(np.clip(q,0,1))*di*0.42
        iy=(int(y)+np.arange(-m,m+1))%h; ix=(int(x)+np.arange(-m,m+1))%w
        D[np.ix_(iy,ix)]=np.maximum(D[np.ix_(iy,ix)],z)
    return D
def srgb(l): l=np.clip(l,0,1); return np.where(l<=.0031308,l*12.92,1.055*np.power(l,1/2.4)-.055)
def lin(s): return np.where(s<=.04045,s/12.92,((s+.055)/1.055)**2.4)
def save_rgb(p,a,lin_in=True):
    a=srgb(a) if lin_in else a
    cv2.imwrite(p,cv2.cvtColor((np.clip(a,0,1)*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR))
def save_nr(p,n,rough,cav):
    """R,G = normal xy, B = roughness, cavity goes to alpha of nothing: it is multiplied into albedo"""
    o=np.dstack([n[...,0]*.5+.5,n[...,1]*.5+.5,rough]); cv2.imwrite(p,cv2.cvtColor((np.clip(o,0,1)*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR))
def preview(alb,n,rough,sun=(-.55,.45,.7),amb=.35,size=1024):
    s=np.array(sun,np.float32); s/=np.linalg.norm(s); d=np.clip((n*s).sum(2),0,1)/s[2]
    img=alb*(d[...,None]*np.array([1.18,1.05,.88])[None,None]*1.0+np.array([.75,.95,1.25])[None,None]*amb)
    img=srgb(np.clip(img*.95,0,1)); img=(img*255).astype(np.uint8); return img[:size,:size]
