# the lab: linear light -> lens (veil, halation, falloff) -> negative and print -> grain. The page does the same in a shader; this is the reference.
import numpy as np, cv2
def lum(c): return c@np.array([.2126,.7152,.0722],np.float32)
def blur(c,s):
    H,W=c.shape[:2]
    if s<3: return cv2.GaussianBlur(c,(0,0),s)
    k=max(1,int(s/3)); a=cv2.resize(c,(max(2,W//k),max(2,H//k)),interpolation=cv2.INTER_AREA); a=cv2.GaussianBlur(a,(0,0),s/k); return cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
def lens(c,k=1.,hal=1.):
    """light that strays in the glass and in the film base"""
    W=c.shape[1]; c=np.minimum(c,60.); g=.0; out=c.copy(); 
    for s,a in ((.0016,.10),(.006,.055),(.022,.035),(.075,.024)): b=blur(c,W*s); out+=a*k*(b-c*(.55 if s<.01 else .2)); 
    h=np.clip(c-1.1,0,14); h=blur(h,W*.0032)*.6+blur(h,W*.009)*.4; out+=hal*h*np.array([.085,.022,.004],np.float32); return np.maximum(out,0)
def curve(x,toe=.0,sh=.18):
    """filmic print: soft toe, long shoulder; x is linear exposure with .18 as grey"""
    x=np.maximum(x,0)
    a,b,c_,d,e=2.55,.045,2.45,.62,.15; return np.clip((x*(a*x+b))/(x*(c_*x+d)+e),0,1)
def develop(c,ev=0.,warm=(1.,1.,1.),sat=1.,contrast=1.,vig=.30,split=1.):
    c=np.maximum(c,0)*2.**ev*np.array(warm,np.float32); H,W=c.shape[:2]
    if vig: y,x=np.mgrid[0:H,0:W].astype(np.float32); r2=((x-W/2)/(W/2))**2+((y-H/2)/(W/2))**2; c=c/(1+vig*r2)[...,None]**2
    # dyes are not perfect: channels leak into each other, bright things lose their colour
    M=np.array([[.900,.075,.025],[.045,.905,.050],[.020,.085,.895]],np.float32); c=c@M.T; l=lum(c)[...,None]; c=l+(c-l)*sat*1.12
    c=np.maximum(c,0); x=curve(c*.92)
    if contrast!=1: x=np.clip(.42+(x-.42)*contrast,0,1)
    l=lum(x)[...,None]; x=x+split*((1-l)**3*np.array([-.010,.000,.014],np.float32)+l*(1-l)*4*np.array([.010,.002,-.010],np.float32)*(.5+l)); return np.clip(x,0,1)
def grain(x,seed=0,amt=1.,size=1.):
    r=np.random.default_rng(seed); H,W=x.shape[:2]; n=r.standard_normal((H,W,3)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),.55*size)+.45*cv2.GaussianBlur(r.standard_normal((H,W,3)).astype(np.float32),(0,0),1.25*size)*1.6; m=n.mean(-1,keepdims=True); n=m*.8+(n-m)*.35; l=lum(x)[...,None]; a=.034*np.sqrt(np.clip(l*(1.02-l),0,1)+.02)*2.; return np.clip(x+n*a*amt,0,1)
def write(fn,x,q=92): cv2.imwrite(fn,(np.clip(x,0,1)[...,::-1]*255+.5).astype(np.uint8),[1,q] if fn.endswith('jpg') else [])
