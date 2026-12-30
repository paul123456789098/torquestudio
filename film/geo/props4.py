# the same things in the same places, closer: soft corners, filled pillows, books that lean, boxes that have been carried. props.npz (with the fallen cloth in it) goes in, props6.npz comes out
import sys,math,numpy as np; sys.path[:0]=['/home/claude/og/film/geo']
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1
G='/home/claude/og/film/geo/'; d=np.load(G+'props.npz'); P={}
for i,q in enumerate(d['names']): n,m,s=str(q).split('|'); P.setdefault(n,[]).append([m,s=='1',d['V%d'%i],d['F%d'%i],d['U%d'%i]])
NEW={}
def add(k,mat,V,F,uv=None,smooth=False):
    V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); F=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]) if F.shape[1]==4 else F; uv=np.asarray(uv,np.float32) if uv is not None else np.stack([V[:,0]+V[:,1]*.37,V[:,2]+V[:,1]*.61],-1); NEW.setdefault(k,[]).append((mat,smooth,V,F,uv))
def rot(V,rz=0.,rx=0.,ry=0.,t=(0,0,0)):
    V=np.asarray(V,float); c,s=math.cos(rx),math.sin(rx); V=V@np.array([[1,0,0],[0,c,s],[0,-s,c]]); c,s=math.cos(ry),math.sin(ry); V=V@np.array([[c,0,-s],[0,1,0],[s,0,c]]); c,s=math.cos(rz),math.sin(rz); return V@np.array([[c,s,0],[-s,c,0],[0,0,1]])+np.array(t)
def tube(Q,r,n=10,close=False):
    Q=np.asarray(Q,float); r=np.broadcast_to(r,len(Q)); T=np.gradient(Q,axis=0) if not close else np.roll(Q,-1,0)-np.roll(Q,1,0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12; u=np.cross(T[0],[0,0,1.]); u=u if np.linalg.norm(u)>.05 else np.cross(T[0],[1.,0,0]); u/=np.linalg.norm(u); V=[]
    for i in range(len(Q)): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); v=np.cross(T[i],u); a=np.arange(n)*2*math.pi/n; V.append(Q[i]+r[i]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v))
    V=np.concatenate(V); m=len(Q); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]); F=[]
    for i in range(m if close else m-1):
        for j in range(n): a,b=i*n+j,i*n+(j+1)%n; c=((i+1)%m)*n; F.append((a,b,c+(j+1)%n,c+j))
    return V,F,np.stack([np.repeat(L,n),np.tile(np.arange(n)/n*2*math.pi*float(r[0]),m)],-1)
def soft(w,dp,h,r,n=22,crown=(.02,.006),wr=.003,seed=0,sag=0.):
    """an upholstered block: round edges, full faces, small pulls in the cloth"""
    H=np.array([w,dp,h])/2; I=np.maximum(H-r,1e-3); g=np.random.default_rng(seed); a=np.sin(np.linspace(-math.pi/2,math.pi/2,n)*.94)/math.sin(math.pi/2*.94); VV=[];FF=[];UU=[];k=0; ph=g.uniform(0,6.28,(6,3)); fq=g.uniform(8,24,(6,3))*g.choice([-1,1],(6,3))
    for ax in range(3):
        for sg in(-1,1):
            u,v=[i for i in range(3) if i!=ax]; nu=max(n,int(n*H[u]/.25)) if H[u]>.25 else n; nv=max(n,int(n*H[v]/.25)) if H[v]>.25 else n; A=np.sin(np.linspace(-math.pi/2,math.pi/2,nu)*.94)/math.sin(math.pi/2*.94); B=np.sin(np.linspace(-math.pi/2,math.pi/2,nv)*.94)/math.sin(math.pi/2*.94); X,Y=np.meshgrid(A,B,indexing='ij'); p=np.zeros((*X.shape,3)); p[...,u]=X*H[u]; p[...,v]=Y*H[v]; p[...,ax]=sg*H[ax]; q=np.clip(p,-I,I); e=p-q; e/=np.linalg.norm(e,axis=-1,keepdims=True)+1e-9; p=q+r*e; c=crown[0] if ax==2 else crown[1]; f=(1-(p[...,u]/H[u])**2).clip(0)*(1-(p[...,v]/H[v])**2).clip(0); p[...,ax]+=sg*c*f**.8
            w_=sum(np.sin(p@(fq[i])+ph[i,0]+1.7*np.sin(p@(fq[(i+1)%6])*.5+ph[i,1])) for i in range(6))/6; p+=e*0+wr*w_[...,None]*(np.eye(3)[ax]*sg)
            if sag and ax==2 and sg>0: p[...,2]-=sag*f**1.5
            i=k+np.arange(X.size).reshape(X.shape); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); F=F if (sg>0)^(ax==1) else F[:,::-1]; VV.append(p.reshape(-1,3)); FF.append(F); UU.append(np.stack([p[...,u],p[...,v]],-1).reshape(-1,2)); k+=X.size
    return np.concatenate(VV),np.concatenate(FF),np.concatenate(UU)
