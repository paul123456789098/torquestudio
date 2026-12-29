# linear render -> what the film stock and the lens make of it
import numpy as np, cv2, sys, os, OpenEXR
def load(p):
    c={}
    for q in OpenEXR.File(p).parts: c.update(q.channels)
    k=[n for n in c if n.endswith('Combined') or n in('RGB','RGBA')]
    if k: return c[k[0]].pixels[...,:3].astype(np.float32)
    b=[n[:-1] for n in c if n.endswith('.R') or n=='R']; b=sorted(b,key=lambda n:('Combined' not in n,len(n)))[0]; return np.dstack([c[b+q].pixels for q in 'RGB']).astype(np.float32)
def depth(p):
    for q in OpenEXR.File(p).parts:
        for n,c in q.channels.items():
            if n.split('.')[-1] in('Z','V') or 'Depth' in n: return c.pixels.astype(np.float32).reshape(c.pixels.shape[:2]) if c.pixels.ndim==2 else c.pixels[...,0].astype(np.float32)
def calm(f,z,far=36.,k=.00125):
    """what is far behind is out of focus anyway: whatever fleck is left in a blurred lamp goes, the edge of everything near stays"""
    w=cv2.medianBlur(((z>far)*255).astype(np.uint8),11)>127; m=w.astype(np.float32); W=f.shape[1]; s=max(1.1,k*W); den=cv2.GaussianBlur(m,(0,0),s); num=cv2.GaussianBlur(f*m[...,None],(0,0),s); keep=cv2.GaussianBlur(cv2.erode(w.astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),2.2)[...,None]; return (f*(1-keep)+num/np.maximum(den,1e-3)[...,None]*keep).astype(np.float32)
def clean(p): return calm(load(p),depth(p))
def agx(c,power=1.18,sat=1.12):
    A=np.array([[.856627153315983,.0951212405381588,.0482516061458583],[.137318972929847,.761241990602591,.101439036467562],[.11189821299995,.0767994186031903,.811302368396859]]); B=np.array([[1.1271005818144368,-.11060664309660323,-.016493938717834573],[-.1413297634984383,1.157823702216272,-.016493938717834257],[-.14132976349843826,-.11060664309660294,1.2519364065950405]])
    R=np.array([[.6274,.3293,.0433],[.0691,.9195,.0113],[.0164,.0880,.8956]]); Q=np.array([[1.6605,-.5876,-.0728],[-.1246,1.1329,-.0083],[-.0182,-.1006,1.1187]])
    c=c@R.T; c=c@A.T; c=np.maximum(c,1e-10); c=np.clip((np.log2(c)+12.47393)/(4.026069+12.47393),0,1); x2=c*c; x4=x2*x2; c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232; c=np.maximum(c,0)**power; l=(c*[.2126,.7152,.0722]).sum(-1,keepdims=True); c=l+(c-l)*sat; c=c@B.T; c=np.maximum(c,0)**2.2; return np.clip(c@Q.T,0,1)
def srgb(c): return np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
def wide(a,s,q):
    h,w=a.shape[:2]; m=cv2.resize(a,(max(1,w//q),max(1,h//q)),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(m,(0,0),s/q),(w,h),interpolation=cv2.INTER_LINEAR)
def film(im,exp=1.,seed=1,grain=.028,hal=.16,vig=.22,soft=.45,ca=.0009,power=1.18,sat=1.12,flare=0.,mist=0.):
    im=im[...,:3].astype(np.float32)*exp; h,w=im.shape[:2]; k=w/1512
    if ca: # the lens: colours part a little towards the edge
        Y,X=np.mgrid[0:h,0:w].astype(np.float32); cx,cy=(w-1)/2,(h-1)/2
        for i,s in ((0,1+ca),(2,1-ca)): im[...,i]=cv2.remap(im[...,i],(X-cx)*s+cx,(Y-cy)*s+cy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if soft: im=cv2.GaussianBlur(im,(0,0),soft*k)
    if hal: # light that bounces off the back of the film: red first
        b=np.maximum(im-.75,0); b=np.minimum(b,12); g1=cv2.GaussianBlur(b,(0,0),5*k); g2=wide(b,22*k,4); g3=wide(np.minimum(im,6),75*k,8); im=im+hal*(g1*[.95,.34,.12]*.7+g2*[1.,.42,.20]*.5)+g3*[.030,.026,.026]
    if flare or mist: # an anamorphic lens draws a bright lamp out sideways; wet air glows round it
        q=8; m=cv2.resize(np.maximum(im-9,0),(w//q,h//q),interpolation=cv2.INTER_AREA); m=np.minimum(m,150)
        if flare: a=sum(cv2.GaussianBlur(m,(0,0),sigmaX=sx*k/q,sigmaY=.62)*g for sx,g in ((40,.30),(130,.42),(380,.50))); im=im+cv2.resize(a*np.float32([.30,.55,1.])*flare,(w,h),interpolation=cv2.INTER_CUBIC).clip(0)
        if mist: a=cv2.GaussianBlur(m,(0,0),46*k/q)*.6+cv2.GaussianBlur(m,(0,0),150*k/q); im=im+cv2.resize(a*np.float32([1.,.93,.86])*mist,(w,h),interpolation=cv2.INTER_LINEAR)
    y,x=np.mgrid[0:h,0:w]; r=np.hypot((x-w/2)/(w/2),(y-h/2)/(w/2)); im=im*(1-vig*np.clip(r,0,1.3)**2.2)[...,None]; c=srgb(agx(im,power,sat))
    if grain: # clumps of silver, strongest in the middle tones
        rng=np.random.default_rng(seed); n=rng.standard_normal((h,w,3)).astype(np.float32); m=rng.standard_normal((h,w,1)).astype(np.float32); n=cv2.GaussianBlur(n*.45+m*.9,(0,0),.62*k)*1.75; l=c.mean(-1,keepdims=True); c=c+n*grain*(.35+1.3*np.sqrt(np.clip(l*(1.05-l),0,1)))
    return np.clip(c,0,1)
if __name__=='__main__':
    i,o=sys.argv[1:3]; e=float(sys.argv[3]) if len(sys.argv)>3 else 1.; im=load(i); print(im.shape,'median',np.median(im),'max',im.max()); c=film(im,e); cv2.imwrite(o,(c[...,::-1]*255+.5).astype(np.uint8),[1,93])
