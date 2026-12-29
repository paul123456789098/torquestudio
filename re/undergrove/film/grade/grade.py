# from scene light to a picture: lens first, then stock, then print
import os,sys,math
import numpy as np, cv2
def load(path):
    import OpenEXR
    f=OpenEXR.File(path,separate_channels=True); ch={}
    for p in f.parts: ch.update({k:v.pixels for k,v in p.channels.items()})
    g=lambda s:next((np.asarray(ch[k],np.float32) for k in ch if k.endswith(s)),None); o={'rgb':np.stack([g('Combined.'+c) for c in 'RGB'],-1),'keys':list(ch)}; z=g('Depth.Z')
    if z is not None: o['z']=z
    v=[g('Vector.'+c) for c in 'XYZW']
    if v[0] is not None: o['v']=np.stack(v,-1)
    o['lg']={k.split('Combined_')[1].rsplit('.',1)[0]:np.stack([np.asarray(ch[k.rsplit('.',1)[0]+'.'+c],np.float32) for c in 'RGB'],-1) for k in ch if 'Combined_' in k and k.endswith('.R')}
    A=[g('Denoising Albedo.'+c) for c in 'RGB']; Nn=[g('Denoising Normal.'+c) for c in 'XYZ']
    if A[0] is not None: o['alb']=np.stack(A,-1); o['nrm']=np.stack(Nn,-1)
    n=path[:-4]+'.npz'
    if os.path.exists(n): q=np.load(n); o['vs'],o['zs']=q['v'].astype(np.float32),q['z'].astype(np.float32)
    i=g('Object Index.X') if g('Object Index.X') is not None else g('IndexOB.X')
    if i is not None: o['id']=i
    return o
blur=lambda a,s:cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REPLICATE)
def lens(c,ca=.35,bloom=.030,hal=.055,vig=.30,dist=.012,veil=.012):
    """c: linear light. sizes are relative to a 1920 wide frame"""
    h,w=c.shape[:2]; k=w/1920.; Y,X=np.mgrid[0:h,0:w].astype(np.float32); cx,cy=(w-1)/2,(h-1)/2; x=(X-cx)/cx; y=(Y-cy)/cx; r2=x*x+y*y; o=np.empty_like(c)
    # barrel and lateral colour, both tiny
    for i,s in enumerate((ca,0.,-ca)):
        f=(1+dist*r2)/(1+dist*1.316)*(1+s*r2*1.1/1000.); o[...,i]=cv2.remap(c[...,i],cx+x*f*cx,cy+y*f*cx,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    c=np.maximum(o,0)
    # light spreads in the glass; the wide skirts are what the eye reads as a real lens
    q=cv2.resize(c,(max(8,w//4),max(8,h//4)),interpolation=cv2.INTER_AREA); s=k/4; g=.50*blur(q,3.2*4*s)+.30*blur(q,12*4*s)+.20*blur(q,46*4*s); g=cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); c=c*(1-bloom)+g*bloom; m=c.reshape(-1,3).mean(0); c=c*(1-veil)+m*veil
    # halation: light through the emulsion, back from the base, red first
    b=np.maximum(c-1.1,0); b=b/(1+b*.10); l=b@np.array([.3,.6,.1],np.float32); a=blur(l,5.5*k)*.65+blur(l,15*k)*.35; c=c+hal*a[...,None]*np.array([1.,.24,.045],np.float32)
    return c*(1-vig*np.clip(r2/1.316,0,1)**1.35)[...,None]
# AgX, the published fit
M1=np.array([[.842479062253094,.0784335999999992,.0792237451477643],[.0423282422610123,.878468636469772,.0791661274605434],[.0423756549057051,.0784336,.879142973793104]],np.float32); M2=np.linalg.inv(M1).astype(np.float32)
def curve(x): x2=x*x; x4=x2*x2; return 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232
def film(c,ev=0.,con=1.16,sat=1.10,shad=(.985,1.0,1.03),high=(1.02,1.0,.955),lift=.012,piv=.42,lo=-10.4,hi=5.4):
    c=np.maximum(c*2.**ev,0)@M1.T; x=np.clip((np.log2(np.maximum(c,1e-10))-math.log2(.18)-lo*1.)/(hi-lo) if False else (np.log2(np.maximum(c,1e-10))+12.47393)/16.5,0,1); v=curve(x)
    v=np.clip(v,0,1); v=v**(1.0) ; v=np.where(v>0,piv*(np.maximum(v,1e-6)/piv)**con,0); v=1-np.maximum(0,1-v) if con<=1 else v/(1+np.maximum(0,v-1)) ; l=v@np.array([.2126,.7152,.0722],np.float32); v=l[...,None]+(v-l[...,None])*sat; v=np.clip(v,0,None)@M2.T; v=np.clip(v,0,1.4); v=v**2.2; v=np.where(v<=.0031308,12.92*v,1.055*np.maximum(v,1e-9)**(1/2.4)-.055)
    l=np.clip(v@np.array([.2126,.7152,.0722],np.float32),0,1)[...,None]; t=l*l*(3-2*l); v=v*(np.array(shad,np.float32)*(1-t)+np.array(high,np.float32)*t); return np.clip(lift+v*(1-lift),0,1)
def grain(v,a=.036,size=1.15,seed=0,col=.35):
    """clumps, not pixels: two sizes, strongest in the mid tones, each layer has a bit of its own"""
    h,w=v.shape[:2]; r=np.random.default_rng(seed); k=max(.55,size*w/1920.)
    def n(ch): a_=r.normal(size=(h,w,ch)).astype(np.float32); f=blur(a_,k*.62); g=blur(a_[::-1],k*1.6); f=f.reshape(h,w,ch); g=g.reshape(h,w,ch); return .75*f/f.std()+.35*g/g.std()
    m=n(1); c=n(3); l=(v@np.array([.2126,.7152,.0722],np.float32))[...,None]; amp=a*(.30+1.5*np.sqrt(np.clip(l,0,1))*(1-l)**.8); return np.clip(v+amp*(m*(1-col)+c*col),0,1)
def save(v,p,q=95): v=(np.clip(v,0,1)*255+np.random.default_rng(1).random(v.shape)).clip(0,255).astype(np.uint8)[...,::-1]; cv2.imwrite(p,v,[cv2.IMWRITE_JPEG_QUALITY,q])
def haze(d,col,dist,start): z=d['z']; f=1-np.exp(-np.maximum(np.minimum(z,3e5)-start,0)/dist); return d['rgb']*(1-f[...,None])+np.array(col,np.float32)*f[...,None]
if __name__=='__main__':
    a=sys.argv; d=load(a[1]); ev=float(a[3]) if len(a)>3 else 0.; c=lens(d['rgb']); v=film(c,ev); v=grain(v) if (a[4] if len(a)>4 else '1')=='1' else v
    if len(a)>5: v=cv2.resize(v,None,fx=float(a[5]),fy=float(a[5]),interpolation=cv2.INTER_LANCZOS4)
    save(v,a[2]); print(d['keys'],d['rgb'].mean(),np.percentile(d['rgb'],[1,50,99]))
