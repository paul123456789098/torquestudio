# what is packed inside each of the five cans: real geometry dropped piece by piece into a half cylinder, then rendered to relief maps
from common import *
from patch import gn
FL=int(os.environ.get('FL','1')); RES=int(os.environ.get('RES','1024')); SPP=int(os.environ.get('SPP','24')); ONLY=os.environ.get('ONLY','alb,nrm,hgt,sky,dir').split(',')
W,Ht,CS=58.0,142.0,.4; R0=28.35
sc=reset(); raw(sc); rng=np.random.default_rng(100+FL)
nx,ny=int(W/CS),int(Ht/CS); X1=(np.arange(nx)+.5)*CS-W/2; BED=-np.sqrt(np.maximum(0,R0**2-X1**2)); HF=np.tile(np.maximum(BED,-15.5),(ny,1)); VAR={}; INST={}
def cell(x,y): return np.clip(((y)/CS).astype(int),0,ny-1),np.clip(((x+W/2)/CS).astype(int),0,nx-1)
def mix(a,b,t): t=np.asarray(t)[...,None]; return np.asarray(a)*(1-t)+np.asarray(b)*t
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def add(name,v,f,c,kind='m'):
    """register a variant: vertices, faces, linear colour per vertex"""
    v=np.asarray(v,np.float32); o=mesh_obj(f'{name}_{len(VAR.get(name,[])):02d}',v,f); attr(o,'vc',np.clip(c,0,1)*.45/dict(umbel=.84,spray=.80,ginger=.70).get(name,.45),'FLOAT_VECTOR'); bpy.context.scene.collection.objects.unlink(o)
    VAR.setdefault(name,[]).append((o,v)); INST.setdefault(name,[])
