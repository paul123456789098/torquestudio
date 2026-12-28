"""Precise geometry from vector outlines. Right-handed, Y up, Z to the viewer."""
import numpy as np, math
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
import mapbox_earcut as earcut

class Q: arc=1.;ang=1.;len=1.;rev=1.;edge=0;corner=0;rows=1.;lod=False
def _n(n): return max(1,int(round(n*Q.arc)))
# ---------- mesh container ----------
class Mesh:
    def __init__(s): s.P=[];s.N=[];s.G=[];s.A=[];s.I=[];s.n=0
    def add(s,P,N,I,g,A=None):
        P=np.asarray(P,float);N=np.asarray(N,float);I=np.asarray(I,np.int64).reshape(-1,3)
        s.P.append(P);s.N.append(N);s.G.append(np.full(len(P),g,np.uint8))
        s.A.append(np.zeros((len(P),2)) if A is None else np.asarray(A,float).reshape(len(P),2))
        s.I.append(I+s.n);s.n+=len(P)
    def merge(s,m,xf=None):
        P,N,G,A,I=m.arrays()
        if xf is not None:
            R=xf[:3,:3];P=P@R.T+xf[:3,3];N=N@np.linalg.inv(R);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
        s.P.append(P);s.N.append(N);s.G.append(G);s.A.append(A);s.I.append(I+s.n);s.n+=len(P)
    def arrays(s):
        return np.concatenate(s.P),np.concatenate(s.N),np.concatenate(s.G),np.concatenate(s.A),np.concatenate(s.I)
    def fix(s):
        """orient triangles along their normals, drop degenerate ones"""
        P,N,G,A,I=s.arrays()
        a,b,c=P[I[:,0]],P[I[:,1]],P[I[:,2]]
        fn=np.cross(b-a,c-a);ar=np.linalg.norm(fn,axis=1)
        nn=N[I].sum(1);flip=(fn*nn).sum(1)<0
        I=I.copy();I[flip]=I[flip][:,[0,2,1]];I=I[ar>1e-12]
        s.P,s.N,s.G,s.A,s.I=[P],[N],[G],[A],[I];s.n=len(P);return s
    def save(s,path,**kw):
        P,N,G,A,I=s.fix().arrays();np.savez(path,P=P.astype(np.float32),N=N.astype(np.float32),G=G,A=A.astype(np.float32),I=I.astype(np.uint32),**kw)
        print(path.split('/')[-1],'verts',len(P),'tris',len(I),'bbox',P.min(0).round(3),P.max(0).round(3))

# ---------- outlines ----------
def glyph(font,ch,flat=24):
    from fontTools.pens.basePen import BasePen
    gs=font.getGlyphSet();cm=font.getBestCmap();loops=[]
    class Pen(BasePen):
        def _moveTo(s,p): loops.append([p])
        def _lineTo(s,p): loops[-1].append(p)
        def _curveToOne(s,a,b,c):
            p0=np.array(loops[-1][-1],float);a,b,c=map(lambda q:np.array(q,float),(a,b,c))
            for i in range(1,flat+1):
                t=i/flat;loops[-1].append(tuple((1-t)**3*p0+3*(1-t)**2*t*a+3*(1-t)*t*t*b+t**3*c))
        def _qCurveToOne(s,a,c):
            p0=np.array(loops[-1][-1],float);a,c=np.array(a,float),np.array(c,float)
            for i in range(1,flat+1):
                t=i/flat;loops[-1].append(tuple((1-t)**2*p0+2*(1-t)*t*a+t*t*c))
        def _closePath(s): pass
    g=gs[cm[ord(ch)]];g.draw(Pen(gs));return loops,g.width
def loops_to_shape(loops):
    """even-odd fill"""
    sh=None
    for l in sorted((Polygon(l).buffer(0) for l in loops if len(l)>2),key=lambda p:-p.area):
        sh=l if sh is None else sh.symmetric_difference(l)
    return sh.buffer(0)
def soften(sh,convex=0,concave=0,seg=48):
    if convex: sh=sh.buffer(-convex,join_style='mitre',mitre_limit=20).buffer(convex,quad_segs=seg)
    if concave: sh=sh.buffer(concave,join_style='mitre',mitre_limit=20).buffer(-concave,quad_segs=seg)
    return sh
def polys(sh): return [p for p in (sh.geoms if isinstance(sh,MultiPolygon) else [sh]) if p.area>1e-7]
def resample(ring,ang=2.5,maxlen=.06,fine=.0012):
    """closed ring -> points + unit normals pointing into the material, denser on curves"""
    ang*=Q.ang;maxlen*=Q.len
    c=np.asarray(ring.coords)[:-1];d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[c,c[:1]],axis=0),axis=1))]
    L=d[-1];n=max(200,int(L/fine));t=np.linspace(0,L,n,endpoint=False);cc=np.r_[c,c[:1]]
    P=np.c_[np.interp(t,d,cc[:,0]),np.interp(t,d,cc[:,1])]
    T=np.roll(P,-2,0)-np.roll(P,2,0)
    k=np.array([1,2,3,2,1.])/9
    for _ in range(2): T=sum(w*np.roll(T,s,0) for w,s in zip(k,(-2,-1,0,1,2)))
    T/=np.linalg.norm(T,axis=1,keepdims=True)
    th=np.unwrap(np.arctan2(T[:,1],T[:,0]));keep=[0];a0=th[0];l0=0;step=L/n
    for i in range(1,n):
        if abs(th[i]-a0)>=math.radians(ang) or (i-l0)*step>=maxlen: keep.append(i);a0=th[i];l0=i
    P,T=P[keep],T[keep];nx=np.c_[-T[:,1],T[:,0]]
    return P,nx
