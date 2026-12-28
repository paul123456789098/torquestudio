# the look of the film: linear light in, printed picture out
import numpy as np, cv2, os
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
def load(p):
    import OpenEXR
    with OpenEXR.File(p) as f:
        c=f.channels()
        for k in ('RGB','RGBA'):
            if k in c: return np.asarray(c[k].pixels)[...,:3].astype(np.float32)
        return np.dstack([np.asarray(c[k].pixels) for k in 'RGB']).astype(np.float32)
def blur(a,s): 
    k=max(1,int(s/6)); 
    if k>1: h,w=a.shape[:2]; b=cv2.resize(a,(max(2,w//k),max(2,h//k)),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(b,(0,0),s/k,borderType=cv2.BORDER_REPLICATE); return cv2.resize(b,(w,h),interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REPLICATE)
def curve(x,toe=.020,con=1.18,wh=9.0):
    """print stock: soft shoulder, firm toe, middle grey stays"""
    x=np.maximum(x,0); g=.18; y=g*(x/g)**con; y=np.maximum(y-toe*.12,0); s=y*(1+y/(wh*wh))/(1+y*.80); return s
def sat(a,k): l=(a@np.array([.2126,.7152,.0722],np.float32))[...,None]; return np.maximum(l+(a-l)*k,0)
def srgb(x): x=np.clip(x,0,1); return np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055)
def film(a,ev=0,halo=.16,glow=.10,vig=.34,ca=.0011,s=1.12,con=1.18,toe=.020,shadow=(-.004,.0,.010),high=(1.03,1.0,.965)):
    h,w=a.shape[:2]; a=a*2**ev
    if ca:  # red and blue fall a little beside green towards the corners
        o=[]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); cx,cy=w/2,h/2
        for c,k in ((0,1+ca),(1,1),(2,1-ca)): o.append(a[...,c] if k==1 else cv2.remap(a[...,c],(xx-cx)/k+cx,(yy-cy)/k+cy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
        a=np.dstack(o)
    a=np.maximum(a,0); hot=np.maximum(a-.9,0); hot=hot/(1+hot*.12)
    if glow: a=a+glow*(.50*blur(hot,w*.004)+.32*blur(hot,w*.014)+.18*blur(hot,w*.05))
    if halo: r=blur(np.maximum(a-.55,0)/(1+np.maximum(a-.55,0)*.2),w*.0022); r2=blur(np.maximum(a-.8,0)/(1+np.maximum(a-.8,0)*.2),w*.007); l=(r+r2*.6)@np.array([.4,.4,.2],np.float32); a=a+halo*l[...,None]*np.array([1.,.26,.10],np.float32)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); d=((xx-w/2)/(w/2))**2*.62+((yy-h/2)/(w/2))**2*.9; a=a*(1-vig*np.clip(d,0,1.4)**1.25)[...,None]
    l=np.array([.2126,.7152,.0722],np.float32); y=(a@l)[...,None]; m=a.max(-1,keepdims=True); 
    b=curve(a,toe,con); c=curve(y,toe,con)/np.maximum(y,1e-6)*a; k=np.clip((m-.8)/4,0,1); b=b*.62+c*.38*(1-k)+b*.38*k   # keeps hue of saturated light, burns out to white
    b=sat(np.clip(b,0,None),s); q=np.clip((b@l)[...,None],0,1); b=b+np.array(shadow,np.float32)*(1-q)**4; b=b*(1+(np.array(high,np.float32)-1)*q); return srgb(b).astype(np.float32)
def grain(p,seed=0,amt=.030,size=1.15):
    """silver grain: strongest in the middle tones, softer than a pixel, slightly coloured"""
    h,w=p.shape[:2]; R=np.random.default_rng(seed); n=R.normal(0,1,(h,w,3)).astype(np.float32); n=n*.45+n.mean(-1,keepdims=True)*1.35; n=cv2.GaussianBlur(n,(0,0),size*.55); n/=n.std(); l=p.mean(-1,keepdims=True); return np.clip(p+n*amt*(.35+1.3*np.sqrt(np.clip(l*(1-l),0,1))),0,1)
def save(p,a,q=94): cv2.imwrite(p,(np.clip(a,0,1)[...,::-1]*255+.5).astype(np.uint8),[1,q])
if __name__=='__main__':
    import sys; a=load(sys.argv[1]); kw=eval('dict('+(sys.argv[3] if len(sys.argv)>3 else '')+')'); g=kw.pop('g',.03); p=film(a,**kw); save(sys.argv[2],grain(p,1,g) if g else p)
