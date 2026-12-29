# the lab: linear light -> film. The page does the same in its shader
import OpenEXR,numpy as np,cv2,sys,json,os,glob
sys.path.insert(0,'/home/claude/work'); from sim import A1,A2,R1,R2
def load(p):
    f=OpenEXR.File(p,separate_channels=True); return {k:v.pixels for q in f.parts for k,v in q.channels.items()}
def layers(p):
    c=load(p); o={}
    for k in c:
        n,_,x=k.rpartition('.')
        if x=='R' and n+'.G' in c: o[n.split('.')[-1] if '.' in n else n]=np.nan_to_num(np.stack([c[n+'.'+q] for q in 'RGB'],-1).astype(np.float32),posinf=1e3)
        if k in('z.V','z') or k.startswith('z.'): o['z']=c[k].astype(np.float32)
    return o
def agx(x,look=(1.0,1.18,1.18)):
    """AgX with a film look on top: slope, power, saturation"""
    x=np.maximum(x,0)@R1.T@A1.T; x=np.clip((np.log2(np.maximum(x,1e-10))+12.47393)/(4.026069+12.47393),0,1); x2=x*x; x4=x2*x2; y=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232
    s,p,sa=look; y=np.maximum(y*s,0)**p; l=(y@np.array([.2126,.7152,.0722]))[...,None]; y=l+(y-l)*sa
    y=y@A2.T; y=np.maximum(y,0)**2.2; y=y@R2.T; y=np.clip(y,0,1); return np.where(y<.0031308,y*12.92,1.055*np.maximum(y,1e-9)**(1/2.4)-.055)
def blur(a,s): return cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REPLICATE)
def glow(c,W,k=.05,hal=.035):
    """bloom of the lens and the red halo of film round bright lamps"""
    h=np.minimum(c,60); s=W/1512; b=.45*blur(h,3*s)+.28*blur(h,10*s)+.17*blur(h,32*s)+.10*blur(h,96*s); r=blur(np.maximum(h-1.2,0),5*s); return c*(1-k)+b*k+r*np.array([1,.30,.07])*hal
def haze(c,z,d=.012,col=None,mx=.75):
    t=np.exp(-np.minimum(z,400)*d)[...,None]; t=np.maximum(t,1-mx); H,W=z.shape; f=blur(np.minimum(c,4),W/14) if col is None else np.array(col); return c*t+f*(1-t)
def film(c,ev=0,wb=(1,1,1),look=(1.0,1.18,1.18),vig=.16):
    H,W=c.shape[:2]; y,x=np.mgrid[0:H,0:W]; q=((x/W-.5)**2+((y/H-.5)*H/W)**2)*4; return agx(c*np.array(wb)*2.0**ev*(1-vig*q)[...,None],look)
def save(p,a,q=94): cv2.imwrite(p,(np.clip(a,0,1)*255+np.random.default_rng(0).random(a.shape)-.5+.5).clip(0,255).astype(np.uint8)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,q])
def find(o): return o+'.exr' if os.path.exists(o+'.exr') else sorted(glob.glob(o+'*.exr'))[-1]
def mix(L,w): return sum(L[k]*np.array(v,np.float32) for k,v in w.items() if k in L)
def rays(cam,W,H):
    """world position of every pixel out of its distance (Blender depth is along the axis)"""
    s=cam['sensor']/cam['lens']; x=((np.arange(W)+.5)/W-.5+cam['sx'])*s; y=(.5-(np.arange(H)+.5)/H)*s*H/W+cam['sy']*s; X,Y=np.meshgrid(x,y); return X,Y,np.array(cam['m'])
def world(z,cam):
    H,W=z.shape; X,Y,m=rays(cam,W,H); z=np.minimum(z,400); P=np.stack([X*z,Y*z,-z,np.ones_like(z)],-1); return (P@m.T)[...,:3].astype(np.float32)
def art(name):
    a=cv2.imread('/home/claude/work/blend/tex/'+name)[:,:,::-1].astype(np.float32)/255; return np.where(a<.04045,a/12.92,((a+.055)/1.055)**2.4)
def cookie(P,lamp,yaw,pitch,hw,img,asp=1.5,leak=.02,warm=(1,.62,.30),mirror=False):
    """what the lantern throws into every direction: the picture inside its frame, a little warm leak outside"""
    d=P-np.array(lamp,np.float32); y,p=np.radians(yaw),np.radians(pitch); f=np.array([np.cos(y)*np.cos(p),np.sin(y)*np.cos(p),np.sin(p)]); r=np.array([np.sin(y),-np.cos(y),0]); u=np.cross(r,f)
    df=d@f; px=(d@r)/np.maximum(df,1e-4)/hw; py=(d@u)/np.maximum(df,1e-4)/(hw/asp); ok=(df>0); H,W=img.shape[:2]; s=cv2.remap(img,((px*(-1 if mirror else 1)+1)/2*W-.5).astype(np.float32),((1-py)/2*H-.5).astype(np.float32),cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT)
    e=np.clip((1-abs(px))/.012,0,1)*np.clip((1-abs(py))/.018,0,1)*ok; return s*e[...,None]+leak*np.array(warm)*(1-e[...,None])
