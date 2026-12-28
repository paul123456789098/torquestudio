"""numpy geometry for the coin. Every mesh is (verts, tris, corner normals): normals are explicit, so facets stay crisp and rounds stay round."""
import numpy as np, math
from scipy.spatial import cKDTree

class Mesh:
    def __init__(s): s.v=[]; s.f=[]; s.n=[]; s.k=0
    def add(s, v, f, n):
        """v (N,3), f (M,3) ints, n (M,3,3) corner normals or (N,3) vertex normals"""
        v=np.asarray(v,float); f=np.asarray(f,int); n=np.asarray(n,float)
        if n.ndim==2: n=n[f]
        s.v.append(v); s.f.append(f+s.k); s.n.append(n); s.k+=len(v); return s
    def get(s):
        v=np.concatenate(s.v); f=np.concatenate(s.f); n=np.concatenate(s.n)
        n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-9)
        a=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1)
        keep=a>1e-12; return v,f[keep],n[keep]

def strip(m, A, B, nA, nB, closed=True):
    """quads between two loops of points A and B (same length); normals per loop"""
    A,B,nA,nB=map(lambda q:np.asarray(q,float),(A,B,nA,nB)); N=len(A); i=np.arange(N if closed else N-1); j=(i+1)%N
    v=np.concatenate([A,B]); n=np.concatenate([nA,nB])
    f=np.concatenate([np.stack([i,j,j+N],1),np.stack([i,j+N,i+N],1)]); m.add(v,f,n)

def lathe(m, prof, nrm, seg=720, a0=0.0):
    """revolve profile [(r,z)...] with profile normals [(nr,nz)...] about Z; outward winding when the profile runs counter-clockwise"""
    t=a0+np.arange(seg)*2*np.pi/seg; c,s=np.cos(t),np.sin(t)
    for (r0,z0),(r1,z1),(a,b) in zip(prof[:-1],prof[1:],nrm):
        n0,n1=(a,b)
        A=np.stack([r0*c,r0*s,np.full(seg,z0)],1); B=np.stack([r1*c,r1*s,np.full(seg,z1)],1)
        NA=np.stack([n0[0]*c,n0[0]*s,np.full(seg,n0[1])],1); NB=np.stack([n1[0]*c,n1[0]*s,np.full(seg,n1[1])],1)
        strip(m,A,B,NA,NB)

def round_profile(pts, rad, n=5):
    """polyline [(r,z)] with corner radii -> smooth profile and per-segment end normals. Travel direction d, normal = (dz,-dr)."""
    pts=[np.array(p,float) for p in pts]; P=[]; 
    def nrm(d): d=d/np.linalg.norm(d); return np.array([d[1],-d[0]])
    segs=[]; cur=pts[0]
    for k in range(1,len(pts)):
        d=pts[k]-pts[k-1]; L=np.linalg.norm(d); d/=L
        if k<len(pts)-1:
            e=pts[k+1]-pts[k]; M=np.linalg.norm(e); e/=M; R=rad[k] if isinstance(rad,(list,tuple)) else rad
            ang=math.acos(max(-1,min(1,float(d@e))))
            if R>0 and ang>1e-3:
                t=min(R*math.tan(ang/2),L*.49,M*.49); a=pts[k]-d*t; b=pts[k]+e*t
                segs.append((cur,a,nrm(d),nrm(d)))
                n0,n1=nrm(d),nrm(e); prev=a; pn=n0
                for q in range(1,n+1):
                    u=q/n; w0=math.sin((1-u)*ang)/math.sin(ang); w1=math.sin(u*ang)/math.sin(ang); nn=w0*n0+w1*n1
                    # point on arc through tangent directions
                    rr=t/math.tan(ang/2); cr=np.sign(d[0]*e[1]-d[1]*e[0]) or 1
                    cen=a-n0*rr*(1 if cr>0 else -1); p=cen+nn*rr*(1 if cr>0 else -1)
                    segs.append((prev,p,pn,nn)); prev=p; pn=nn
                cur=b
                continue
        segs.append((cur,pts[k],nrm(d),nrm(d))); cur=pts[k]
    prof=[segs[0][0]]+[s[1] for s in segs]; ns=[(s[2],s[3]) for s in segs]
    return prof,ns

def revolve(m, pts, rad=0.0, seg=720, n=5): p,ns=round_profile(pts,rad,n); lathe(m,p,ns,seg)

