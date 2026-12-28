# tiles made of numbers: foam skin, foam cut, rubber, carbon twill ; every tile wraps
import numpy as np, sys
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from PIL import Image
def gf(a,s): return gaussian_filter(a,s,mode='wrap')
def pts(n,rng,relax=2):
    """evenly scattered points on the unit torus"""
    p=rng.random((n,2))
    g=np.stack(np.meshgrid(np.arange(220),np.arange(220),indexing='ij'),-1).reshape(-1,2)/220.
    for _ in range(relax):
        _,i=cKDTree(p,boxsize=1).query(g); d=(g-p[i]+.5)%1-.5; c=np.maximum(np.bincount(i,minlength=n),1); p=(p+np.stack([np.bincount(i,d[:,k],minlength=n)/c for k in (0,1)],-1)*.8)%1
    return p
def worley(px,n,rng,relax=2,k=3,warp=0):
    x=(np.arange(px)+.5)/px; X,Y=np.meshgrid(x,x,indexing='ij'); q=np.stack([X,Y],-1).reshape(-1,2)
    if warp: q=(q+warp*np.stack([noise(px,14,rng).ravel(),noise(px,14,rng).ravel()],-1))%1
    p=pts(n,rng,relax); d,i=cKDTree(p,boxsize=1).query(q,k=k); s=np.sqrt(n); return (d*s).reshape(px,px,k),i[:,0].reshape(px,px)
def noise(px,f,rng,ax=1.0,ang=0,pw=0):
    """band noise with about f waves per tile"""
    w=np.fft.fft2(rng.standard_normal((px,px))); fx=np.fft.fftfreq(px)*px; FX,FY=np.meshgrid(fx,fx,indexing='ij'); c,s=np.cos(ang),np.sin(ang); a=(c*FX+s*FY)*ax; b=(-s*FX+c*FY)/ax; r=np.hypot(a,b); m=np.exp(-((r-f)/(f*.45))**2) if pw==0 else (r>0)*np.where(r>0,1/np.maximum(r,1e-6)**pw,0)*(r<f); n=np.real(np.fft.ifft2(w*m)); return n/n.std()
def normal(h,mm):
    """height in mm on a tile mm wide -> normal"""
    px=h.shape[0]; k=px/mm; dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k; n=np.stack([-dx,dy,np.ones_like(h)],-1); return n/np.linalg.norm(n,axis=-1,keepdims=True)   # rows go down, y goes up
def cavity(h,mm,r):
    px=h.shape[0]; d=gf(h,r*px/mm)-h; return np.clip(1-np.maximum(d,0)/r*2.2,.0,1)
