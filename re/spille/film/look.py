# the lens and the film in numpy: same maths as in the page
import numpy as np, cv2
def grain(h,w,seed=1,size=1.35):
    r=np.random.default_rng(seed); n=np.stack([cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),size*.42) for _ in range(3)],2); n/=n.std(); m=n.mean(2,keepdims=True); return .72*m/m.std()+.45*n
def film(lin,ex=1.,hal=1.,gr=1.,vig=1.,seed=1):
    """lin: linear rgb, display out 0..1"""
    h,w=lin.shape[:2]; x=np.maximum(lin*ex,0); lum=x@np.array([.2126,.7152,.0722]); hi=x*np.clip((lum-.75)/1.2,0,1)[...,None]; hi=np.minimum(hi,14.); s=w/1920.
    b1=cv2.GaussianBlur(hi,(0,0),5*s); b2=cv2.GaussianBlur(cv2.resize(hi,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),22*s/4); b2=cv2.resize(b2,(w,h)); b3=cv2.GaussianBlur(cv2.resize(hi,(w//8,h//8),interpolation=cv2.INTER_AREA),(0,0),90*s/8); b3=cv2.resize(b3,(w,h))
    x=x+hal*(b1*np.array([.10,.035,.012])*1.1+b2*np.array([.075,.030,.016])+b3*np.array([.030,.024,.026])*1.3)
    Y,X=np.mgrid[0:h,0:w].astype(np.float32); r2=((X/w-.5)**2+((Y/h-.5)*h/w)**2)*4; x*=(1-vig*.42*np.clip(r2,0,2))[...,None].clip(.2,1); y=tone(x)
    L=y.mean(2,keepdims=True); y=y+gr*grain(h,w,seed)*(.007+.034*np.sqrt(np.clip(L,0,1))*(1-L*.75)); return np.clip(y,0,1)
AGX=np.array([[.842479062253094,.0784335999999992,.0792237451477643],[.0423282422610123,.878468636469772,.0791661274605434],[.0423756549057051,.0784336,.879142973793104]]); INV=np.linalg.inv(AGX)
def tone(x,sat=1.32,pw=1.16):
    v=np.maximum(x@AGX.T,1e-10); v=(np.clip(np.log2(v),-12.47393,4.026069)+12.47393)/16.5; v2=v*v; v4=v2*v2; v=15.5*v4*v2-40.14*v4*v+31.96*v4-6.868*v2*v+.4298*v2+.1191*v-.00232; v=np.clip(v@INV.T,0,1)**pw; l=(v@np.array([.2126,.7152,.0722]))[...,None]; return np.clip(l+sat*(v-l),0,1)
def rdexr(p,ch=None):
    import OpenEXR; f=OpenEXR.File(p); return f
