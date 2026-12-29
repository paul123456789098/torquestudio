# opens the shadows of a raw frame: every place gets the exposure it needs, edges stay clean, the paper does not burn
import numpy as np,cv2
A3=lambda *v:np.array(v,np.float32)
def grad(h,w,v,m,t):
    x=np.linspace(0,1,w,dtype=np.float32)[None,:,None]; st=lambda q:q*q*(3-2*q); return np.where(x<.52,v+(m-v)*st(np.clip(x/.52,0,1)),m+(t-m)*st(np.clip((x-.52)/.48,0,1)))
def air(h,w):
    """the air of the set: violet on the left, teal on the right"""
    y=np.linspace(-1,1,h,dtype=np.float32)[:,None,None]; return grad(h,w,A3(.030,.006,.115),A3(.016,.010,.085),A3(.002,.042,.075))*(1-.35*y*y)
LV=.95   # the same number stands in src2/main.js
def void(h,w,lv=LV):
    """exactly the light that stands behind the burst"""
    c=grad(h,w,A3(.10,.012,.42),A3(.040,.020,.205),A3(0,.16,.26)); u=(np.linspace(0,1,w,dtype=np.float32)[None,:]-.5)*1.15; v=(np.linspace(0,1,h,dtype=np.float32)[:,None]-.5)*.75; k=np.clip(1-np.sqrt(u*u+v*v),0,1); k=k*k*(3-2*k); return c*(.03+.97*k)[...,None]*lv
def opened(a,T=.29,k=.53,hi=2.8,lo=.25,haze=.7,flat=False,rad=.045,eps=.35,jar=None,own=.42):
    h,w=a.shape[:2]; a=np.maximum(a,0)
    if flat: a=a*2**lo; z=np.full((1,1,3),0,np.float32)+A3(.014,.011,.078)*haze
    else:
        s=max(1,w//640); q=cv2.resize(a,(w//s,h//s),interpolation=cv2.INTER_AREA) if s>1 else a; l=np.log2(q@A3(.35,.45,.20)+.0035); r=max(2,int(q.shape[1]*rad)); g=cv2.ximgproc.guidedFilter(l,l,r,eps); G=cv2.ximgproc.guidedFilter(l,g,max(2,r//2),eps*.6); ev=np.clip((np.log2(T)-G)*k,lo,hi)
        if s>1: ev=cv2.resize(ev,(w,h),interpolation=cv2.INTER_CUBIC)
        z=air(h,w)*haze
        if jar is not None: j=cv2.resize(jar,(w,h),interpolation=cv2.INTER_LINEAR); ev=ev*(1-j)+j*own; z=z*(1-j)[...,None]   # the product keeps its own light and its blacks
        a=a*np.exp2(ev)[...,None]
    L=(a@A3(.2126,.7152,.0722))[...,None]; return a+z*np.exp(-L*9.)
def behind(p,k,jar=None):
    """the light of the void behind a printed picture: p is the print, k how much"""
    x=np.maximum(void(*p.shape[:2]),0)*1.2746; y=.18*(x/.18)**1.18; y=np.maximum(y-.0024,0); v=y*(1+y/81.)/(1+y*.8); l=np.where(p<=.04045,p/12.92,((p+.055)/1.055)**2.4); L=(l@A3(.2126,.7152,.0722))[...,None]; j=0 if jar is None else cv2.resize(jar,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_LINEAR)[...,None]; l=l+v*k*np.exp(-L*14.)*(1-j); return np.where(l<=.0031308,l*12.92,1.055*np.clip(l,0,1)**(1/2.4)-.055).astype(np.float32)
