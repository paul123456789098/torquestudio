# SET 4. Five cans standing away from us through wet moss, late gold light from the side. The camera walks past them
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_undergrove/film'))
import field as F0
from parts import *
STEP=np.array([235.,0.,-190.]); C=[STEP*(i-2) for i in range(5)]; HY=math.hypot(STEP[0],STEP[2])
def along(t,d):
    """t: which can, d: millimetres behind the line"""
    t=np.asarray(t,float)-2; return t*STEP[0]+np.asarray(d)*STEP[2]/HY, t*STEP[2]-np.asarray(d)*STEP[0]/HY
def sundir(el,az): e,a=math.radians(el),math.radians(az); return np.array([math.sin(a)*math.cos(e),math.sin(e),-math.cos(a)*math.cos(e)])
SUNR=sundir(E('REL',11.),E('RAZ',-46.))
def simple(name,col,rough=.5,sss=0,tr=0.,var=.25,sc_=.8,bmp=.1,coat=0.,inst=True):
    m=Mat(name); c=m.attr('c',True).outputs['Vector'] if inst else None; p=m.obj(); n=m.noise(p,sc_,6,.62).outputs[0]; a=m.mix(n,tuple(np.array(col)*(1-var))+(1,),tuple(np.array(col)*(1+var))+(1,)); a=m.n('VectorMath',{0:a,1:c},operation='MULTIPLY').outputs[0] if inst else a; b=m.bsdf(Base_Color=a,Roughness=rough,Normal=m.bump(n,bmp,.7),Coat_Weight=coat,Coat_Roughness=.12)
    if sss: m.set(b.inputs['Subsurface Weight'],sss); m.set(b.inputs['Subsurface Radius'],(1.,.6,.35)); m.set(b.inputs['Subsurface Scale'],1.5)
    return m.done(m.shmix(tr,b,m.n('BsdfTranslucent',{0:m.mul(a,1.5)})) if tr else b)
def pile(name,c,ctr,n,R,s,g,r,flat=False,lift=.45,col=None,cv=.12,y0=0.,top=1.7):
    """things dropped one by one: each looks for a low place before it settles"""
    q=np.sort(r.uniform(*s,n))[::-1]; P=np.zeros((0,4)); 
    for i in range(n):
        m=36; a=r.uniform(0,6.28,m); d=R*np.sqrt(r.random(m)); x=ctr[0]+d*np.cos(a); z=ctr[2]+d*np.sin(a)*.8; y=g.at(x,z)+q[i]*lift; y0_=y.copy()
        if len(P): e=(x[:,None]-P[None,:,0])**2+(z[:,None]-P[None,:,2])**2; t=(q[i]+P[None,:,3])*(.40 if flat else .86); y=np.maximum(y,np.where(e<t*t,P[None,:,1]+np.sqrt(np.maximum(t*t-e,0))*(.35 if flat else .92),-1e9).max(1))
        j=np.argmin(y-y0_+.25*d/R*q[i]); 
        if y[j]-y0_[j]>q[i]*top: continue
        P=np.concatenate([P,[[x[j],y[j],z[j],q[i]]]])
    n=len(P); qt=rquat(n,r) if not flat else qmul(quat_z(nz(r.normal(size=(n,3))*[.35,.35,0]+[0,0,1]),r=r),np.tile([.7071068,.7071068,0,0],(n,1))); return scatter(name,c,B(P[:,:3])+[0,0,y0],P[:,3],qt,np.clip((np.ones(3) if col is None else np.asarray(col)[r.integers(0,len(col),n)])*(1+cv*r.normal(size=(n,1))),.1,3),seed=int(r.integers(1e6)))
def blob(name,n,sub,seed,mat,f): 
    o=[]
    for i in range(n): v,fa=ico(sub); o.append(mesh(f'{name}{i}',f(v,np.random.default_rng(seed+i),seed+i),fa,mat))
    return coll(name,o)
