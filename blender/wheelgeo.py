# Roulette wheel geometry, real size, millimetres. Pure numpy: the same meshes go to Blender (reference, bakes) and to the page.
import numpy as np, math, sys, os
PI=math.pi; TAU=2*PI
ORDER=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]
RED={1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
NP=37; PITCH=TAU/NP

def fillet(pts,step=9.0):
    """polyline [(r,z,fillet radius)] -> smooth profile points"""
    out=[]; n=len(pts)
    for i,p in enumerate(pts):
        r=p[2] if len(p)>2 else 0
        P=np.array(p[:2],float)
        if r<=0 or i in(0,n-1): out.append(P); continue
        A=np.array(pts[i-1][:2],float); B=np.array(pts[i+1][:2],float)
        a=A-P; b=B-P; la=np.linalg.norm(a); lb=np.linalg.norm(b); a/=la; b/=lb
        ang=math.acos(np.clip(a@b,-1,1)); t=r/math.tan(ang/2); m=min(la,lb)*.499
        if t>m: t=m; r=t*math.tan(ang/2)
        c=P+(a+b)/np.linalg.norm(a+b)*(r/math.sin(ang/2)); s=P+a*t; e=P+b*t
        a0=math.atan2(*(s-c)[::-1]); a1=math.atan2(*(e-c)[::-1]); d=(a1-a0+PI)%TAU-PI
        k=max(3,int(abs(math.degrees(d))/step)+1)
        for q in range(k+1): 
            w=a0+d*q/k; out.append(c+r*np.array([math.cos(w),math.sin(w)]))
    P=[out[0]]
    for q in out[1:]:
        if np.linalg.norm(q-P[-1])>1e-4: P.append(q)
    return np.array(P)
def densify(P,maxlen):
    out=[P[0]]
    for a,b in zip(P[:-1],P[1:]):
        n=max(1,int(math.ceil(np.linalg.norm(b-a)/maxlen)))
        for i in range(1,n+1): out.append(a+(b-a)*i/n)
    return np.array(out)
def pnormals(P,flip=False):
    """normals of a profile walked so that the outside is on the left"""
    T=np.zeros_like(P); d=np.diff(P,axis=0); l=np.linalg.norm(d,axis=1,keepdims=True); u=d/np.maximum(l,1e-9)
    T[0]=u[0]; T[-1]=u[-1]
    # weight by the shorter neighbour so flats stay flat next to fillets
    w0=1/np.maximum(l[:-1],1e-6); w1=1/np.maximum(l[1:],1e-6); T[1:-1]=(u[:-1]*w0+u[1:]*w1)/(w0+w1)
    T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9); N=np.stack([-T[:,1],T[:,0]],1)
    return -N if flip else N
class Mesh:
    def __init__(s,name,v,n,uv,f,mat): s.name=name; s.v=np.asarray(v,np.float64); s.n=np.asarray(n,np.float64); s.uv=np.asarray(uv,np.float64); s.f=np.asarray(f,np.int64); s.mat=mat
def grid(nu,nv,wrap=False):
    """nu columns, nv rows -> triangles"""
    a=np.arange(nu*nv).reshape(nv,nu); A=a[:-1,:-1].ravel(); B=a[:-1,1:].ravel(); C=a[1:,1:].ravel(); D=a[1:,:-1].ravel()
    return np.concatenate([np.stack([A,B,C],1),np.stack([A,C,D],1)])
def lathe(name,P,M,mat,flip=True,mod=None):
    P=np.asarray(P,float); N=pnormals(P,flip); th=np.linspace(0,TAU,M+1); c,s=np.cos(th),np.sin(th)
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); K=len(P)
    R=np.repeat(P[:,0:1],M+1,1); Z=np.repeat(P[:,1:2],M+1,1)
    if mod is not None: R=R+mod(R,Z,th[None,:])
    V=np.stack([R*c,R*s,Z],-1)
    if mod is None: Nn=np.stack([N[:,0:1]*c,N[:,0:1]*s,np.repeat(N[:,1:2],M+1,1)],-1)
    else:
        dt=np.roll(V[:,:-1],-1,1)-np.roll(V[:,:-1],1,1); dt=np.concatenate([dt,dt[:,:1]],1)
        dp=np.gradient(V,axis=0); Nn=np.cross(dt,dp); Nn/=np.maximum(np.linalg.norm(Nn,axis=-1,keepdims=True),1e-12)
        ref=np.stack([N[:,0:1]*c,N[:,0:1]*s,np.repeat(N[:,1:2],M+1,1)],-1); sg=np.sign((Nn*ref).sum(-1,keepdims=True)); sg[sg==0]=1; Nn*=sg
    UV=np.stack([np.repeat((th/TAU)[None,:],K,0),np.repeat((L/L[-1])[:,None],M+1,1)],-1)
    F=grid(M+1,K)
    m=Mesh(name,V.reshape(-1,3),Nn.reshape(-1,3),UV.reshape(-1,2),F,mat); fixwind(m); return m