# ---------- chiselled relief: every outline point climbs along its normal to the medial axis ----------
def resample(P, J, step):
    """even spacing between corners, corners kept"""
    idx=np.where(J)[0]; out=[]; cor=[]
    e0=P-np.roll(P,1,0); e1=np.roll(P,-1,0)-P
    a=np.degrees(np.arctan2(e0[:,0]*e1[:,1]-e0[:,1]*e1[:,0],(e0*e1).sum(1)))
    idx=[i for i in idx if a[i]>38 or a[i]<-24]
    if not idx: idx=[0]
    for q,i in enumerate(idx):
        j=idx[(q+1)%len(idx)]; seg=P[i:j+1] if j>i else np.concatenate([P[i:],P[:j+1]])
        L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(seg,axis=0),axis=1))]); n=max(2,int(round(L[-1]/step)))
        t=np.linspace(0,L[-1],n+1)[:-1]; out.append(np.stack([np.interp(t,L,seg[:,0]),np.interp(t,L,seg[:,1])],1)); c=np.zeros(n,bool); c[0]=a[i]>38 or a[i]<-24; cor.append(c)
    Q=np.concatenate(out); K=np.concatenate(cor)
    for _ in range(6):  # round off what is left between corners
        S=(np.roll(Q,1,0)+2*Q+np.roll(Q,-1,0))/4; Q=np.where(K[:,None],Q,S)
    return Q,K

def medial(P, C, fan=7.0):
    """returns boundary samples B, inward normals N, medial radius R. Reflex corners are fanned out, convex corners keep both side normals."""
    P=P.copy()
    if 0.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])<0: P=P[::-1].copy(); C=np.roll(C[::-1],0).copy()
    e1=np.roll(P,-1,0)-P; e0=np.roll(e1,1,0); e1/=np.linalg.norm(e1,axis=1,keepdims=True); e0/=np.linalg.norm(e0,axis=1,keepdims=True)
    n1=np.stack([-e1[:,1],e1[:,0]],1); n0=np.stack([-e0[:,1],e0[:,0]],1); turn=e0[:,0]*e1[:,1]-e0[:,1]*e1[:,0]; dot=(e0*e1).sum(1)
    B=[];N=[];TIP=[]
    for i in range(len(P)):
        ang=math.degrees(math.atan2(turn[i],dot[i]))
        if C[i] and ang<-8:
            k=max(2,int(math.ceil(-ang/fan)))+1; a0=math.atan2(n0[i,1],n0[i,0]); d=math.radians(ang)
            for q in range(k): a=a0+d*q/(k-1); B.append(P[i]); N.append((math.cos(a),math.sin(a)))
        elif C[i] and ang>8: TIP+=[len(B),len(B)+1]; B+= [P[i],P[i]]; N+= [n0[i],n1[i]]
        else: v=n0[i]+n1[i]; B.append(P[i]); N.append(v/np.linalg.norm(v))
    B=np.array(B);N=np.array(N)
    # distances are measured against a much denser outline than the one we mesh
    K=12; Pn=np.roll(P,-1,0); P=(P[:,None]*(1-np.arange(K)/K)[None,:,None]+Pn[:,None]*(np.arange(K)/K)[None,:,None]).reshape(-1,2)
    T=cKDTree(P); R=np.full(len(B),.6)
    for _ in range(40):
        c=B+N*R[:,None]; d,q=T.query(c); hit=d<R-1e-6
        if not hit.any(): break
        w=P[q]-B; den=2*(w*N).sum(1); num=(w*w).sum(1); rr=np.where((den>1e-9)&(num>1e-14),num/np.maximum(den,1e-9),R)
        R=np.where(hit,np.minimum(R,rr),R)
    R[TIP]=1e-5
    return B,N,R