def rot(e): return np.array(__import__('mathutils').Euler(e).to_matrix(),np.float32)
def drop(name,n,scale=(.9,1.1),tilt=.35,tint=(.85,1.12),q=88,tries=7,ymin=1.5,ymax=135,zmax=3.5,xr=27.6,spin=None,flip=.0,lift=0.,out=.03):
    global HF; ok=0
    for i in range(n):
        vi=rng.integers(len(VAR[name])); v=VAR[name][vi][1]; s=rng.uniform(*scale); e=(rng.normal()*tilt+(math.pi if rng.random()<flip else 0),rng.normal()*tilt,rng.uniform(0,6.283) if spin is None else rng.normal(*spin)); p=v*s@rot(e).T
        sub=p[::max(1,len(p)//500)]; best=None; lo,hi=p.min(0),p.max(0)
        for t in range(tries):
            if hi[0]-lo[0]>2*xr: break
            x=rng.uniform(-xr-lo[0],xr-hi[0]); y=rng.uniform(ymin-lo[1],ymax-hi[1]) if ymax-hi[1]>ymin-lo[1] else 0; cy,cx=cell(sub[:,0]+x,sub[:,1]+y); dz=np.percentile(HF[cy,cx]-sub[:,2],q)+lift; top=dz+hi[2]
            w=sub[:,2]+dz; r=np.hypot(sub[:,0]+x,np.minimum(w,0)); 
            if (r>R0).mean()>out: continue
            if best is None or top<best[0]: best=(top,x,y,dz)
        if best is None or best[0]>zmax: continue
        _,x,y,dz=best; cy,cx=cell(p[:,0]+x,p[:,1]+y); np.maximum.at(HF,(cy,cx),p[:,2]+dz); INST[name].append((vi,(x,y,dz),s,e,rng.uniform(*tint)*(1+.05*rng.normal(size=3)))); ok+=1
    log(name,'placed',ok,'of',n,'mean height',round(float(HF[8:330].mean()),2))
# ── shapes
def patchgrid(nu,nv): return grid(nu,nv)
def leaf(L,wf,nu=61,nv=33,fold=.25,bend=.2,rip=(.5,5),lobe=0,seed=0,col=((.10,.21,.035),(.23,.36,.09)),rib=(.42,.12,.10),sec=6,noise_=.5):
    r=np.random.default_rng(seed); s=np.linspace(0,1,nu); t=np.linspace(-1,1,nv); S,T=np.meshgrid(s,t,indexing='ij'); w=wf(S); x=T*w; y=S*L-lobe*np.exp(-S/.10)*np.abs(T)**1.6; ph=r.uniform(0,6.28,4)
    z=fold*np.abs(x)+bend*L*(S-.5)**2*r.choice([-1,1])*1.6+rip[0]*np.abs(T)**2*np.sin(S*rip[1]*6.28+ph[0]+T*1.3)+.25*np.sin(S*9+ph[1])*np.sin(T*3+ph[2])
    d=S*L-np.abs(x)*1.05; k=(d/sec); vein=np.exp(-(np.abs(k-np.round(k))*sec/.28)**2)*sm(0,.5,w); mid=np.exp(-(np.abs(x)/(.42*(1-.7*S)))**2); z=z+.22*vein*-1+.10*np.cos(k*6.283)+(-.35)*mid
    v=np.stack([x,y-L/2,z],-1).reshape(-1,3); n1=fbm3(v,.12,4,.55,2,seed).reshape(nu,nv); n2=fbm3(v,1.1,3,.6,2,seed+5).reshape(nu,nv); c=mix(col[0],col[1],np.clip(.42+n1*.9+.25*n2,0,1)); c=mix(c,np.array(col[1])*1.35,vein*.45); c=mix(c,rib,mid*.85); e=sm(.86,1,np.abs(T)); c=mix(c,np.array(col[0])*.8,e*.4)
    v+=noise_*np.stack([n1*0,n1*0,n1],-1).reshape(-1,3); return v,patchgrid(nu,nv),c.reshape(-1,3)
def tube(path,rad,col,sides=8,groove=0,seed=0):
    path=np.asarray(path,np.float32); t=np.gradient(path,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; up=np.array([.13,.21,.97]); a=np.cross(t,up); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(t,a); th=np.arange(sides)/sides*2*np.pi; m=len(path); rr=np.asarray(rad)[:,None]*np.ones(sides)
    if groove: 
        q=np.stack([np.cos(th)[None]*3+0*rr,np.sin(th)[None]*3+0*rr,np.arange(m)[:,None]*.10+0*rr],-1).reshape(-1,3); n=fbm3(q,.8,4,.6,2,seed).reshape(m,sides); rr=rr*(1+groove*n)
    v=((np.cos(th)[None,:,None]*a[:,None]+np.sin(th)[None,:,None]*b[:,None])*rr[...,None]+path[:,None]).reshape(-1,3); I,J=np.meshgrid(np.arange(m-1),np.arange(sides),indexing='ij'); I=I.ravel();J=J.ravel();J2=(J+1)%sides; f=np.stack([I*sides+J,I*sides+J2,(I+1)*sides+J2,(I+1)*sides+J],1)
    c=np.tile(np.asarray(col,np.float32),(len(v),1)) if np.ndim(col)==1 else np.repeat(np.asarray(col),sides,0)
    if groove: c=c*np.clip(1+1.6*n.reshape(-1,1),.35,2.0)
    return v,f,c
class Bag:
    def __init__(s): s.v=[];s.f=[];s.c=[];s.o=0
    def put(s,v,f,c,m=None,p=(0,0,0),k=1):
        v=np.asarray(v)*k; v=v@m.T if m is not None else v; v=v+np.asarray(p); f=np.asarray(f); f=f if f.shape[1]==3 else np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]],0); s.v.append(v);s.f.append(f+s.o);s.c.append(c);s.o+=len(v)
    def out(s): return np.concatenate(s.v),np.concatenate(s.f),np.concatenate(s.c)
def frame(n,spin=0):
    n=np.asarray(n,float); n/=np.linalg.norm(n); a=np.cross(n,[.3,.9,.2]); a/=np.linalg.norm(a); b=np.cross(n,a); c,s=math.cos(spin),math.sin(spin); return np.stack([a*c+b*s,-a*s+b*c,n],1)
