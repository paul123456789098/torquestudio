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
GZ=None
def gz(k):
    """meshes are kept as small whole numbers, each as the step from the one before"""
    global GZ
    if GZ is None: GZ=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'goods_q.npz'))
    if k+'q' not in GZ.files: return GZ[k] if k in GZ.files else None
    q=GZ[k+'q']; t=k[-2:]
    if t=='_f': return np.cumsum(q.astype(np.int64),0).astype(np.int32)
    if t=='_c': return (q.astype(np.float32)/255)**2
    if t=='_k': return q.astype(np.float32)/255
    s=GZ[k+'s']; return ((np.cumsum(q.astype(np.int64),0)&65535)*s[1]+s[0]).astype(np.float32)
def m_goods(kind):
    """the colour is painted on the thing itself; here is only how its skin takes the light"""
    m=Mat('g_'+kind); c=m.attr('cv').outputs['Vector']; k=m.attr('k').outputs['Fac']; p=m.obj(); n1=m.noise(p,1.9,4,.62).outputs[0]; n2=m.noise(p,6.5,3,.6).outputs[0]; H_=lambda a,b:m.math('ADD',m.math('MULTIPLY',n1,a),m.math('MULTIPLY',n2,b)); two=lambda f,t,b:m.shmix(f,b,m.n('BsdfTranslucent',{0:t}))
    tint=lambda x:m.n('VectorMath',{0:c,1:x},operation='MULTIPLY').outputs[0]
    def sss(b,w,r,s): m.set(b.inputs['Subsurface Weight'],w); m.set(b.inputs['Subsurface Radius'],r); m.set(b.inputs['Subsurface Scale'],s); return b
    if kind=='bark':
        uv=m.uv(); here=os.path.dirname(os.path.abspath(__file__)); t=m.n('TexImage',{0:m.n('Mapping',{'Vector':uv,'Scale':(1,-1,1),'Location':(0,1,0)}).outputs[0]}); t.image=image(here+'/bark_c.png','sRGB'); h=m.n('TexImage',{0:m.n('Mapping',{'Vector':uv,'Scale':(1,-1,1),'Location':(0,1,0)}).outputs[0]}); h.image=image(here+'/bark_h.png'); b=m.bsdf(Base_Color=t.outputs[0],Roughness=m.mixf(n1,.46,.68),Normal=m.bump(m.math('ADD',h.outputs[0],m.math('MULTIPLY',n2,.035)),.62,.9)); return m.done(two(m.mixf(k,.0,.40),m.n('VectorMath',{0:t.outputs[0],1:(1.35,1.,.62)},operation='MULTIPLY').outputs[0],b))
    if kind=='ginger': return m.done(sss(m.bsdf(Base_Color=c,Roughness=m.mixf(k,m.mixf(n1,.44,.66),.30),Normal=m.bump(H_(.10,.035),1.,.8)),m.mixf(k,.12,.55),(1.,.58,.22),1.7))
    if kind=='hib': b=m.bsdf(Base_Color=c,Roughness=m.mixf(n1,.30,.52),Normal=m.bump(H_(.07,.02),1.,.8),Coat_Weight=.18,Coat_Roughness=.25); return m.done(two(m.math('MULTIPLY',k,.62),(.62,.016,.040,1),b))
    if kind=='husk': b=m.bsdf(Base_Color=c,Roughness=m.mixf(n1,.40,.62),Normal=m.bump(H_(.05,.02),1.,.8)); return m.done(two(.16,tint((2.4,1.9,1.4)),b))
    if kind=='bean': return m.done(m.bsdf(Base_Color=c,Roughness=m.mixf(k,m.mixf(n1,.46,.70),.38),Normal=m.bump(H_(.06,.02),1.,.8)))
    if kind=='chi': return m.done(m.bsdf(Base_Color=c,Roughness=m.mixf(n1,.58,.82),Normal=m.bump(H_(.13,.04),1.,.9)))
    if kind=='sars': return m.done(m.bsdf(Base_Color=c,Roughness=m.mixf(n1,.62,.85),Normal=m.bump(H_(.08,.03),1.,.8)))
    if kind=='twine': return m.done(two(.18,tint((1.3,1.2,1.)),m.bsdf(Base_Color=c,Roughness=.85)))
    if kind=='sorrel': b=m.bsdf(Base_Color=c,Roughness=m.mixf(n1,.30,.42),Normal=m.bump(H_(.05,.02),1.,.7),Coat_Weight=.12,Coat_Roughness=.2); return m.done(two(m.math('MULTIPLY',k,.46),tint((2.0,2.15,.75)),b))
    if kind=='petal': c2=m.n('VectorMath',{0:c,1:m.attr('c',True).outputs['Vector']},operation='MULTIPLY').outputs[0]; b=m.bsdf(Base_Color=c2,Roughness=.50); return m.done(two(m.math('MULTIPLY',k,.48),c2,b))
    if kind=='juni': return m.done(sss(m.bsdf(Base_Color=c,Roughness=m.mixf(k,.24,.62),Normal=m.bump(H_(.03,.012),1.,.7),Coat_Weight=m.mixf(k,.35,.0),Coat_Roughness=.18),.10,(1.,.4,.5),.8))
