# what grows on the building. every plant: wood as a mesh, leaves as a list of small folded blades (place, direction, face, length, width, tone 0..1, kind)
import numpy as np, math, sys
from scipy.spatial import cKDTree
f32=np.float32
KIND=dict(olive=0,bract=1,bleaf=2,ivy=3,grass=4,lemon=5,plume=6,big=7,cypress=8)
def nrm(a): return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
class Plant:
    def __init__(s,seed): s.r=np.random.default_rng(seed); s.L=[]; s.W=[]
    def leaf(s,P,D,N,ln,wd,tone,kind):
        n=len(P); f=lambda a: np.broadcast_to(np.asarray(a,f32),(n,)).astype(f32); D=nrm(D); N=nrm(N-D*(N*D).sum(-1,keepdims=True)); s.L.append(np.concatenate([P,D,N,f(ln)[:,None],f(wd)[:,None],f(tone)[:,None],f(kind)[:,None]],1).astype(f32))
    def tube(s,P,r,n=8,bump=0.,seed=0):
        P=np.asarray(P,float); r=np.broadcast_to(r,len(P)).astype(float); T=nrm(np.gradient(P,axis=0)); u=np.cross(T[0],[0,0,1.]); u=u if np.linalg.norm(u)>.05 else np.cross(T[0],[1.,0,0]); u/=np.linalg.norm(u); V=[]
        a=np.arange(n)*2*math.pi/n
        for i in range(len(P)):
            u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); v=np.cross(T[i],u); k=1+bump*(np.sin(a*3+i*.23+seed)*.5+np.sin(a*5-i*.31+seed*2)*.35+np.sin(a*9+i*.17)*.25); V.append(P[i]+(r[i]*k)[:,None]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v))
        V=np.concatenate(V); m=len(P); i=np.arange(m-1)[:,None]*n; j=np.arange(n)[None]; A=i+j; B=i+(j+1)%n; F=np.concatenate([np.stack([A,B,B+n],-1).reshape(-1,3),np.stack([A,B+n,A+n],-1).reshape(-1,3)]); s.W.append((V.astype(f32),F.astype(np.int32)))
    def out(s):
        L=np.concatenate(s.L) if s.L else np.zeros((0,13),f32); n=0; V=[];F=[]
        for v,f in s.W: V.append(v); F.append(f+n); n+=len(v)
        return L,np.concatenate(V) if V else np.zeros((0,3),f32),np.concatenate(F) if F else np.zeros((0,3),np.int32)
def colonize(r,att,root,step=.11,di=.9,dk=.20,up=.05,it=400):
    """branches that go after free air: attractors att, start points root (n,3)"""
    N=[np.array(p,float) for p in root]; par=[-1]+list(range(len(root)-1)); A=att.copy()
    for _ in range(it):
        if len(A)==0: break
        t=cKDTree(np.array(N)); d,i=t.query(A); k=d<di
        if not k.any(): di*=1.3; 
        if di>6: break
        if not k.any(): continue
        nd=np.zeros((len(N),3)); np.add.at(nd,i[k],nrm(A[k]-np.array(N)[i[k]])); g=np.nonzero(np.abs(nd).sum(1)>0)[0]; new=[]
        for q in g:
            v=nd[q]/np.linalg.norm(nd[q])+r.normal(0,.16,3)+np.array([0,0,up]); v/=np.linalg.norm(v); new.append((q,N[q]+v*step))
        t2=cKDTree(np.array(N)); 
        for q,p in new:
            if t2.query(p)[0]>step*.45: N.append(p); par.append(q)
        d,_=cKDTree(np.array(N)).query(A); A=A[d>dk]
    return np.array(N),np.array(par)