def floret(np_,r,cup,col,anth,ns,fl,seed,cen=(.55,.62,.25),pw=.40,an=.12):
    g=Bag(); q=np.random.default_rng(seed)
    for i in range(np_):
        a=i/np_*6.283+q.normal()*.06; nu,nv=9,7; s=np.linspace(0,1,nu); t=np.linspace(-1,1,nv); S,T=np.meshgrid(s,t,indexing='ij'); rr=r*(1+.08*q.normal()); w=rr*pw*np.sqrt(np.maximum(0,1-(2*S**.72-1)**2))+.10*r; X=.10*r+S*rr; Y=T*w; Z=cup*r*S**1.6+.16*r*T**2*(1-S*.4)+.05*r*np.sin(S*5+q.random()*6)
        v=np.stack([X*np.cos(a)-Y*np.sin(a),X*np.sin(a)+Y*np.cos(a),Z],-1).reshape(-1,3); c=mix(np.array(col)*.86,col,sm(.05,.5,S)).reshape(-1,3)*(1+.05*q.normal()); g.put(v,grid(nu,nv),c)
    vv,ff=ico(1); g.put(vv*r*.17+[0,0,.04*r],ff,np.tile(cen,(len(vv),1)))
    for i in range(ns):
        a=i/ns*6.283+q.normal()*.12+.3; h=fl*r*q.uniform(.75,1.1); sp=q.uniform(.35,.95); P=[(math.cos(a)*r*(.12+sp*k*.62),math.sin(a)*r*(.12+sp*k*.62),h*(k**.8)) for k in np.linspace(0,1,5)]; v,f,c=tube(P,[.028*r]*5,np.array(col)*.95,4); g.put(v,f,c); g.put(vv*r*an*np.array([1.25,.9,.8]),ff,np.tile(anth,(len(vv),1)),p=P[-1])
    return g.out()
# ── five recipes
if FL==1:   # sarsaparilla root and sweet birch bark
    for k in range(4):   # curls of bark: dark outside with pale lenticels, cinnamon inside
        r=np.random.default_rng(k+3); L=r.uniform(24,42); turns=r.uniform(.62,1.35); nu,nv=170,110; s=np.linspace(-.5,.5,nu); t=np.linspace(0,1,nv); S,T=np.meshgrid(s,t,indexing='ij'); base=r.uniform(4.2,6.6); th=T*turns*6.283; rad=base*(1-.30*T); y=S*L*(1+.05*np.sin(T*7+k))+.8*np.sin(T*9)*np.sign(S)*np.abs(S)**3*4; G=Bag()
        q=np.stack([rad*np.sin(th),y,-rad*np.cos(th)],-1); n=fbm3(np.stack([S*L,T*turns*base*6.28,S*0+k*9],-1).reshape(-1,3),.35,5,.55,2,k).reshape(nu,nv); q=q*(1+.03*n[...,None])
        arc=T*turns*base*6.28; ln=np.zeros((nu,nv)); 
        for j in range(70): yy,aa,l_,w_=r.uniform(-L/2,L/2),r.uniform(0,arc.max()),r.uniform(1.2,5),r.uniform(.16,.34); ln=np.maximum(ln,np.exp(-((S*L-yy)/w_)**2)*sm(1.0,.75,np.abs(arc-aa)/l_*1.0))
        out=mix((.046,.022,.013),(.112,.058,.036),np.clip(.5+n,0,1)); out=mix(out,(.46,.36,.27),ln*.95); nrm=np.stack([np.sin(th),0*th,-np.cos(th)],-1); G.put((q+nrm*(.35+.18*ln[...,None])).reshape(-1,3),grid(nu,nv),out.reshape(-1,3))
        n2=fbm3(np.stack([S*L*.35,arc*2.2,S*0+k*5],-1).reshape(-1,3),.9,5,.6,2,k+40).reshape(nu,nv); inn=mix((.36,.150,.062),(.60,.31,.155),np.clip(.5+n2*1.2,0,1)); G.put((q-nrm*.35+nrm*n2[...,None]*.12).reshape(-1,3),grid(nu,nv)[:,::-1],inn.reshape(-1,3)); add('bark',*G.out())
    def root(seed,L,rad,amp):
        r=np.random.default_rng(seed); m=int(L/.45); a=0; da=0; x=y=0; P=[]; z=0
        for i in range(m): da=da*.93+r.normal()*amp; a=a*.97+da; x+=math.cos(a)*.45; y+=math.sin(a)*.45; P.append((x,y,1.2*math.sin(i*.07+seed)))
        P=np.array(P); P-=P.mean(0); t=np.linspace(0,1,m); rr=rad*(1-.35*t)*(1+.10*np.sin(t*40+seed)); G=Bag(); G.put(*tube(P,rr,(.150,.060,.027),16,groove=.42,seed=seed))
        for k in range(int(L/3.2)):
            i=r.integers(4,m-4); b=r.uniform(0,6.28); p=P[i]; Q=[p]; d=np.array([math.cos(b),math.sin(b),r.normal()*.5]); 
            for j in range(r.integers(8,26)): d+=r.normal(size=3)*.22; d/=np.linalg.norm(d); Q.append(Q[-1]+d*.4)
            G.put(*tube(Q,np.linspace(.24,.08,len(Q)),(.21,.10,.05),5))
        return G.out()
    for k in range(14): add('root',*root(k+20,rng.uniform(40,86),rng.uniform(.75,1.75),.020+.012*(k%3)))
    drop('root',90,scale=(.7,1.1),tilt=.10,q=78,zmax=-5,out=.12,tries=9); drop('bark',9,tilt=.35,q=80,zmax=1.0,tries=18,flip=.35,out=.08); drop('root',49,scale=(.6,1.05),tilt=.12,q=76,zmax=1.0,out=.1,tries=12); drop('bark',8,scale=(.75,1.0),tilt=.35,q=78,zmax=4.4,tries=20,flip=.35,out=.06); drop('root',38,scale=(.55,.95),tilt=.10,q=74,zmax=3.4,out=.08,tries=16)