def piping(w,dp,z,r,rr=.0055,n=14):
    a=np.linspace(0,math.pi/2,n); Q=[]
    for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))): t=a+i*math.pi/2; Q.append(np.stack([sx*(w/2-r)+r*np.cos(t),sy*(dp/2-r)+r*np.sin(t),0*t+z],-1))
    Q=np.concatenate(Q); L=[]
    for i in range(len(Q)): b=Q[(i+1)%len(Q)]; k=max(1,int(np.linalg.norm(b-Q[i])/.03)); L+=[Q[i]+(b-Q[i])*j/k for j in range(k)]
    return tube(L,rr,8,True)
def cushion(k,mat,w,dp,h,r=.05,t=(0,0,0),rz=0.,rx=0.,ry=0.,crown=.035,seed=0,sag=0.,wr=.004):
    V,F,U=soft(w,dp,h,r,24,(crown,.012),wr,seed,sag); add(k,mat,rot(V,rz,rx,ry,t),F,U,True)
    for z in (h/2-r*.42,-(h/2-r*.42)): V,F,U=piping(w+.004,dp+.004,z,r); add(k,mat,rot(V,rz,rx,ry,t),F,U,True)
def pil(k,mat,name,w,dp,h,t=(0,0,0),rz=0.,rx=0.,ry=0.,flip=1.):
    q=np.load('/tmp/cl/%s.npz'%name); V=q['V'].copy().astype(float); V[:,2]-=np.ptp(V[:,2])/2; V*=np.array([w,dp,h])/np.ptp(V,axis=0); V[:,0]*=flip; F=q['F'] if flip>0 else q['F'][:,::-1]; add(k,mat,rot(V,rz,rx,ry,t),F,q['U'],True)
def keep(k,*mats): [add(k,m,V,F,U,s) for m,s,V,F,U in P[k] if m in mats]
def board(a,b,c=.002):
    """a box with a small chamfer, corners shared, uv along the longest side from its middle"""
    a,b=np.array(a,float),np.array(b,float); m=(a+b)/2; h=(b-a)/2; c=min(c,h.min()*.45); from scipy.spatial import ConvexHull; V=[]
    for s in np.stack(np.meshgrid([-1,1],[-1,1],[-1,1],indexing='ij'),-1).reshape(-1,3):
        for ax in range(3): q=h-c; q[ax]=h[ax]; V.append(s*q)
    V=np.array(V); H=ConvexHull(V); F=H.simplices.copy(); n=H.equations[:,:3]; cr=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); F[(cr*n).sum(1)<0]=F[(cr*n).sum(1)<0][:,::-1]; f=V[F]; ax=np.abs(np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0])).argmax(1); L=np.argsort(-h); uv=np.zeros((len(F)*3,2))
    for i in range(len(F)): o=[k for k in L if k!=ax[i]]; uv[i*3:i*3+3]=f[i][:,o]
    return f.reshape(-1,3)+m,np.arange(len(F)*3).reshape(-1,3),uv
