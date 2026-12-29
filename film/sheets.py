"""real books cut to a shape: every leaf is its own sheet with a cut rim, leaves lie wavy in their gatherings, gatherings part.
output npz: V (n,3) blender axes (x right, y away, z up, cm), T triangles, U uv, A per vertex: leaf id 0..1, kind (0 top 1 rim 2 bottom 3 board rim 4 board face), volume, gathering tone; S start of each leaf in T"""
import sys,time,numpy as np,triangle
sys.path.insert(0,'/home/claude/vera/v1/tools')
from skimage.measure import find_contours
rng=np.random.default_rng(7)
TB=.27; TL=.0125; GATH=8                    # board, leaf (cm), leaves in a gathering
def hash2(ix,iz,s):
    h=(ix*374761393+iz*668265263+s*1274126177)&0xffffffff; h=((h^(h>>13))*1274126177)&0xffffffff; return ((h^(h>>16))&0xffffff)/16777215.
def vnoise(x,z,s):
    ix=np.floor(x).astype(np.int64); iz=np.floor(z).astype(np.int64); fx=x-ix; fz=z-iz; fx=fx*fx*(3-2*fx); fz=fz*fz*(3-2*fz)
    a=hash2(ix,iz,s); b=hash2(ix+1,iz,s); c=hash2(ix,iz+1,s); d=hash2(ix+1,iz+1,s); return (a+(b-a)*fx)*(1-fz)+(c+(d-c)*fx)*fz
def fbm(x,z,s,o=4,g=.5):
    r=0;a=1;t=0
    for i in range(o): r=r+a*vnoise(x*2**i+i*17.3,z*2**i-i*9.1,s+i*101); t+=a; a*=g
    return r/t
class Pile:
    """five bound books on top of each other; heights of every leaf as a field over the plane"""
    def __init__(s,vols=5,hv=3.08,seed=3,open_=1.):
        s.n=int(round((hv-2*TB)/TL)); s.vols=vols; s.hv=hv; s.seed=seed; s.open=open_; s.L=[]
        for v in range(vols):
            s.L.append((v,-1)); s.L+= [(v,i) for i in range(s.n)]; s.L.append((v,s.n))
    def ynom(s):
        y=[]
        for v,i in s.L: y.append(v*s.hv+(0. if i<0 else TB+i*(s.hv-2*TB)/s.n if i<s.n else s.hv-TB))
        return np.array(y)
    def rel(s,v,i,x,z):
        """thickness of leaf i with the air above it, in leaves"""
        w=1+.22*vnoise(x*.35+i*3.1,z*.35-i*1.7,s.seed+v*7)
        if (i+1)%GATH==0:
            q=fbm(x*.16+v*5.2,z*.16+i*.77,s.seed+i*13+v*977,3); w=w+s.open*(.35+np.maximum(0,q-.46)*26)
        return w
    def field(s,v,x,z):
        """bottom heights (n+1, len(x)) of all leaves of volume v at the points"""
        W=np.stack([s.rel(v,i,x,z) for i in range(s.n)]); C=np.vstack([np.zeros((1,len(x))),np.cumsum(W,0)]); H=(s.hv-2*TB); return v*s.hv+TB+C/C[-1]*H
def resample(P,step):
    d=np.linalg.norm(np.roll(P,-1,0)-P,axis=1); c=np.concatenate([[0],np.cumsum(d)]); n=max(8,int(round(c[-1]/step))); t=np.linspace(0,c[-1],n,endpoint=False); Q=np.vstack([P,P[:1]]); return np.stack([np.interp(t,c,Q[:,k]) for k in (0,1)],1),t,c[-1]