MG={}
def gm_(k):
    if k not in MG: MG[k]=m_goods(k)
    return MG[k]
def laid(name,src,mat,R,t,s=1.,tint_=1.):
    """a thing put down: turned, moved, with its own shade"""
    v=gz(src+'_v')*s@np.asarray(R).T+np.asarray(t); at={'cv':('FLOAT_VECTOR',np.clip(gz(src+'_c').astype(np.float32)*tint_,0,1))}; k=gz(src+'_k'); at['k']=('FLOAT',k.astype(np.float32) if k is not None else np.zeros(len(v))); mesh(name,B(v),gz(src+'_f'),gm_(mat),uv=gz(src+'_u'),attrs=at); return v
def turn(yaw=0.,pitch=0.,roll=0.):
    a,b,c=yaw,pitch,roll; Y=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]); X=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]]); Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]); return Y@X@Z
LD=None
def heap(name,mat,c,i,tone=(.75,1.3)):
    """what fell stays as it fell. the few things that rolled away are left out"""
    global LD
    if LD is None: LD=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'laid.npz'))
    n,s,R,t=(LD[f'{name}_{k}'] for k in 'nsRt'); r=np.random.default_rng(len(n)); m=t.mean(0) if len(n)<4 else np.median(t,0)
    for j in range(len(n)):
        if np.hypot(t[j,0]-m[0],t[j,2]-m[2])>(62 if len(n)>5 else 90): continue
        k=str(n[j]); laid(f'{name}_{j}',k,mat[k[:3]] if isinstance(mat,dict) else mat,R[j],t[j],float(s[j]),r.uniform(*tone))