def back(t,dp,h,rd=.004):
    """a book standing: its back is a little round, the covers stand out over the pages"""
    a=np.linspace(-1,1,9); prof=[(-t/2,dp)]+[(x*t/2,-rd*(1-x*x)) for x in a]+[(t/2,dp)]; Q=np.array(prof); n=len(Q); V=[];F=[];U=[]
    def face(p,uv): i=len(V); V.extend(p); U.extend(uv); F.append((i,i+1,i+2)); F.append((i,i+2,i+3))
    for i in range(n-1): (x0,y0),(x1,y1)=Q[i],Q[i+1]; u0,u1=(x0,x1) if 0<i<n-2 else (y0+.03,y1+.03); face([(x0,y0,0),(x1,y1,0),(x1,y1,h),(x0,y0,h)],[(-h/2,u0),(-h/2,u1),(h/2,u1),(h/2,u0)])
    c=.0016; face([(-t/2,0,h),(t/2,0,h),(t/2,dp,h),(-t/2,dp,h)],[(0,0)]*4); face([(-t/2+c,.004,h+.0002),(t/2-c,.004,h+.0002),(t/2-c,dp,h+.0002),(-t/2+c,dp,h+.0002)],[(0,0)]*4)
    return np.array(V,float),np.array(F),np.array(U,float)
def shelf(k='shelf',W=2.9,H=3.05,D=.30,rows=7,seed=6):
    """the books of version 3 one by one, in their places and colours; some have begun to lean, some stand further in"""
    for m,s,V,F,U in P[k]:
        if s: add(k,m,V,F,U,True)
    for x in np.linspace(-W/2,W/2,4): add(k,'oak',*board((x-.014,-D/2,0),(x+.014,D/2,H)))
    zz=np.linspace(.02,H-.02,rows+1)
    for z in zz: add(k,'oak',*board((-W/2,-D/2,z-.012),(W/2,D/2,z+.012)))
    g=np.random.default_rng(seed); r=np.random.default_rng(99); cols=['coral','cobalt','lemon','cotton','black','sage','sky','red','orange','terra','paper','navy','paper','cotton']
    for i in range(rows):
        for j in range(3):
            x=-W/2+j*W/3+.02; end=x+W/3-.05; stop=x+(end-x)*g.choice([1.,1.,.78,.55,.9]); row=[]
            while x<stop:
                t=g.uniform(.016,.048); h=g.uniform(.20,.345); dp=g.uniform(.16,.235); c=cols[g.integers(0,len(cols))]
                if x+t>end: break
                row.append((x,t,h,dp,c)); x+=t
            free=end-x; n=len(row); lean=min(n,int(r.integers(1,4))) if free>.05 else 0; a=0.; X=None
            for q,(x0,t,h,dp,c) in enumerate(row):
                h=min(h,zz[i+1]-zz[i]-.04); V,F,U=back(t-.0016,dp,h,.002+.004*r.random()); y=-D/2+.012+abs(r.normal(0,.007))+(.03 if r.random()<.06 else 0); tilt=r.normal(0,.004)
                if q>=n-lean: tilt=-(.05+.16*(q-(n-lean)+1)/lean)*min(1.,free/.12)
                if tilt<-.02:
                    X=x0 if X is None else X; V[:,0]+=t/2; V=rot(V,0,0,-tilt); V+=[X,y,zz[i]+.012]; V[:,2]+=t*math.sin(-tilt)*1.; X+=t/math.cos(tilt)+.001
                else: V=rot(V,r.normal(0,.010),0,tilt); V+=[x0+t/2,y,zz[i]+.012]
                add(k,c,V,F,U)
            if stop<end-.18 and g.random()<.8:
                if g.random()<.5: g.integers(0,3)
                else: g.integers(0,3)
def books(k='books'):
    r=np.random.default_rng(4); z=0
    for i in range(6):
        t=r.uniform(.018,.042); w=.21+.02*r.random(); V,F,U=board((-w/2,-.15,0),(w/2,.15,t),.0015); c=['paper','red','paper','yellow','black','paper'][i]; q=(r.uniform(-.015,.015),r.uniform(-.015,.015),z); a=r.uniform(-.25,.25)+(math.pi/2 if i in(1,3,4) else 0)
        # two covers and the block of pages between them, a finger narrower
        for z0,z1 in ((0,.0028),(t-.0028,t)): add(k,c,*[rot(v,a,0,0,q) if j==0 else v for j,v in enumerate(board((-w/2,-.15,z0),(w/2,.15,z1),.0008))])
        add(k,c,*[rot(v,a,0,0,q) if j==0 else v for j,v in enumerate(board((-w/2,-.15,0),(-w/2+.004,.15,t),.0012))]); add(k,'pages',*[rot(v,a,0,0,q) if j==0 else v for j,v in enumerate(board((-w/2+.003,-.146,.0028),(w/2-.005,.146,t-.0028),.0004))]); z+=t