if FL==2:   # elderflower and sorrel
    def wf(s): return 12.2*np.sin(np.pi*np.clip(s*.90+.10,0,1)**.62)**.78*(1-.18*s)+.05
    for k in range(6): add('leaf',*leaf(rng.uniform(36,50),lambda s,q=rng.uniform(.8,1.15):wf(s)*q,seed=k,lobe=13,fold=.16,rip=(1.5,2.3),bend=.12,col=((.050,.140,.012),(.165,.30,.040)),rib=(.30,.105,.050)))
    F=[floret(5,2.75,.20,(.88,.76,.40),(.84,.50,.05),5,.85,k,cen=(.52,.60,.16)) for k in range(5)]
    for k in range(4):
        r=np.random.default_rng(k+70); G=Bag(); n=120; hub=np.array([0,0,-13.])
        for i in range(n):
            a=i*2.39996; q=math.sqrt((i+.5)/n); rad=17.5*q*(1+.08*r.normal()); p=np.array([math.cos(a)*rad,math.sin(a)*rad*.92,3.4*(1-q*q)+r.normal()*.55]); nn=np.array([p[0]*.022,p[1]*.022,1])+r.normal(size=3)*.20; v,f,c=F[r.integers(5)]; G.put(v,f,c*r.uniform(.9,1.06),frame(nn,r.uniform(0,6.28)),p,r.uniform(.85,1.12))
            j=np.array([math.cos(round(a/1.2566)*1.2566),math.sin(round(a/1.2566)*1.2566),0])*8*q+[0,0,-6]; G.put(*tube([p-[0,0,.2],(p+j)/2+r.normal(size=3)*.3,j],[.16,.2,.26],(.33,.43,.13),5))
        for m in range(5): G.put(*tube([np.array([math.cos(m*1.2566),math.sin(m*1.2566),0])*8+[0,0,-6],np.array([math.cos(m*1.2566),math.sin(m*1.2566),0])*4+[0,0,-9.5],hub],[.35,.45,.55],(.28,.38,.11),6))
        v,f,c=G.out(); add('umbel',v,f,c)
    drop('leaf',49,scale=(.7,1.05),tilt=.22,q=70,zmax=-6.0,flip=.2,out=.10); drop('umbel',12,scale=(.70,.98),tilt=.28,q=88,zmax=2.0,tries=30,out=.16); drop('leaf',10,scale=(.5,.78),tilt=.28,q=80,zmax=1.6,tries=26,out=.08); drop('umbel',18,scale=(.42,.78),tilt=.34,q=88,zmax=5.0,tries=34,out=.12); drop('leaf',7,scale=(.40,.60),tilt=.28,q=84,zmax=5.6,tries=26,out=.05)
