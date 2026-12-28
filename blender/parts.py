"""Watchmaking primitives on top of geo: chamfered plates from outlines, wheels, screws, jewels, lettering."""
import numpy as np, math, geo
from shapely.geometry import Polygon, MultiPolygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity
import triangle as tri

def rings(poly):
    for g in (poly.geoms if hasattr(poly,'geoms') else [poly]):
        if g.is_empty or g.area<1e-6: continue
        yield g,[np.array(g.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in g.interiors]
def orient(P,ccw):
    a=0.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]); return P if (a>0)==ccw else P[::-1]
def dens(P,step):
    out=[]
    for a,b in zip(P,np.roll(P,-1,0)):
        n=max(1,int(np.ceil(np.linalg.norm(b-a)/step))); out.append(a+(b-a)*(np.arange(n)/n)[:,None])
    return np.concatenate(out)
def clean(P,eps=2e-5):
    k=np.linalg.norm(P-np.roll(P,1,0),axis=1)>eps; return P[k]
def offs(P,c,sharp=35.):
    """inward offset (interior on the left) with mitres; also returns the wall normal pair for every vertex"""
    e1=np.roll(P,-1,0)-P; e1/=np.linalg.norm(e1,axis=1,keepdims=True); e0=np.roll(e1,1,0)
    n1=np.stack([-e1[:,1],e1[:,0]],1); n0=np.stack([-e0[:,1],e0[:,0]],1); m=n0+n1; m/=np.maximum(np.linalg.norm(m,axis=1,keepdims=True),1e-9); cs=np.clip((m*n1).sum(1),.35,1)
    turn=np.degrees(np.arctan2(e0[:,0]*e1[:,1]-e0[:,1]*e1[:,0],(e0*e1).sum(1))); hard=np.abs(turn)>sharp
    a=np.where(hard[:,None],n1,m); b=np.where(hard[:,None],n0,m)   # normal leaving vertex, normal arriving at vertex
    return P+m*(c/cs)[:,None],a,b
def wall(m,A,B,za,zb,na,nb,tilt):
    """strip between loops A (z=za) and B (z=zb); na/nb wall normals leaving/arriving (inward), tilt = (outward weight, up weight)"""
    N=len(A); i=np.arange(N); j=(i+1)%N; A3=np.concatenate([A,np.full((N,1),za)],1); B3=np.concatenate([B,np.full((N,1),zb)],1)
    f=lambda n: np.concatenate([-n*tilt[0],np.full((N,1),tilt[1])],1)
    Na,Nb=f(na),f(nb); v=np.concatenate([A3,B3]); F=np.concatenate([np.stack([i,j,j+N],1),np.stack([i,j+N,i+N],1)])
    n=np.concatenate([np.stack([Na[i],Nb[j],Nb[j]],1),np.stack([Na[i],Nb[j],Na[i]],1)]); m.add(v,F,n)
def cap(m,loops,z,area=None,up=1.):
    """triangulate a region bounded by loops (first outer) at height z"""
    V=[];S=[];k=0;H=[]
    for q,P in enumerate(loops):
        n=len(P); V.append(P); S.append(np.stack([np.arange(n),(np.arange(n)+1)%n],1)+k); k+=n
        if q: H.append(np.array(Polygon(P).representative_point().coords)[0])
    d=dict(vertices=np.concatenate(V),segments=np.concatenate(S)); 
    if H: d['holes']=np.array(H)
    try: t=tri.triangulate(d,'pq20'+(f'a{area:.8f}' if area else '')) if area else tri.triangulate(d,'p')
    except RuntimeError:  # a degenerate sliver in the outline: clean it and use the robust triangulator
        from shapely import constrained_delaunay_triangles
        for g in (lambda q:(q.geoms if hasattr(q,'geoms') else [q]))(Polygon(loops[0],loops[1:]).buffer(0)):
            for q in constrained_delaunay_triangles(g).geoms: v=np.array(q.exterior.coords)[:3]; m.add(np.concatenate([v,np.full((3,1),z)],1),[[0,1,2]],np.tile([0,0,up],(3,1)))
        return
    v=np.concatenate([t['vertices'],np.full((len(t['vertices']),1),z)],1); m.add(v,t['triangles'],np.tile([0,0,up],(len(v),1)))