def armchair(k='armchair',mat='mustard'):
    V,F,U=soft(.80,.72,.15,.035,18,(.004,.004),.002,1); add(k,mat,V+[0,-.02,.24],F,U,True); cushion(k,mat,.655,.68,.17,.055,(0,-.06,.40),crown=.045,seed=2,sag=.018)
    V,F,U=soft(.80,.165,.64,.062,22,(.006,.016),.004,3); add(k,mat,rot(V,0,-.20,0,(0,.405,.535)),F,U,True); cushion(k,mat,.63,.44,.17,.060,(0,.255,.665),0,1.22,0,crown=.055,seed=5,wr=.006)
    for s in(-1,1): V,F,U=soft(.150,.77,.44,.058,22,(.010,.010),.0035,6+s); add(k,mat,V+[s*.40,-.02,.385],F,U,True); a=np.linspace(0,1,40)
    keep(k,'oak')
def sofa(k='sofa',mat='sage',W=2.2):
    V,F,U=soft(W,.82,.19,.035,18,(.004,.004),.002,1); add(k,mat,V+[0,-.01,.23],F,U,True); V,F,U=soft(W,.20,.64,.07,22,(.006,.018),.005,3); add(k,mat,rot(V,0,-.14,0,(0,.425,.515)),F,U,True)
    for s in(-1,1): V,F,U=soft(.20,.88,.45,.075,22,(.012,.012),.004,6+s); add(k,mat,V+[s*W/2,0,.365],F,U,True)
    for i in(-1,1): cushion(k,mat,W/2-.105,.76,.185,.060,(i*(W/4-.02),-.07,.42),crown=.045,seed=10+i,sag=.02); cushion(k,mat,W/2-.15,.47,.17,.060,(i*(W/4-.03),.25,.70),0,1.25,0,crown=.055,seed=14+i,wr=.007)
    pil(k,'coral','pilB',.46,.46,.17,(-W/2+.34,.05,.70),.2,1.0,.1); pil(k,'cotton','pilB',.46,.46,.17,(W/2-.36,.06,.70),-.2,1.0,-.1,-1); keep(k,'oak')
def bed(k='bed',W=1.62,L=2.04):
    keep(k,'oak'); V,F,U=soft(W,L,.22,.045,26,(.006,.004),.002,2); add(k,'cotton',V+[0,0,.35],F,U,True); pil(k,'cotton','pilA',.75,.50,.20,(-.42,L/2-.30,.57),.06,.42,0); pil(k,'cotton','pilA',.75,.50,.20,(.42,L/2-.30,.57),-.10,.42,0,-1); pil(k,'sky','pilC',.53,.42,.155,(.05,L/2-.56,.59),.16,.50,0); import os; q=np.load('/tmp/cl/blanket.npz') if os.path.exists('/tmp/cl/blanket.npz') else None; keep(k,'sage') if q is None else add(k,'sage',q['V'],q['F'],q['U'],True)
def tent(k='tent'):
    for m,s,V,F,U in P[k]:
        if m in('tentc','pine'): add(k,m,V,F,U,s)
    g=np.random.default_rng(3)
    for i,(c,x,y) in enumerate((('coral',-.45,.2),('lemon',.3,.45),('sky',.05,-.25),('cotton',.55,-.1))): pil(k,c,'pilB',.47,.47,.17,(x,y,.098),g.uniform(-1,1),flip=(-1)**i)
def basket(k='basket'):
    for i in range(13): z=.02+i*.024; r=.20+.05*(i/12); a=np.linspace(0,2*math.pi,97)[:-1]; add(k,'rope',*tube(np.stack([r*np.cos(a)*(1+.006*np.sin(a*3+i)),r*np.sin(a),0*a+z+.002*np.sin(a*5+i*1.7)],-1),.0135,10,True),True)
    a=np.linspace(0,2*math.pi,41); add(k,'rope',np.concatenate([[(0,0,.012)],np.stack([.2*np.cos(a),.2*np.sin(a),0*a+.012],-1)]),[(0,i+1,i+2) for i in range(40)],None); pil(k,'cotton','pilC',.44,.42,.20,(0,0,.285),.4)