def fixwind(m):
    a,b,c=m.v[m.f[:,0]],m.v[m.f[:,1]],m.v[m.f[:,2]]; g=np.cross(b-a,c-a); nn=m.n[m.f].sum(1); bad=(g*nn).sum(1)<0; m.f[bad]=m.f[bad][:,[0,2,1]]
    ar=np.linalg.norm(g,axis=1); m.f=m.f[ar>1e-9]
def join(name,ms,mat):
    v=[];n=[];u=[];f=[];o=0
    for m in ms: v.append(m.v);n.append(m.n);u.append(m.uv);f.append(m.f+o);o+=len(m.v)
    return Mesh(name,np.concatenate(v),np.concatenate(n),np.concatenate(u),np.concatenate(f),mat)
def rot(m,a,name=None):
    c,s=math.cos(a),math.sin(a); R=np.array([[c,-s,0],[s,c,0],[0,0,1]]); return Mesh(name or m.name,m.v@R.T,m.n@R.T,m.uv,m.f,m.mat)

# ---------------------------------------------------------------- profiles (r,z), table top z=0
RIM_OUT=400.0
def lin(r,a,b): return a[1]+(r-a[0])/(b[0]-a[0])*(b[1]-a[1])
APR_A=(326.0,113.0); APR_B=(274.0,88.0)           # wooden slope the ball falls down
RNG_A=(272.0,86.4); RNG_B=(261.0,82.4)            # brass outer ring of the rotor
NUM_A=(260.6,81.9); NUM_B=(221.4,67.6)            # number ring
FL_A=(218.6,55.0); FL_B=(181.0,51.6)              # pocket floor
def zfloor(r): return lin(r,FL_A,FL_B)
def ztop(r):   # top of the separators
    t=(218.6-r)/(218.6-181.0); return 65.6-2.6*t-2.2*math.sin(PI*t)
def zcone(r):  # wooden cone, a shallow dome
    t=np.clip((174.0-r)/(174.0-48.0),0,1); return 62.4+31.0*(1-(1-t)**1.75)

def profiles():
    P={}
    P['body']=fillet([(300,0),(312,0,3),(330,16,18),(372,40,40),(391,74,26),(393.5,96.4,1.2),(396,97.6)],7)
    P['rimwood']=densify(fillet([(396.4,97.9),(400,98.4,2.2),(400.3,144.6,6.5),(358.6,150.6,2.4),(357.2,149.6)],7),6)
    # black lacquer: lip, ball track, band, step
    c=np.array([340.0,134.0]); R=15.0
    arc=[c+R*np.array([math.cos(a),math.sin(a)]) for a in np.radians(np.linspace(22,-90,34))]
    up=fillet([(357.0,149.9),(355.6,150.9,1.6),(352.2,150.2,1.9),(352.6,142.6,2.2),(arc[0][0],arc[0][1])],9)
    dn=fillet([(340.0,119.0),(331.6,116.6,1.6),(329.8,112.9,1.4),(326.4,113.2)],8)
    P['track']=densify(np.concatenate([up,np.array(arc[1:]),dn[1:]]),2.4)
    P['apron']=densify(fillet([(326.2,113.1),(274.9,88.45,1.0),(273.4,87.0,.7),(273.3,82)],8),4)
    P['ring']=densify(fillet([(272.4,80),(272.3,85.9,.8),(271.3,86.35,.5),(261.6,82.75,.5),(261.0,82.0,.3),(260.8,81.2)],8),2.5)
    P['num']=np.array([[260.8,81.95],[221.2,67.5]]); P['num']=densify(P['num'],3)
    P['ring2']=densify(fillet([(221.4,67.2),(221.1,67.95,.35),(218.9,67.35,.45),(218.55,66.4,.3),(218.5,52)],8),2)
    P['ring3']=densify(fillet([(181.1,49),(181.0,62.6,.9),(179.2,64.0,1.1),(175.4,63.7,1.0),(174.2,62.0,.5),(174.1,60)],8),2)
    r=np.concatenate([np.linspace(174.0,60,46),np.linspace(58,48,8)]); P['cone']=np.stack([r,zcone(r)],1)
    z0=zcone(50.0)
    # turret, bottom to top: flange, plinth, engraved drum, cove, foot, stem, vase, shoulder, neck, cup
    T=[(52.0,-.8),(52.2,1.6,.8),(47.5,3.2,1.2),(45.6,3.6,.6),(45.4,10.6,2.4),(41.2,12.4,.9),(40.4,13.2,.5),(40.3,16.0,.5),(39.2,17.0,.3),(39.2,36.2,.3),(40.3,37.2,.5),(40.3,40.2,.6),(41.0,41.6,1.4),(35.6,46.4,3.5),(26.5,49.0,5),(21.6,54.0,5),(16.2,62.6,9),(15.0,68.0,1.6),(17.6,70.0,1.3),(17.6,72.4,1.2),(14.2,74.6,3.0),(16.2,81.0,9),(25.6,92.0,18),(31.2,109.0,16),(31.6,119.6,3.4),(29.6,122.4,1.6),(28.0,123.4,1.4),(20.0,130.6,9),(12.6,139.6,10),(11.8,148.6,6),(14.2,153.4,1.2),(14.6,155.0,.9),(18.8,162.2,2.6),(20.2,165.6,1.7),(18.4,167.8,1.5),(12.4,167.0,3.5),(6.0,164.4,5),(0.02,164.0)]
    P['turret']=densify(fillet([(a[0],a[1]+z0)+tuple(a[2:]) for a in T],8),1.1); P['tz0']=z0
    return P