def area(P): x,y=P[:,0],P[:,1]; return .5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
def rims(org,pile,scale,y0,rot=0.,h=.034,R=8.7,step=.065,cutw=1.,minA=.010,sel=None):
    """outlines of every leaf: smooth body + the marks of the knife + torn and worn places"""
    Y=pile.ynom(); hh=h/scale; out=[]; c,s_=np.cos(rot),np.sin(rot); B=64
    for a in range(0,len(Y),B):
        ys=Y[a:a+B]; F,xs,zs=org.slices((ys+TL*.5)/scale+y0,-R/scale,R/scale,-R/scale,R/scale,hh); F=F*scale; X,Z=np.meshgrid(xs*scale,zs*scale)
        for k,(y,f) in enumerate(zip(ys,F)):
            i=a+k; v,l=pile.L[i]; bd=l<0 or l>=pile.n
            if sel is not None and not sel(i): out.append(None); continue
            if f.min()>.1: out.append([]); continue
            near=np.abs(f)<.5
            # facets of the blade: broad flat strokes that go through many leaves, then fine tooth marks
            m=np.zeros_like(f); xx,zz=X[near],Z[near]
            fac=np.abs(((xx*.83+zz*.55+y*.9+.35*np.sin(y*1.7))*1.15)%1-.5)*.05+np.abs(((xx*-.42+zz*.9-y*.7+.3*np.sin(y*1.1+2))*.93)%1-.5)*.045
            m[near]=(fac-.024+.030*(fbm(xx*.9+y*.8,zz*.9-y*.6,11,3)-.5))*cutw+.012*(fbm(xx*3.1+y*2.2,zz*3.1,23,2)-.5)
            g=f+m-(.055 if bd else 0.); polys=[]
            for C in find_contours(g,0.):
                if len(C)<8 or np.linalg.norm(C[0]-C[-1])>1.5: continue
                P=np.stack([xs[0]+C[:-1,1]*hh,zs[0]+C[:-1,0]*hh],1)*scale; P=(np.roll(P,1,0)+2*P+np.roll(P,-1,0))/4; ar=area(P)
                if abs(ar)<minA: continue
                Q,t,Lp=resample(P,step*(1.6 if bd else 1.))
                # rim: gathering slightly in or out, every leaf by itself, torn and rubbed places
                nx=np.roll(Q,-1,0)-np.roll(Q,1,0); nx=np.stack([nx[:,1],-nx[:,0]],1); nx/=np.linalg.norm(nx,axis=1,keepdims=True)+1e-9; nx*=np.sign(ar)
                if not bd:
                    gi=l//GATH; o=.016*(hash2(np.int64(gi),np.int64(v),5)-.5)+.010*(vnoise(Q[:,0]*1.6+i*.37,Q[:,1]*1.6-i*.21,31)-.5)+.007*(vnoise(Q[:,0]*8+i*7.7,Q[:,1]*8+i*3.3,37)-.5)
                    rub=np.maximum(0,fbm(Q[:,0]*.8+gi*2.3,Q[:,1]*.8+v*3.1,41,3)-.60)*.42*vnoise(Q[:,0]*5+i*5.1,Q[:,1]*5-i*2.7,43)
                    Q=Q+nx*(o-rub)[:,None]
                else: Q=Q+nx*(.012*(fbm(Q[:,0]*2+i,Q[:,1]*2,47,3)-.5))[:,None]
                Q=np.stack([Q[:,0]*c+Q[:,1]*s_,-Q[:,0]*s_+Q[:,1]*c],1); polys.append((ar,Q))
            if polys: big=max(polys,key=lambda q:abs(q[0]))[0]; sg=np.sign(big); polys=[(q[0]*sg,q[1] if sg>0 else q[1][::-1]) for q in polys]
            out.append(polys)
    return out
def inpoly(P,q):
    x,y=q; X,Y=P[:,0],P[:,1]; X2,Y2=np.roll(X,1),np.roll(Y,1); return (np.sum(((Y>y)!=(Y2>y))&(x<(X2-X)*(y-Y)/(Y2-Y+1e-12)+X))%2)==1