def goods(i,c,g,r,q):
    """the two plants of each can, laid by its foot. every can throws its own dice, so a still of one can matches the walk past all five"""
    r=np.random.default_rng(1500+i); f=c+np.array([66.,0.,40.]); f2=c+np.array([-80.,0.,14.]); U=r.uniform
    if i==0:   # sarsaparilla root, birch bark
        R=turn(-.34,.03,.02); v0=gz('sar_v')@R.T; o=c+np.array([74.,0,28.]); t=np.array([o[0],0.,o[2]]); t[1]=np.quantile(g.at(v0[::50,0]+t[0],v0[::50,2]+t[2]),.6)+.8-np.quantile(v0[:,1],.01); laid('sar','sar','sars',R,t); laid('twi','twi','twine',R,t); heap('h0','bark',c,i,(.9,1.08))
    if i==1:   # elderflower, sorrel
        lib=coll('eldl',[mesh(f'eldo{j}',B(gz(f'eld{j}_v')),gz(f'eld{j}_f'),gm_('petal'),attrs={'cv':('FLOAT_VECTOR',gz(f'eld{j}_c').astype(np.float32)),'k':('FLOAT',gz(f'eld{j}_k').astype(np.float32))}) for j in range(5)]); st=simple('elds',(.16,.24,.055),.5,.2,inst=False); P=[];Q=[];b=Bag()
        for h_ in range(5):
            o=f+np.array([-11+h_*7.+r.normal()*2.,0,-54+r.normal()*7+(h_%2)*9]); o[1]=float(g.at(o[0],o[2]))+4; top=o+np.array([r.normal()*7+1,17+r.normal()*4,r.normal()*7]); v,fa=tube(curve([o,(o+top)/2+[2,0,1],top],22),np.linspace(1.45,1.0,22)*(1+.04*np.sin(np.arange(22)*1.1)),12); b.add(v,fa); lean=nz(np.array([[r.normal()*.22,1.,r.normal()*.22+.12]]))[0]
            for u in range(5):
                a=u/5*6.28+r.normal()*.2; e=top+np.array([math.cos(a)*U(9,14),U(6,9),math.sin(a)*U(9,14)])*(1. if u else .8); v,fa=tube(curve([top,(top+e)/2+[0,-.8,0],e],12),np.linspace(.68,.42,12),8); b.add(v,fa)
                for w_ in range(5):
                    a2=w_/5*6.28+r.normal()*.3; e2=e+np.array([math.cos(a2)*3.6,2.6+r.normal()*.3,math.sin(a2)*3.6])*U(.8,1.1); v,fa=tube(curve([e,(e+e2)/2+[0,-.25,0],e2],7),np.linspace(.34,.24,7),6); b.add(v,fa)
                    for x_ in range(5): a3=x_/5*6.28+r.normal()*.4; p=e2+np.array([math.cos(a3)*U(1.2,2.6),1.6+r.normal()*.45,math.sin(a3)*U(1.2,2.6)]); v,fa=tube(np.array([e2,(e2+p)/2+[0,-.1,0],p]),np.array([.17,.14,.12]),5); b.add(v,fa); P.append(p); Q.append(nz((np.array([math.cos(a3)*.42,1.,math.sin(a3)*.42])+lean*.4+r.normal(size=3)*.20)[None])[0])
        b.obj('eldst',st); P=np.array(P); Q=np.array(Q); scatter('eldp',lib,B(P),U(2.2,2.95,len(P)),qmul(quat_z(B(Q),spin=np.zeros(len(P))),quat_z(np.tile([0,0,1.],(len(P),1)),r=r)),np.clip(np.ones((len(P),3))*(1+.07*r.normal(size=(len(P),1))),.7,1.08),seed=2)
        dp=[];dn=[]
        for j in range(8):
            a=(-2.75,-2.2,-1.75,-1.1,-.55,-.1,2.7,.35)[j]+r.normal()*.12; L=U(44,66); R=turn(-a,0,0)*L; o=f2+np.array([r.normal()*7,0,r.normal()*6]); R0=R/L; v0=gz(f'sor{j}_v')*L@R0.T; t=np.array([o[0],float(g.at(o[0],o[2]))+1.5-np.quantile(v0[:,1],.004)-6.,o[2]]); laid(f'sor{j}',f'sor{j}','sorrel',R0,t,L,U(.85,1.15)); dp.append(gz(f'sor{j}_dp')*L@R0.T+t); dn.append(gz(f'sor{j}_dn')@R0.T)
        dp=np.concatenate(dp); dn=np.concatenate(dn); k=r.random(len(dp))<.62; dp,dn=dp[k],dn[k]; sz=np.minimum(.20*(1-r.random(len(dp))*.97)**(-1/1.7),1.25); scatter('sordew',drops_lib('sd',5,4,60,0.,1.1),B(dp+dn*sz[:,None]*.25),sz,quat_z(B(dn),r=r),seed=12)
    if i==2:   # hibiscus calyx, ginger
        heap('h2r','hib',c,i,(1.2,2.2)); heap('h2l','ginger',c,i,(.92,1.08))
    if i==3:   # roasted chicory root, cocoa husk
        heap('h3r','chi',c,i,(.85,1.45)); heap('h3l',{'bea':'bean','hus':'husk'},c,i,(.9,1.6))
    if i==4:   # juniper, meadowsweet
        nd=simple('need',(.075,.135,.050),.42,0,.3,.2,inst=False); b=Bag()
        for j in range(5):
            a=(-.25,.22,2.75,3.3,-.7)[j]+r.normal()*.1; d=np.array([math.cos(a),.16,math.sin(a)*.8]); o=f+np.array([(-14,-10,10,14,0)[j]+r.normal()*4,0,-8+r.normal()*7]); o[1]=float(g.at(o[0],o[2]))+4; P=curve([o,o+d*20+[0,6,0],o+d*44+[0,6,0],o+d*62+[0,3,0]],60); v,fa=tube(P,np.linspace(1.3,.5,60)*(1+.10*r.normal(size=60)),8); b.add(v,fa); T=nz(np.gradient(P,axis=0))
            for k in range(1,60):
                e0=nz((r.normal(size=3))[None])[0]
                for w_ in range(3): e=nz((e0-T[k]*(e0@T[k]))[None])[0]; e=e*math.cos(w_*2.094)+np.cross(T[k],e)*math.sin(w_*2.094); h_=nz((e+T[k]*U(.45,.8))[None])[0]*U(7,11.5); s_=np.cross(h_,T[k]); s_=s_/np.linalg.norm(s_)*.62; up=np.cross(s_,h_); up=up/np.linalg.norm(up)*.22; b.add(np.array([P[k]-s_*.7,P[k]+up*.1,P[k]+s_*.7,P[k]+h_*.55-s_-up,P[k]+h_*.55,P[k]+h_*.55+s_-up,P[k]+h_,P[k]+h_+T[k]*.01,P[k]+h_+T[k]*.02]),np.array([[0,1,4,3],[1,2,5,4],[3,4,7,6],[4,5,8,7]]))
        b.obj('junn',nd)
        heap('h4r','juni',c,i,(.7,1.5))
        lib=coll('meadl',[mesh(f'mb{j}',B(gz(f'mea{j}_v')),gz(f'mea{j}_f'),gm_('petal'),attrs={'cv':('FLOAT_VECTOR',gz(f'mea{j}_c').astype(np.float32)),'k':('FLOAT',gz(f'mea{j}_k').astype(np.float32))}) for j in range(4)]); st=simple('meads',(.14,.20,.06),.5,inst=False); P=[];Q=[];V_=[]; b=Bag()
        for j in range(6):
            o=f2+np.array([r.normal()*9-13,0,r.normal()*10]); o[1]=float(g.at(o[0],o[2]))+4; a=U(-2.7,-.9); d=np.array([math.cos(a)*.8,.52,math.sin(a)*.6]); L=U(34,52); top=o+d*L; v,fa=tube(curve([o,(o+top)/2+[0,-3,0],top],20),np.linspace(1.25,.75,20),9); b.add(v,fa)
            for u in range(24):
                e=top+nz(np.array([[r.normal(),U(-.2,1.2),r.normal()]]))[0]*U(5,17); v,fa=tube(curve([top+(e-top)*.1,(top+e)/2+[0,.9,0],e],8),np.linspace(.36,.18,8),5); b.add(v,fa); m_=int(r.integers(7,15)); p=e+r.normal(size=(m_,3))*2.3
                for x_ in p: v,fa=tube(np.array([e,(e+x_)/2+[0,-.15,0],x_]),np.array([.13,.11,.09]),4); b.add(v,fa)
                P.append(p); Q.append(nz(p-top+[0,3.,0]+r.normal(size=(m_,3))*2.)); V_.append(np.where(r.random(m_)<.42,r.integers(0,2,m_),r.integers(2,4,m_)))
        b.obj('meadst',st); P=np.concatenate(P); Q=np.concatenate(Q); V_=np.concatenate(V_); sz=np.where(V_<2,U(.62,1.05,len(P)),U(1.15,1.6,len(P))); scatter('meadp',lib,B(P),sz,qmul(quat_z(B(Q),spin=np.zeros(len(P))),quat_z(np.tile([0,0,1.],(len(P),1)),r=r)),np.clip(np.ones((len(P),3))*(1+.08*r.normal(size=(len(P),1))),.7,1.08),vi=V_,seed=6)
