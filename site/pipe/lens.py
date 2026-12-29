# a longer lens. what stands far behind the ball goes out of focus the way a wide open telephoto puts it there: light is spread, not pixels, so lamps open into discs and the net and the rain melt
import numpy as np,cv2
def disc(r):
    # a round aperture with a soft rim. r in pixels
    n=int(np.ceil(r))+1; y,x=np.mgrid[-n:n+1,-n:n+1].astype('f'); d=np.sqrt(x*x+y*y); k=np.clip(r+.5-d,0,1)*(1+.10*np.clip(d/max(r,1e-3),0,1)**4); return k/k.sum()
def spread(a,r):
    # disc blur of any width at a fair price: wide discs are laid on a smaller picture
    if r<.7: return a
    s=1
    while r/s>9 and s<8: s*=2
    h,w=a.shape[:2]
    if s>1: q=cv2.resize(a,(w//s,h//s),interpolation=cv2.INTER_AREA)
    else: q=a
    k=disc(r/s); q=cv2.filter2D(q,-1,k,borderType=cv2.BORDER_REPLICATE)
    if s>1: q=cv2.GaussianBlur(q,(0,0),.55); q=cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC)
    return q
def wide(x,rad,keep=None,steps=(0,2,5,10,18,30,48,70)):
    # x: light, rad: how wide each point is spread, keep: what stays as it was filmed, 0..1, over everything. from the far end to the near one
    x=x.astype('f'); S=[s for s in steps if s<=rad.max()*1.2]+[]; S=S or [0]; k=1-(keep if keep is not None else 0); H,W=rad.shape; out=None; cov=None
    for i in range(len(S)-1,-1,-1):
        lo=S[i-1] if i>0 else None; hi=S[i+1] if i<len(S)-1 else None; w=np.ones_like(rad)
        if hi is not None: w=np.minimum(w,np.clip((hi-rad)/(hi-S[i]),0,1))
        else: w=np.where(rad>=S[i],1,w)
        if lo is not None: w=np.minimum(w,np.clip((rad-lo)/(S[i]-lo),0,1))
        else: w=np.where(rad<=S[i],1,w)*np.where(rad<=S[i],1,1)
        if hi is not None and lo is None: w=np.clip((hi-rad)/(hi-S[i]),0,1)
        w=(w*k).astype('f')
        if w.max()<1e-3: continue
        c=spread(np.dstack([x*w[...,None],w]),S[i]); a=np.clip(c[...,3:4],0,1)
        if out is None: out=c[...,:3]; cov=a
        else: out=c[...,:3]+out*(1-a); cov=a+cov*(1-a)
    if out is None: return x
    # behind the thing in focus nobody saw anything: it is filled with the light around it
    miss=cov<.98
    if miss.any():
        y=out.copy(); c=cov.copy()
        for s in (6,16,40,90): b=spread(np.dstack([out,cov]),s); a=b[...,3:4]; y=np.where(c<.6,b[...,:3]/np.maximum(a,1e-4),y); c=np.maximum(c,np.where(a>.02,.6,0))
        out=np.where(cov>.55,out/np.maximum(cov,1e-3),y)
    if keep is not None: out=out*(1-keep[...,None])+x*keep[...,None]
    return out.astype('f')