def holept(P):
    d=np.roll(P,-1,0)-P; n=np.stack([-d[:,1],d[:,0]],1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    for e in (.02,.01,.004,.002):
        for k in range(0,len(P),max(1,len(P)//12)):
            for sg in (1,-1):
                q=(P[k]+P[(k+1)%len(P)])/2+n[k]*e*sg
                if inpoly(P,q): return q
    return P.mean(0)
def mesh(pile,rm,grid=.55,only=None,uvrot=True):
    """rims -> triangles; interior points let the leaf follow the wave"""
    Vs=[];Ts=[];Us=[];As=[];St=[];nv=0;nt=0; gx=np.arange(-10,10.01,grid); GX,GZ=np.meshgrid(gx,gx); GP=np.stack([GX.ravel()+.13*np.sin(GZ.ravel()*3),GZ.ravel()+.11*np.cos(GX.ravel()*2.7)],1)
    # heights are asked for all leaves of one volume at once
    for v in range(pile.vols):
        idx=[k for k,(vv,l) in enumerate(pile.L) if vv==v]; pts=[]; where=[]
        for k in idx:
            if rm[k] is None or not rm[k] or (only is not None and not only(k)): where.append(None); continue
            polys=rm[k]; rings=[p for a,p in polys]; P=np.vstack(rings); seg=[];o=0
            for r in rings: n=len(r); seg.append(np.stack([np.arange(n),(np.arange(n)+1)%n],1)+o); o+=n
            holes=[holept(p) for a,p in polys if a<0]
            mn,mx=P.min(0)-.1,P.max(0)+.1; g=GP[(GP[:,0]>mn[0])&(GP[:,0]<mx[0])&(GP[:,1]>mn[1])&(GP[:,1]<mx[1])]
            # keep grid points away from the rim
            if len(g):
                from scipy.spatial import cKDTree
                d,_=cKDTree(P).query(g); g=g[d>grid*.35]
            D=dict(vertices=np.vstack([P,g]),segments=np.vstack(seg))
            if holes: D['holes']=np.array(holes)
            T=triangle.triangulate(D,'pQ'); where.append((k,P,rings,T['vertices'],T['triangles']))
        for w in where:
            if w is None: continue
            k,P,rings,Q,tri=w; l=pile.L[k][1]; bd=l<0 or l>=pile.n; n=len(Q); x,z=Q[:,0],Q[:,1]; lid=hash2(np.int64(k),np.int64(9),3); gid=hash2(np.int64(max(l,0)//GATH),np.int64(v),77)
            if bd: y0=np.full(n,v*pile.hv+(0. if l<0 else pile.hv-TB)); y1=y0+TB*.985
            else: y0,th=leafheight(pile,v,l,x,z); y1=y0+np.minimum(th*.93,TL*.90)
            u=np.stack([x,z],1); a=tri[:,0];b=tri[:,1];c=tri[:,2]; ccw=((x[b]-x[a])*(z[c]-z[a])-(z[b]-z[a])*(x[c]-x[a]))>0; tri=np.where(ccw[:,None],tri,tri[:,[0,2,1]])
            top=np.stack([x,z,y1],1); bot=np.stack([x,z,y0],1); kt,kb=(4,4) if bd else (0,2)
            Vs+=[top,bot]; Us+=[u,u]; As+=[np.tile([lid,kt,v,gid],(n,1)),np.tile([lid,kb,v,gid],(n,1))]; Ts+=[tri+nv,tri[:,[0,2,1]]+nv+n]; m=2*len(tri); o=nv+2*n; q=0
            for r in rings:
                L_=len(r); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.roll(r,-1,0)-r,axis=1))]); ii=np.arange(L_+1); jj=ii%L_
                Vs+=[top[q+jj],bot[q+jj]]; Us+=[np.stack([s,np.ones(L_+1)],1),np.stack([s,np.zeros(L_+1)],1)]; ka=3 if bd else 1; As+=[np.tile([lid,ka,v,gid],(2*(L_+1),1))]
                p=o+np.arange(L_); Ts+=[np.stack([p+L_+1,p+L_+2,p+1],1),np.stack([p+L_+1,p+1,p],1)]; o+=2*(L_+1); q+=L_; m+=2*L_
            St.append((k,nt,m)); nt+=m; nv=o
    return np.vstack(Vs).astype(np.float32),np.vstack(Ts).astype(np.int32),np.vstack(Us).astype(np.float32),np.vstack(As).astype(np.float32),np.array(St,np.int32)
_cache={}
def leafheight(pile,v,l,x,z,cell=.25,R=9.6):
    """bilinear lookup in a table of all leaves of the volume"""
    key=(id(pile),v)
    if key not in _cache:
        g=np.arange(-R,R+cell/2,cell); GX,GZ=np.meshgrid(g,g); _cache[key]=(pile.field(v,GX.ravel(),GZ.ravel()).reshape(pile.n+1,len(g),len(g)).astype(np.float32),len(g))
    F,m=_cache[key]; a=np.clip((x+R)/cell,0,m-1.001); b=np.clip((z+R)/cell,0,m-1.001); i=a.astype(int); j=b.astype(int); fa=a-i; fb=b-j
    def s(q): M=F[q]; return (M[j,i]*(1-fa)+M[j,i+1]*fa)*(1-fb)+(M[j+1,i]*(1-fa)+M[j+1,i+1]*fa)*fb
    lo=s(l); return lo,s(l+1)-lo
def save(path,M,**k): V,T,U,A,S=M; np.savez(path,V=V,T=T,U=U.astype(np.float32),A=A.astype(np.float32),S=S,**k); print(path,'verts',len(V),'tris',len(T),'leaves',len(S),'%.1f MB'%(V.nbytes/1e6+T.nbytes/1e6))
if __name__=='__main__':
    from heart import heart
    t=time.time(); P=Pile(); print('leaves per volume',P.n,'total',len(P.L)); R=rims(heart(True),P,.932,-7.02,np.radians(-8)); print('rims %.0fs'%(time.time()-t)); np.save('/home/claude/film/geo/heart_rims.npy',np.array(R,dtype=object),allow_pickle=True)
    M=mesh(P,R); print('mesh %.0fs'%(time.time()-t)); save('/home/claude/film/geo/heart.npz',M)