def cartons(k='cartons',seed=3):
    B=[(-.62,.10,0,.62,.46,.42,.05),(.12,.02,0,.56,.44,.48,-.08),(-.58,.08,.42,.50,.42,.36,.16),(.10,.06,.48,.52,.40,.34,-.22),(.95,-.12,0,.50,.40,.36,.32),(-.50,.10,.78,.40,.34,.30,-.12),(.92,-.10,.36,.42,.34,.28,.10),(1.75,.25,0,.60,.44,.40,-.15)]
    for i,(x,y,z,w,dp,h,a) in enumerate(B):
        V,F,U=soft(w,dp,h,.0045,20,(.006,.007),.0012,20+i); add(k,'carton',rot(V+[0,0,h/2],a,0,0,(x,y,z)),F,U,True); n=26; X=np.linspace(-w/2,w/2,n); Z=h+.0026+.006*np.clip(1-(X/(w/2))**2,0,1)**.8; sd=lambda q: .0022+.007*np.clip(1-((q-h/2)/(h/2))**2,0,1)**.8; g=np.random.default_rng(40+i)
        # the tape over the slit, and down both ends
        def strip(Q,wd=.027): T=np.repeat(Q[:,None],2,1).copy(); T[:,0,1]-=wd; T[:,1,1]+=wd; j=np.arange(len(Q)-1)*2; add(k,'tape',rot(T.reshape(-1,3),a,0,0,(x,y,z)),np.stack([j,j+2,j+3,j+1],1),np.stack([np.repeat(np.linspace(0,w,len(Q)),2),np.tile([0,2*wd],len(Q))],-1),True)
        e0,e1=h*g.uniform(.24,.38),h*g.uniform(.24,.38); L=np.concatenate([[(-w/2-sd(zz_),0,zz_) for zz_ in np.linspace(h-e0,h-.003,10)],np.stack([X*.995,0*X,Z],-1),[(w/2+sd(zz_),0,zz_) for zz_ in np.linspace(h-.003,h-e1,10)]]); strip(L)
        for s in(-1,1): add(k,'slit',rot(np.array([(-w/2+.002,s*.0275,h+.0018),(w/2-.002,s*.0275,h+.0018),(w/2-.002,s*.0290,h+.0018),(-w/2+.002,s*.0290,h+.0018)])*1.,a,0,0,(x,y,z)),[(0,1,2,3)],None) if 0 else None
def bike(k='bike'):
    for m,s,V,F,U in P[k]: add(k,m,V,F,U,s)
    bb=np.array((-.06,0,.275)); rx=np.array((-.51,0,.335)); R1,R2=.092,.040; y=-.045; a=np.linspace(math.pi*.5,-math.pi*.5,26); up=np.array([rx[0],y,rx[2]+R2]); 
    ch=[np.array([bb[0]+R1*math.cos(t),y,bb[2]+R1*math.sin(t)]) for t in a]+[np.array([rx[0]+R2*math.cos(t),y,rx[2]+R2*math.sin(t)]) for t in np.linspace(-math.pi*.5,-math.pi*1.5,14)]; Q=[]
    for i in range(len(ch)): b=ch[(i+1)%len(ch)]; n=max(1,int(np.linalg.norm(b-ch[i])/.0127)); Q+=[ch[i]+(b-ch[i])*j/n for j in range(n)]
    Q=np.array(Q); add(k,'steel',*tube(Q,np.where(np.arange(len(Q))%2,.0030,.0044),6,True),True); t=np.arange(24)*2*math.pi/24; add(k,'steel',*tube(np.stack([rx[0]+.038*np.cos(t),0*t+y,rx[2]+.038*np.sin(t)],-1),.005,6,True),True)
    for c in ([(.30,.25,.965),(.40,.20,1.03),(.44,.08,.95),(.40,.02,.80),(.395,.0,.70)],[(.30,-.25,.965),(.41,-.17,1.04),(.43,-.04,.93),(.33,.01,.84),(.10,.02,.80),(-.18,.02,.795)]):
        c=np.array(c); s=np.linspace(0,len(c)-1,40); add(k,'rubber',*tube(np.stack([g1(np.interp(s,range(len(c)),c[:,i]),2.5,mode='nearest') for i in range(3)],-1),.0026,6),True)
    for s in(-1,1): add(k,'leather',*tube(np.stack([np.linspace(.20,.265,8),s*np.linspace(.27,.258,8),np.full(8,.965)],-1),.0165,12),True)
    for x in(-.51,.51): t=np.linspace(.25,math.pi*.80,30) if x<0 else np.linspace(math.pi*.18,math.pi*.86,30); add(k,'steel',*tube(np.stack([x+.362*np.cos(t),0*t,.335+.362*np.sin(t)],-1),.0125,8),True)