if FL==3:   # roselle calyces and ginger
    for k in range(5):
        r=np.random.default_rng(k+5); G=Bag(); L=r.uniform(21,26); R=r.uniform(8.0,9.6); op=r.uniform(-.10,.30)
        for i in range(5):
            a=i*1.2566+r.normal()*.05; nu,nv=54,25; S,T=np.meshgrid(np.linspace(0,1,nu),np.linspace(-1,1,nv),indexing='ij'); rr=R*(np.sin(np.clip(S*2.05+.16,0,3.0))**.72)*(1-.30*S)+op*L*S**2.4*.7+1.2; hw=np.where(S<.46,.66,.66*np.clip(1-(S-.46)/.54,0,1)**.60+.012); ph=T*hw; bulge=.55*np.cos(T*1.5)*sm(0,.3,S)*(1-S*.5); edge=np.exp(-((1-np.abs(T))*hw*rr/.55)**2)*.45*sm(.02,.2,S); mid=np.exp(-(T*hw*rr/.5)**2)*.5
            n=fbm3(np.stack([S*L,T*6,S*0+i*7+k*31],-1).reshape(-1,3),.35,5,.55,2,k*9+i).reshape(nu,nv); n2=fbm3(np.stack([S*L*.4,T*22,S*0+i*3+k],-1).reshape(-1,3),.8,4,.6,2,k*5+i).reshape(nu,nv); rad=rr+bulge+edge+mid+n*.9+n2*.16; tw=.12*S+.1*n
            v=np.stack([rad*np.cos(a+ph+tw),rad*np.sin(a+ph+tw),S*L+(np.abs(T)**2)*-.0],-1).reshape(-1,3); c=mix((.115,.002,.010),(.335,.008,.026),np.clip(.45+n*1.1+.35*mid+.5*n2,0,1)); c=mix(c,(.50,.055,.055),sm(.12,.0,S)*.7); G.put(v-[0,0,L/2],grid(nu,nv),c.reshape(-1,3))
        for i in range(9): a=i*.698; P=[(math.cos(a)*R*(.3+.5*q),math.sin(a)*R*(.3+.5*q),-1.8+5.2*q**1.4-L/2) for q in np.linspace(0,1,8)]; G.put(*tube(P,np.linspace(1.0,.15,8),(.24,.020,.025),7))
        G.put(*tube([(0,0,-L/2+1),(0,.4,-L/2-3),(.6,.9,-L/2-7)],[1.5,1.2,1.25],(.20,.05,.03),10)); add('calyx',*G.out())
    for k in range(5):  # cut rounds of ginger
        r=np.random.default_rng(k+50); nt,nr=150,40; th=np.arange(nt)/nt*2*np.pi; R=r.uniform(8.5,12)*(1+.16*np.sin(th*2+r.random()*6)+.09*np.sin(th*3+r.random()*6)+.03*np.sin(th*7)); G=Bag(); q=np.linspace(0,1,nr); Q,TH=np.meshgrid(q,th,indexing='ij'); X=Q*R*np.cos(TH);Y=Q*R*np.sin(TH); P=np.stack([X,Y,X*0+k*9],-1).reshape(-1,3); fb=fbm3(P,2.6,4,.65,2,k).reshape(nr,nt); lo=fbm3(P,.22,3,.5,2,k+9).reshape(nr,nt); ring=np.exp(-((Q-.80)/.025)**2); dots=np.clip(fbm3(P,1.5,2,.5,2,k+3).reshape(nr,nt)-.22,0,1)*3.4
        c=mix((.70,.50,.155),(.86,.71,.33),np.clip(.5+.6*lo+.5*fb,0,1)); c=mix(c,(.50,.33,.10),np.clip(ring*.6+dots*.6,0,1)); c=mix(c,(.40,.25,.10),sm(.95,1,Q)); h=2.0; Z=h+.10*fb+.10*dots-.12*ring+.25*lo; i,j=np.meshgrid(np.arange(nr-1),np.arange(nt),indexing='ij'); i=i.ravel();j=j.ravel(); f=np.stack([i*nt+j,(i+1)*nt+j,(i+1)*nt+(j+1)%nt,i*nt+(j+1)%nt],1)
        G.put(np.stack([X,Y,Z],-1).reshape(-1,3),f,c.reshape(-1,3)); G.put(np.stack([X,Y,-Z],-1).reshape(-1,3),f[:,::-1],c.reshape(-1,3)); z=np.linspace(-h,h,12); ZZ,TT=np.meshgrid(z,th,indexing='ij'); RR=np.broadcast_to(R,(12,nt))*(1+.028*np.cos(ZZ/h*1.5)); P=np.stack([RR*np.cos(TT),RR*np.sin(TT),ZZ],-1).reshape(-1,3); s=fbm3(P,.8,4,.6,2,k+20); P=P*(1+.012*s[:,None]*[1,1,0]); i,j=np.meshgrid(np.arange(11),np.arange(nt),indexing='ij'); i=i.ravel();j=j.ravel(); G.put(P,np.stack([i*nt+j,i*nt+(j+1)%nt,(i+1)*nt+(j+1)%nt,(i+1)*nt+j],1),mix((.30,.17,.070),(.56,.38,.185),np.clip(.5+s,0,1))); add('ginger',*G.out())
    drop('calyx',67,scale=(.7,.95),tilt=1.3,q=66,zmax=-1.0,out=.16,tries=12); drop('ginger',10,scale=(.75,1.0),tilt=.45,q=82,zmax=2.2,tries=22,out=.05); drop('calyx',52,scale=(.62,.92),tilt=1.3,q=66,zmax=4.4,tries=30,out=.10); drop('ginger',7,scale=(.55,.8),tilt=.4,q=82,zmax=4.8,tries=26); drop('calyx',34,scale=(.5,.75),tilt=1.3,q=68,zmax=5.2,tries=30,out=.08)
