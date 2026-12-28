import numpy as np
from scipy.interpolate import splprep,splev
F=np.float32
def profile(n=150):
    half=[(0,360.0),(40,359.95),(80,359.8),(115,359.4),(145,358.6),(165,357.4),(177,355.6),(186,352.2),(193.2,346.8),(198.0,340.0),(200.8,332),(202.6,322),(203.8,310),(204.0,298),(203.0,285),(200.8,272),(198.2,261.5),(196.6,256.8)]
    x,r=np.array(half,float).T
    tck,_=splprep([x,r],s=0,k=3); u=np.linspace(0,1,2000); px,pr=splev(u,tck)
    # rim protector rib and bead, sharp details added as explicit points
    tail=[(196.9,255.6),(197.9,254.4),(198.2,252.8),(198.0,251.0),(196.8,249.4),(194.6,248.2),(191.8,247.2),(189.6,245.6),(188.6,243.0),(186.0,238.6),(181.0,233.8)]
    px=np.r_[px,[p[0] for p in tail]]; pr=np.r_[pr,[p[1] for p in tail]]
    s=np.r_[0,np.cumsum(np.hypot(np.diff(px),np.diff(pr)))]
    # denser sampling where the curvature lives
    k=np.linspace(0,s[-1],n*6); xx=np.interp(k,s,px); rr=np.interp(k,s,pr)
    t=np.unwrap(np.arctan2(np.gradient(rr),np.gradient(xx))); w=np.abs(np.gradient(t))*40+1; c=np.cumsum(w); c=(c-c[0])/(c[-1]-c[0])
    q=np.interp(np.linspace(0,1,n),c,k); xx=np.interp(q,s,px); rr=np.interp(q,s,pr)
    return xx,rr
def inner(n=60):
    half=[(0,346),(90,345.6),(140,344.6),(168,341.5),(182,334),(188.5,322),(191.8,306),(191.8,290),(189.5,274),(186.5,260),(182,248),(177,239),(175.5,233.5),(181.0,233.8)]
    x,r=np.array(half,float).T; tck,_=splprep([x[:-1],r[:-1]],s=0,k=3); px,pr=splev(np.linspace(0,1,n),tck)
    return np.r_[px,181.0],np.r_[pr,233.8]
def lathe(px,pr,seg):
    """full section from the half profile (mirrored), revolved; returns v,f(quads),n"""
    X=np.r_[-px[:0:-1],px]; R=np.r_[pr[:0:-1],pr]; m=len(X)
    a=np.linspace(0,2*np.pi,seg,endpoint=False)
    v=np.stack([np.repeat(X[None],seg,0),R[None]*np.sin(a)[:,None],R[None]*np.cos(a)[:,None]],-1).reshape(-1,3)
    tx,tr=np.gradient(X),np.gradient(R); L=np.hypot(tx,tr); nx,nr=-tr/L,tx/L
    n=np.stack([np.repeat(nx[None],seg,0),nr[None]*np.sin(a)[:,None],nr[None]*np.cos(a)[:,None]],-1).reshape(-1,3)
    i=np.arange(seg)[:,None]; j=np.arange(m-1)[None]; i2=(i+1)%seg
    f=np.stack([i*m+j,i*m+j+1,i2*m+j+1,i2*m+j],-1).reshape(-1,4)
    return v.astype(F),f.astype(np.int32),n.astype(F)
def tyre(seg=288,n=150):
    v,f,nn=lathe(*profile(n),seg); vi,fi,ni=lathe(*inner(),seg)
    g=lambda v,f,n: np.einsum('ij,ij->i',np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),n[f[:,0]]).mean()
    if g(v,f,nn)<0: f=f[:,::-1]
    ni=-ni
    if g(vi,fi,ni)<0: fi=fi[:,::-1]
    return (v,f,nn),(vi,fi,ni)
