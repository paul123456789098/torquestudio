"""signed-distance modelling: numpy fields -> marching cubes -> meshes with exact normals and curvature"""
import numpy as np, time
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter, map_coordinates
F=np.float32
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def rbox2(dx,dy,r):
    """2d rounded box from already 'abs()-half' distances"""
    qx=dx+r; qy=dy+r
    return np.minimum(np.maximum(qx,qy),0)+np.hypot(np.maximum(qx,0),np.maximum(qy,0))-r
def poly2(px,py,pts):
    """unsigned distance to an open 2d polyline"""
    d=np.full(px.shape,1e9,F)
    for (ax,ay),(bx,by) in zip(pts[:-1],pts[1:]):
        ex,ey=bx-ax,by-ay; t=np.clip(((px-ax)*ex+(py-ay)*ey)/(ex*ex+ey*ey),0,1)
        d=np.minimum(d,np.hypot(px-ax-t*ex,py-ay-t*ey))
    return d
def poly2t(px,py,pts):
    """distance to a polyline with varying half-thickness: pts=(x,y,h)"""
    d=np.full(px.shape,1e9,F)
    for (ax,ay,ah),(bx,by,bh) in zip(pts[:-1],pts[1:]):
        ex,ey=bx-ax,by-ay; t=np.clip(((px-ax)*ex+(py-ay)*ey)/(ex*ex+ey*ey),0,1)
        d=np.minimum(d,np.hypot(px-ax-t*ex,py-ay-t*ey)-(ah+(bh-ah)*t))
    return d
def closed2(px,py,pts):
    """signed distance to a closed 2d polygon"""
    n=len(pts); d=np.full(px.shape,1e18,F); s=np.ones(px.shape,F)
    for i in range(n):
        ax,ay=pts[i]; bx,by=pts[i-1]
        ex,ey=bx-ax,by-ay; wx,wy=px-ax,py-ay
        t=np.clip((wx*ex+wy*ey)/(ex*ex+ey*ey),0,1); d=np.minimum(d,(wx-ex*t)**2+(wy-ey*t)**2)
        c1=py>=ay; c2=py<by; c3=ex*wy>ey*wx
        f=(c1&c2&c3)|(~c1&~c2&~c3); s=np.where(f,-s,s)
    return s*np.sqrt(d)
def polygonise(field,origin,h,sigma=2.5):
    t=time.time()
    v,f,_,_=marching_cubes(field,0.0,spacing=(h,h,h),allow_degenerate=False)
    # normals from the field gradient, trilinear at the vertices
    idx=(v/h).T
    g=[map_coordinates(np.gradient(field,axis=a),idx,order=1,mode='nearest') for a in range(3)]
    n=np.stack(g,1).astype(F); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
    occ=gaussian_filter((field<0).astype(F),sigma/h); c=map_coordinates(occ,idx,order=1,mode='nearest')
    v=v.astype(F)+np.array(origin,F)
    f=f[:,::-1] if np.einsum('ij,ij->i',np.cross(v[f[:2000,1]]-v[f[:2000,0]],v[f[:2000,2]]-v[f[:2000,0]]),n[f[:2000,0]]).mean()<0 else f
    print('mc',field.shape,len(v),len(f),round(time.time()-t,1),'s',flush=True)
    return v,f.astype(np.uint32),n,c.astype(F)
def grid(lo,hi,h):
    ax=[np.arange(a,b+h,h,dtype=F) for a,b in zip(lo,hi)]
    return ax
