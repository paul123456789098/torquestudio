# scene light to a film frame, the same steps the browser takes for the live scenes. wide blurs run at a quarter of the size
import numpy as np, cv2, os
cv2.setNumThreads(2)
def load(p):
    import OpenEXR
    with OpenEXR.File(p) as f:
        ch={}
        for q in f.parts: ch.update({k:v.pixels for k,v in q.channels.items()})
    k=next((k for k in ch if k.endswith('Combined')),None) or next((k for k in ch if k.endswith('RGB') or k.endswith('RGBA')),None); a=ch[k] if k else (np.stack([ch[c] for c in 'RGB'],-1) if 'R' in ch else np.stack([ch[c] for c in sorted(c for c in ch if c.split('.')[-1] in 'RGB' and 'Noisy' not in c and 'Mist' not in c)][::-1],-1)); m=next((ch[c] for c in ch if 'Mist' in c),None)
    x=np.nan_to_num(np.asarray(a)[...,:3].astype('f'),nan=0,posinf=50); return x,(None if m is None else np.nan_to_num(np.asarray(m).astype('f')).reshape(x.shape[:2]))
def one(p):
    # a single layer written by the compositor
    import OpenEXR
    with OpenEXR.File(p) as f: ch=f.channels(); k=list(ch); a=ch[k[0]].pixels if len(k)==1 else np.stack([ch[c].pixels for c in 'RGB'],-1)
    return np.nan_to_num(np.asarray(a).astype('f'),nan=0,posinf=50)
def G(x,s):
    # gaussian blur of any width at a fair price
    f=1
    while s/f>5 and f<16: f*=2
    if f==1: return cv2.GaussianBlur(x,(0,0),max(.6,s))
    h,w=x.shape[:2]; q=cv2.resize(x,(max(2,w//f),max(2,h//f)),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),s/f),(w,h),interpolation=cv2.INTER_LINEAR)
def dist(m,near,far): return near+(far-near)*np.clip(m,0,1)
def hazeof(x):
    # the light of the whole place, far out of focus
    h,w=x.shape[:2]; q=cv2.resize(np.minimum(x,3),(w//16,h//16),interpolation=cv2.INTER_AREA); return cv2.GaussianBlur(q,(0,0),w*.10/16)
def air(x,m,k,near,far,tone=(.62,.52,.46),hz=None):
    if m is None or k<=0: return x
    d=dist(m,near,far); a=(1-np.exp(-(d/210.)**1.25))*k; a=np.where(m>.995,0,a)[...,None]; h,w=x.shape[:2]; hx=cv2.resize(hazeof(x) if hz is None else hz,(w,h),interpolation=cv2.INTER_LINEAR); mean=hx.mean(); hz=hx*.55+np.array(tone,'f')*mean/np.mean(tone)*.45; return x*(1-a)+hz*a
# the sun in the frame is far brighter than any film can hold: what the glass does with it. a ball crossing the disc dims it all
SUN=23824.*2.
def glare(x,m,k=1.,full=1.):
    if m is None or k<=0: return x
    h,w=x.shape[:2]; s=np.where((m>.995)&(x[...,0]>12),x[...,0]-2.8,0); s=np.maximum(s,0); E=s.sum()*(2560/w)**2
    if E<200: return x
    e=min(1.,E/22000./full); yy,xx=np.mgrid[0:h,0:w].astype('f'); cx=(s*xx).sum()/s.sum(); cy=(s*yy).sum()/s.sum(); dx=(xx-cx)/w; dy=(yy-cy)/w; r=np.sqrt(dx*dx+dy*dy)+1e-5; a=np.arctan2(dy,dx)
    rays=0
    for i in range(14):
        t=i*np.pi/7+.19; l=(.026,.014,.021,.012,.023,.013,.018)[i%7]; d=np.abs(np.sin(a-t))*r; f=np.cos(a-t)>0; rays=rays+np.where(f,np.exp(-(d/(.00055+.010*r))**2)*np.exp(-r/l),0)
    g=(1.5/(1+(r/.0105)**2)**1.25)[...,None]*np.array([1,.80,.52],'f')*2.2+(.62*np.exp(-r/.030))[...,None]*np.array([1,.62,.30],'f')+(.085*np.exp(-r/.17))[...,None]*np.array([1,.66,.42],'f')+(rays*1.75)[...,None]*np.array([1,.86,.62],'f')
    return x+g*(e*k)
_l=np.linspace(-14,6,8193,dtype='f')
def _curve(l): t=np.clip((l+8.6)/14.2,0,1); return np.clip(t**2.35*(3.02-2.02*t**1.35),0,1)
_c=_curve(_l).astype('f')
def curve(x): l=np.log2(np.maximum(x,1e-5)/.18); i=np.clip((l+14)*(8192/20.),0,8191); j=i.astype('i4'); f=i-j; return _c[j]*(1-f)+_c[j+1]*f
M_=np.array([[.86,.10,.04],[.07,.86,.07],[.03,.10,.87]],'f')
def film(x,ev=0,vig=.32,bloom=1.,hal=1.,sat=1.06,wb=(1,1,1),dim=0,tail=0.,frame=None):
    h,w=x.shape[:2]; x=x*(2**ev)*np.array(wb,'f'); k=w/3024
    yy=(np.arange(h,dtype='f')+.5)/h-.5 if frame is None else (np.arange(h,dtype='f')+.5-frame[0])/frame[1]-.5; xx=(np.arange(w,dtype='f')+.5)/w-.5; r2=np.clip(xx[None]**2*3.3+yy[:,None]**2,0,1); x=x*(1-vig*r2**1.1*1.5)[...,None]
    br=np.minimum(np.maximum(x-1.1,0),26)
    if br.max()>0: x=x+bloom*(.10*G(br,9*k)+.055*G(br,38*k)+.03*G(br,150*k))+hal*G(br.max(2),15*k)[...,None]*np.array([.085,.018,.004],'f')
    if tail>0:
        # lamps in the frame: their light runs over the whole glass and has no edge
        b2=np.minimum(np.maximum(x-5,0),60)
        if b2.max()>0: x=x+tail*(.050*G(b2,75*k)+.030*G(b2,260*k)+.020*G(b2,620*k)+.014*G(b2,1500*k))
    y=curve(x@M_.T); L=(y@np.array([.27,.67,.06],'f'))[...,None]; y=L+(y-L)*sat; return np.clip(y+np.array([-.010,-.002,.016],'f')*(1-L)**3+np.array([.012,.003,-.012],'f')*L**2,0,1)
def u8(y,seed=0):
    # half a level of noise before rounding, so skies do not band
    r=np.random.default_rng(seed); n=r.random(y.shape[:2],dtype='f')[...,None]; return np.clip(y*255+n,0,255).astype('uint8')