if FL==4:   # roasted chicory and cocoa husk
    for k in range(9):
        r=np.random.default_rng(k+8); v,f=ico(5); pl=r.normal(size=(9,3)); pl/=np.linalg.norm(pl,axis=1,keepdims=True); h=r.uniform(.60,.95,9); d=v@pl.T; rad=np.minimum(np.min(np.where(d>.05,h/np.maximum(d,.05),9),axis=1),1.1); n=fbm3(v,3.2,5,.6,2.1,k); po=np.clip(fbm3(v,7,3,.6,2,k+30)-.10,0,1); v2=v*(rad*(1+.09*n)-.30*po)[:,None]*r.uniform(.75,1.2,3)*3.3; c=mix((.040,.017,.008),(.155,.072,.030),np.clip(.45+.9*n-1.6*po,0,1)); add('nib',v2,f,c)
    for k in range(9):
        r=np.random.default_rng(k+80); nu,nv=64,44; S,T=np.meshgrid(np.linspace(-1,1,nu),np.linspace(-1,1,nv),indexing='ij'); L,B=r.uniform(6,9.5),r.uniform(3.6,5.6); ang=np.arctan2(T,S); ed=1+.16*np.sin(3*ang+r.random()*6)+.10*np.sin(7*ang+r.random()*6)+.06*np.sin(13*ang+r.random()*6); sq=np.maximum(np.abs(S),np.abs(T)); le=np.maximum(np.hypot(S,T),1e-6); x=S/le*sq*L*ed; y=T/le*sq*B*ed; Rc=r.uniform(4.6,7); zz=np.sqrt(np.maximum(.5,Rc**2-np.minimum(np.abs(y),Rc*.93)**2))-Rc-(x/L)**2*r.uniform(.6,2.2)
        P=np.stack([x*.35,y*2.6,x*0+k*7],-1).reshape(-1,3); vn=fbm3(P,.75,5,.6,2,k).reshape(nu,nv); fine=fbm3(np.stack([x,y,x*0+k],-1).reshape(-1,3),1.8,4,.6,2,k+9).reshape(nu,nv); ribs=np.exp(-(np.abs((y/1.5+.25*np.sin(x*.4))%1-.5)/.10)**2); zz=zz+.22*vn+.20*ribs+.08*fine; co=mix((.150,.058,.026),(.36,.175,.082),np.clip(.45+vn+.4*fine+.25*ribs,0,1)); ci=mix((.26,.125,.062),(.47,.27,.150),np.clip(.5+vn+.5*fine,0,1)); G=Bag(); G.put(np.stack([x,y,zz],-1).reshape(-1,3),grid(nu,nv),co.reshape(-1,3)); G.put(np.stack([x,y,zz-.22],-1).reshape(-1,3),grid(nu,nv)[:,::-1],ci.reshape(-1,3)); add('husk',*G.out())
    drop('nib',370,scale=(.75,1.5),tilt=2,q=84,zmax=-5,tries=5); drop('husk',101,scale=(.9,1.35),tilt=.55,q=84,zmax=-1.5,tries=8,flip=.45); drop('nib',235,scale=(.7,1.35),tilt=2,q=82,zmax=1.2,tries=12); drop('husk',123,scale=(.85,1.35),tilt=.6,q=84,zmax=3.2,tries=14,flip=.45); drop('nib',168,scale=(.55,1.15),tilt=2,q=80,zmax=3.4,tries=14)
