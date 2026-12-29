# the lab: haze by distance, lens bloom, film curve, grain. EXR in, picture out
import numpy as np,cv2,sys,os; sys.path.insert(0,'/home/claude/w/blend'); from see import load
f32=np.float32
def read(p):
    ch=load(p); ks=list(ch); g=lambda s:[k for k in ks if s(k)][0]; rgb=np.stack([ch[g(lambda k,c=c:'Combined' in k and k.endswith('.'+c))].astype(f32) for c in 'RGB'],-1); z=ch[g(lambda k:k.endswith('Depth.Z') or k.endswith('Depth.V'))].astype(f32); v=None
    vs=[k for k in ks if '.Vector.' in k]
    if vs: v=np.stack([ch[[k for k in vs if k.endswith('.'+c)][0]].astype(f32) for c in 'XYZW'],-1)
    return rgb,np.minimum(z,2e4),v
def rays(W,H,lens=36/(2*.60),horizon=.66,yaw=0.,pitch=0.):
    a=36/lens; x=(np.arange(W)+.5)/W-.5; y=(horizon-(np.arange(H)+.5)/H)*H/W; X,Y=np.meshgrid(x*a,y*a); d=np.stack([X,np.ones_like(X),Y],-1); d/=np.linalg.norm(d,axis=-1,keepdims=True); c,s=np.cos(np.radians(yaw)),np.sin(np.radians(yaw)); return np.stack([d[...,0]*c+d[...,1]*s,-d[...,0]*s+d[...,1]*c,d[...,2]],-1).astype(f32)
def haze(rgb,z,dirs,sun,sig=1/1150.,col=(.74,.70,.71),glow=(1.9,1.25,.72),g=.80,k=1.,low=60.):
    mu=dirs@np.array(sun,f32); ph=(1-g*g)/np.power(1+g*g-2*g*mu,1.5)/ (4*np.pi); air=(np.array(col,f32)[None,None]*k+np.array(glow,f32)[None,None]*ph[...,None]*.55)
    up=np.maximum(dirs[...,2],0); d=np.where(z>1.5e4,low/np.maximum(up,low/2.6e4),z); t=np.exp(-d*sig).astype(f32); t=cv2.GaussianBlur(t,(0,0),.7,borderType=cv2.BORDER_REPLICATE)[...,None]; return rgb*t+air*(1-t) # the air is as soft on an edge as the edge itself
def blur(a,s): return cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REPLICATE)
def wide(a,s): # large blur at a small size
    k=max(1,int(s/3)); h,w=a.shape[:2]; b=cv2.resize(a,(max(8,w//k),max(8,h//k)),interpolation=cv2.INTER_AREA); return cv2.resize(blur(b,s/k),(w,h),interpolation=cv2.INTER_CUBIC)
M_IN=np.array([[.856627153,.0951212405,.0482516061],[.137318973,.761241991,.101439036],[.111898212,.0767994186,.811302368]],f32)
M_OUT=np.array([[1.12710058,-.110606643,-.0164939387],[-.141329763,1.15782370,-.0164939387],[-.141329763,-.110606643,1.25193641]],f32)
def film(c,ev=0.,con=1.0,sat=1.0,mix=.42):
    """negative and print: a soft inset keeps strong colours from clipping, then three slightly different curves, warm lights and cool shadows"""
    c=np.maximum(c*2.**ev,0); I=np.eye(3,dtype=f32)*(1-mix)+M_IN*mix; c=c@I.T; x=np.log2(np.maximum(c,1e-6)/.18)
    out=np.empty_like(c)
    for k,(g_,lift,sh,wh) in enumerate(((.98,.004,.04,1.0),(.965,.006,.0,.992),(.93,.014,-.06,.955))):
        s=1.12*con*g_; t=(x[...,k]+sh); y=1/(1+np.exp(-s*(t-.42)*.92)); y0=1/(1+np.exp(-s*(-9-.42)*.92)); y=(y-y0)/(1-y0); out[...,k]=lift+(wh-lift)*y
    l=(out@np.array([.2126,.7152,.0722],f32))[...,None]; out=l+(out-l)*sat*1.10; return np.clip(out,0,1)
def lens(rgb,s=1.,bloom=.055,hal=.035): # s: pixels per 1512 px of width
    hot=np.maximum(rgb-1.1,0); hot=hot/(1+hot*.12); W=rgb.shape[1]/1512*s; o=rgb+bloom*(.5*wide(hot,5*W)+.32*wide(hot,22*W)+.22*wide(hot,90*W)); r=wide(hot,3.2*W); o[...,0]+=hal*r.mean(-1)*1.6; o[...,1]+=hal*r.mean(-1)*.45; return o
def vig(c,k=.22): h,w=c.shape[:2]; q=max(h,w); x=np.linspace(-1,1,w)[None]*w/q; y=np.linspace(-1,1,h)[:,None]*h/q; r=(x*x+y*y); return c*(1-k*r/(1+.25*r))[...,None].astype(f32)
def grain(y,k=.022,seed=1,s=1.):
    r=np.random.default_rng(seed); h,w=y.shape[:2]; n=r.normal(size=(h,w,3)).astype(f32); n=.55*n+.45*n.mean(-1,keepdims=True)*1.7; n=blur(n,.62*s); n/=n.std(); l=y.mean(-1,keepdims=True); return np.clip(y+n*k*(.35+1.3*np.sqrt(np.clip(l*(1-l),0,1))),0,1)
def save(p,y,q=92): cv2.imwrite(p,(np.clip(y,0,1)[...,::-1]*255+.5).astype(np.uint8),[1,q])
if __name__=='__main__':
    from math import radians,sin,cos
    p,o=sys.argv[1:3]; ev=float(sys.argv[3]) if len(sys.argv)>3 else 0.; rgb,z,_=read(p); H,W=z.shape; print(W,H,'mean',rgb.mean((0,1)),'p99',np.percentile(rgb,99)); e,a=radians(float(os.environ.get("EL",13))),radians(float(os.environ.get("AZ",-104))); d=rays(W,H); c=haze(rgb,z,d,(sin(a)*cos(e),cos(a)*cos(e),sin(e))); c=lens(vig(c)); y=grain(film(c,ev),float(os.environ.get('GR',.008))); save(o,y)
