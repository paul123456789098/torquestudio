# triangle soup for small things: tubes, bars, planks, letters. Built with numpy, lit from the probe grid in the browser
import numpy as np, math
def nz(v): v=np.asarray(v,float); return v/(np.linalg.norm(v)+1e-12)
def basis(d):
    d=nz(d); a=np.array([0,1.,0]) if abs(d[1])<.9 else np.array([1.,0,0]); u=nz(np.cross(a,d)); return u,np.cross(d,u),d
class Soup:
    def __init__(s): s.P=[];s.N=[];s.F=[];s.M=[];s.G=[];s.c=0;s.gid=0
    def add(s,p,n,f,m,g=None):
        p=np.asarray(p,np.float32).reshape(-1,3); n=np.asarray(n,np.float32).reshape(-1,3); f=np.asarray(f,np.int64).reshape(-1,3); s.G.append(np.full(len(p),s.gid%251,np.uint8) if g is None else g); s.P.append(p); s.N.append(n); s.F.append(f+s.c); s.M+= [m]*len(f); s.c+=len(p); return s
    def flat(s,tris,m):
        t=np.asarray(tris,np.float32).reshape(-1,3,3); n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12; s.add(t.reshape(-1,3),n.repeat(3,0),np.arange(len(t)*3),m)
    def quad(s,a,b,c,d,m): s.flat([[a,b,c],[a,c,d]],m)
    def tube(s,p0,p1,r,m,k=10,r1=None,cap=True):
        s.gid+=1; p0,p1=np.asarray(p0,float),np.asarray(p1,float); u,v,d=basis(p1-p0); a=np.arange(k)/k*2*np.pi; R=np.cos(a)[:,None]*u+np.sin(a)[:,None]*v; r1=r if r1 is None else r1
        P=np.concatenate([p0+R*r,p1+R*r1]); f=[]
        for i in range(k): j=(i+1)%k; f+=[(i,j,k+j),(i,k+j,k+i)]
        s.add(P,np.concatenate([R,R]),f,m)
        if cap:
            for c,rr,sg in ((p0,r,-1),(p1,r1,1)):
                t=[];
                for i in range(k): j=(i+1)%k; x,y=(i,j) if sg>0 else (j,i); t.append([c,c+R[x]*rr,c+R[y]*rr])
                s.flat(t,m)
        return s
    def path(s,pts,r,m,k=8,close=False):
        s.gid+=1; pts=[np.asarray(p,float) for p in pts]; n=len(pts); 
        if close: pts=pts+[pts[0],pts[1]]; n=len(pts)
        T=[nz(pts[min(i+1,n-1)]-pts[max(i-1,0)]) for i in range(n)]; u,v,_=basis(T[0]); a=np.arange(k)/k*2*np.pi; P=[];N=[]
        for i in range(n):
            u=nz(u-T[i]*np.dot(u,T[i])); v=np.cross(T[i],u); R=np.cos(a)[:,None]*u+np.sin(a)[:,None]*v
            sc=1.0
            if 0<i<n-1: c=np.dot(nz(pts[i]-pts[i-1]),nz(pts[i+1]-pts[i])); sc=1/max(math.sqrt((1+c)/2),.5)
            P.append(pts[i]+R*r*sc); N.append(R)
        f=[]
        for i in range(n-1):
            for q in range(k): w=(q+1)%k; a0,b0,a1,b1=i*k+q,i*k+w,(i+1)*k+q,(i+1)*k+w; f+=[(a0,b0,b1),(a0,b1,a1)]
        s.add(np.concatenate(P),np.concatenate(N),f,m); return s
    def box(s,c,h,m,ax=None,ch=.003):
        """c centre, h half sizes, ax 3x3 rows = local axes, ch chamfer"""
        s.gid+=1; c=np.asarray(c,float); h=np.asarray(h,float); A=np.eye(3) if ax is None else np.asarray(ax,float); ch=min(ch,h.min()*.45); T=[]
        def pt(sx,sy,sz,k):            # corner point pulled in along two axes, face k keeps full size
            v=np.array([sx,sy,sz],float)*h; 
            for q in range(3):
                if q!=k: v[q]-=np.sign(v[q])*ch
            return c+v@A
        S=(-1,1)
        for k in range(3):
            a,b=(k+1)%3,(k+2)%3
            for sg in S:
                q=[]
                for (i,j) in ((-1,-1),(1,-1),(1,1),(-1,1)): v=[0,0,0]; v[k]=sg; v[a]=i; v[b]=j; q.append(pt(*v,k))
                if sg<0: q=q[::-1]
                T+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]]
        if ch>0:
            for k in range(3):       # edges along k between faces a and b
                a,b=(k+1)%3,(k+2)%3
                for i in S:
                    for j in S:
                        v0=[0,0,0]; v0[a]=i; v0[b]=j; v1=list(v0); v0[k]=-1; v1[k]=1; q=[pt(*v0,a),pt(*v1,a),pt(*v1,b),pt(*v0,b)]
                        n=np.cross(q[1]-q[0],q[2]-q[0]); o=np.array([0,0,0.]); o[a]=i; o[b]=j
                        if np.dot(n,o@A)<0: q=q[::-1]
                        T+=[[q[0],q[1],q[2]],[q[0],q[2],q[3]]]
            for i in S:
                for j in S:
                    for l in S:
                        q=[pt(i,j,l,0),pt(i,j,l,1),pt(i,j,l,2)]
                        if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),np.array([i,j,l],float)@A)<0: q=q[::-1]
                        T.append(q)
        s.flat(T,m); return s
    def bar(s,p0,p1,w,h,m,up=(0,1,0),ch=.003,roll=0):
        """rectangular bar from p0 to p1; w across, h along up"""
        p0,p1=np.asarray(p0,float),np.asarray(p1,float); d=p1-p0; L=np.linalg.norm(d); d=d/L; up=np.asarray(up,float)
        if abs(np.dot(up,d))>.98: up=np.array([1.,0,0])
        v=nz(up-d*np.dot(up,d)); u=np.cross(v,d)
        if roll: c,q=math.cos(roll),math.sin(roll); u,v=u*c+v*q,v*c-u*q
        return s.box((p0+p1)/2,(w/2,h/2,L/2),m,[u,v,d],ch)
    def poly(s,geom,xf,m_top,m_side=None,m_bot=None):
        """extrude shapely geometry; xf(u,v,t) with t 0..1"""
        import mapbox_earcut as ec
        from shapely.geometry.polygon import orient
        s.gid+=1; gs=list(geom.geoms) if hasattr(geom,'geoms') else [geom]; m_side=m_side or m_top; m_bot=m_bot or m_top
        for g in gs:
            g=orient(g); rings=[list(g.exterior.coords)[:-1]]+[list(r.coords)[:-1] for r in g.interiors]; pts=np.array([p[:2] for r in rings for p in r],float); ends=np.cumsum([len(r) for r in rings]).astype(np.uint32); tri=ec.triangulate_float64(pts,ends).reshape(-1,3)
            A=np.array([xf(p[0],p[1],0) for p in pts]); B=np.array([xf(p[0],p[1],1) for p in pts]); up=nz(B.mean(0)-A.mean(0))
            def face(Q,t,want,m):
                q=Q[t]; n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]).sum(0)
                if np.dot(n,want)<0: q=q[:,::-1]
                s.flat(q,m)
            if m_top!='-': face(B,tri,up,m_top)
            if m_bot!='-': face(A,tri,-up,m_bot)
            i0=0
            for r in rings:
                k=len(r); T=[]
                for i in range(k):
                    a=i0+i; b=i0+(i+1)%k; T+=[[A[a],A[b],B[b]],[A[a],B[b],B[a]]]
                i0+=k; T=np.array(T); q=T[0]; e=pts[(i0-k+1)] -pts[i0-k]; out=np.array([e[1],-e[0]])      # exterior is ccw, holes cw: outward is to the right
                p=pts[i0-k]; w=np.array(xf(p[0]+out[0]*1e-3,p[1]+out[1]*1e-3,0))-A[i0-k]
                if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),w)<0: T=T[:,::-1]
                s.flat(T,m_side)
        return s
    def merge(s,o,R=None,t=(0,0,0),sc=1.0):
        P,N,F,M=o.arrays(); R=np.eye(3) if R is None else np.asarray(R,float); s.add(P@R*sc+np.asarray(t),N@R,F,'?',g=(np.concatenate(o.G).astype(int)+s.gid).astype(np.uint8)); s.M[-len(F):]=list(M); s.gid+=o.gid; return s
    def arrays(s):
        return np.concatenate(s.P),np.concatenate(s.N),np.concatenate(s.F),np.array(s.M)
    def tris(s): return sum(len(f) for f in s.F)
    def save(s,path):
        P,N,F,M=s.arrays(); names,ids=np.unique(M,return_inverse=True); np.savez_compressed(path,p=P,n=N,f=F.astype(np.int32),m=ids.astype(np.uint8),names=names,g=np.concatenate(s.G))
    def blender(s,name,only=''):
        from kit import bpy,link,M as MAT
        P,N,F,M=s.arrays(); names,ids=np.unique(M,return_inverse=True); me=bpy.data.meshes.new(name); co=np.stack([P[:,0],-P[:,2],P[:,1]],1).astype(np.float32); me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32))
        try: me.polygons.foreach_set('loop_total',np.full(len(F),3,np.int32))
        except Exception: pass
        for q in names: me.materials.append(MAT(str(q)))
        me.polygons.foreach_set('material_index',ids.astype(np.int32)); me.update(calc_edges=True); o=link(bpy.data.objects.new(name,me)); o['only']=only; return o