def umbr(k):
    """six more turns of the wheel: the cloth hangs in between the ribs"""
    mats={m for m,s,V,F,U in P[k]}; cl=[m for m in ('coral','sky','sage','cobalt','red','cotton','yellow') if m in mats and any(len(F)>1500 for q,s,V,F,U in P[k] if q==m)][0]
    for m,s,V,F,U in P[k]:
        if m!=cl or len(F)<1000: add(k,m,V,F,U,s)
    R=.56; n=8; a=np.linspace(0,2*math.pi,n*26+1); t=np.linspace(0,1,34); A,T=np.meshgrid(a,t,indexing='ij'); ph=(A*n/(2*math.pi))%1; sg=np.sin(math.pi*ph); sc=1-.115*sg*T**2.4; r=R*np.sin(T*1.12)/math.sin(1.12)*sc; z=.30*np.cos(T*1.12)-.30*math.cos(1.12)-.030*sg**.9*T**1.3+.004*np.sin(ph*math.pi*6)*T**4; i=np.arange(A.size).reshape(A.shape); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); add(k,cl,np.stack([r*np.cos(A),r*np.sin(A),z],-1).reshape(-1,3),F,np.stack([A*R,T*R],-1).reshape(-1,2),True)
def paras(k='parasol',R=1.25,H=2.45,cols=('coral','cotton')):
    keep(k,'white','terra'); n=8
    for g in range(n):
        q=np.linspace(0,1,24); A,T=np.meshgrid((g+q)/n*2*math.pi,np.linspace(0,1,36),indexing='ij'); f=np.repeat(q[:,None],36,1); sg=np.sin(math.pi*f); sc=1-.060*sg*T**2; r=R*T*sc; z=H-.50*T**1.55-.050*sg*T**1.6; i=np.arange(A.size).reshape(A.shape); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); add(k,cols[g%2],np.stack([r*np.cos(A),r*np.sin(A),z],-1).reshape(-1,3),F,np.stack([A*R,T*R],-1).reshape(-1,2),True)
        e=np.linspace(g/n,(g+1)/n,64)*2*math.pi; s=np.linspace(0,1,64); rr=R*(1-.060*np.sin(math.pi*s)); z0=H-.50-.050*np.sin(math.pi*s); L=np.linspace(0,1,9); V=np.concatenate([np.stack([(rr+.010*np.sin(e*46+g)*l)*np.cos(e),(rr+.010*np.sin(e*46+g)*l)*np.sin(e),z0-l*(.135-.032*np.abs(np.sin(s*3*math.pi)))],-1) for l in L]); i=np.arange(64*9).reshape(9,64); add(k,cols[g%2],V,np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),np.stack([np.tile(e*R,9),np.repeat(L*.12,64)],-1),True)
    for g in range(n): t=g/n*2*math.pi; q=np.linspace(0,1,14); add(k,'steel',*tube(np.stack([R*q*math.cos(t),R*q*math.sin(t),H-.50*q**1.55-.010],-1),.004,6),True); q=np.linspace(0,1,4); add(k,'steel',*tube(np.stack([R*.52*q*math.cos(t),R*.52*q*math.sin(t),H-.52+(.52-.50*.52**1.55-.012)*q],-1),.0032,6),True)
def beam(k,mat,A,B,w,t):
    """a slat from A to B in the plane x = const: w across it, t along x"""
    A,B=np.array(A,float),np.array(B,float); D=B-A; L=np.linalg.norm(D); D/=L; X=np.array([1.,0,0]); Y=np.cross(D,X); V,F,U=board((-t/2,-w/2,-L/2),(t/2,w/2,L/2),.0028); add(k,mat,V[:,:1]*X+V[:,1:2]*Y+V[:,2:]*D+(A+B)/2,F,U)
