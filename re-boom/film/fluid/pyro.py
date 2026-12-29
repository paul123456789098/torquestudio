import numpy as np,ctypes as ct,scipy.fft as sf,math,os
L=ct.CDLL(os.path.dirname(os.path.abspath(__file__))+('/libpyro2.so' if os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/libpyro2.so') else '/libpyro.so'));F=np.float32
def P(a):
    assert a.dtype==np.float32 and a.flags.c_contiguous,(a.dtype,a.shape)
    return a.ctypes.data_as(ct.c_void_p)
i32=ct.c_int;f32=ct.c_float
class Sim:
    """grid nx,ny,nz; vox in scene units; velocities in cells per second"""
    def __init__(s,n,vox,org):
        s.n=n;s.vox=vox;s.org=np.array(org,F);nx,ny,nz=n;Z=lambda:np.zeros((nz,ny,nx),F);s.u,s.v,s.w,s.d,s.t,s.f=Z(),Z(),Z(),Z(),Z(),Z();s.b=[Z() for _ in range(6)]
        lx=2-2*np.cos(np.pi*(np.arange(nx)+1)/nx);ly=2-2*np.cos(np.pi*(np.arange(ny)+1)/ny);lz=2-2*np.cos(np.pi*(np.arange(nz)+.5)/nz);s.lam=(lz[:,None,None]+ly[None,:,None]+lx[None,None,:]).astype(F);s.time=0.
        s.z,s.y,s.x=[a.astype(F) for a in np.meshgrid(np.arange(nz),np.arange(ny),np.arange(nx),indexing='ij',sparse=True)]
    def cell(s,p): return (np.array(p,F)-s.org)/s.vox
    def project(s,src=None):
        for k in('u','v','w','d','t','f'): setattr(s,k,np.ascontiguousarray(getattr(s,k),dtype=F))
        if src is not None: src=np.ascontiguousarray(src,dtype=F)
        nx,ny,nz=s.n;d=s.b[0];z=s.b[1];
        if src is None: z.fill(0);src=z
        L.divergence(P(s.u),P(s.v),P(s.w),P(src),None,P(d),nx,ny,nz)
        h=sf.dst(sf.dst(sf.dct(d,4,axis=0,workers=2),2,axis=1,workers=2,overwrite_x=True),2,axis=2,workers=2,overwrite_x=True);h/=-s.lam
        p=sf.idct(sf.idst(sf.idst(h,2,axis=2,workers=2,overwrite_x=True),2,axis=1,workers=2,overwrite_x=True),4,axis=0,workers=2,overwrite_x=True).astype(F);p=np.ascontiguousarray(p);L.gradient(P(s.u),P(s.v),P(s.w),P(p),nx,ny,nz);s.p=p
    def advect(s,dt,fields=('d','t','f'),mac=True):
        nx,ny,nz=s.n;o,a,b=s.b[2],s.b[3],s.b[4];nu=[]
        for k in('u','v','w'): q=np.empty_like(s.u);L.trace_scalar(P(getattr(s,k)),P(q),P(a),P(b),P(s.u),P(s.v),P(s.w),nx,ny,nz,f32(dt),1);nu.append(q)
        for k in fields: q=np.empty_like(s.u);L.trace_scalar(P(getattr(s,k)),P(q),P(a),P(b),P(s.u),P(s.v),P(s.w),nx,ny,nz,f32(dt),int(mac));setattr(s,k,q)
        s.u,s.v,s.w=nu
    def smooth(s):
        nx,ny,nz=s.n
        for k in('u','v','w'): L.shapiro(P(getattr(s,k)),P(s.b[5]),nx,ny,nz)
    def confine(s,eps,dt,mask):
        nx,ny,nz=s.n;a=s.b[:4];[q.fill(0) for q in a];L.confine(P(s.u),P(s.v),P(s.w),*[P(q) for q in a],P(mask),nx,ny,nz,f32(eps),f32(dt))
def noise3(n,cells,rg,o=1):
    """smooth random field, values about -1..1"""
    from scipy.ndimage import zoom
    nx,ny,nz=n;out=np.zeros((nz,ny,nx),F);a=1.;tot=0
    for k in range(o):
        c=cells*2**k;g=rg.normal(size=(int(nz/max(n)*c)+4,int(ny/max(n)*c)+4,int(nx/max(n)*c)+4)).astype(F);q=zoom(g,(nz/(g.shape[0]-3),ny/(g.shape[1]-3),nx/(g.shape[2]-3)),order=2)[:nz,:ny,:nx];out+=a*q;tot+=a*a;a*=.55
    return out/math.sqrt(tot)
class Cam:
    def __init__(s,at,to,fovv,W,H):
        at=np.array(at,float);f=np.array(to,float)-at;f/=np.linalg.norm(f);r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,f);s.th=math.tan(math.radians(fovv)/2);s.tw=s.th*W/H;s.a=np.array([*at,*r,*u,*f,s.th,s.tw],F);s.W=W;s.H=H
def blackbody(T):
    """rgb of a hot body, green about 1 at 2000K"""
    T=np.asarray(T,float)[...,None];l=np.array([610.,549.,468.])*1e-9;b=1./(l**5*(np.exp(.014388/(l*T))-1));r=1./(l**5*(np.exp(.014388/(l*2000.))-1));return b/r[1]
def march(s,cam,lights,amb,sig,fire=None,fmax=1.,firesig=0.,step=.7,g=.45,zbuf=None,q=2,seed=0,dn=None,tp=None):
    """lights: (position, colour as watts per steradian, softness)"""
    nx,ny,nz=s.n;dn=s.d if dn is None else dn;qx,qy,qz=nx//q,ny//q,nz//q;sh=[];lc=[];lp=[]
    for pos,col,soft in lights: a=np.empty((qz,qy,qx),F);c=np.array([*s.cell(pos)],F);L.shadow(P(dn),nx,ny,nz,P(c),f32(sig*s.vox),P(a),qx,qy,qz,48);sh.append(a);lc+=list(col);lp+=[*c,(soft/s.vox)**2]
    arr=(ct.c_void_p*max(1,len(sh)))(*[a.ctypes.data for a in sh]);lc=np.array(lc or [0],F);lp=np.array(lp or [0],F);am=np.array(amb,F);fr=np.zeros((2,3),F) if fire is None else np.ascontiguousarray(fire.astype(F));out=np.empty((cam.H,cam.W,4),F);tp=(s.t if tp is None else tp) if fire is not None else None
    L.march(P(dn),P(tp) if tp is not None else None,nx,ny,nz,P(s.org),f32(s.vox),arr,P(lc),P(lp),len(sh),qx,qy,qz,P(am),P(cam.a),cam.W,cam.H,P(zbuf) if zbuf is not None else None,f32(sig),P(fr),len(fr),f32(fmax),f32(firesig),f32(step),f32(g),P(out),seed);return out

_nt=None
def curltile(M=64,seed=3):
    """periodic curling noise: three parts of the warp and one plain part, waves of about 4 cells"""
    global _nt
    if _nt is None:
        rg=np.random.default_rng(seed);k=np.fft.fftfreq(M)*M;kr=np.fft.rfftfreq(M)*M;KZ,KY,KX=np.meshgrid(k,k,kr,indexing='ij');K=np.sqrt(KX**2+KY**2+KZ**2)+1e-6;k0=M/4.;B=np.exp(-((K-k0*.8)/(k0*.34))**2)
        P_=[np.fft.rfftn(rg.normal(size=(M,)*3))*B for _ in range(4)];c=lambda a,b:1j*a*b;C=[c(KY,P_[2])-c(KZ,P_[1]),c(KZ,P_[0])-c(KX,P_[2]),c(KX,P_[1])-c(KY,P_[0])]
        o=[np.fft.irfftn(q,s=(M,)*3,axes=(0,1,2)) for q in C]+[np.fft.irfftn(P_[3],s=(M,)*3,axes=(0,1,2))];_nt=np.ascontiguousarray(np.stack([a/a.std() for a in o],-1).astype(F))
    return _nt
def finer(s,q=2,c=None,R=1.,lam=7.,amp=.055,oct=3,tm=.16):
    """the same smoke on a grid q times finer, with curls smaller than the cells"""
    nx,ny,nz=s.n;t=curltile();o=object.__new__(Sim);o.n=(nx*q,ny*q,nz*q);o.vox=s.vox/q;o.org=(s.org+(.5/q-.5)*s.vox).astype(F);o.d=np.empty((nz*q,ny*q,nx*q),F);o.t=np.empty_like(o.d);cc=np.array(s.cell(c),F)
    L.upres(P(s.d),P(s.t),nx,ny,nz,q,P(t),t.shape[0],P(cc),f32(R),f32(lam),f32(amp),oct,f32(tm),P(o.d),P(o.t));return o