def plate(poly,z0,z1,ch,top,chm,side,step=.015,area=4e-4,floor=False,groove=None):
    """solid with polished 45 degree chamfer: top/chamfer/side go to separate meshes"""
    for g,R in rings(poly):
        L=[]
        for q,P in enumerate(R):
            P=orient(clean(dens(P,step)),q==0); I,a,b=offs(P,ch); L.append(I)
            wall(side,P,P,z0,z1-ch,a,b,(1,0)); s=math.sqrt(.5); wall(chm,P,I,z1-ch,z1,a,b,(s,s))
        cap(top,L,z1,area)
        if floor: cap(side,[orient(clean(dens(P,step)),q==0) for q,P in enumerate(R)],z0,None,-1.)
def smooth_poly(p,r): return p.buffer(-r,32).buffer(2*r,32).buffer(-r,32)
def spline(P,n=24):
    P=[np.array(q,float) for q in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]
    for i in range(1,len(P)-2):
        for t in np.arange(n)/n:
            a,b,c,d=P[i-1:i+3]; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    out.append(P[-2]); return np.array(out)
def circle(c,r,n=128): return Point(*c).buffer(r,n//4)
def capsule(a,b,r): return LineString([a,b]).buffer(r,24)

def gear(N,rt,rr,k=7,tip=.34,root=.62):
    """round-topped train tooth: N teeth, tip radius rt, root radius rr"""
    A=[];p=2*np.pi/N
    for i in range(N):
        a=i*p
        for u,r in ((-.5*root-.0,rr),(-.5*root*.86,rr+(rt-rr)*.25),(-.5*tip*1.12,rr+(rt-rr)*.70),(-.5*tip*.72,rr+(rt-rr)*.93),(-.10*tip,rt),(.10*tip,rt),(.5*tip*.72,rr+(rt-rr)*.93),(.5*tip*1.12,rr+(rt-rr)*.70),(.5*root*.86,rr+(rt-rr)*.25),(.5*root,rr)): A.append((r*math.cos(a+u*p),r*math.sin(a+u*p)))
    return Polygon(A)
def escape(N,rt,rr):
    """club-foot escape wheel"""
    A=[];p=2*np.pi/N
    for i in range(N):
        a=i*p
        for u,r in ((-.30,rr),(-.16,rr+(rt-rr)*.12),(.02,rr+(rt-rr)*.70),(.03,rt*.985),(.17,rt),(.19,rt*.965),(.10,rr+(rt-rr)*.45),(.16,rr+(rt-rr)*.05),(.32,rr)): A.append((r*math.cos(a+u*p),r*math.sin(a+u*p)))
    return Polygon(A)
def spokes(rim_in,hub,n,w,r=.006,twist=0.):
    """windows between spokes; subtract from a wheel blank"""
    ring=Point(0,0).buffer(rim_in,48).difference(Point(0,0).buffer(hub,32)); arms=unary_union([affinity.rotate(LineString(spline([(0,0),(rim_in*.5,twist*rim_in),(rim_in*1.1,0)],8)).buffer(w/2,12),360*i/n,origin=(0,0)) for i in range(n)]); return smooth_poly(ring.difference(arms),r)
def screw(M,c,r,z,slot=None,top='blue',side='blue',h=.010,ch=.0045,dome=.0):
    """blued screw: polished chamfer, slot with a real floor"""
    a=(hash((round(c[0],4),round(c[1],4)))%180) if slot is None else slot; d=Point(0,0).buffer(r,16); s=affinity.rotate(box(-r*1.3,-r*.13,r*1.3,r*.13),a,origin=(0,0)); 
    for g in d.difference(s).geoms: plate(affinity.translate(g,*c),z-.004,z+h,min(ch,r*.25),M[top],M['pol_b'],M[side],step=.006,area=None)
    cap(M['dark'],[np.array(affinity.translate(d.buffer(-.001),*c).exterior.coords)[:-1]],z+h*.25)
def ringprof(m,c,prof,rad=0.,seg=72,n=4):
    q=geo.Mesh(); geo.revolve(q,prof,rad,seg,n); v,f,nn=q.get(); m.add(v+np.array([c[0],c[1],0]),f,nn)
def jewel(M,c,r,z,chaton=True):
    """ruby in a polished gold-less chaton: ring, sink, dome, hole"""
    if chaton: ringprof(M['pol'],c,[(r*1.62,z-.004),(r*1.62,z+.0035),(r*1.10,z+.0035),(r*1.02,z-.004)],[0,.0018,.0018,0],48,3)
    ringprof(M['ruby'],c,[(r*1.02,z-.004),(r*.93,z+.0055),(r*.42,z+.0060),(r*.17,z-.0020),(r*.17,z-.010)],[0,.004,.004,.001,0],44,4)
    q=geo.Mesh(); geo.dome(q,(c[0],c[1],z-.0085),r*.17,.0045,4,20); v,f,n=q.get(); M['pol'].add(v,f,n)