def goods(i,c,g,r,q):
    """the two plants of each can, laid by its foot"""
    f=c+np.array([66.,0.,40.]); f2=c+np.array([-80.,0.,14.])
    if i==0:   # sarsaparilla root, birch bark
        mt=simple('sars',(.23,.105,.050),.7,.1,bmp=.3,sc_=.6,inst=False); b=Bag()
        for j in range(26): a=r.uniform(-.5,.5)+(.2 if j%2 else 2.9); L=r.uniform(46,92); d=np.array([math.cos(a),0,math.sin(a)]); o=f+np.array([r.normal()*9,3+j*.55,r.normal()*8]); w=np.cross(d,[0,1,0]); P=np.array([o+d*(t-.5)*L+w*4.5*math.sin(t*5+j)+[0,2.4*math.sin(t*4+j*2),0] for t in np.linspace(0,1,7)]); P=curve(P,60); v,fa=tube(P,(1.55+r.random()*.9)*(1+.10*np.sin(np.arange(60)*.55+j)+.06*r.normal(size=60)),12); b.add(v,fa)
        b.obj('sarsr',mt); mb=Mat('birch'); p=mb.uv(); n=mb.noise(mb.scaled(p,(7,60,1)),1.,5,.6).outputs[0]; l=mb.ramp(mb.noise(mb.scaled(p,(5.5,85,1),(3,1,0)),1.,3,.5).outputs[0],.60,.66); a=mb.mix(n,(.60,.55,.47,1),(.82,.79,.72,1)); a=mb.mix(l,a,(.055,.036,.026,1)); back=mb.n('NewGeometry').outputs['Backfacing']; a=mb.mix(back,a,(.46,.235,.115,1)); mb=mb.done(mb.bsdf(Base_Color=a,Roughness=.62,Normal=mb.bump(mb.math('ADD',n,mb.math('MULTIPLY',l,-.8)),.35,.8)))
        for j in range(4):
            t=np.linspace(0,1,70); s=np.linspace(0,1,50); k=2*np.pi*r.uniform(.75,1.35); R=r.uniform(7,11); T,S=np.meshgrid(t,s,indexing='ij'); rr_=R*(1+.35*T); L=r.uniform(40,58); co=np.stack([rr_*np.cos(T*k),rr_*np.sin(T*k)+R,(S-.5)*L+5*np.sin(T*7+j)*np.abs(S-.5)],-1).reshape(-1,3); co+=.5*nz(co)*fbm(co,.12,4)[:,None]; a=r.uniform(-1,1)+1.3; rot=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]); ctr=f2+np.array([-10+j*17,-1.,r.normal()*14]); co=co@rot.T+ctr+[0,float(g.at(ctr[0],ctr[2])),0]; mesh(f'bark{j}',B(co),grid(70,50),mb,uv=np.stack([T.ravel()*2,S.ravel()],1))
    if i==1:   # elderflower, sorrel
        fl=simple('eldf',(.86,.84,.70),.5,.4,.35,.06,3.); st=simple('elds',(.16,.24,.055),.5,.2,inst=False); an=simple('elda',(.85,.62,.14),.6,inst=True); ob=[]
        for j in range(4):
            q0=np.random.default_rng(40+j); b=Bag()
            for k in range(5): a=k/5*2*np.pi+q0.normal()*.1; d=np.array([math.cos(a),0,math.sin(a)]); w=np.cross(d,[0,1,0]); t=np.linspace(0,1,7); wd=np.array([.10,.30,.42,.45,.40,.26,.05]); c0=d*t[:,None]+np.array([0,1,0])*(.24*t**2+.05*q0.normal())[:,None]; V=np.concatenate([c0-w*wd[:,None]+[0,.06,0],c0,c0+w*wd[:,None]+[0,.06,0]]); s=np.arange(6); b.add(V,np.concatenate([np.stack([s,s+1,s+8,s+7],1),np.stack([s+7,s+8,s+15,s+14],1)]))
            ob.append(b.obj(f'eldo{j}',fl))
        lib=coll('eldl',ob); P=[];Q=[];A=[];b=Bag()
        for h_ in range(5):
            o=f+np.array([-14+h_*13+r.normal()*4,0,r.normal()*13]); o[1]=float(g.at(o[0],o[2]))+4; top=o+np.array([r.normal()*10,24+r.normal()*5,r.normal()*8]); v,fa=tube(curve([o,(o+top)/2+[2,0,1],top],14),np.linspace(1.3,.9,14),7); b.add(v,fa)
            for u in range(5):
                a=u/5*6.28+r.normal()*.2; e=top+np.array([math.cos(a)*r.uniform(8,13),r.uniform(6,9),math.sin(a)*r.uniform(8,13)]); v,fa=tube(curve([top,(top+e)/2+[0,-.8,0],e],8),np.linspace(.62,.36,8),6); b.add(v,fa)
                for w_ in range(22): d=nz(np.array([[r.normal(),1.3,r.normal()]]))[0]; p=e+d*np.array([5.4,2.2,5.4])*r.uniform(.6,1.1); v,fa=tube(np.array([e,(e+p)/2,p]),np.array([.2,.15,.12]),4); b.add(v,fa); P.append(p); Q.append(nz((d*[.6,1,.6]+r.normal(size=3)*.25)[None])[0]); A.append(p+Q[-1]*.35)
        b.obj('eldst',st); P=np.array(P); Q=np.array(Q); tilt=qmul(quat_z(B(Q),r=r),np.tile([.7071068,-.7071068,0,0],(len(P),1))); scatter('eldp',lib,B(P),r.uniform(1.7,2.5,len(P)),qmul(quat_z(B(Q),spin=np.zeros(len(P))),quat_z(np.tile([0,0,1.],(len(P),1)),r=r)),np.ones((len(P),3))*(1+.08*r.normal(size=(len(P),1))),seed=2); v,fa=ico(2); scatter('eldan',coll('eldal',[mesh('ea',v,fa,an)]),B(np.array(A)),r.uniform(.28,.45,len(A)),None,np.ones((len(A),3)),seed=3)
        lf=Mat('sorrel'); u_=lf.uv(); xx=lf.n('SeparateXYZ',{0:u_}); d_=lf.math('ABSOLUTE',lf.math('MULTIPLY_ADD',xx.outputs[1],2.,-1.)); vv=lf.math('ABSOLUTE',lf.math('SINE',lf.math('ADD',lf.math('MULTIPLY',xx.outputs[0],34.),lf.math('MULTIPLY',d_,-9.)))); rib=lf.ramp(d_,.07,.0); vn=lf.math('MAXIMUM',rib,lf.math('MULTIPLY',lf.ramp(vv,.20,.0),.55)); nn_=lf.noise(lf.obj(),.09,6,.62).outputs[0]; n3=lf.noise(lf.obj(),1.1,4,.6).outputs[0]; cl=lf.mix(nn_,(.060,.125,.018,1),(.150,.235,.035,1)); cl=lf.mix(lf.ramp(lf.noise(lf.obj(),.05,3,.5).outputs[0],.62,.74),cl,(.26,.20,.035,1)); cl=lf.mix(lf.math('MULTIPLY',vn,.75),cl,lf.mix(rib,(.20,.29,.075,1),(.34,.070,.050,1))); bb=lf.bump(lf.math('SUBTRACT',lf.math('MULTIPLY',n3,.35),lf.math('MULTIPLY',vn,.8)),.45,.8); lf=lf.done(lf.shmix(.42,lf.bsdf(Base_Color=cl,Roughness=.36,Normal=bb,Coat_Weight=.15,Coat_Roughness=.2),lf.n('BsdfTranslucent',{0:lf.n('VectorMath',{0:cl,1:(1.9,2.1,.7)},operation='MULTIPLY').outputs[0],'Normal':bb})))
        for j in range(9): a=r.uniform(-2.6,.3); L=r.uniform(38,64); d=np.array([math.cos(a)*.75,0,math.sin(a)*.9]); o=f2+np.array([r.normal()*10,0,r.normal()*8]); o[1]=float(g.at(o[0],o[2]))+1; t=np.linspace(0,1,30); w=np.linspace(-1,1,11); T,W_=np.meshgrid(t,w,indexing='ij'); wd=(L*.17)*np.sin(np.clip(T*1.06,0,1)**.62*np.pi)**.75+.35; c0=o+d*(T[...,None]*L)+np.array([0,1,0])*((np.sin(T*2.2)*L*.40)[...,None]); s_=np.cross(d,[0,1,0]); co=c0+s_*(W_*wd)[...,None]+np.array([0,1,0])*((np.abs(W_)*wd*.34+1.1*np.sin(T*17+j)*np.abs(W_)**2)[...,None]); mesh(f'sor{j}',B(co.reshape(-1,3)),grid(30,11),lf,uv=np.stack([T.ravel(),(W_.ravel()+1)/2],1))
    if i==2:   # hibiscus calyx, ginger
        hb=simple('hib',(.30,.012,.030),.42,.25,.35,.35,.5,.3); ob=[]
        for j in range(5):
            q0=np.random.default_rng(70+j); b=Bag()
            for k in range(6): a=k/6*2*np.pi; t=np.linspace(0,1,16); w=np.linspace(-1,1,7); T,W_=np.meshgrid(t,w,indexing='ij'); R=.34*np.sin(np.minimum(T*2.6,1.35))+.30*T**2.2*(1+.5*q0.normal()); y=T*1.75-.75-.18*np.abs(W_)*T; aa=a+W_*(.56*(1-T**1.7)+.02)+.16*np.sin(T*4+k+j); b.add(np.stack([R*np.cos(aa),y+.05*np.sin(W_*5+T*9+k),R*np.sin(aa)],-1).reshape(-1,3),grid(16,7))
            ob.append(b.obj(f'hb{j}',hb))
        pile('hibp',coll('hibl',ob),f,22,46,(9,13),g,r,lift=.6); gi=simple('ging',(.56,.40,.215),.66,.35,0,.22,.35,.5); cut=simple('gingc',(.83,.66,.27),.35,.6,0,.1,.7,.2,.5)
        def gf(v,q0,sd): 
            K=np.array([[-.75,0,0],[-.1,.10,.16],[.6,.02,-.06],[.15,.40,-.36],[-.45,.30,.40],[.95,.28,.26]])*(1+.18*q0.normal(size=(6,3))); w_=np.array([.50,.58,.48,.36,.34,.30]); o=np.zeros_like(v); d=v; t=np.full(len(v),2.6)
            for _ in range(46): p=d*t[:,None]; s=np.min([np.linalg.norm((p-c_)*[1,1.15,1],axis=1)-w0 for c_,w0 in zip(K,w_)],0); t=t-np.clip(s,-.2,.2)*.9
            p=d*t[:,None]; return p*(1+.018*np.sin(p[:,0]*42+3*np.sin(p[:,2]*3)))[:,None]*(1+.05*fbm(p,2.6,4,.6,2.1,sd))[:,None]
        pile('gingp',blob('gingl',3,6,80,gi,gf),f2,3,34,(15,20),g,r,lift=.40,top=.5)
    if i==3:   # roasted chicory root, cocoa husk
        ck=simple('rchic',(.055,.026,.013),.62,0,0,.45,.6,.5); hs=simple('husk',(.17,.075,.036),.55,.0,.22,.4,.5,.3)
        def cf(v,q0,sd): e=.55; c_=np.sign(v)*np.abs(v)**e; c_/=np.abs(c_).max(0); return (c_*[1.2,.62,.8]*q0.uniform(.7,1.2,3)+nz(v)*(.16*fbm(v,2.2,5,.6,2.1,sd))[:,None])
        pile('chicp',blob('chicl',7,4,90,ck,cf),f,190,40,(2.6,5.4),g,r,lift=.4)
        def hf_(v,q0,sd): w=v.copy(); w[:,1]=np.abs(v[:,1])*.10*(1 if q0.random()<2 else 1)+.55*(v[:,0]**2)*.5+.18*fbm(v*[1,.2,1],1.8,3,.5,2.1,sd); return w*[1.15,1,.72]
        pile('huskp',blob('huskl',8,4,120,hs,hf_),f2,230,38,(4.,8.6),g,r,True,.3)
    if i==4:   # juniper, meadowsweet
        jb=simple('juni',(.030,.040,.105),.50,.1,0,.5,1.1,.12); nd=simple('need',(.075,.135,.050),.42,0,.3,.2,inst=False); jl=[]
        def jf(v,q0,sd): return v*(1+.05*fbm(v,1.5,3,.5,2.1,sd)-.10*np.exp(-((v[:,1]-1)/.10)**2)*np.abs(np.cos(1.5*np.arctan2(v[:,0],v[:,2]))))[:,None]
        pile('junp',blob('junl',5,4,140,jb,jf),f,90,36,(3.4,4.6),g,r,lift=.8,cv=.3); b=Bag()
        for j in range(7):
            a=r.uniform(-1.2,1.2); d=np.array([math.cos(a),.12,math.sin(a)]); o=f+np.array([r.normal()*14-16,0,r.normal()*14]); o[1]=float(g.at(o[0],o[2]))+3; P=curve([o,o+d*26+[0,5,0],o+d*56+[0,3,0]],40); v,fa=tube(P,np.linspace(1.1,.5,40),7); b.add(v,fa); T=nz(np.gradient(P,axis=0))
            for k in range(1,40):
                for w_ in range(3): e=nz((r.normal(size=3))[None])[0]; e=nz((e-T[k]*(e@T[k]))[None])[0]; h_=nz((e+T[k]*.55)[None])[0]*r.uniform(7,11); s_=np.cross(h_,T[k]); s_=s_/np.linalg.norm(s_)*.55; b.add(np.array([P[k]-s_,P[k]+s_,P[k]+h_*.6+s_*.8,P[k]+h_*.6-s_*.8,P[k]+h_,P[k]+h_+[0,.01,0]]),np.array([[0,1,2,3],[3,2,5,4]]))
        b.obj('junn',nd); ms=simple('mead',(.86,.80,.62),.6,.4,.3,.08,2.); st=simple('meads',(.14,.20,.06),.5,inst=False); P=[]; b=Bag()
        for j in range(6):
            o=f2+np.array([r.normal()*12,0,r.normal()*10]); o[1]=float(g.at(o[0],o[2]))+4; a=r.uniform(-2.4,.2); d=np.array([math.cos(a)*.8,.52,math.sin(a)*.6]); L=r.uniform(34,52); top=o+d*L; v,fa=tube(curve([o,(o+top)/2+[0,-3,0],top],16),np.linspace(1.2,.7,16),7); b.add(v,fa)
            for u in range(26): e=top+nz(np.array([[r.normal(),r.uniform(-.2,1.2),r.normal()]]))[0]*r.uniform(5,16); v,fa=tube(np.array([top+(e-top)*.1,(top+e)/2+[0,.8,0],e]),np.array([.34,.26,.18]),4); b.add(v,fa); m_=r.integers(9,20); P.append(e+r.normal(size=(m_,3))*2.1)
        b.obj('meadst',st); P=np.concatenate(P); v,fa=ico(2); scatter('meadp',coll('meadl',[mesh('mb',v*[1,.8,1],fa,ms)]),B(P),r.uniform(.55,1.05,len(P)),None,np.ones((len(P),3))*(1+.1*r.normal(size=(len(P),1))),seed=6)