# ---- things found on a building site
def shore(s,x,z,y0,y1,hy=None,fork=True):
    """steel telescopic prop"""
    ym=y0+(y1-y0)*.60; s.box((x,y0+.004,z),(.065,.004,.065),'zinc',ch=.001); s.tube((x,y0+.008,z),(x,ym,z),.0302,'redpaint',12); s.tube((x,ym-.16,z),(x,ym,z),.036,'zinc',12); s.tube((x,ym-.115,z),(x,ym-.075,z),.052,'zinc',12); s.tube((x,ym,z),(x,y1-.008,z),.0242,'zinc',12)
    s.path([(x-.075,ym-.095,z),(x-.13,ym-.095,z),(x-.13,ym-.19,z)],.006,'zinc',6); s.tube((x-.045,ym+.05,z),(x+.055,ym+.05,z),.006,'steel',6)
    for k in range(int((y1-ym)/.12)): s.tube((x-.0246,ym+.12*(k+1),z),(x+.0246,ym+.12*(k+1),z),.0055,'black',6)
    if fork:
        s.box((x,y1-.004,z),(.085,.004,.05),'zinc',ch=.001)
        for q in (-1,1): s.box((x+q*.082,y1+.045,z),(.003,.05,.05),'zinc',ch=.001)
def h20(s,p0,p1,m=None):
    """timber I beam, 200 high, hangs with its top at p.y"""
    p0,p1=np.array(p0,float),np.array(p1,float); m=m or ('pineX' if abs(p1[0]-p0[0])>abs(p1[2]-p0[2]) else 'pineZ'); d=np.array([0,1,0])
    s.bar(p0-d*.02,p1-d*.02,.08,.04,m,ch=.004); s.bar(p0-d*.18,p1-d*.18,.08,.04,m,ch=.004); s.bar(p0-d*.10,p1-d*.10,.027,.12,'ply',ch=0)