def save(name,N,A,q=80):
    a=np.stack([N[...,0]*.5+.5,N[...,1]*.5+.5,A],-1); im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)); im.save(f'/home/claude/umbra/tex/{name}.png'); im.save(f'/home/claude/umbra/tex/{name}.avif',quality=q,subsampling='4:4:4',speed=4)
    import os; print(name,im.size,os.path.getsize(f'/home/claude/umbra/tex/{name}.avif')//1024,'KB'); return im
def foam_skin(px=2048,mm=26.):
    """moulded skin: soft pebbles, pin pores and a few creases that fork"""
    r=np.random.default_rng(11); d,_=worley(px,int((mm/.74)**2),r,2); e=d[...,1]-d[...,0]; dome=1-np.exp(-(e/.34)**1.5); amp=.45+.55*np.clip(noise(px,5,r)*.55+.5,0,1.5)
    d2,_=worley(px,int((mm/.31)**2),r,1); fine=1-np.exp(-((d2[...,1]-d2[...,0])/.3)**1.5)
    h=.052*gf(dome,2.2)*amp+.012*gf(fine,1.4)+.012*noise(px,11,r)*.6+.012*noise(px,5,r)
    p,_=worley(px,int((mm/1.9)**2),r,0); h-=.030*np.exp(-(p[...,0]/.055)**2)
    # creases: edges of big warped cells, thinned out by a slow mask
    for sp,am,wd,wp,sd in ((9.0,.018,.050,.030,.35),(5.2,.010,.045,.022,.75)):
        c,_=worley(px,max(int((mm/sp)**2),4),r,1,warp=wp); g=c[...,1]-c[...,0]; m=np.clip(noise(px,2.6,r)*.8-sd+.2*noise(px,9,r),0,1); w=wd*(.7+.5*m); h-=am*gf(np.exp(-(g/w)**1.3)*m,1.5); h+=am*.35*gf(np.exp(-((g-.20)/.13)**2)*m,3)
    return save('foam',normal(h,mm),np.clip(cavity(h,mm,.3)*.55+.45*np.clip(.45+.65*gf(dome,2),0,1),0,1),q=76)
def foam_cut(px=1024,mm=14.):
    r=np.random.default_rng(12); d,i=worley(px,int((mm/.78)**2),r,1,warp=.004); n=i.max()+1; e=d[...,1]-d[...,0]; bowl=np.clip(e/.55,0,1); cell=r.random(n)[i]; h=-.16*(1-(1-bowl)**2)*(.6+.7*cell)
    d2,i2=worley(px,int((mm/.24)**2),r,1); e2=d2[...,1]-d2[...,0]; h2=-.022*np.clip(e2/.5,0,1)*(.5+r.random(i2.max()+1)[i2]); h=gf(h+h2*np.clip(bowl*1.6,0,1),.9)+.012*noise(px,9,r); a=np.clip(.35+.65*(1-bowl)+.25*(cell-.5),0,1)
    return save('cell',normal(h,mm),np.clip(cavity(h,mm,.35)*.6+.4*a,0,1))
def rubber(px=512,mm=9.):
    r=np.random.default_rng(13); h=.0040*noise(px,90,r)+.0032*noise(px,48,r)+.0035*noise(px,20,r); s=np.zeros((px,px))
    for k in range(5): n=np.abs(noise(px,3.2,r,3.4,r.uniform(0,3.1))); s+=np.exp(-(n/.012)**2)*np.clip(noise(px,4,r)-.6,0,1)
    h-=.006*gf(s,.6); return save('rubber',normal(h,mm),np.clip(.86+9*h,0,1))
def carbon(px=1024,mm=8.,tows=4):
    """2x2 twill: rg = normal of the tow, b = 1 where the warp is on top (direction for the anisotropy)"""
    r=np.random.default_rng(14); x=(np.arange(px)+.5)/px*tows; X,Y=np.meshgrid(x,x,indexing='xy'); ci=np.floor(X).astype(int); ri=np.floor(Y).astype(int); warp=((ci+ri)%4<2); fx=X-ci-.5; fy=Y-ri-.5
    def fil(axis):
        n=noise(px,1,r)*0; l=r.standard_normal((px,)); l=np.real(np.fft.ifft(np.fft.fft(l)*np.exp(-(np.abs(np.fft.fftfreq(px)*px)/250.)**4))); l/=l.std(); a=np.tile(l[None,:],(px,1)) if axis=='v' else np.tile(l[:,None],(1,px)); 
        b=gf(a,(9,0) if axis=='v' else (0,9)); return a*.8+.35*(gf(r.standard_normal((px,px)),(60,1.2) if axis=='v' else (1.2,60))*9)
    def tow(w,l): return .095*(np.clip(1-(np.abs(w)/.5)**3.2,0,1)**.5)*np.clip(.72+.28*np.cos(l*np.pi/1.0),0,1)
    # distance along the float: two cells long
    def along(a,b,isw): 
        k=(a+b)%4 if isw else (a+b-2)%4; return k
    lw=(Y-ri)+((ci+ri)%4)-1.0; lf=(X-ci)+((ci+ri-2)%4)-1.0
    hw=tow(fx,lw*.92)+.0030*fil('v'); hf=tow(fy,lf*.92)+.0030*fil('h'); h=np.where(warp,hw,hf); h=gf(h,.8); N=normal(h,mm); return save('carbon',N,warp*.8+.1,q=86)
def cloth(k,q=78,zhole=None):
    from readexr import load
    d=load(k); g=lambda n:next(a for m,a in d.items() if n in m); al=g('Combined')[...,3]; N=np.stack([next(a for m,a in d.items() if m.endswith('Normal.'+c)) for c in 'XYZ'],-1); ao=g('Ambient Occlusion')[...,0]; hole=al<.5
    n=N.copy(); n[hole]=(0,0,1); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9; a=np.where(hole,0,.22+.78*np.clip(ao,0,1)); return save(k,n,a,q)
if __name__=='__main__':
    w=sys.argv[1:] or ['foam','cell','rubber','carbon','mesh','knit','lace']
    for k in w: {'foam':foam_skin,'cell':foam_cut,'rubber':rubber,'carbon':carbon}.get(k,lambda:cloth(k))()