HEAPS=[(i,x,z,hh) for i,x,z,hh in((0,-78,26,3.),(0,74,28,2.),(1,-78,16,0.),(1,68,42,0.),(2,-78,26,2.),(2,68,42,3.),(3,-78,26,9.),(3,68,42,5.),(4,-80,16,0.),(4,68,42,11.))]
def H_(X,Z,H):
    D_=np.min([np.hypot(X-c[0],Z-c[2]) for c in C],0); u=sum(hh*np.exp(-((X-C[i][0]-x)**2+(Z-C[i][2]-z)**2)/(2*22.**2)) for i,x,z,hh in HEAPS); return H*.8*sm(24,80,D_)-1.0*sm(60,24,D_)+u
def build(q=1.,dew=1.,only=None):
    MG.clear(); r=np.random.default_rng(15); F0.SUN=SUNR; F0.FOG=np.array([.250,.186,.112]); F0.FOGD=7500.; F0.WARM=(1.,.56,.24); os.environ.setdefault('H1','3.'); os.environ.setdefault('H2','.80'); os.environ.setdefault('H3','.34'); w=F0.world(); far(r); D.objects['treesp'].visible_shadow=False; sun(SUNR,E('RSUN',14.),1.4,(1.,.66,.36)); area((520,420,760),(150,60,-200),(700,460),E('RCARD',2.2e6),(1.,.90,.78))
    K=np.array(C); near=lambda x,z,s:np.min([np.hypot(x-c[0],z-c[2]) for c in C],0)>29+np.asarray(s)*.8
    g=Ground(1000,1500,6,H_); so=m_soil('soilI',.7); st=m_stone(); big=dress(clods('clA',9,5,100),so); mid=dress(clods('clB',12,4,160),so); fine=dress(clods('clC',10,2,260),so); peb=dress(clods('pb',7,4,300,'stone'),st); fl=dress(clods('fl',6,3,700,'flake'),so); M=None
    def lay(name,c,n,lo,hi,pw,col,emb,lift=False):
        t=r.uniform(-1.7,5.4,n); d=r.uniform(-360,560,n); x,z=along(t,d); u=r.random(n); q_=(lo**(1-pw)+u*(hi**(1-pw)-lo**(1-pw)))**(1/(1-pw)); k=near(x,z,q_); x,z,q_=x[k],z[k],q_[k]; y=g.at(x,z)+q_*r.uniform(*emb,len(x)); cc=np.clip(np.asarray(col)[r.integers(0,len(col),len(x))]*(1+.14*r.normal(size=(len(x),1))),.003,1); scatter(name,c,B(np.stack([x,y,z],1)),q_,rquat(len(x),r),cc,seed=int(r.integers(1e6)))
    lay('cl0',big,int(900*q),4.5,14,2.2,np.concatenate([HUM,CLAY]),(-.6,.0)); lay('cl1',mid,int(26000*q),1.2,4.5,2.3,np.concatenate([HUM,HUM,CLAY]),(-.35,.35)); lay('cl2',mid,int(110000*q),.5,1.4,2.3,np.concatenate([HUM,HUM,CLAY]),(-.1,.6)); lay('fl',fl,int(5200*q),.9,5.5,2.0,np.concatenate([CLAY,HUM,[(.16,.10,.05)]]),(.1,.8)); g.base(m_soil('soilB',.62,False))
    # moss everywhere but where the goods lie
    n=int(330000*q); x,z=along(r.uniform(-1.6,5.2,n),r.uniform(-330,520,n)); e=.52+.85*fbm(np.stack([x,0*x,z],1),.0085,4,.55,2.1,21)+.25*fbm(np.stack([x,0*x,z],1),.05,3,.6,2.1,22); bare=np.max([np.exp(-((x-C[i][0]-hx)**2/1500+(z-C[i][2]-hz-8)**2/2300)) for i,hx,hz,_ in HEAPS],0); e=e-1.15*bare; k=(e>.18)&near(x,z,0.); x,z,e=x[k],z[k],e[k]; h=(3.4+6.5*sm(.15,.8,e))*r.uniform(.7,1.25,len(x)); y=g.at(x,z)+5.*sm(.18,.8,e)+2.4*fbm(np.stack([x,0*x,z],1),.08,3,.5,2.1,44)-1.; nr=nz(np.stack([r.normal(size=len(x))*.24,np.ones(len(x)),r.normal(size=len(x))*.24],1)); T=np.array([1,1,1])*(1+.22*r.normal(size=(len(x),1))); T*=np.stack([1+.5*sm(.5,.15,e),1+.1*sm(.5,.15,e),np.ones(len(x))],1); T*=(1+.4*fbm(np.stack([x,0*x,z],1),.02,3,.5,2.1,55))[:,None]; scatter('mossp',moss_lib(),B(np.stack([x,y,z],1)),h,qmul(quat_z(B(nr),spin=np.zeros(len(x))),quat_z(np.tile([0,0,1.],(len(x),1)),r=r)),np.clip(T,.25,2.4),seed=9); log('moss',len(x)); w_=r.random(len(x))<.22; scatter('mossdew',drops_lib('md',5,4,40,0.,1.1),B(np.stack([x[w_],y[w_]+h[w_]*.98,z[w_]],1)),r.uniform(.14,.6,w_.sum())**1.25,seed=10)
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
    # sky between branches hangs over the last can. only its lid sees it, so that the lid answers like metal when the camera looks straight down
    c=C[4]; h=E('AH',620.); m=Mat('above'); s=m.n('SeparateXYZ',{0:m.pos()}); x=m.math('DIVIDE',m.math('SUBTRACT',s.outputs[0],float(c[0])),h); y=m.math('DIVIDE',m.math('ADD',s.outputs[1],float(c[2])),h); v=m.n('CombineXYZ',{0:x,1:y,2:1.}).outputs[0]; k=m.math('ADD',m.math('ADD',m.math('MULTIPLY',x,-1.7),m.math('MULTIPLY',y,1.1)),m.math('ADD',m.math('MULTIPLY',m.noise(v,2.6,3,.5,.4).outputs[0],1.5),m.math('MULTIPLY',m.noise(v,7.,4,.55).outputs[0],.30))); m=m.done(m.n('Emission',{0:m.mix(m.ramp(k,E('G0',.52),E('G1',1.22)),(.040,.050,.028,1),(.60,.64,.70,1)),1:E('ASTR',1.)}))
    o=mesh('above',B(np.array([[-700,150+h,-700],[700,150+h,-700],[700,150+h,700],[-700,150+h,700]],float)+[c[0],0,c[2]]),np.array([[0,1,2,3]]),m,smooth=False)
    for n_ in('camera','diffuse','transmission','volume_scatter','shadow'): setattr(o,'visible_'+n_,False)
    sees=D.collections.new('lidsees'); [sees.objects.link(D.objects[f'can4_{n_}']) for n_ in('panel','tab','seam','ring')]; o.light_linking.receiver_collection=sees
    return g
far=lambda r:F0.far(r)
def rig(i):
    """the same framing for every can; between the cans i is a fraction"""
    c=STEP*(i-2.); return c+np.array([-150.,62.,430.]),c+np.array([-52.,73.,0.])
if __name__=='__main__':
    sc=reset(); i=E('I',0.); on=[int(x) for x in os.environ['ON'].split(',')] if os.environ.get('ON') else None; build(E('Q',1.),E('DEW',1.),on); W=E('W',640); o,t=rig(i); camera(o,t,E('LENS',42.),E('F',3.2),STEP*(i-2)+np.array([-8,80,26]),W,int(round(W*9/16))); out(OUT+'/'+E('NAME','row_t')+'.exr',E('SPP',24),E('THR',0.)); log('done')