if FL==5:   # juniper and meadowsweet
    for k in range(6):
        r=np.random.default_rng(k); v,f=ico(5); n=fbm3(v,1.2,4,.5,2,k); fine=fbm3(v,7,4,.6,2,k+7); ang=np.arctan2(v[:,1],v[:,0]); pr=np.hypot(v[:,0],v[:,1]); tri=np.exp(-(np.abs(np.sin(ang*1.5))*pr/.05)**2)*sm(.42,.05,pr)*(v[:,2]>0); rad=1+.035*n-.055*tri+.03*np.exp(-(pr/.42-1)**2*40)*(v[:,2]>0); bloom=np.clip(.52+1.0*n+.55*fine,0,1); c=mix((.016,.017,.040),(.225,.285,.440),bloom*.62); c=mix(c,(.020,.018,.030),tri*.9); add('berry',v*rad[:,None]*[1,1,.95]*3.35,f,c)
    for k in range(5):
        r=np.random.default_rng(k+30); G=Bag(); L=r.uniform(26,38); m=22; P=np.stack([np.linspace(-.5,.5,m)*L,2.2*np.sin(np.linspace(0,2.2,m)+k),1.0*np.sin(np.linspace(0,3,m))],1); G.put(*tube(P,np.linspace(.85,.4,m),(.17,.085,.040),8,groove=.25,seed=k)); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); nw=int(L/1.9)
        for j in range(nw):
            u=(j+.5)/nw*(m-1); i=int(u); p=P[i]+(P[min(i+1,m-1)]-P[i])*(u-i); fr=frame(T[i],j*1.05+r.normal()*.1)
            for q in range(3):
                a=q*2.0944+r.normal()*.12; d=fr@np.array([math.cos(a),math.sin(a),.62+.25*r.normal()]); d/=np.linalg.norm(d); l=r.uniform(8.5,12.5)*(1-.35*max(0,j/nw-.6)); side=np.cross(d,T[i]); side/=np.linalg.norm(side); up=np.cross(side,d); s=np.linspace(0,1,12); w=.72*(1-s)**.55*(1-.35*np.exp(-s*14)); cv=np.stack([p+d*l*x+up*(-.10*l*x*x+.0*l) for x in s]); t=np.linspace(-1,1,5); v=(cv[:,None]+side[None,None]*(w[:,None]*t[None])[...,None]+up[None,None]*((np.abs(t)[None]*w[:,None]*.42))[...,None]).reshape(-1,3); band=np.exp(-(t/.42)**2)[None]*sm(0,.15,s)[:,None]*sm(1,.7,s)[:,None]; gcol=mix((.060,.125,.035),(.135,.215,.070),np.full((12,5),r.random())); c=mix(gcol,(.42,.50,.44),band*.8); c=mix(c,(.32,.20,.09),np.broadcast_to(sm(.9,1,s)[:,None],(12,5))); G.put(v,grid(12,5),c.reshape(-1,3))
        add('sprig',*G.out())
    F=[floret(5,1.75,.35,(.84,.70,.34),(.78,.52,.12),16,1.35,k,cen=(.45,.52,.18),pw=.46,an=.075) for k in range(5)]
    for k in range(4):
        r=np.random.default_rng(k+90); G=Bag(); n=190; stems=[]
        for b in range(9): a=r.uniform(0,6.28); d=np.array([math.cos(a)*1.25,math.sin(a)*.8,r.uniform(-.1,.55)]); stems.append(d*r.uniform(8,13.5)); G.put(*tube([(0,0,-3),stems[-1]*.5+[0,0,-1],stems[-1]],[.5,.36,.22],(.26,.33,.10),6))
        for i in range(n): s=stems[r.integers(9)]; q=r.uniform(.35,1.08); p=s*q+r.normal(size=3)*[1.9,1.9,1.5]; nn=(p-s*q)*.8+np.array([0,0,1.3])+r.normal(size=3)*.4; v,f,c=F[r.integers(5)]; G.put(v,f,c*r.uniform(.88,1.06),frame(nn,r.uniform(0,6.28)),p,r.uniform(.72,1.08))
        add('spray',*G.out())
    drop('sprig',52,scale=(.85,1.15),tilt=.25,q=38,zmax=-1,out=.42); drop('berry',101,scale=(.85,1.12),tilt=2,q=52,zmax=-3.0,tries=8,out=.1); drop('spray',9,scale=(.9,1.2),tilt=.30,q=50,zmax=2.0,tries=20,out=.25); drop('sprig',25,scale=(.8,1.05),tilt=.25,q=40,zmax=4.5,tries=18,out=.3); drop('berry',106,scale=(.8,1.1),tilt=2,q=50,zmax=2.4,tries=14,out=.06,xr=21); drop('spray',7,scale=(.6,.9),tilt=.3,q=50,zmax=4.6,tries=24,out=.2); drop('berry',90,scale=(.8,1.05),tilt=2,q=50,zmax=4.8,tries=12,out=.05,xr=24); drop('sprig',10,scale=(.6,.85),tilt=.25,q=44,zmax=6.5,tries=22,out=.2)