def build(q=1.,dew=1.,only=None):
    r=np.random.default_rng(15); F0.SUN=SUNR; F0.FOG=np.array([.250,.186,.112]); F0.FOGD=7500.; F0.WARM=(1.,.56,.24); os.environ.setdefault('H1','3.'); os.environ.setdefault('H2','.80'); os.environ.setdefault('H3','.34'); w=F0.world(); far(r); D.objects['treesp'].visible_shadow=False; sun(SUNR,E('RSUN',14.),1.4,(1.,.66,.36)); area((520,420,760),(150,60,-200),(700,460),E('RCARD',2.2e6),(1.,.90,.78))
    K=np.array(C); near=lambda x,z,s:np.min([np.hypot(x-c[0],z-c[2]) for c in C],0)>29+np.asarray(s)*.8
    def H_(X,Z,H): D_=np.min([np.hypot(X-c[0],Z-c[2]) for c in C],0); return H*.8*sm(24,80,D_)-1.0*sm(60,24,D_)
    g=Ground(1000,1500,6,H_); so=m_soil('soilI',.7); st=m_stone(); big=dress(clods('clA',9,5,100),so); mid=dress(clods('clB',12,4,160),so); fine=dress(clods('clC',10,2,260),so); peb=dress(clods('pb',7,4,300,'stone'),st); fl=dress(clods('fl',6,3,700,'flake'),so); M=None
    def lay(name,c,n,lo,hi,pw,col,emb,lift=False):
        t=r.uniform(-1.7,5.4,n); d=r.uniform(-360,560,n); x,z=along(t,d); u=r.random(n); q_=(lo**(1-pw)+u*(hi**(1-pw)-lo**(1-pw)))**(1/(1-pw)); k=near(x,z,q_); x,z,q_=x[k],z[k],q_[k]; y=g.at(x,z)+q_*r.uniform(*emb,len(x)); cc=np.clip(np.asarray(col)[r.integers(0,len(col),len(x))]*(1+.14*r.normal(size=(len(x),1))),.003,1); scatter(name,c,B(np.stack([x,y,z],1)),q_,rquat(len(x),r),cc,seed=int(r.integers(1e6)))
    lay('cl0',big,int(900*q),4.5,14,2.2,np.concatenate([HUM,CLAY]),(-.6,.0)); lay('cl1',mid,int(26000*q),1.2,4.5,2.3,np.concatenate([HUM,HUM,CLAY]),(-.35,.35)); lay('cl2',mid,int(110000*q),.5,1.4,2.3,np.concatenate([HUM,HUM,CLAY]),(-.1,.6)); lay('fl',fl,int(5200*q),.9,5.5,2.0,np.concatenate([CLAY,HUM,[(.16,.10,.05)]]),(.1,.8)); g.base(m_soil('soilB',.62,False))
    # moss everywhere but where the goods lie
    n=int(330000*q); x,z=along(r.uniform(-1.6,5.2,n),r.uniform(-330,520,n)); e=.52+.85*fbm(np.stack([x,0*x,z],1),.0085,4,.55,2.1,21)+.25*fbm(np.stack([x,0*x,z],1),.05,3,.6,2.1,22); bare=np.max([np.maximum(np.exp(-((x-c[0]-66)**2+(z-c[2]-40)**2)/1500),np.exp(-((x-c[0]+80)**2+(z-c[2]-14)**2)/1300)) for c in C],0); e=e-1.15*bare; k=(e>.18)&near(x,z,0.); x,z,e=x[k],z[k],e[k]; h=(3.4+6.5*sm(.15,.8,e))*r.uniform(.7,1.25,len(x)); y=g.at(x,z)+5.*sm(.18,.8,e)+2.4*fbm(np.stack([x,0*x,z],1),.08,3,.5,2.1,44)-1.; nr=nz(np.stack([r.normal(size=len(x))*.24,np.ones(len(x)),r.normal(size=len(x))*.24],1)); T=np.array([1,1,1])*(1+.22*r.normal(size=(len(x),1))); T*=np.stack([1+.5*sm(.5,.15,e),1+.1*sm(.5,.15,e),np.ones(len(x))],1); T*=(1+.4*fbm(np.stack([x,0*x,z],1),.02,3,.5,2.1,55))[:,None]; scatter('mossp',moss_lib(),B(np.stack([x,y,z],1)),h,qmul(quat_z(B(nr),spin=np.zeros(len(x))),quat_z(np.tile([0,0,1.],(len(x),1)),r=r)),np.clip(T,.25,2.4),seed=9); log('moss',len(x)); w_=r.random(len(x))<.22; scatter('mossdew',drops_lib('md',5,4,40,0.,1.1),B(np.stack([x[w_],y[w_]+h[w_]*.98,z[w_]],1)),r.uniform(.14,.6,w_.sum())**1.25,seed=10)
    k=np.where((e>.5)&(r.random(len(x))<.010/max(q,.3)))[0]; hs=r.uniform(9,20,len(k)); sq=qmul(quat_z(B(nz(np.stack([r.normal(size=len(k))*.14,np.ones(len(k)),r.normal(size=len(k))*.14],1))),spin=np.zeros(len(k))),quat_z(np.tile([0,0,1.],(len(k),1)),r=r)); scatter('sporep',spore_lib(),B(np.stack([x[k],y[k]+h[k]*.4,z[k]],1)),hs,sq,np.clip(1+.25*r.normal(size=(len(k),1))+.05*r.normal(size=(len(k),3)),.4,2),seed=3)
    # grass on the far side of the line and a few blades close to the lens
    G=[]
    for n_,d0,d1,h0,h1 in((int(1300*q),70,460,60,190),(int(5200*q),460,2800,110,300),(int(70*q),-215,-95,20,60)): x,z=along(r.uniform(-2.4,6.6,n_),r.uniform(d0,d1,n_)); G.append(np.stack([x,z,r.uniform(h0,h1,n_)],1))
    G=np.concatenate(G); G=G[near(G[:,0],G[:,1],22.)]; inn=(np.abs(G[:,0])<990)&(np.abs(G[:,1])<990); yy=np.where(inn,g.at(G[:,0],G[:,1]),-14)-2; gq=quat_z(B(nz(np.stack([r.normal(size=len(G))*.18,np.ones(len(G)),r.normal(size=len(G))*.18],1))),r=r); vi=r.integers(0,14,len(G)); gp=B(np.stack([G[:,0],yy,G[:,1]],1)); scatter('grassp',grass_lib('grass',14,21,18,.0105,(.05,.85)),gp,G[:,2],gq,tint(len(G),r,(.70,.62,.55),dry=.3),vi=vi); np.savez(OUT+'/glints_row.npz',p=np.stack([G[:,0],-G[:,1],yy+G[:,2]*r.uniform(.5,1.,len(G))],1))
    for i,c in enumerate(C):
        if only is not None and i not in only: continue
        o=can(i+1,0.,True,f'can{i}',256); o.location=Vector(B(c)); o.rotation_euler=(0,0,[-.02,.03,-.03,.02,-.02][i]-.335); 
        if dew: dew_on_can(o,seed=30+i,dens=dew*.7,name=f'dw{i}')
        goods(i,c,g,r,q)
    return g
far=lambda r:F0.far(r)
def rig(i):
    """the same framing for every can; between the cans i is a fraction"""
    c=STEP*(i-2.); return c+np.array([-150.,62.,430.]),c+np.array([-52.,73.,0.])
if __name__=='__main__':
    sc=reset(); i=E('I',0.); on=[int(x) for x in os.environ['ON'].split(',')] if os.environ.get('ON') else None; build(E('Q',1.),E('DEW',1.),on); W=E('W',640); o,t=rig(i); camera(o,t,E('LENS',42.),E('F',3.2),STEP*(i-2)+np.array([-8,80,26]),W,int(round(W*9/16))); out(OUT+'/'+E('NAME','row_t')+'.exr',E('SPP',24),E('THR',0.)); log('done')
