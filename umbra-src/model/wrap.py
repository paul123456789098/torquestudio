# everything that is laid on or in the upper: shell with a padded collar, tongue, cage, laces, heel tab
import numpy as np, sys, time, igl
from scipy.interpolate import RectBivariateSpline, CubicSpline, PchipInterpolator, RegularGridInterpolator, interp1d
from scipy.ndimage import gaussian_filter, gaussian_filter1d, map_coordinates
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
import curves as C, upper as U
from sole import smax, smin, sd_poly, sstep, to_mesh
rng=np.random.default_rng(7)
# ---------- parametrisation helpers
class Skin:
    def __init__(s,nu=1440,nv=241):
        P,u,v=U.surface(nu,nv); N=U.normals(P); s.nu,s.nv=nu,nv; s.P,s.N,s.u,s.v=P,N,u,v
        d=np.linalg.norm(np.diff(P,axis=1),axis=2); s.S=np.c_[np.zeros(nu),np.cumsum(d,1)]; s.len=s.S[:,-1]; s.E=s.len[:,None]-s.S
    def samp(s,A,u,v):
        """periodic in u"""
        iu=np.mod(np.asarray(u,float),1)*s.nu; iv=np.clip(np.asarray(v,float),0,1)*(s.nv-1); A3=np.concatenate([A,A[:4]],0) if A.shape[0]==s.nu else A
        if A3.ndim==2: return map_coordinates(A3,[iu,iv],order=1)
        return np.stack([map_coordinates(A3[...,k],[iu,iv],order=1) for k in range(A3.shape[2])],-1)
    def v_at(s,u,e):
        """v where the distance from the opening edge is e (mm)"""
        u=np.asarray(u,float); L=np.interp(np.mod(u,1),np.r_[s.u,1],np.r_[s.len,s.len[0]]); 
        iu=np.mod(u,1)*s.nu; lo=np.zeros_like(u); hi=np.ones_like(u)
        for _ in range(18):
            m=.5*(lo+hi); big=s.samp(s.S,u,m)<L-e; lo=np.where(big,m,lo); hi=np.where(big,hi,m)
        return .5*(lo+hi)
K=Skin()
# opening edge as an arc-length curve on each side, 0 at the top eyelet (x=127), growing towards the toe
def edge(side):
    O=K.P[:,-1]; m=np.where((np.sign(O[:,1])==side)&(O[:,0]>70)&(O[:,0]<218))[0]; m=m[np.argsort(O[m,0])]; p=O[m]; uu=K.u[m]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
    l0=np.interp(127,p[:,0],l); return interp1d(l-l0,uu,fill_value='extrapolate'), interp1d(p[:,0],l-l0,fill_value='extrapolate')
EDGE={-1:edge(-1),1:edge(1)}
def on_skin(side,c,e,t):
    """point at c mm along the edge, e mm down from it, t mm above the skin"""
    u=EDGE[side][0](c); v=K.v_at(u,e); return K.samp(K.P,u,v)+K.samp(K.N,u,v)*np.asarray(t)[...,None], u, v
# ---------- folds and padding (geometry)
def relief(P,E,S,u,v):
    x,y,z=P[...,0],P[...,1],P[...,2]
    pad=sstep(120,104,x)*sstep(27+3*np.sin(x*.06),17,E)*sstep(0,2.5,E)         # padded collar
    pad*=1-.35*sstep(18,4,E)
    h=2.7*pad
    top=sstep(58,80,z)*0+1
    w=sstep(200,222,x)*sstep(286,262,x)*sstep(6,20,S)                         # flex folds over the toes
    a=x+.0022*(y+6)**2*np.where(y>0,1,.8)+5*np.sin(y*.07+1.3)
    f=np.abs(np.sin(a*.24+1.1*np.sin(y*.09)+.6*np.sin(y*.031+2)))**.8
    h+=w*(f-.62)*.62*(.55+.45*np.sin(y*.11+.4))
    for sd,cs in ((-1,(-2,12,36,58,82)),(1,(-2,12,36,58,82))):                # pull lines from the lace points
        for k,c in enumerate(cs):
            uu=float(EDGE[sd][0](c)); du=(u-uu+.5)%1-.5; dd=du*640+(7+4*k)*(1-v)*(1 if sd<0 else -1)*(.6+.25*k)
            h+=.42*np.exp(-(dd/3.1)**2)*sstep(.1,.45,v)*sstep(.97,.72,v)-.20*np.exp(-((dd-5.2)/3.4)**2)*sstep(.1,.45,v)*sstep(.97,.72,v)
    return h
def thick(P,E):
    x=P[...,0]; col=sstep(122,100,x); return 1.25+col*(4.9*sstep(46,8,E)-.6)*1.0