def rebar(s,pts,r=.008,k=7): s.path(pts,r,'rust',k)
def cage(s,x,z,y0,y1,w=.36,d=.36,nb=3,step=.18,r=.009):
    """column starter cage"""
    xs=np.linspace(-w/2,w/2,nb); zs=np.linspace(-d/2,d/2,nb)
    for a in xs:
        for b in zs:
            if abs(abs(a)-w/2)<1e-6 or abs(abs(b)-d/2)<1e-6: rebar(s,[(x+a,y0,z+b),(x+a+.004,(y0+y1)/2,z+b-.004),(x+a*.98,y1,z+b*.98)],r)
    y=y0+.08; e=.014
    while y<y1-.25: q=[(x-w/2-e,y,z-d/2-e),(x+w/2+e,y,z-d/2-e),(x+w/2+e,y,z+d/2+e),(x-w/2-e,y,z+d/2+e)]; rebar(s,q+[q[0]],.0045,5); y+=step
def ladder(s,p0,p1,w=.42,side=(1,0,0),m='pine',n=None):
    p0,p1=np.array(p0,float),np.array(p1,float); e=nz(side)*w/2; L=np.linalg.norm(p1-p0); s.bar(p0-e,p1-e,.028,.07,m,up=np.cross(nz(side),p1-p0)); s.bar(p0+e,p1+e,.028,.07,m,up=np.cross(nz(side),p1-p0)); n=n or int(L/.28)
    for i in range(n): c=p0+(p1-p0)*(i+.7)/(n+.4); s.tube(c-e,c+e,.015,m,8)