def rings(sh,**k):
    out=[]
    for p in polys(sh):
        from shapely.geometry.polygon import orient
        p=orient(p,1.0)                      # outer ccw, holes cw => left normal points into the material
        out.append(([resample(p.exterior,**k)]+[resample(h,**k) for h in p.interiors]))
    return out

# ---------- profiles: list of pieces (group, rows[s,z,ns,nz]) ----------
def line(g,s0,z0,s1,z1,n=1):
    t=np.linspace(0,1,n+1)[:,None];d=np.array([s1-s0,z1-z0]);nn=np.array([-d[1],d[0]])/np.hypot(*d)
    return (g,np.c_[np.array([s0,z0])+t*d,np.repeat(nn[None],n+1,0)])
def arc(g,cs,cz,r,a0,a1,n,inv=False):
    n=_n(n);a=np.radians(np.linspace(a0,a1,n+1));k=-1 if inv else 1
    return (g,np.c_[cs+r*np.cos(a),cz+r*np.sin(a),k*np.cos(a),k*np.sin(a)])
def sweep(m,P,nx,prof,z0=0,xform=None):
    """sweep profile pieces along the outline; s grows into the material"""
    n=len(P)
    for g,rows in prof:
        k=len(rows)
        V=np.concatenate([np.c_[P+nx*s,np.full(n,z0+z)] for s,z,_,_ in rows])
        N=np.concatenate([np.c_[nx*ns,np.full(n,nz)] for _,_,ns,nz in rows])
        A=np.concatenate([np.full((n,2),[s,z]) for s,z,_,_ in rows])
        i=np.arange(n);j=(i+1)%n;I=[]
        for r in range(k-1):
            a,b=r*n,(r+1)*n;I.append(np.c_[a+i,a+j,b+j]);I.append(np.c_[a+i,b+j,b+i])
        if xform is not None: V,N=xform(V,N)
        m.add(V,N,np.concatenate(I),g,A)
def cap(m,rset,s,z,g,up=1,z0=0,xform=None):
    pts=[P+nx*s for P,nx in rset];ends=np.cumsum([len(p) for p in pts]).astype(np.uint32)
    V2=np.concatenate(pts);T=earcut.triangulate_float64(V2,ends).reshape(-1,3)
    V=np.c_[V2,np.full(len(V2),z0+z)];N=np.tile([0,0,float(up)],(len(V2),1))
    if xform is not None: V,N=xform(V,N)
    m.add(V,N,T,g,np.tile([s,z],(len(V2),1)))
def emboss(m,sh,prof,capg,caps,z0=0,back=None,xform=None,**k):
    """prof from the outline inwards; capg/caps = group and inset of the final flat cap; back=(group,z) closes the bottom"""
    for rs in rings(sh,**k):
        for P,nx in rs: sweep(m,P,nx,prof,z0,xform)
        if capg is not None: cap(m,rs,caps[0],caps[1],capg,1,z0,xform)
        if back: cap(m,rs,back[1],back[2],back[0],-1,z0,xform)
def revolve(m,prof,n=192,ax='z',z0=0):
    """prof pieces in (r,z) with normals (nr,nz)"""
    n=max(12,int(round(n*Q.rev)))
    th=np.linspace(0,2*np.pi,n,endpoint=False);c,s=np.cos(th),np.sin(th);i=np.arange(n);j=(i+1)%n
    for g,rows in prof:
        V=np.concatenate([np.c_[r*c,r*s,np.full(n,z0+z)] for r,z,_,_ in rows]);N=np.concatenate([np.c_[nr*c,nr*s,np.full(n,nz)] for _,_,nr,nz in rows])
        A=np.concatenate([np.full((n,2),[r,z]) for r,z,_,_ in rows]);I=[]
        for r in range(len(rows)-1):
            a,b=r*n,(r+1)*n;I.append(np.c_[a+i,a+j,b+j]);I.append(np.c_[a+i,b+j,b+i])
        m.add(V,N,np.concatenate(I),g,A)
def rline(g,r0,z0,r1,z1,n=1):
    """revolve line; outward normal is to the right of the direction of travel (r0,z0)->(r1,z1)"""
    t=np.linspace(0,1,n+1)[:,None];d=np.array([r1-r0,z1-z0]);nn=np.array([d[1],-d[0]])/np.hypot(*d)
    return (g,np.c_[np.array([r0,z0])+t*d,np.repeat(nn[None],n+1,0)])
def rarc(g,cr,cz,r,a0,a1,n,inv=False):
    n=_n(n);a=np.radians(np.linspace(a0,a1,n+1));k=-1 if inv else 1
    return (g,np.c_[cr+r*np.cos(a),cz+r*np.sin(a),k*np.cos(a),k*np.sin(a)])
def rrect(w,h,r,seg=48): return Polygon([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]).buffer(-r).buffer(r,quad_segs=seg)
def rot(ax,deg):
    a=math.radians(deg);c,s=math.cos(a),math.sin(a);M=np.eye(4)
    if ax=='x': M[1:3,1:3]=[[c,-s],[s,c]]
    if ax=='y': M[0,0],M[0,2],M[2,0],M[2,2]=c,s,-s,c
    if ax=='z': M[0:2,0:2]=[[c,-s],[s,c]]
    return M
def trans(x,y,z): M=np.eye(4);M[:3,3]=[x,y,z];return M