def flutes(z0):
    def mod(R,Z,th):
        z=Z-z0; w=np.clip((z-79)/10,0,1)*np.clip((118-z)/7,0,1); w=w*w*(3-2*w)
        k=np.abs(np.cos(9*th)); return -w*1.75*(1-k**.75)*np.clip(R/28,0,1.1)
    return mod

def canoe(L=35.0,W=10.8,H=5.6,nu=56,nv=26):
    u=np.linspace(-1,1,nu); v=np.linspace(0,PI,nv); U,Vv=np.meshgrid(u,v); q=np.clip(1-U**2,0,1)
    w=W/2*q**.86; x=U*L/2; y=w*np.cos(Vv); z=H*q**.72*np.sin(Vv)**.92-.05
    P=np.stack([x,y,z],-1); du=np.gradient(P,axis=1); dv=np.gradient(P,axis=0); N=np.cross(du,dv); l=np.linalg.norm(N,axis=-1,keepdims=True)
    N=np.where(l>1e-9,N/np.maximum(l,1e-12),np.array([0,0,1.0])); N*=np.where(N[...,2:]<-.02,-1,1)
    ctr=np.stack([x*0,y,z],-1); s=np.sign((N*ctr).sum(-1,keepdims=True)); s[s==0]=1; N*=s
    m=Mesh('canoe',P.reshape(-1,3),N.reshape(-1,3),np.stack([(U+1)/2,Vv/PI],-1).reshape(-1,2),grid(nu,nv),'brass'); fixwind(m); return m
def stops():
    al=math.atan2(APR_A[1]-APR_B[1],APR_A[0]-APR_B[0]); base=canoe(); out=[]
    for k in range(8):
        a=k*TAU/8+TAU/16; r=300.5; z=lin(r,APR_A,APR_B)
        m=base; v=m.v.copy(); n=m.n.copy()
        if k%2==1:   # lies along the circle
            R=np.array([[0,-1,0],[1,0,0],[0,0,1.0]]); v=v@R.T; n=n@R.T
        S=np.array([[math.cos(al),0,-math.sin(al)],[0,1,0],[math.sin(al),0,math.cos(al)]]); v=v@S.T; n=n@S.T
        v=v+np.array([r,0,z]); out.append(rot(Mesh('s',v,n,m.uv,m.f,'brass'),a))
    return join('stops',out,'brass')

