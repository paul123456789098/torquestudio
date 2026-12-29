import ctypes, numpy as np, os
from concurrent.futures import ThreadPoolExecutor
L=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libsdf.so'))
class Ins(ctypes.Structure):
    _fields_=[('type',ctypes.c_int),('op',ctypes.c_int),('reg',ctypes.c_int),('src',ctypes.c_int),('k',ctypes.c_float),('M',ctypes.c_float*12),('s',ctypes.c_float),('p',ctypes.c_float*12),('xf',ctypes.c_int)]
assert L.insize()==ctypes.sizeof(Ins)
OPS={'set':0,'u':1,'su':2,'sub':3,'ssub':4,'i':5,'si':6}
def V(*a): return np.array(a,float)
def spline(pts,n=24,closed=False):
    """Catmull-Rom through points (any dimension), n samples per span"""
    P=np.array(pts,float); m=len(P)
    if m<3: t=np.linspace(0,1,n+1)[:,None]; return P[0]*(1-t)+P[-1]*t
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
    for i in range(m-1):
        p0,p1,p2,p3=Q[i],Q[i+1],Q[i+2],Q[i+3]
        for t in np.linspace(0,1,n,endpoint=False):
            out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    out.append(P[-1]); return np.array(out)
def frame(ax,ay=None):
    """rotation rows: local x,y,z axes given main axis (local y)"""
    y=np.array(ax,float); y/=np.linalg.norm(y); r=np.array(ay if ay is not None else (0,0,1.),float); r-=y*(r@y)
    if np.linalg.norm(r)<1e-6: r=np.array((1.,0,0)); r-=y*(r@y)
    z=r/np.linalg.norm(r); x=np.cross(y,z); return np.array([x,y,z])
class Prog:
    def __init__(s): s.l=[]
    def _add(s,type,op,k,reg,p,xf=None,sc=1.,src=0):
        q=Ins(); q.type=type; q.op=OPS[op]; q.reg=reg; q.src=src; q.k=max(k,1e-4); q.s=sc
        for i,v in enumerate(p): q.p[i]=float(v)
        q.xf=0
        if xf is not None:
            R,t=xf; q.xf=1
            for i,v in enumerate(np.array(R).ravel()): q.M[i]=float(v)
            for i,v in enumerate(t): q.M[9+i]=float(v)
        s.l.append(q); return s
    def cone(s,a,b,ra,rb,op='su',k=.2,reg=0,squash=None,at=(0,0,0)):
        if squash is None: return s._add(0,op,k,reg,[*a,*b,ra,rb])
        q=np.array(squash,float); return s._add(0,op,k,reg,[*((np.array(a)-at)/q),*((np.array(b)-at)/q),ra,rb],xf=(np.diag(1/q),at),sc=float(q.min()))
    def ell(s,c,r,op='su',k=.2,reg=0,R=None):
        if R is None: return s._add(1,op,k,reg,[*c,*r])
        return s._add(1,op,k,reg,[0,0,0,*r],xf=(R,c))
    def sup(s,c,r,e=3,op='su',k=.2,reg=0,R=None):
        if R is None: return s._add(4,op,k,reg,[*c,*r,e])
        return s._add(4,op,k,reg,[0,0,0,*r,e],xf=(R,c))
    def box(s,c,h,r,op='su',k=.2,reg=0,R=None):
        if R is None: return s._add(3,op,k,reg,[*c,*h,r])
        return s._add(3,op,k,reg,[0,0,0,*h,r],xf=(R,c))
    def plane(s,n,d,op='i',k=.2,reg=0): n=np.array(n,float); l=np.linalg.norm(n); return s._add(2,op,k,reg,[*(n/l),d/l])
    def tube(s,pts,r,n=8,op='su',k=.2,reg=0,inner='u'):
        """smooth tube through pts; r scalar or list per control point. segments are united (min) in reg 9 first, then combined"""
        pts=np.array(pts,float); r=np.full(len(pts),r,float) if np.isscalar(r) else np.array(r,float)
        S=spline(np.hstack([pts,r[:,None]]),n)
        for i in range(len(S)-1): s._add(0,'set' if i==0 else inner,.05,9,[*S[i,:3],*S[i+1,:3],S[i,3],S[i+1,3]])
        return s._add(100,op,k,reg,[],src=9)
    def loft(s,pts,r,squash=(1,1,1),at=(0,0,0),n=10,op='su',k=.2,reg=0):
        """smooth tapered body along a spline in squashed space (elliptic cross-section)"""
        q=np.array(squash,float); pts=(np.array(pts,float)-at)/q; S=spline(np.hstack([pts,np.array(r,float)[:,None]]),n)
        for i in range(len(S)-1): s._add(0,'set' if i==0 else 'u',.05,9,[*S[i,:3],*S[i+1,:3],S[i,3],S[i+1,3]],xf=(np.diag(1/q),at),sc=float(q.min()))
        return s._add(100,op,k,reg,[],src=9)
    def comb(s,src,op='su',k=.2,reg=0): return s._add(100,op,k,reg,[],src=src)
    def absorb(s,o,reg=1,aux=8):
        """run another program inside this one: its reg0 -> reg, its reg9 -> aux"""
        mp={0:reg,9:aux}
        for q in o.l:
            w=Ins(); ctypes.pointer(w)[0]=q; w.reg=mp[q.reg]; 
            if q.type==100: w.src=mp[q.src]
            s.l.append(w)
        return s
    def mouths(s,inner,balls,k=.05):
        """open the hollow for real only near the given points (c,r); keep the full hollow as .inner for print"""
        s.absorb(inner,1,8)
        for i,(c,r) in enumerate(balls): s.ell(c,(r,r,r),op='set' if i==0 else 'u',reg=4)
        s._add(100,'i',0,1,[],src=4); s.comb(1,op='ssub',k=k); s.inner=inner; return s
    def grow(s,v,reg=0): return s._add(101,'u',0,reg,[-v])
    def arr(s):
        A=(Ins*len(s.l))(*s.l); return A
    def eval(s,X,Y,Z):
        A=s.arr(); X=np.ascontiguousarray(X,np.float32).ravel(); Y=np.ascontiguousarray(Y,np.float32).ravel(); Z=np.ascontiguousarray(Z,np.float32).ravel(); o=np.empty(X.size,np.float32); f=ctypes.POINTER(ctypes.c_float)
        L.eval(A,len(s.l),X.size,X.ctypes.data_as(f),Y.ctypes.data_as(f),Z.ctypes.data_as(f),o.ctypes.data_as(f)); return o
    def slices(s,ys,x0,x1,z0,z1,h):
        """field for horizontal planes: returns array [ny,nz,nx], plus axes"""
        xs=np.arange(x0,x1+h/2,h); zs=np.arange(z0,z1+h/2,h); X,Z=np.meshgrid(xs,zs)
        def one(y): return s.eval(X,np.full_like(X,y),Z).reshape(X.shape)
        with ThreadPoolExecutor(2) as ex: F=list(ex.map(one,ys))
        return np.array(F,np.float32),xs,zs