def rail(s,a,b,y,h=1.0,step=1.4,rods=4,m='steel'):
    a,b=np.array([a[0],y,a[1]],float),np.array([b[0],y,b[1]],float); L=np.linalg.norm(b-a); n=max(1,round(L/step)); d=(b-a)/L; up=np.array([0,1,0.])
    for i in range(n+1): c=a+d*L*i/n; s.bar(c-up*.12,c+up*h,.010,.045,m,up=d,ch=.001)
    s.bar(a+up*h,b+up*h,.045,.012,m,ch=.002)
    for k in range(rods): yy=h*(k+.55)/(rods+.35); s.tube(a+up*yy,b+up*yy,.005,m,6,cap=False)
def planks(s,x0,x1,z0,z1,y,along='x',w=.2,t=.045,gap=.008,m=None,seed=1):
    r=np.random.default_rng(seed); 
    if along=='x':
        z=z0
        while z+w<=z1+1e-6: a,b=r.uniform(-.05,.05,2); j=r.uniform(-.002,.002); s.box(((x0+a+x1+b)/2,y-t/2+j,z+w/2),((x1+b-x0-a)/2,t/2,w/2-gap/2),m or 'pineX',ch=.004); z+=w
    else:
        x=x0
        while x+w<=x1+1e-6: a,b=r.uniform(-.05,.05,2); j=r.uniform(-.002,.002); s.box((x+w/2,y-t/2+j,(z0+a+z1+b)/2),(w/2-gap/2,t/2,(z1+b-z0-a)/2),m or 'pineZ',ch=.004); x+=w
def bucket(s,x,y,z,r=.15,h=.28,m='black'):
    s.tube((x,y,z),(x,y+h,z),r*.78,m,20,r1=r,cap=False); s.tube((x,y+.01,z),(x,y+h-.004,z),r*.755,m,20,r1=r*.972,cap=False)
    s.path([(x+r*math.cos(a),y+h,z+r*math.sin(a)) for a in np.arange(20)/20*2*np.pi],.006,m,6,close=True); s.tube((x,y+h*.72,z),(x,y+h*.72+.002,z),r*.90,'plaster',20)
    s.path([(x+math.cos(a)*r*1.02,y+h*.92-math.sin(a)*r*.9,z+.03+.06*math.sin(a)) for a in np.linspace(0,math.pi,12)],.003,'zinc',5)
