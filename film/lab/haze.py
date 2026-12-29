# sun in the air of the hall: single scattering through the openings of the wall. same maths as the shader of the page
import numpy as np, math, pickle
from numba import njit, prange
import cv2
from shapely.geometry import Polygon
def field(g,x0,z0,x1,z1,px=.02):
    """signed distance in metres, positive inside the openings; row 0 is z0"""
    W=int(round((x1-x0)/px)); H=int(round((z1-z0)/px)); m=np.zeros((H*2,W*2),np.uint8)
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        f=lambda r: ((np.array(r.coords)-[x0,z0])/px*2-.5).round().astype(np.int32); cv2.fillPoly(m,[f(p.exterior)],255); 
        for i in p.interiors: cv2.fillPoly(m,[f(i)],0)
    a=cv2.distanceTransform(m,cv2.DIST_L2,5); b=cv2.distanceTransform(255-m,cv2.DIST_L2,5); d=(a-b)*px/2; return cv2.resize(d,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
@njit(fastmath=True)
def samp(F,x,z,x0,z0,px):
    H,W=F.shape; u=(x-x0)/px-.5; v=(z-z0)/px-.5
    if u<0 or v<0 or u>=W-1 or v>=H-1: return -1.
    i=int(u); j=int(v); a=u-i; b=v-j; return (F[j,i]*(1-a)+F[j,i+1]*a)*(1-b)+(F[j+1,i]*(1-a)+F[j+1,i+1]*a)*b
@njit(fastmath=True)
def vis(F,px,py,pz,S,D,x0,z0,q):
    """how much of the sun disc the point sees through the wall that stands at 0<y<D"""
    if py>=D: return 1.
    t0=max(0.,-py/S[1]); t1=(D-py)/S[1]; r=1e9
    for k in range(4):
        t=t0+(t1-t0)*k/3.; d=samp(F,px+S[0]*t,pz+S[2]*t,x0,z0,q); r=min(r,d)
    w=.0046*(t0+.35*(t1-t0))+.006; a=.5+.5*r/w; a=0. if a<0 else (1. if a>1 else a); return a*a*(3-2*a)
@njit(parallel=True,fastmath=True)
def march(F,x0,z0,q,C,P,S,D,n,g,jit,NZ,nscale,floorz):
    H,W=P.shape[:2]; out=np.zeros((H,W),np.float32)
    for y in prange(H):
        for x in range(W):
            dx,dy,dz=P[y,x,0]-C[0],P[y,x,1]-C[1],P[y,x,2]-C[2]; L=math.sqrt(dx*dx+dy*dy+dz*dz)
            if L<1e-3 or L>400: L=60.; 
            dn=math.sqrt(dx*dx+dy*dy+dz*dz)+1e-9; dx/=dn; dy/=dn; dz/=dn
            if dy>1e-4: L=min(L,(D-C[1])/dy)
            c=dx*S[0]+dy*S[1]+dz*S[2]; ph=(1-g*g)/(4*math.pi*(1+g*g-2*g*c)**1.5)*.85+.15/(4*math.pi)*1.2; a=0.; st=L/n; j=jit[y%jit.shape[0],x%jit.shape[1]]
            for k in range(n):
                t=(k+j)*st; px,py,pz=C[0]+dx*t,C[1]+dy*t,C[2]+dz*t
                if pz<floorz: break
                v=vis(F,px,py,pz,S,D,x0,z0,q)
                if v>0:
                    m=NZ.shape[0]; i0=int((px*nscale)%1*m)%m; i1=int((py*nscale*.6)%1*m)%m; i2=int((pz*nscale)%1*m)%m; a+=v*NZ[i0,i1,i2]*math.exp(-.012*t)
            out[y,x]=a*st*ph
    return out
def fog3(n=64,seed=3):
    r=np.random.default_rng(seed); out=0; 
    k=np.fft.fftfreq(n)*n; kx,ky,kz=np.meshgrid(k,k,k,indexing='ij'); m=np.sqrt(kx**2+ky**2+kz**2); m[0,0,0]=1; a=m**-2.1*(m<20); a[0,0,0]=0; z=np.fft.ifftn(np.fft.fftn(r.normal(size=(n,)*3))*a).real; z/=z.std(); return np.clip(1+.42*z,.12,2.4).astype(np.float32)
@njit(parallel=True,fastmath=True)
def marchsm(Zm,Mi,ext,C,D_,L_,S,n,g,jit,NZ,nscale,ext2):
    """air lit by the sun through a depth map drawn from the sun. Mi: world -> light space; Zm: distance along the ray from the light plane"""
    H,W=L_.shape; out=np.zeros((H,W),np.float32); N=Zm.shape[0]; m=NZ.shape[0]
    for y in prange(H):
        for x in range(W):
            dx,dy,dz=D_[y,x,0],D_[y,x,1],D_[y,x,2]; L=min(L_[y,x],90.); c=dx*S[0]+dy*S[1]+dz*S[2]; ph=(1-g*g)/(4*math.pi*(1+g*g-2*g*c)**1.5)*.85+.18/(4*math.pi); a=0.; st=L/n; j=jit[y%jit.shape[0],x%jit.shape[1]]
            for k in range(n):
                t=(k+j)*st; px,py,pz=C[0]+dx*t,C[1]+dy*t,C[2]+dz*t
                u=Mi[0,0]*px+Mi[0,1]*py+Mi[0,2]*pz+Mi[0,3]; v=Mi[1,0]*px+Mi[1,1]*py+Mi[1,2]*pz+Mi[1,3]; w=-(Mi[2,0]*px+Mi[2,1]*py+Mi[2,2]*pz+Mi[2,3])
                iu=int((u/ext+.5)*N); iv=int((.5-v/ext)*N)
                if iu<0 or iv<0 or iu>=N or iv>=N: continue
                if w<Zm[iv,iu]+.05: i0=int((px*nscale)%1*m)%m; i1=int((py*nscale*.6)%1*m)%m; i2=int((pz*nscale)%1*m)%m; a+=NZ[i0,i1,i2]*math.exp(-ext2*t)
            out[y,x]=a*st*ph
    return out