def wood(pl,N,par,tip=.006,ex=2.35,thick=1.,rmin=.004,n0=10,least=None):
    n=len(N); ch=[[] for _ in range(n)]
    for i,p in enumerate(par):
        if p>=0: ch[p].append(i)
    R=np.zeros(n); order=np.arange(n)[::-1]
    for i in order: R[i]=max(tip**ex,sum(R[c] for c in ch[i])) if ch[i] else tip**ex
    # parents always come before their children
    R=R**(1/ex)*thick; R=R if least is None else np.maximum(R,least)
    st=[0]; seen=set()
    while st:
        b=st.pop(); line=[par[b]] if par[b]>=0 else []; q=b
        while True:
            line.append(q)
            if not ch[q]: break
            k=sorted(ch[q],key=lambda c:-R[c]); st+=k[1:]; q=k[0]
        if len(line)>1:
            P=N[line]; r=R[line].copy(); 
            if par[b]>=0: r[0]=min(r[0],r[1]*1.35)
            if r.max()>rmin:
                Q=P.copy(); 
                if len(P)>4: Q[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4
                m=n0 if r.max()>.03 else 6 if r.max()>.012 else 4; pl.tube(Q,r,m,.10 if r.max()>.05 else 0.,b)
    return R,ch
def olive(seed=3,H=5.2,crown=2.5,leaves=44000,blobs=11,trunk=.24,lean=.25,size=1.35):
    """an old olive tree, its crown kept in clouds"""
    pl=Plant(seed); r=pl.r; zc=H*.62; B=[]
    for i in range(blobs): a=2.4*i+r.uniform(-.4,.4); q=(i+.5)/blobs; rr=crown*.72*math.sqrt(q); B.append((rr*math.cos(a),rr*math.sin(a),zc+(1-q**1.4)*H*.26-.05*q*H+r.uniform(-.22,.22),crown*r.uniform(.34,.46)))
    A=[]
    for x,y,z,s in B: p=nrm(r.normal(size=(170,3)))*(r.random((170,1))**.42)*np.array([s,s,s*.74]); A.append(p+[x,y,z])
    A=np.concatenate(A); t=np.linspace(0,1,15)[:,None]; h=zc*.44; root=np.concatenate([np.sin(t*2.6+seed)*lean*t,np.cos(t*2.1+seed)*lean*.7*t-lean*.7*math.cos(seed)*0,t*h],1); N,par=colonize(r,A,root,.13,1.1,.24,.06)
    nr=len(root); up_=np.linspace(0,1,nr); keep=N[:nr].copy()
    R,ch=wood(pl,N,par,.0066,2.2,1.,.0045,least=np.concatenate([trunk*(1-.50*up_)*.72,np.zeros(len(N)-nr)]))
    # the foot: thick, twisted, in strands that run up into the heaviest bough
    line=list(range(nr)); q=nr-1
    while ch[q] and len(line)<nr+7: q=max(ch[q],key=lambda c:R[c]); line.append(q)
    C=N[line]; sl=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); sl/=sl[-1]
    for j in range(6):
        a=j*1.047+seed; s=np.linspace(0,1,44); w=a+s*(2.3+.4*math.sin(j)); rad=trunk*(.60-.52*s**.8)+trunk*.70*np.exp(-s*10.)*(1+.35*math.sin(j*2.3)); c=np.stack([np.interp(s,sl,C[:,i]) for i in range(3)],1); pl.tube(np.stack([c[:,0]+np.cos(w)*rad,c[:,1]+np.sin(w)*rad,c[:,2]-.05],1),trunk*(.48-.34*s)*(1+.09*np.sin(s*19+j)),12,.10,j)
    # leaves in pairs on the last twigs
    tips=np.nonzero(R<.0115)[0]; d=nrm(N[tips]-N[np.maximum(par[tips],0)]+1e-6); n=leaves; k=r.integers(0,len(tips),n//14); D0=nrm(d[k]+r.normal(0,.55,(len(k),3))+[0,0,.10]); L0=r.uniform(.12,.30,len(k)); P0=N[tips[k]]+r.normal(0,.075,(len(k),3)); q=np.repeat(np.arange(len(k)),14); f=np.tile(np.repeat(np.linspace(.12,1,7),2),len(k)); sd=np.tile([1,-1],7*len(k)); s0=nrm(np.cross(D0,r.normal(size=(len(k),3)))); s1=np.cross(D0,s0); tw=np.tile(np.repeat(np.arange(7)*1.57,2),len(k)); sv=(np.cos(tw)[:,None]*s0[q]+np.sin(tw)[:,None]*s1[q])*sd[:,None]; P=P0[q]+D0[q]*(L0[q]*f)[:,None]+[0,0,-1]*(.10*L0[q]*f**2)[:,None]; D=nrm(D0[q]*.75+sv+r.normal(0,.22,(len(q),3))); Nn=nrm(np.cross(D,np.cross(D0[q],D))+r.normal(0,.35,(len(q),3))+[0,0,.55]); m=len(q)
    pl.leaf(P,D,Nn,r.uniform(.050,.078,m)*size*(1-.25*f),.23,np.clip(r.normal(.5,.22,m),0,1),KIND['olive']); return pl
def hang(pl,S0,D0,ln,per,spread,kinds,size,rib=.004,curl=.35,seed=0,out=(0,-1,0),dens_tip=1.):
    """a strand that arches over an edge and hangs"""
    r=pl.r; n=max(6,int(ln/.09)); P=[np.array(S0,float)]; v=np.array(D0,float); v/=np.linalg.norm(v); w=r.uniform(0,6.28)
    for i in range(n): v=v+np.array([0,0,-1])*curl+np.array([math.sin(i*.31+w),math.cos(i*.27+w*2),0])*.05+r.normal(0,.03,3); v/=np.linalg.norm(v); P.append(P[-1]+v*ln/n)
    P=np.array(P); 
    if rib: pl.tube(P,np.linspace(rib,rib*.35,len(P)),4)
    m=int(ln*per); t=r.random(m)**.86; x=t*(len(P)-1); i=np.minimum(x.astype(int),len(P)-2); f=(x-i)[:,None]; Q=P[i]*(1-f)+P[i+1]*f; T=nrm(P[i+1]-P[i]); o=nrm(r.normal(size=(m,3))+np.array(out)*.9); o=nrm(o-T*(o*T).sum(1,keepdims=True)*.7); return P,Q+o*(r.random((m,1))**.7)*spread*(.35+.9*np.sin(np.pi*np.clip(t*.9+.1,0,1)))[:,None],T,o,t
def bougain(edge,out,seed=5,strands=110,ln=(1.5,6.5),width=4.,depth=.55,leaves=34000,prof=None):
    """a cascade of bougainvillea over the top of a wall: edge(u)-> point, out -> where the air is"""
    pl=Plant(seed); r=pl.r; o=np.array(out,float); T=0; Q=[]
    for i in range(strands):
        u=r.random(); L=(ln[0]+(ln[1]-ln[0])*r.random()**1.3)*(prof(u) if prof else (math.sin(math.pi*min(max(u,.02),.98))**.6)); 
        if L<.4: continue
        P,q,t,oo,s=hang(pl,edge(u)-o*r.uniform(0,.5)+np.array([0,0,r.uniform(.0,.35)]),o*r.uniform(.5,1.3)+np.array([0,0,r.uniform(.0,.7)])+r.normal(0,.12,3),L+.6,leaves/strands/3.2,.20*r.uniform(.7,1.35),None,1.,.006,.16,out=out); Q.append((q,t,oo,s))
    q=np.concatenate([a[0] for a in Q]); t=np.concatenate([a[1] for a in Q]); oo=np.concatenate([a[2] for a in Q]); s=np.concatenate([a[3] for a in Q]); n=len(q); outer=(q@o); outer=(outer-np.quantile(outer,.1))/max(1e-6,np.quantile(outer,.95)-np.quantile(outer,.1)); fl=r.random(n)<np.clip(.42+.55*outer+.25*(s-.4),.08,.93)
    # bracts come in threes round a small star, leaves lie between them
    b=np.nonzero(fl)[0]; g=np.nonzero(~fl)[0]; k=len(b); c=q[b]; a0=nrm(oo[b]*.9+r.normal(0,.5,(k,3))+[0,0,.15]); e0=nrm(np.cross(a0,r.normal(size=(k,3)))); e1=np.cross(a0,e0); tn=np.clip(r.normal(.5,.2,k),0,1)
    for j in range(3): an=j*2.094+r.normal(0,.15,k); e=np.cos(an)[:,None]*e0+np.sin(an)[:,None]*e1; D=nrm(e*.92+a0*.42); pl.leaf(c+e*.004,D,nrm(a0*.9-e*.35),r.uniform(.034,.050,k),.80,tn+r.normal(0,.06,k),KIND['bract'])
    m=len(g); D=nrm(oo[g]*.8+t[g]*.5+r.normal(0,.5,(m,3))); pl.leaf(q[g],D,nrm(np.cross(D,r.normal(size=(m,3)))*.6+np.array([0,0,.7])+o*.5),r.uniform(.045,.075,m),.62,np.clip(r.normal(.45,.2,m),0,1),KIND['bleaf']); return pl
def trail(edges,out_of,seed=8,per=95,ln=(.4,2.2),size=(.055,.085),spread=.10,kind='ivy'):
    """thin curtains of green over a parapet: edges = list of points, out_of(p)-> direction to the air"""
    pl=Plant(seed); r=pl.r
    for p,k in edges:
        o=np.array(out_of(p),float); L=(ln[0]+(ln[1]-ln[0])*r.random()**1.7)*k
        if L<.2: continue
        P,q,t,oo,s=hang(pl,np.array(p,float)-o*r.uniform(.02,.16)+[0,0,r.uniform(.01,.07)],o*1.2+np.array([0,0,.25])+r.normal(0,.2,3),L+.22,per,spread*r.uniform(.7,1.3),None,1.,.0032,.42,out=o); m=len(q); D=nrm(t*.75+oo*.6+r.normal(0,.35,(m,3))); pl.leaf(q,D,nrm(oo*.8+o*.6+np.array([0,0,.45])+r.normal(0,.3,(m,3))),r.uniform(*size,m)*(1.1-.45*s),.72,np.clip(r.normal(.5,.2,m)-.25*(s>.85),0,1),KIND[kind])
    return pl
def reeds(pts,seed=12,h=(.7,1.5),blades=26,kind='grass',plume=.0,wid=.0075,seg=5,pl_n=110):
    pl=Plant(seed); r=pl.r
    for (x,y,z,k) in pts:
        n=max(3,int(blades*k)); a=r.uniform(0,6.283,n); b=r.uniform(0,.09,n)*k**.5; H=r.uniform(*h,n)*k**.35; bend=r.uniform(.10,.75,n); P=np.stack([x+b*np.cos(a),y+b*np.sin(a),np.full(n,z)],1); dr=np.stack([np.cos(a),np.sin(a),0*a],1); tn=np.clip(r.normal(.5,.22,n),0,1)
        for j in range(seg):
            t0=j/seg; t=(j+.5)/seg; ang=bend*t**1.3*1.5; D=dr*np.sin(ang)[:,None]+np.array([0,0,1.])*np.cos(ang)[:,None]; ln=H/seg; N=np.cross(D,np.cross([0,0,1.],dr)); N=dr*np.cos(ang)[:,None]-np.array([0,0,1.])*np.sin(ang)[:,None]; pl.leaf(P,D,N,ln*1.10,wid*2*(1-.72*t0)/(H/seg*1.1)*.5*2,tn,KIND[kind]); P=P+D*ln[:,None]
        if plume and r.random()<plume:
            q=r.integers(0,n,max(1,n//7)); 
            for i in q:
                m=pl_n; s=r.random(m); c=P[i]+np.array([0,0,1.])*(s*.34)[:,None]+dr[i]*(s**2*.10)[:,None]; e=r.normal(size=(m,3)); e[:,2]=np.abs(e[:,2])*.9+.5; pl.leaf(c,nrm(e),nrm(np.cross(e,r.normal(size=(m,3)))),r.uniform(.05,.10,m)*(1.1-.6*s),.10,r.random(m),KIND['plume'])
    return pl
def bigleaf(seed=4,n=17,h=1.5,size=.50,wid=.56):
    """a house plant with a few large leaves on long stalks"""
    pl=Plant(seed); r=pl.r
    for i in range(n):
        a=i*2.4+r.uniform(-.3,.3); e=.35+.9*(i/n); H=h*(1-.45*i/n)*r.uniform(.85,1.1); s=np.linspace(0,1,12); P=np.stack([np.cos(a)*np.sin(s*e)*H*.72,np.sin(a)*np.sin(s*e)*H*.72,np.sin(np.clip(s*1.25,0,1.4))*H*(1.05-.35*e)],1); pl.tube(P,np.linspace(.011,.006,12),7); d=nrm(P[-1]-P[-3]); D=nrm(np.array([np.cos(a),np.sin(a),-.25-.35*e*.6])*.9+d*.35); N=nrm(np.array([0,0,1.])*1.+np.array([np.cos(a),np.sin(a),0])*.35); pl.leaf(P[-1:],D[None],N[None],size*r.uniform(.8,1.15),wid,r.uniform(.3,.7),KIND['big'])
    return pl
def cypress(seed=2,H=9.,R=.85,leaves=16000,size=.15):
    """a dark flame of a tree"""
    pl=Plant(seed); r=pl.r; n=leaves; z=r.random(n)**.9; a=r.uniform(0,6.283,n); pr=np.sin(np.pi*np.clip(z*.86+.10,0,1))**.62*(1-z**3*.75); lump=.86+.16*np.sin(a*3+z*9+seed)+.09*np.sin(a*7-z*23); rr=R*pr*lump*(1-.30*r.random(n)**2); o=np.stack([np.cos(a),np.sin(a),0*a],1); P=np.stack([rr*np.cos(a),rr*np.sin(a),.35+z*(H-.35)],1); D=nrm(np.array([0,0,1.])+o*.55+r.normal(0,.28,(n,3))); pl.leaf(P,D,nrm(o+r.normal(0,.4,(n,3))),r.uniform(.7,1.3,n)*size,.21,np.clip(r.normal(.17,.16,n)+.25*(lump-.9),0,1),KIND['cypress']); pl.tube(np.array([(0,0,-.05),(0,0,.6),(0,0,H*.5)]),[.13,.11,.05],8); return pl
def lemon(seed=6,H=2.6,crown=1.05,leaves=7000,fruit=34,size=1.35):
    """a small round tree with fruit; fruit places come back in pl.fruit"""
    pl=olive(seed,H,crown,leaves,6,.055,.05,size); L=np.concatenate(pl.L); L[:,12]=KIND['lemon']; L[:,10]=.46; L[:,9]*=1.25; pl.L=[L]; k=pl.r.choice(len(L),fruit,replace=False); pl.fruit=L[k,:3]*np.array([1.02,1.02,1.])-[0,0,.05]; return pl
def merge(*pls):
    L=[];V=[];F=[];n=0
    for p in pls:
        l,v,f=p.out() if hasattr(p,'out') else p; L.append(l); V.append(v); F.append(f+n); n+=len(v)
    return np.concatenate(L),np.concatenate(V),np.concatenate(F)
def move(q,t=(0,0,0),rz=0.,s=1.):
    L,V,F=q.out() if hasattr(q,'out') else q; c,d=math.cos(rz),math.sin(rz); M=np.array([[c,d,0],[-d,c,0],[0,0,1]],f32); L=L.copy(); L[:,:3]=L[:,:3]@M*s+np.array(t,f32); L[:,3:6]=L[:,3:6]@M; L[:,6:9]=L[:,6:9]@M; L[:,9]*=s; return L,(V@M*s+np.array(t,f32)).astype(f32),F
def blades(L):
    """leaves as triangles: six points, folded along the rib. uv: x tone, y kind"""
    P,D,N,ln,wd,tn,kd=L[:,:3],L[:,3:6],L[:,6:9],L[:,9:10],L[:,10:11],L[:,11],L[:,12]; S=np.cross(D,N); w=ln*wd*.5; f=w*.38; q=[P,P+D*ln*.32+S*w+N*f,P+D*ln*.32-S*w+N*f,P+D*ln*.70+S*w*.72+N*f*.7,P+D*ln*.70-S*w*.72+N*f*.7,P+D*ln]; m=[P+D*ln*.32,P+D*ln*.70]
    V=np.stack(q+m,1).reshape(-1,3).astype(f32); o=np.arange(len(L))[:,None]*8; F=np.concatenate([o+np.array(t) for t in ((0,6,1),(0,2,6),(1,6,7),(1,7,3),(6,2,4),(6,4,7),(3,7,5),(7,4,5))],1).reshape(-1,3).astype(np.int32); return V,F,np.repeat(np.stack([tn,kd],1),8,0).astype(f32)
