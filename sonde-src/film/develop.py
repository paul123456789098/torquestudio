# from the light a camera would see to a graded film frame. Linear EXR in, PNG/JPG out
import numpy as np, cv2, sys, os
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import OpenEXR
def load(p):
    f=OpenEXR.File(p); c=f.channels(); k=[n for n in c if n in('RGB','RGBA') or n.endswith('RGB') or n.endswith('.RGBA')]
    a=c[k[0]].pixels if k else np.stack([c[n].pixels for n in 'RGB'],-1); return np.ascontiguousarray(a[...,:3]).astype(np.float32)
def blur(a,s):
    k=max(1,int(s/3)); 
    if k>1: b=cv2.resize(a,(max(2,a.shape[1]//k),max(2,a.shape[0]//k)),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(b,(0,0),s/k,borderType=cv2.BORDER_REFLECT); return cv2.resize(b,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REFLECT)
def curve(x,toe=.0,con=1.0):
    """film stock: log exposure through a soft S, stays colourful in the lights. x linear, .18 = grey"""
    l=np.log2(np.maximum(x,1e-6)/.18); l=l*con; t=np.clip((l+7.2)/(7.2+5.4),0,1); y=t*t*t*(t*(6*t-15)+10)*.45+t**2.35*.55; return y
def film(a,ev=0.,wb=(1,1,1),halo=.10,bloom=.05,vig=.32,ca=.0009,con=1.,sat=1.06,shadow=(0,.0,.006),lights=(1,1,1),black=.012,grain=0.,seed=0,gamma=1.):
    h,w=a.shape[:2]; a=np.maximum(a,0)*np.float32(2.**ev)*np.float32(wb); a=np.minimum(a,60)
    if ca:   # the red and blue images are a hair larger and smaller, like in a real lens
        for c,s in((0,1+ca),(2,1-ca)): M=np.float32([[s,0,(1-s)*w/2],[0,s,(1-s)*h/2]]); a[...,c]=cv2.warpAffine(a[...,c],M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    d=w/2880; b=blur(a,7*d)*.45+blur(a,28*d)*.32+blur(a,110*d)*.23; a=a*(1-bloom)+b*bloom
    if halo:  # light that goes through the film, hits the back and returns red
        L=np.maximum(a.max(-1,keepdims=True)-.9,0)*a/np.maximum(a.max(-1,keepdims=True),1e-4); H=blur(L,11*d)*.6+blur(L,34*d)*.4; a=a+H*np.float32([1.,.26,.05])*halo
    y,x=np.mgrid[0:h,0:w].astype(np.float32); r=((x/w-.5)**2*4*.62+(y/h-.5)**2*4*.38); a=a*(1/(1+vig*r)**2)[...,None]
    Y=(a*np.float32([.25,.65,.10])).sum(-1,keepdims=True); a=np.maximum(Y+(a-Y)*sat,0); o=curve(a,con=con)
    # a little of the neighbours' dye in every layer, cooler shadows
    m=o.mean(-1,keepdims=True); o=o+(1-m)**3*np.float32(shadow); o=black+o*(1-black)*np.float32(lights)
    if grain:
        rng=np.random.default_rng(seed); g=rng.normal(size=(h,w,3)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),.62*max(1,d)); g/=g.std(); g=g*.55+g.mean(-1,keepdims=True)*.9; k=np.sqrt(np.clip(o,0,1)*(1-np.clip(o,0,1)*.8)+.02); o=o+g*k*grain
    return np.clip(o,0,1)**gamma
def save(o,p,q=95):
    rng=np.random.default_rng(1); o=(o*255+rng.random(o.shape,np.float32)-.0).clip(0,255).astype(np.uint8); cv2.imwrite(p,o[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,q] if p.endswith('jpg') else [])
if __name__=='__main__':
    kw={k:eval(v) for k,v in (s.split('=') for s in sys.argv[3:])}; a=load(sys.argv[1]); print('p50 %.4f p90 %.4f p99 %.3f max %.1f'%(*np.percentile(a.max(-1),[50,90,99]),a.max())); save(film(a,**kw),sys.argv[2])