# ── materials and passes
def mat(tr):
    m=bpy.data.materials.new('m'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); em=N.new('ShaderNodeEmission'); df=N.new('ShaderNodeBsdfDiffuse'); tl=N.new('ShaderNodeBsdfTranslucent'); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=tr; L.new(df.outputs[0],mx.inputs[1]); L.new(tl.outputs[0],mx.inputs[2])
    a=N.new('ShaderNodeAttribute'); a.attribute_name='vc'; a.attribute_type='GEOMETRY'; b=N.new('ShaderNodeAttribute'); b.attribute_name='c'; b.attribute_type='INSTANCER'; q=N.new('ShaderNodeVectorMath'); q.operation='MULTIPLY'; L.new(a.outputs['Vector'],q.inputs[0]); L.new(b.outputs['Vector'],q.inputs[1])
    g=N.new('ShaderNodeNewGeometry'); nm=N.new('ShaderNodeVectorMath'); nm.operation='MULTIPLY_ADD'; nm.inputs[1].default_value=(.5,)*3; nm.inputs[2].default_value=(.5,)*3; L.new(g.outputs['Normal'],nm.inputs[0]); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); h=N.new('ShaderNodeMapRange'); h.inputs['From Min'].default_value=-18; h.inputs['From Max'].default_value=8; L.new(s.outputs['Z'],h.inputs['Value'])
    return dict(m=m,out=out,em=em,df=df,tl=tl,mx=mx,alb=q.outputs[0],nrm=nm.outputs[0],hgt=h.outputs[0])
TR=dict(umbel=.38,leaf=.42,spray=.38,calyx=.18,husk=.10); GR=dict(umbel=.84,spray=.80,ginger=.70); MS=[]
for name,vs in VAR.items():
    I=INST[name]
    if not I: continue
    M=mat(TR.get(name,0)); M['g']=GR.get(name,.45); MS.append(M); col=bpy.data.collections.new(name); [col.objects.link(o) for o,_ in vs]
    gn(col,np.array([i[1] for i in I],np.float32),np.array([[i[2]]*3 for i in I],np.float32),np.array([i[3] for i in I],np.float32),np.array([i[4] for i in I],np.float32),np.array([i[0] for i in I]),name+'_p',M['m'])
# the shell behind everything
th=np.linspace(np.pi/2,3*np.pi/2,97); yy=np.linspace(-4,Ht+4,3); v=np.array([[ (R0+.15)*math.sin(t),y,(R0+.15)*math.cos(t)] for t in th for y in yy]); wall=mesh_obj('wall',v,grid(97,3)); wall.visible_camera=False; wm=bpy.data.materials.new('w'); wm.use_nodes=True; wall.data.materials.append(principled('wallm',(.5,.46,.38),.9))
co=cam_ortho(W,Ht,RES*2 if False else int(RES*Ht/W),loc=(0,Ht/2,200)); sc.render.film_transparent=True; sc.cycles.max_bounces=6; sc.cycles.diffuse_bounces=4; sc.cycles.transmission_bounces=4; sc.cycles.filter_width=1.0; bg=sc.world.node_tree.nodes['Background']
def mode(k):
    for d in MS:
        L=d['m'].node_tree.links
        for l in list(d['out'].inputs['Surface'].links)+list(d['em'].inputs['Color'].links): L.remove(l)
        if k in('alb','nrm','hgt'): L.new(d[k],d['em'].inputs['Color']); L.new(d['em'].outputs[0],d['out'].inputs['Surface'])
        else:
            for n in('df','tl'): d[n].inputs['Color'].default_value=(d['g'],d['g'],d['g'],1)
            L.new(d['mx'].outputs[0],d['out'].inputs['Surface'])
n=f'fill{FL}'
if 'alb' in ONLY: mode('alb'); render(f'{O}/{n}_alb.png',max(16,SPP//3),depth='16')
if 'nrm' in ONLY: mode('nrm'); render(f'{O}/{n}_nrm.png',max(16,SPP//3),depth='16')
if 'hgt' in ONLY: mode('hgt'); render(f'{O}/{n}_hgt.png',max(8,SPP//4),depth='16')
if 'sky' in ONLY: mode('lit'); bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=1; render(f'{O}/{n}_sky.png',SPP,depth='16'); bg.inputs[1].default_value=0
if 'dir' in ONLY: mode('lit'); sun((-.66,.46,.59),math.pi,6,(1,0,0)); sun((0,.70,.71),math.pi,6,(0,1,0)); sun((.66,.46,.59),math.pi,6,(0,0,1)); render(f'{O}/{n}_dir.png',SPP,depth='16')
log('done')