def pockets():
    """one pitch: enamel floor and brass separator, both with real fillets; repeated 37 times"""
    rs=np.linspace(218.55,181.0,30); fl=[]; fr=[]
    ht=.72; hb=1.15; rf=2.2      # half thickness at the top and at the foot, foot fillet
    def section(r):
        zf=zfloor(r); zt=ztop(r); pts=[]
        # from the floor edge up over the separator, x = tangential offset from the separator axis
        for a in np.linspace(0,1,9): w=-PI/2+a*PI/2*.96; pts.append((-(hb+rf)+rf*math.cos(w),zf+rf+rf*math.sin(w)))
        zt0=zt-ht
        for a in (.25,.5,.75): x0,z0=pts[8]; pts.append((x0+( -ht-x0)*a,z0+(zt0-z0)*a))
        for a in np.linspace(0,1,13): w=PI-a*PI; pts.append((ht*math.cos(w),zt0+ht*math.sin(w)))
        L=[(-x,z) for x,z in pts[:12]][::-1]; return np.array(pts+L)
    S=np.array([section(r) for r in rs]); K=S.shape[1]
    X=S[...,0]/rs[:,None]; V=np.stack([rs[:,None]*np.cos(X),rs[:,None]*np.sin(X),S[...,1]],-1)
    du=np.gradient(V,axis=1); dr=np.gradient(V,axis=0); N=np.cross(du,dr); N/=np.linalg.norm(N,axis=-1,keepdims=True); N*=np.where((N[...,2:3]+1e-4)<0,-1,1)
    sgn=np.sign(N[:, :K//2,1].mean()); 
    if sgn>0: N*=np.where(np.abs(N[...,2:3])<.2,-1,1)
    UV=np.stack([np.broadcast_to(np.linspace(0,1,K),(len(rs),K)),np.broadcast_to(((218.55-rs)/37.55)[:,None],(len(rs),K))],-1)
    fret=Mesh('fret',V.reshape(-1,3),N.reshape(-1,3),UV.reshape(-1,2),grid(K,len(rs)),'brass')
    # normals from geometry, oriented away from the separator core
    core=np.stack([rs[:,None]*np.cos(0*X),rs[:,None]*np.sin(0*X),np.broadcast_to(np.array([zfloor(r) for r in rs])[:,None],X.shape)],-1)
    d=(V-core); s=np.sign((N*d).sum(-1,keepdims=True)); s[s==0]=1; N=N*s
    foot=np.abs(S[...,0])>hb+.2; N=np.where(foot[...,None]&(N[...,2:]<0),-N,N)
    fret.n=N.reshape(-1,3); fixwind(fret)
    nt=14; tt=np.linspace(0,1,nt); a0=(hb+rf)/rs; W=a0[:,None]+(PITCH-2*a0)[:,None]*tt[None,:]
    zf=np.array([zfloor(r) for r in rs])[:,None]*np.ones((1,nt)); V=np.stack([rs[:,None]*np.cos(W),rs[:,None]*np.sin(W),zf],-1)
    sl=(FL_A[1]-FL_B[1])/(FL_A[0]-FL_B[0]); nz=1/math.hypot(1,sl); N=np.stack([-sl*nz*np.cos(W),-sl*nz*np.sin(W),np.full_like(W,nz)],-1)
    UV=np.stack([np.broadcast_to(tt,W.shape),np.broadcast_to(((218.55-rs)/37.55)[:,None],W.shape)],-1)
    floor=Mesh('floor',V.reshape(-1,3),N.reshape(-1,3),UV.reshape(-1,2),grid(nt,len(rs)),'enamel'); fixwind(floor)
    # pocket i is centred on angle i*PITCH: separator axis half a pitch before it
    F=[rot(fret,(i-.5)*PITCH) for i in range(NP)]; G=[]
    for i in range(NP):
        g=rot(floor,(i-.5)*PITCH); g.uv=g.uv.copy(); g.idx=i; G.append(g)
    return F,G

def glyphs(ttf,size_mm):
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    f=TTFont(ttf); gs=f.getGlyphSet(); cm=f.getBestCmap(); upm=f['head'].unitsPerEm; out={}
    capH=f['OS/2'].sCapHeight or 700
    for ch in '0123456789':
        p=DecomposingRecordingPen(gs); loops=[]; cur=[]
        try: # the outlines of this face run over themselves in the hairlines: one clean contour each
            import pathops; q=pathops.Path(); gs[cm[ord(ch)]].draw(q.getPen(glyphSet=gs)); q.simplify(fix_winding=True,keep_starting_points=False); q.draw(p)
        except ImportError: gs[cm[ord(ch)]].draw(p)
        for op,a in p.value:
            if op=='moveTo': cur=[a[0]]
            elif op=='lineTo': cur.append(a[0])
            elif op=='qCurveTo':
                if a[-1] is None: st=tuple((a[-2][k]+a[0][k])/2 for k in (0,1)); cur=[st]; a=list(a[:-1])+[st]   # a ring without a single corner
                pts=[cur[-1]]+list(a); off=pts[1:-1]; end=pts[-1]; P0=pts[0]
                for i,c in enumerate(off):
                    e=end if i==len(off)-1 else ((c[0]+off[i+1][0])/2,(c[1]+off[i+1][1])/2)
                    for t in np.linspace(0,1,9)[1:]: cur.append(((1-t)**2*P0[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*P0[1]+2*t*(1-t)*c[1]+t*t*e[1]))
                    P0=e
            elif op=='curveTo':
                P0=cur[-1]
                for t in np.linspace(0,1,13)[1:]: cur.append(tuple((1-t)**3*P0[k]+3*t*(1-t)**2*a[0][k]+3*t*t*(1-t)*a[1][k]+t**3*a[2][k] for k in(0,1)))
            elif op in('closePath','endPath'):
                if len(cur)>2: loops.append(np.array(cur,float)*(size_mm/capH))
        out[ch]=(loops,gs[cm[ord(ch)]].width*size_mm/capH)
    return out
