"""Development of the linear frame: lens glow, halation, film curve, grain. Same maths as the page uses."""
import numpy as np, cv2
def blur(a,s):
    k=max(1,int(s/3)); h,w=a.shape[:2]
    if k>1: b=cv2.resize(a,(max(1,w//k),max(1,h//k)),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(b,(0,0),s/k); return cv2.resize(b,(w,h),interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(a,(0,0),s)
def curve(x,a=1.55,toe=.012,white=7.):
    """soft shoulder, slight toe; x=1 is diffuse white"""
    x=np.maximum(x,0); y=1-np.exp(-x*a); y=y/(1-np.exp(-white*a)); return y
def develop(lin,ev=0.,glow=.035,hal=.05,sat=1.04,contrast=1.06,grain=.0,vig=.0,seed=1,a=1.55,tint=(1,1,1),raw=False):
    h,w=lin.shape[:2]; k=w/1920; x=np.minimum(lin*2**ev,60.).astype(np.float32)*np.array(tint,np.float32)
    g=.6*blur(x,6*k)+.3*blur(x,24*k)+.1*blur(x,90*k); x=x*(1-glow)+g*glow
    hot=np.maximum(x-1.4,0); hh=blur(hot,9*k); x[:,:,0]+=hh[:,:,0]*hal*1.0; x[:,:,1]+=hh[:,:,1]*hal*.35
    if vig: yy,xx=np.mgrid[0:h,0:w]; r2=((xx/w-.5)**2+((yy/h-.5)*h/w)**2); x*=(1/(1+r2*vig)**2)[:,:,None]
    y=curve(x,a); l=(y*[.2126,.7152,.0722]).sum(2,keepdims=True); y=l+(y-l)*sat
    y=np.clip(y,0,1); y=np.where(y<.0031308,y*12.92,1.055*np.power(np.maximum(y,1e-6),1/2.4)-.055); y=np.clip((y-.5)*contrast+.5,0,1)
    if grain:
        r=np.random.default_rng(seed); n=r.normal(size=(h,w,3)).astype(np.float32); n=n*.35+r.normal(size=(h,w,1)).astype(np.float32)*.8; n=cv2.GaussianBlur(n,(0,0),.62*max(k,.6)); n/=n.std(); L=y.mean(2,keepdims=True); y=np.clip(y+n*grain*(.25+np.sqrt(np.clip(L*(1-L)*4,0,1))*.9)*np.where(L>.985,.0,1),0,1)
    return y if raw else (y*255+.5).astype(np.uint8)
def develop16(lin,**k): return (develop(lin,raw=True,**k)*65535+.5).astype(np.uint16)
def save(p,rgb): cv2.imwrite(p,rgb[:,:,::-1])