def deck(k='deck'):
    """a real one: two frames that cross on a bolt, a prop, a sling that goes round both bars"""
    x1,x2,x3=.308,.276,.338; top=(.625,.868); front=(-.565,.292)
    f1=lambda t: (-.47+(top[0]+.030+.47)*t,.019+(top[1]+.024-.019)*t); f2=lambda t: (front[0]-.026+(.56-front[0]+.026)*t,front[1]+.010+(.018-front[1]-.010)*t)
    for s in(-1,1):
        for (f,x,w) in ((f1,x1,.040),(f2,x2,.038)): a,b=f(0),f(1); beam(k,'oak',(s*x,*a),(s*x,*b),w,.024)
        c=(.345,.660); e=(.475,.055); beam(k,'oak',(s*x3,*c),(s*x3,*e),.032,.022)
        for y,z,r in ((-.2165,.2115,.0075),(c[0],c[1]-.018,.0065)): add(k,'steel',*tube([(s*(x2-.016),y,z),(s*(x3+.012),y,z)],r,12),True)
    for (y,z),x,r in ((top,x1,.0150),(front,x2,.0150),(f1(.075),x1,.0125),(f2(.90),x2,.0125),((.475,.062),x3,.0125)): V,F,U=tube([(-x-.012,y,z),(-x*.5,y,z),(0,y,z),(x*.5,y,z),(x+.012,y,z)],r,16); add(k,'oak',V,F,np.stack([V[:,0],U[:,1]],-1),True)
    p=np.array([(front[0]+.004,front[1]-.030),(front[0]-.012,front[1]-.012),(front[0]-.0165,front[1]+.003),(front[0]-.008,front[1]+.0155),(front[0]+.012,front[1]+.013),(-.49,.262),(-.38,.240),(-.2,.206),(0,.197),(.15,.250),(.30,.392),(.44,.590),(.55,.768),(.605,.862),(.6165,.8805),(.630,.8835),(.6405,.873),(.640,.855),(.632,.835)])
    q=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); from scipy.interpolate import PchipInterpolator as PI; n,m=170,34; t=np.linspace(0,q[-1],n); y,z=PI(q,p[:,0])(t),PI(q,p[:,1])(t); X=np.linspace(-1,1,m); w=.250-.006*np.sin(np.pi*np.clip((t-.1)/(q[-1]-.2),0,1)); r=np.random.default_rng(4)
    XX=X[None]*w[:,None]; load=np.exp(-((t-.62)/.30)**2); Y=np.repeat(y[:,None],m,1); Z=z[:,None]-.024*load[:,None]*(1-X[None]**2)+.0022*np.sin(X[None]*17.+t[:,None]*6.)*load[:,None]*(1-X[None]**2)+.0030*np.exp(-((np.abs(X[None])-1)/.05)**2)
    i=np.arange(n*m).reshape(n,m); add(k,'canvas',np.stack([XX,Y,Z],-1).reshape(-1,3),np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),np.stack([XX.ravel(),np.repeat(t,m)],-1),True)
def hammock(k='hammock',L=3.6):
    """the far end is tied in shots.py, where the wall is"""
    keep(k,'canvas')
    for j in range(-3,4): add(k,'rope',*tube([(-L/2,j*.016,abs(j)*.004),(-(L/2+.75),0,.42)],.0035,7),True)