def chisel(m, P, C, z0, ped, slope, cap=9.0, step=.004, bev=.0022, soft=.10):
    """solid with vertical wall `ped`, a hairline bevel, facets rising with `slope` to a softly rounded ridge"""
    P,C=resample(P,C,step); fill(m,P,z0+ped); B,N,R=medial(P,C)
    # smooth the radius a little where it is continuous (sampling noise), never across jumps
    for _ in range(3):
        a=np.roll(R,1); b=np.roll(R,-1); ok=(np.abs(a-R)<.004)&(np.abs(b-R)<.004); R=np.where(ok,(a+2*R+b)/4,R)
    R=np.maximum(R,1e-6); rc=np.minimum(R,cap); up=np.array([0,0,1.])
    N3=np.concatenate([N,np.zeros((len(N),1))],1); B3=np.concatenate([B,np.zeros((len(B),1))],1)
    side=-N3; nf=np.stack([-N[:,0]*slope,-N[:,1]*slope,np.ones(len(N))],1); nf/=np.linalg.norm(nf,axis=1,keepdims=True)
    b=np.minimum(bev,rc*.35)[:,None]; zt=z0+ped
    L0=B3+up*z0; L1=B3+up*(zt)-up*b; L2=B3+N3*b+up*zt+up*b*slope
    ks=1-soft; Lk=B3+N3*(rc[:,None]*ks)+up*zt+up*(rc[:,None]*ks*slope); Lm=B3+N3*rc[:,None]+up*zt+up*(rc[:,None]*(1-soft*.35)*slope)
    nr=nf*.25+up*.75; nr/=np.linalg.norm(nr,axis=1,keepdims=True); flat=(R>cap+1e-6)
    nr[flat]=up
    strip(m,L0,L1,side,side); strip(m,L1,L2,side*.9+nf*.1,nf); strip(m,L2,Lk,nf,nf); strip(m,Lk,Lm,nf,nr)
    if flat.any():
        Lr=B3+N3*R[:,None]+up*zt+up*(rc[:,None]*(1-soft*.35)*slope); strip(m,Lm,Lr,nr,np.tile(up,(len(B),1)))
    return B,N,R

def fill(m, P, z):
    """flat floor under the facets, so a hairline gap on a ridge shows the same metal"""
    from shapely.geometry import Polygon; from shapely import constrained_delaunay_triangles
    pg=Polygon(P).buffer(-.0012); 
    for g in (pg.geoms if hasattr(pg,'geoms') else [pg]):
        for t in constrained_delaunay_triangles(g).geoms:
            v=np.array(t.exterior.coords)[:3]; v=np.concatenate([v,np.full((3,1),z)],1); m.add(v,[[0,1,2]],np.tile([0,0,1.],(3,1)))

def star(cx,cy,R,rot=0.0,inner=.382):
    a=rot+np.pi/2+np.arange(10)*np.pi/5; r=np.where(np.arange(10)%2==0,R,R*inner); return np.stack([cx+r*np.cos(a),cy+r*np.sin(a)],1),np.ones(10,bool)

def dome(m, c, r, h, rings=5, seg=14):
    """small bead"""
    V=[];F=[];N=[]
    for i in range(rings+1):
        t=i/rings*np.pi/2; rr=r*math.cos(t); z=h*math.sin(t)
        for j in range(seg if i<rings else 1):
            a=2*np.pi*(j+.5*(i%2))/seg; V.append((c[0]+rr*math.cos(a),c[1]+rr*math.sin(a),c[2]+z)); N.append((math.cos(t)*math.cos(a),math.cos(t)*math.sin(a),math.sin(t)))
    for i in range(rings-1):
        for j in range(seg):
            a=i*seg+j; b=i*seg+(j+1)%seg; c2=(i+1)*seg+j; d=(i+1)*seg+(j+1)%seg; F+=[(a,b,d),(a,d,c2)]
    top=rings*seg
    for j in range(seg): F.append(((rings-1)*seg+j,(rings-1)*seg+(j+1)%seg,top))
    m.add(V,F,np.array(N))

def disc_grid(R0,R1,zf,nr,na,m,nf=None):
    """annulus grid with z=zf(r); used for fields so vertex shading has somewhere to live"""
    rs=np.linspace(R0,R1,nr+1); t=np.arange(na)*2*np.pi/na
    for a,b in zip(rs[:-1],rs[1:]):
        def ring(r):
            e=1e-4; dz=(zf(r+e)-zf(max(r-e,0)))/(2*e if r>e else e); n=np.array([-dz,1.]); n/=np.linalg.norm(n)
            return np.stack([r*np.cos(t),r*np.sin(t),np.full(na,zf(r))],1),np.stack([n[0]*np.cos(t),n[0]*np.sin(t),np.full(na,n[1])],1)
        A,NA=ring(a);B,NB=ring(b); strip(m,B,A,NB,NA) if False else strip(m,A,B,NA,NB)