def shell(nu=760,nv=128):
    v=np.linspace(0,1,nv); v=v+.0*v; P,u,_=U.surface(nu,nv); 
    N=U.normals(P); d=np.linalg.norm(np.diff(P,axis=1),axis=2); S=np.c_[np.zeros(nu),np.cumsum(d,1)]; E=S[:,-1:]-S; uu=np.repeat(u[:,None],nv,1); vv=np.repeat(v[None],nu,0)
    h=relief(P,E,S,uu,vv); Q=P+N*h[...,None]; Q=np.stack([gaussian_filter(Q[...,k],(.8,.6),mode=('wrap','nearest')) for k in range(3)],-1); Q[:,-1]=P[:,-1]+N[:,-1]*h[:,-1:]
    M=U.normals(Q); th=thick(P,E); Tv=Q[:,-1]-Q[:,-2]; Tv/=np.linalg.norm(Tv,axis=1,keepdims=True)
    nr=11; ang=np.linspace(0,np.pi,nr)[1:-1]; t=th[:,-1:]; ce=Q[:,-1]-M[:,-1]*t/2
    rim=np.stack([ce+t/2*(M[:,-1]*np.cos(a)+Tv*np.sin(a)*.85) for a in ang],1)
    I=(P-N*th[...,None])[:,::-1]; I[:,0]=Q[:,-1]-M[:,-1]*t; I=I[:,::2] if nv%2 else I[:,::2]
    full=np.concatenate([Q,rim,I],1); nn=full.shape[1]; F=U.quads(nu,nn); 
    # close the bottom
    b=np.stack([np.arange(nu)*nn+nn-1,((np.arange(nu)+1)%nu)*nn+nn-1,((np.arange(nu)+1)%nu)*nn,np.arange(nu)*nn],-1); 
    vtx=full.reshape(-1,3); uv2=np.zeros((nu,nn,2)); uv2[:,:,0]=u[:,None]; uv2[:,:nv,1]=v; uv2[:,nv:nv+len(ang),1]=1.0; ni=I.shape[1]; uv2[:,nv+len(ang):,1]=2+np.linspace(0,1,ni)
    part=np.zeros((nu,nn),np.uint8); part[:,nv+3:]=1
    return dict(v=vtx,f=np.r_[F,b],uv2=uv2.reshape(-1,2),lin=part.reshape(-1),P=P,Q=Q,E=E,S=S,N=M,nn=nn,nu=nu,nv=nv,h=h)
# ---------- flat pattern of the cloth (so that the weave does not stretch)
def pattern(nu=192,nv=36):
    P,u,v=U.surface(nu,nv); P=np.concatenate([P,P[:1]],0); u=np.r_[u,1.]; V=P.reshape(-1,3); q=U.quads(nu+1,nv,wrap=False); F=np.r_[q[:,[0,1,2]],q[:,[0,2,3]]].astype(np.int64)
    bnd=igl.boundary_loop(F); bnd=bnd[0] if isinstance(bnd,(list,tuple)) else bnd; 
    bc=igl.map_vertices_to_circle(V,bnd); uv=igl.harmonic(V,F,bnd,bc,1)
    try:
        data=igl.ARAPData(); data.max_iter=200; data.with_dynamics=False; igl.arap_precomputation(V,F,2,np.zeros((0),dtype=np.int64),data); uv=igl.arap_solve(np.zeros((0,2)),data,uv)
    except Exception as ex:
        sl=igl.SLIMData(); print('arap api',ex)
    uv=np.asarray(uv).reshape(nu+1,nv,2); c=uv[(nu+1)//2-3:(nu+1)//2+3].mean(0); d=c[-1]-c[0]; an=np.arctan2(d[1],d[0]); R=np.array([[np.cos(-an+np.pi),-np.sin(-an+np.pi)],[np.sin(-an+np.pi),np.cos(-an+np.pi)]]); uv=(uv-c[0])@R.T
    if uv[(nu+1)//4,5,1]>uv[3*(nu+1)//4,5,1]: uv[...,1]*=-1                    # lateral = negative y, as on the foot
    d3=np.linalg.norm(np.diff(P,axis=1),axis=2); d2=np.linalg.norm(np.diff(uv,axis=1),axis=2); sc=np.median(d2/d3); uv/=sc
    a3=np.linalg.norm(np.diff(P,axis=0),axis=2); a2=np.linalg.norm(np.diff(uv,axis=0),axis=2); r=a2/a3; print('pattern stretch u',np.percentile(r,[2,50,98]).round(2),'v',np.percentile(d2/sc/d3,[2,50,98]).round(2),'size',np.ptp(uv.reshape(-1,2),axis=0).round(0))
    return RectBivariateSpline(u,v,uv[...,0],kx=3,ky=3,s=0),RectBivariateSpline(u,v,uv[...,1],kx=3,ky=3,s=0),uv
if __name__=='__main__':
    a,b,uv=pattern()