def rolled(k='rolled',H=1.70):
    """a rug rolled up and tied with string, its top against the wall"""
    r=np.random.default_rng(3); th=.0125; r0,r1=.020,.094; tn=(r1-r0)/th; n=int(tn*64); a=np.linspace(0,tn*2*math.pi,n); m=90; z=np.linspace(0,H,m); w=lambda t: .5*np.sin(t*1.7+.4)+.3*np.sin(t*3.1+2.)+.2*np.sin(t*5.3)
    A,Zz=np.meshgrid(a,z,indexing='ij'); R=r0+th*A/(2*math.pi); R=R*(1+.020*np.sin(A*2+.8)+.012*np.sin(Zz*5.+A))-.0045*np.exp(-((Zz-.42)/.045)**2)*(R>.06)-.0045*np.exp(-((Zz-1.22)/.045)**2)*(R>.06); SP=2.2; X=R*np.cos(A+SP); Y=R*np.sin(A+SP); Z2=Zz+(.007*w(A)*(Zz>H/2)-.004*w(A+1.)*(Zz<=H/2))*np.abs(Zz/H-.5)*2; Z2=np.maximum(Z2,.001)
    L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(X[:,0]),np.diff(Y[:,0])))]); i=np.arange(n*m).reshape(n,m); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); V=np.stack([X,Y,Z2],-1).reshape(-1,3); T=(0,0,0); rx=-.329; add(k,'coral',rot(V,0,rx,0,T),F,np.stack([np.repeat(L,m),np.tile(z,n)],-1),True)
    for zz in (.42,1.22): Q=[(1.006*np.interp(q,a,R[:,int(zz/H*(m-1))])*math.cos(q+SP),1.006*np.interp(q,a,R[:,int(zz/H*(m-1))])*math.sin(q+SP),zz+.004*math.sin(q*2)) for q in np.linspace(a[-1]-2*math.pi+.02,a[-1]-.02,60)]; V,F,U=tube(Q,.0032,7); add(k,'rope',rot(V,0,rx,0,T),F,U,True)
    e=np.array([X[-1].mean(),Y[-1].mean()]); d=np.array([-math.sin(a[-1]+SP),math.cos(a[-1]+SP)]); nn=e/np.linalg.norm(e)
    for q in np.linspace(.02,H-.02,58): b=r.normal(0,.010,3); P=[(e[0]+d[0]*t*.045+nn[0]*(-.004-.010*t*t)+b[0]*t*t,e[1]+d[1]*t*.045+nn[1]*(-.004-.010*t*t)+b[1]*t*t,q+b[2]*t-.012*t*t) for t in np.linspace(0,1,5)]; V,F,U=tube(P,.0021,5); add(k,'cotton',rot(V,0,rx,0,T),F,U,True)
PEG=(.03,.35,.66,.97)
def washing(k,w,seed):
    q=np.load('/tmp/cl/%s3.npz'%k); add(k,'linen',q['V'],q['F'],q['U'],True); r=np.random.default_rng(seed)
    for t in PEG:
        x=(t-.5)*w; z=-.05*math.sin(math.pi*t); a,b=r.uniform(-.10,.10),r.uniform(-.06,.06)
        for s in(-1,1):
            V,F,U=board((-.0055,-.0040,-.040),(.0055,.0040,.040),.0012); V=V.copy(); V[:,1]+=s*(.0052+.055*np.maximum(V[:,2]-.004,0)**1.0+.010*np.maximum(-V[:,2]-.030,0)); add(k,'oak',rot(V,0,b,a,(x,0,z-.010)),F,U)
        add(k,'steel',*[(rot(V,0,b,a,(x,0,z-.004)),F,U) for V,F,U in [tube([(-.0075,0,0),(.0075,0,0)],.0042,10)]][0],True)
RUN=dict(shelf=shelf,books=books,armchair=armchair,sofa=sofa,bed=bed,tent=tent,basket=basket,cartons=cartons,bike=bike,parasol=paras,deck=deck,hammock=hammock,rolled=rolled)
if __name__=='__main__':
    for k,f in RUN.items(): f()
    for k,w,j in (('sheetA',2.3,1),('sheetB',1.9,5),('sheetC',1.5,9)): washing(k,w,j)
    for k in list(P):
        if k[:3]=='umb': umbr(k)
    # a cloth never dips below the board it lies on
    for k,L,W in (('cloth',4.75,1.05),('cloth1',2.30,.92)):
        for q in P[k]: V=q[2]; i=(np.abs(V[:,0])<L/2+.004)&(np.abs(V[:,1])<W/2+.004)&(V[:,2]>.70); V[i,2]=.7475+np.maximum(V[i,2]-.7475,0)+.0006*np.sin(V[i,0]*9.)*np.sin(V[i,1]*7.)
    o={};names=[]
    for k in P:
        by={}
        for m,s,V,F,U in NEW.get(k) or [tuple(q) for q in P[k]]: by.setdefault((m,s),[]).append((V,F,U))
        for (m,s),q in by.items():
            n=0;VV=[];FF=[];UU=[]
            for V,F,U in q: VV.append(V); FF.append(np.asarray(F)+n); UU.append(U); n+=len(V)
            j=len(names); names.append('%s|%s|%d'%(k,m,s)); o['V%d'%j]=np.concatenate(VV).astype(np.float32); o['F%d'%j]=np.concatenate(FF).astype(np.int32); o['U%d'%j]=np.concatenate(UU).astype(np.float32)
    np.savez_compressed(G+'props6.npz',names=np.array(names),**o); print(len(P),'props',sum(len(o[k]) for k in o if k[0]=='F'),'faces, new',sorted(NEW))
