# light that is cheaper to add by hand than to trace: bokeh of far dew, shafts in the mist. all in scene light, before the lens
import numpy as np, cv2, math
from grade import *
nz=lambda a:a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
class Cam:
    """y up millimetres in, pixels out"""
    def __init__(s,loc,tgt,lens,fstop,focus,w,h): s.o=np.array(loc,float); s.f=nz(np.array(tgt,float)-s.o); s.r=nz(np.cross(s.f,[0,1,0])); s.u=np.cross(s.r,s.f); s.L=lens; s.A=lens/fstop; s.w,s.h=w,h; s.k=lens/36*w; s.s=float((np.array(focus,float)-s.o)@s.f) if np.ndim(focus) else float(focus)
    def p(s,P): d=np.asarray(P,float)-s.o; z=d@s.f; return np.stack([s.w/2+(d@s.r)/z*s.k,s.h/2-(d@s.u)/z*s.k,z],-1)
    def dirp(s,v): v=np.array(v,float); z=v@s.f; return np.array([s.w/2+(v@s.r)/z*s.k,s.h/2-(v@s.u)/z*s.k])
    def coc(s,z): return s.A*np.abs(z-s.s)/np.maximum(z,1)*s.L/(s.s-s.L)/36*s.w/2      # radius in px
def disc(R,blades=9,rot=.3,ring=.55,eye=(0,0),ss=1):
    n=int(math.ceil(R+1.5)); y,x=np.mgrid[-n:n+1,-n:n+1].astype(np.float32); r=np.hypot(x,y)+1e-6; a=np.arctan2(y,x)+rot; k=2*math.pi/blades; ed=math.cos(k/2)/np.cos((a%k)-k/2); ed=.55+.45*ed; q=r/(R*ed); m=np.clip((1-q)*R+.5,0,1)
    if eye[0] or eye[1]: r2=np.hypot(x-eye[0]*R,y-eye[1]*R)/(R*1.08); m*=np.clip((1-r2)*R+.5,0,1)
    m=m*(1-ring+ring*np.clip(q,0,1)**3*1.6); m*=1+.10*np.sin(r*.9); return m/max(m.sum(),1e-6)
def glints(c,z,cam,P,sund,n=320,gain=1.,seed=3,col=(1.,.80,.50),spread=24.,minz=900.,rmin=3.):
    r=np.random.default_rng(seed); q=cam.p(P); d=nz(P-cam.o); th=np.degrees(np.arccos(np.clip(d@nz(np.array(sund,float)),-1,1))); I=np.exp(-(th/spread)**2)*np.exp(r.normal(size=len(P))*1.7-1.2); R=cam.coc(q[:,2]); h,w=c.shape[:2]; ok=(q[:,2]>minz)&(q[:,0]>-60)&(q[:,0]<w+60)&(q[:,1]>-60)&(q[:,1]<h+60)&(R>rmin*w/1920); i=np.where(ok)[0]
    if not len(i): return c
    i=i[np.argsort(-I[i])[:n]]; o=np.zeros_like(c); col=np.array(col,np.float32); near=(z<minz*.72).astype(np.float32); near=cv2.GaussianBlur(near,(0,0),1.2*w/1920)
    for j in i:
        x,y,zz=q[j]; rad=float(R[j]); ex=(x-w/2)/w*2; ey=(y-h/2)/h*1.1; k=disc(rad,eye=(-ex*.42,-ey*.42)); m=k.shape[0]//2; X,Y=int(round(x)),int(round(y)); x0,x1,y0,y1=max(0,X-m),min(w,X+m+1),max(0,Y-m),min(h,Y+m+1)
        if x1<=x0 or y1<=y0: continue
        a=k[y0-Y+m:y1-Y+m,x0-X+m:x1-X+m]; t=col*(1+.18*r.normal(size=3)).clip(.5,1.5); o[y0:y1,x0:x1]+=(a*I[j]*gain*(w/1920.)**2*260)[...,None]*t
    return c+o*(1-near)[...,None]
def shafts(c,z,cam,sund,gain=.5,far=2300.,steps=56,length=.62,col=(1.,.74,.42),m=None):
    """light scattered along the way from the sun, cut by whatever stands before it"""
    h,w=c.shape[:2]; W,H=w//4,h//4; s=cam.dirp(sund)/4; l=np.minimum(cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA)@np.array([.3,.6,.1],np.float32),7.)*np.clip((cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA)-far)/far,0,1); Y,X=np.mgrid[0:H,0:W].astype(np.float32); g=np.exp(-((X-s[0])**2+(Y-s[1])**2)/(2*(W*.10)**2)); l=l*(.15+g*1.2); a=np.zeros_like(l); wt=0
    for i in range(steps): t=1-length*i/steps; k=.965**i; a+=k*cv2.remap(l.astype(np.float32),(s[0]+(X-s[0])*t).astype(np.float32),(s[1]+(Y-s[1])*t).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); wt+=k
    a=cv2.GaussianBlur((a/wt).astype(np.float32),(0,0),1.2); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC); return c+gain*(a*(.30+.70*(np.clip((z-700)/900,0,1) if m is None else m)))[...,None]*np.array(col,np.float32)
