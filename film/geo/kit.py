# geometry of the sets, worked out in numpy. every part: verts, tris/quads, uv in metres on its own texture sheet, name of its material
import numpy as np, math, sys
import mapbox_earcut as earcut
from shapely.geometry import Polygon, MultiPolygon, box, LineString
from shapely.ops import unary_union
from shapely.affinity import translate, scale, rotate
class Set:
    def __init__(s): s.p={}
    def add(s,name,mat,V,F,uv,smooth=False,bevel=0.,hide=''):
        V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); uv=np.asarray(uv,np.float32)
        if name in s.p:
            q=s.p[name]; n=len(q['V']); q['V']=np.concatenate([q['V'],V]); q['F']=np.concatenate([q['F'],F+n]); q['uv']=np.concatenate([q['uv'],uv]); return
        s.p[name]=dict(V=V,F=F,uv=uv,mat=mat,smooth=smooth,bevel=bevel,hide=hide)
    def save(s,fn):
        d={}; m=[]
        for i,(k,q) in enumerate(s.p.items()): d['V%d'%i]=q['V']; d['F%d'%i]=q['F']; d['U%d'%i]=q['uv']; m.append('|'.join([k,q['mat'],str(int(q['smooth'])),str(q['bevel']),q['hide']]))
        np.savez_compressed(fn,names=np.array(m),**d); print(fn,len(s.p),'parts',sum(len(q['F']) for q in s.p.values()),'faces')
def polys(g): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>1e-6]
def tri(p):
    rings=[np.array(p.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in p.interiors]; v=np.concatenate(rings); e=np.cumsum([len(r) for r in rings]).astype(np.uint32); t=earcut.triangulate_float64(v,e).reshape(-1,3); a=v[t]; ar=(a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,1,1]-a[:,0,1])*(a[:,2,0]-a[:,0,0]); t[ar<0]=t[ar<0][:,::-1]; return v,t[np.abs(ar)>1e-10]
def slab(s,name,mat,shape,o,u,v,th,uv0=(0,0),side=None,sideuv=None,back=True,bevel=0.,front=True,hide=''):
    """flat shape in the plane o + a*u + b*v; its face looks along n = u x v, the body goes th the other way. uv of the face = (a,b)-uv0, reveals carry (run along edge, depth)"""
    o,u,v=[np.array(x,float) for x in (o,u,v)]; n=np.cross(u,v); W=lambda q,d: o+q[:,:1]*u+q[:,1:2]*v-n*d; uv0=np.array(uv0,float)
    for p in polys(shape):
        q,t=tri(p)
        if front: s.add(name,mat,W(q,0),t,q-uv0,bevel=bevel,hide=hide)
        if back: s.add(name,mat,W(q,th),t[:,::-1],q-uv0+np.array([.37,.21]),bevel=bevel,hide=hide)
        for k,r in enumerate([p.exterior]+list(p.interiors)):
            c=np.array(r.coords)[:-1]; ar=.5*np.sum(c[:,0]*np.roll(c[:,1],-1)-np.roll(c[:,0],-1)*c[:,1]); c=c if (ar>0)==(k==0) else c[::-1]; m=len(c); d=np.roll(c,-1,0)-c; ln=np.hypot(d[:,0],d[:,1]); run=np.concatenate([[0],np.cumsum(ln)]); V=[];F=[];U=[]
            for i in range(m):
                a,b=c[i],c[(i+1)%m]; j=len(V); V+=[W(a[None],0)[0],W(b[None],0)[0],W(b[None],th)[0],W(a[None],th)[0]]; U+=[(run[i],0),(run[i+1],0),(run[i+1],th),(run[i],th)]; F+=[(j,j+3,j+2),(j,j+2,j+1)]
            s.add(name+'_side' if side else name,side or mat,V,F,U,bevel=0.,hide=hide)
def rect(x0,y0,x1,y1): return box(x0,y0,x1,y1)
def boxm(s,name,mat,a,b,bevel=.012,faces='xXyYzZ',uv0=(0,0),hide=''):
    """axis box from corner a to corner b; uv in metres, run and height"""
    a=np.minimum(a,b).astype(float) if False else np.array([min(p,q) for p,q in zip(a,b)],float); b=np.array([max(p,q) for p,q in zip(a,b)],float) if False else np.array(b,float); x0,y0,z0=a; x1,y1,z1=np.maximum(a,b); V=[];F=[];U=[]
    def f(p,uv): j=len(V); V.extend(p); U.extend([(q[0]-uv0[0],q[1]-uv0[1]) for q in uv]); F.extend([(j,j+1,j+2),(j,j+2,j+3)])
    if 'x' in faces: f([(x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)],[(-y1,z0),(-y0,z0),(-y0,z1),(-y1,z1)])
    if 'X' in faces: f([(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],[(y0,z0),(y1,z0),(y1,z1),(y0,z1)])
    if 'y' in faces: f([(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],[(x0,z0),(x1,z0),(x1,z1),(x0,z1)])
    if 'Y' in faces: f([(x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)],[(-x1,z0),(-x0,z0),(-x0,z1),(-x1,z1)])
    if 'Z' in faces: f([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    if 'z' in faces: f([(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)],[(x0,-y1),(x1,-y1),(x1,-y0),(x0,-y0)])
    s.add(name,mat,V,F,U,bevel=bevel,hide=hide)
