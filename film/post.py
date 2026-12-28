# from scene light to film: the lens, the emulsion, the print
import numpy as np, cv2, os, sys
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
def load(p):
    try:
        import OpenEXR; f=OpenEXR.File(p); c=f.parts[0].channels if hasattr(f,'parts') else f.channels()
        for k in('RGB','RGBA','Combined.RGB','Combined.RGBA','ViewLayer.Combined.RGBA'):
            if k in c: return np.asarray(c[k].pixels)[...,:3].astype(np.float32)
        return np.stack([np.asarray(c[k].pixels) for k in('R','G','B')],-1).astype(np.float32)
    except Exception as e: a=cv2.imread(p,cv2.IMREAD_UNCHANGED); return a[...,2::-1].astype(np.float32)
def blur(a,s): 
    k=max(1,int(s/3)); h,w=a.shape[:2]; b=cv2.resize(a,(max(1,w//k),max(1,h//k)),interpolation=cv2.INTER_AREA) if k>1 else a; b=cv2.GaussianBlur(b,(0,0),s/k,borderType=cv2.BORDER_REFLECT); return cv2.resize(b,(w,h),interpolation=cv2.INTER_CUBIC) if k>1 else b
def lens(x,exp=1.,bloom=.055,hal=.05,vig=.42,ca=.0011,veil=.006,ana=0.):
    h,w=x.shape[:2]; u=w/1920.; x=np.maximum(x,0)*exp
    br=np.minimum(x,40.); g=blur(br,6*u)*.45+blur(br,22*u)*.30+blur(br,80*u)*.17+blur(br,260*u)*.08; y=x*(1-bloom)+g*bloom
    hi=np.maximum(br.max(-1)-1.1,0); r=blur(hi,9*u)*.65+blur(hi,26*u)*.35; y[...,0]+=r*hal; y[...,1]+=r*hal*.20                       # light scattered back off the film base
    if ana: s=np.maximum(br-3.,0); k=cv2.blur(s,(int(700*u)|1,1)); k=cv2.blur(k,(int(300*u)|1,3)); y+=k*np.array([.25,.55,1.],np.float32)*ana
    y+=blur(br,500*u).mean((0,1))*veil
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X=(xx-w/2)/(w/2); Y=(yy-h/2)/(w/2); r2=X*X+Y*Y; v=1/(1+vig*r2)**2; y*=v[...,None]
    if ca:
        for c,s in((0,1+ca),(2,1-ca)): M=np.float32([[s,0,w/2*(1-s)],[0,s,h/2*(1-s)]]); y[...,c]=cv2.warpAffine(y[...,c],M,(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
    return y
def _curve(x,toe=.0,con=1.32,mid=.18,sh=4.2):
    """print density curve in log exposure: soft toe, long shoulder"""
    l=np.log2(np.maximum(x,1e-6)/mid); a=l*con*.155; y=1/(1+np.exp(-4*a)); return y
def film(y,con=1.28,sat=1.06,warm=0.,lift=.0):
    # dyes are not clean: a little of each layer in the others, more in the lights
    M=np.array([[.93,.055,.015],[.03,.935,.035],[.01,.07,.92]],np.float32); y=np.maximum(y@M.T,0)
    L=y@np.array([.25,.65,.10],np.float32); y=L[...,None]+(y-L[...,None])*sat; z=_curve(np.maximum(y,0),con=con)
    z=(z-.004)/(.985-.004); z=np.clip(z,0,1)
    # shadows go cold and green, lights a touch warm
    l=z@np.array([.3,.6,.1],np.float32); s=np.clip(1-l*2.2,0,1)[...,None]; t=np.clip(l*1.6-.6,0,1)[...,None]; z=z+s*l[...,None]*np.array([-.10,.012,.055],np.float32)+t*np.array([.010,.004,-.016],np.float32)
    return np.clip(z+lift,0,1)
def grain(z,k=.028,seed=0,size=1.25):
    h,w=z.shape[:2]; R=np.random.default_rng(seed); n=R.normal(size=(int(h/size),int(w/size),3)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),.55); n/=n.std(); n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); m=n.mean(-1,keepdims=True); n=m*1.25+(n-m)*.55; l=z@np.array([.3,.6,.1],np.float32); a=k*(.35+2.6*np.sqrt(np.maximum(l,0))*(1-l)**1.1)[...,None]; return np.clip(z+n*a,0,1)
def develop(p,out=None,exp=1.,gr=.028,**kw):
    x=load(p) if isinstance(p,str) else p; f={k:kw.pop(k) for k in('con','sat','warm','lift') if k in kw}; y=film(lens(x,exp,**kw),**f); y=grain(y,gr) if gr else y; o=(y*255+.5).astype(np.uint8)
    if out: cv2.imwrite(out,o[...,::-1],[1,93])
    return o
if __name__=='__main__': develop(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 1.)
