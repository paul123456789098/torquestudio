# the film: from scene light to a graded frame. exposure, halation and bloom, lens, print curve, grain
import numpy as np, cv2, sys, os
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
def load(p,mist=False):
    import OpenEXR
    with OpenEXR.File(p) as f:
        ch={}
        for q in f.parts: ch.update({k:v.pixels for k,v in q.channels.items()})
        k=next((k for k in ch if k.endswith('Combined')),None) or next((k for k in ch if k.endswith('RGB') or k.endswith('RGBA')),None); a=ch[k] if k else np.stack([ch[c] for c in 'RGB'],-1); m=next((ch[c] for c in ch if 'Mist' in c),None)
    x=np.nan_to_num(np.asarray(a)[...,:3].astype('f'),nan=0,posinf=50); return (x,None if m is None else np.asarray(m).astype('f').reshape(x.shape[:2])) if mist else x
def air(x,m,k=.55,near=6,far=206,tone=(.62,.52,.46)):
    # evening air: distance washes into the light of the horizon; the sky itself is left alone
    if m is None: return x
    d=near+(far-near)*np.clip(m,0,1); a=(1-np.exp(-(d/210.)**1.25))*k; a=np.where(m>.995,0,a)[...,None]; hx=cv2.GaussianBlur(np.minimum(x,3),(0,0),x.shape[1]*.10); hz=hx*.55+np.array(tone,'f')*hx.mean()/np.mean(tone)*.45; return x*(1-a)+hz*a
def curve(x,toe=.0,con=1.0):
    # log exposure into an S: soft shoulder like a print, a little lift in the blacks
    l=np.log2(np.maximum(x,1e-6)/.18); t=(l+8.6)/14.2; t=np.clip(t,0,1); y=t**2.35*(3.02-2.02*t**1.35); return np.clip(y,0,1)
def film(x,ev=0,seed=1,grain=1.0,bloom=1.0,vig=.32,wb=(1,1,1),sat=1.06,hal=1.0,out=None):
    h,w=x.shape[:2]; x=x*2**ev*np.array(wb,'f'); k=w/3024
    yy,xx=np.mgrid[0:h,0:w].astype('f'); r2=((xx/w-.5)**2*3.3+(yy/h-.5)**2); x=x*(1-vig*np.clip(r2,0,1)**1.1*1.5)[...,None]
    br=np.maximum(x-1.1,0); br=np.minimum(br,14); g=lambda s:cv2.GaussianBlur(br,(0,0),max(.6,s*k)); x=x+bloom*(.10*g(9)+.055*g(38)+.03*g(150)); hh=cv2.GaussianBlur(br.max(2),(0,0),max(.7,15*k)); x=x+hal*hh[...,None]*np.array([.085,.018,.004],'f')
    # neighbouring dyes leak: bright colours go towards white instead of clipping
    M_=np.array([[.86,.10,.04],[.07,.86,.07],[.03,.10,.87]],'f'); x=x@M_.T
    y=curve(x); L=(y@np.array([.27,.67,.06],'f'))[...,None]; y=L+(y-L)*sat
    # split tone: cool shadows, warm lights
    y=y+np.array([-.010,-.002,.016],'f')*(1-L)**3+np.array([.012,.003,-.012],'f')*L**2
    rg=np.random.default_rng(seed); n=rg.normal(0,1,(h,w)).astype('f'); n=cv2.GaussianBlur(n,(0,0),.62)*1.9; nc=cv2.GaussianBlur(rg.normal(0,1,(h,w,3)).astype('f'),(0,0),.8)*1.5
    amp=grain*.030*(np.clip(L,0,1)*(1.15-L))**.5*1.6; y=y+(n[...,None]*.8+nc*.35)*amp; return np.clip(y,0,1)
def save(y,p,q=92): cv2.imwrite(p,(np.clip(y,0,1)[:,:,::-1]*255+.5).astype('uint8'),[cv2.IMWRITE_JPEG_QUALITY,q])
if __name__=='__main__':
    p=sys.argv[1]; ev=float(sys.argv[2]) if len(sys.argv)>2 else 0; x=load(p); print(x.shape,'mean',x.mean((0,1)),'max',x.max()); save(film(x,ev),p.replace('.exr','.jpg'))
