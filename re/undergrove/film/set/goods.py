# What lies by the feet of the five cans, modelled after the real things: ginger hands, birch bark, hibiscus calyces,
# chicory slices, cocoa beans and their husk, sarsaparilla, sorrel, elderflower, juniper, meadowsweet.
# Runs once with plain python (numpy, scipy, skimage) and leaves goods.npz + three pictures of bark. Units mm, y up.
import os,re,sys
import numpy as np, cv2
from scipy import ndimage as nd
from skimage import measure
HERE=os.path.dirname(os.path.abspath(__file__)); src=open(HERE+'/lib.py').read(); exec(src[src.index('_P=np.random'):src.index('# ── meshes ──')])
def sm(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def nz(a): return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
def mix(a,b,t): t=np.asarray(t)[...,None]; return np.asarray(a,float)*(1-t)+np.asarray(b,float)*t
def grid(nu,nv,wrap=False):
    I,J=np.meshgrid(np.arange(nu if wrap else nu-1),np.arange(nv-1),indexing='ij'); I=I.ravel(); J=J.ravel(); K=(I+1)%nu; return np.stack([I*nv+J,K*nv+J,K*nv+J+1,I*nv+J+1],1)
def curve(p,n):
    p=np.asarray(p,float); q=np.concatenate([[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]]); t=np.linspace(0,len(p)-1-1e-6,n); i=t.astype(int); f=(t-i)[:,None]; a,b,c,d=q[i],q[i+1],q[i+2],q[i+3]; return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
OUT={}
def keep(name,v,f,c,uv=None,k=None):
    """c is the colour itself, k says how thin the thing is there"""
    OUT[name+'_v']=np.asarray(v,np.float32); OUT[name+'_f']=np.asarray(f,np.int32); OUT[name+'_c']=np.clip(np.asarray(c),0,1).astype(np.float16)
    if uv is not None: OUT[name+'_u']=np.asarray(uv,np.float32)
    if k is not None: OUT[name+'_k']=np.asarray(k,np.float16)
    print(name,len(v),flush=True)
class Bag:
    def __init__(s): s.v=[];s.f=[];s.c=[];s.k=[];s.n=0
    def add(s,v,f,c,k=0.):
        v=np.asarray(v,float); f=np.asarray(f); f=np.concatenate([f,f[:,2:3]],1) if f.shape[1]==3 else f; s.v.append(v); s.f.append(f+s.n); s.n+=len(v); s.c.append(np.broadcast_to(np.asarray(c,float),(len(v),3))); s.k.append(np.broadcast_to(np.asarray(k,float),(len(v),)))
    def keep(s,name): keep(name,np.concatenate(s.v),np.concatenate(s.f),np.concatenate(s.c),k=np.concatenate(s.k))
def frame(P):
    T=nz(np.gradient(P,axis=0)); u=np.array([.13,.97,.2]); U=[];
    for t in T: u=u-t*(u@t); u=u/np.linalg.norm(u); U.append(u)
    U=np.array(U); return T,U,np.cross(T,U)
def tube(P,r,sides=8,h=None):
    """h: relief round and along the stem"""
    T,U,W=frame(P); a=np.linspace(0,2*np.pi,sides,endpoint=False); r=np.broadcast_to(np.asarray(r,float),(len(P),)); R=r[:,None]*(1+(0 if h is None else h)); return (P[:,None]+R[...,None]*(np.cos(a)[None,:,None]*U[:,None]+np.sin(a)[None,:,None]*W[:,None])).reshape(-1,3), np.stack([(i*sides+j,i*sides+(j+1)%sides,(i+1)*sides+(j+1)%sides,(i+1)*sides+j) for i in range(len(P)-1) for j in range(sides)])

# ── ginger ──
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def ginger(name,fingers,seed,cut=None,vox=.42):
    r=np.random.default_rng(seed); F=[]
    for pts,rad in fingers:
        P=curve(np.array(pts,float),90); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); L=s[-1]; nd_=max(2,round(L/r.uniform(8.5,12))); ph=r.uniform(0,6.28); R=rad*(1+.075*np.cos(2*np.pi*s/L*nd_+ph))*(1-.30*sm(.45,1.,s/L)); R[-8:]*=np.linspace(1,.86,8)
        cuts=[r.uniform(1,3)]
        while cuts[-1]<L+rad: cuts.append(cuts[-1]+r.uniform(2.6,5.6)*(1-.55*sm(L*.72,L+rad*.7,cuts[-1])))
        F.append((P,s,R,L,np.array(cuts)))
    al=np.concatenate([p[0] for p in F]); lo=al.min(0)-17; hi=al.max(0)+17; n=((hi-lo)/vox).astype(int); ax=[lo[i]+np.arange(n[i])*vox for i in range(3)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32); sh=G.shape[:3]; g=G.reshape(-1,3); sq=np.array([1,1.16,1],np.float32)
    def dist(p,P,s,R):
        o=np.full(len(p),1e9,np.float32); j=np.zeros(len(p),np.int32)
        for i in range(0,len(P)): e=np.sqrt((((p-P[i].astype(np.float32))*sq)**2).sum(1))-np.float32(R[i]); k=e<o; o[k]=e[k]; j[k]=i
        return o,j
    # a coarse pass is enough for the body, noise comes on top
    d=None
    for P,s,R,L,_ in F:
        idx=np.linspace(0,89,46).astype(int); o,_j=dist(g,P[idx],s[idx],R[idx]); d=o if d is None else smin(d,o,2.6)
    d=d+1.5*fbm(g,.045,3,.5,2.1,seed)+.55*fbm(g,.16,3,.5,2.1,seed+1)
    raw=d.copy()
    if cut is not None: c0,cn=np.array(cut[0],np.float32),nz(np.array(cut[1],float)).astype(np.float32); rough=.35*fbm(g,.5,3,.6,2.1,seed+5); d=np.maximum(d,(g-c0)@cn+rough)
    v,f,_,_=measure.marching_cubes(d.reshape(sh),0.); raw=raw.reshape(sh); vr=nd.map_coordinates(raw,v.T,order=1); v=v*vox+lo; f=f[:,::-1]
    lab=measure.label(np.zeros(1))
    # which finger, how far along it, which way round
    D_=[]; J=[]
    for P,s,R,L,_ in F: o,j=dist(v.astype(np.float32),P,s,R); D_.append(o); J.append(j)
    D_=np.array(D_); k=np.argmin(D_,0); h=np.zeros(len(v)); col=np.zeros((len(v),3)); groove=np.zeros(len(v)); lip=np.zeros(len(v)); tip=np.zeros(len(v)); srt=np.sort(D_,0); crease=np.exp(-np.maximum(srt[1],0)/2.) if len(F)>1 else np.zeros(len(v))
    for i,(P,s,R,L,cu) in enumerate(F):
        m=k==i; p=v[m]; j=J[i][m]; T,U,W=frame(P); e=p-P[j]; ph=np.arctan2((e*W[j]).sum(1),(e*U[j]).sum(1)); over=np.maximum((e*T[j]).sum(1),0)*(j>86); S=s[j]+over; S=S+1.0*fbm(p,.085,3,.5,2.1,seed+7)+.45*fbm(p,.33,3,.6,2.1,seed+8); q=np.clip(np.searchsorted(cu,S)-1,0,len(cu)-2); gap=cu[q+1]-cu[q]; fr=np.clip((S-cu[q])/gap,0,1); rag=np.clip(.62+1.1*fbm(np.stack([np.cos(ph)*2.3,np.sin(ph)*2.3,q*3.7+i*9.1],1),.9,4,.6,2.1,seed+9),.0,1.35)
        lp=np.exp(-((fr-.93)/.075)**2)*rag; gr=np.exp(-(fr/.085)**2)*(.35+.65*rag); wr=np.clip(fbm(np.stack([np.cos(ph)*R[j]*1.,np.sin(ph)*R[j],S*.16],1),.62,4,.6,2.1,seed+10,ridged=True),-1,1); h[m]=.46*fr**2.2*rag*np.minimum(gap/4.,1)+.27*lp-.40*gr+.20*wr+.06*fbm(p,1.1,3,.6,2.1,seed+16); groove[m]=gr; lip[m]=lp; tip[m]=sm(L*.86,L+R[-1]*.55,s[j]+over)
    a=fbm(v,.075,5,.6,2.1,seed+11); b=fbm(v,.42,4,.6,2.1,seed+12); c_=fbm(v*[1,1,1],1.5,3,.6,2.1,seed+13); col=mix((.445,.268,.108),(.60,.405,.185),sm(-.35,.45,a+.35*b)); col=mix(col,(.655,.475,.175),sm(.30,.62,fbm(v,.10,4,.6,2.1,seed+14))*.65); col=mix(col,(.135,.070,.030),np.clip(groove*.95,0,1)); col=mix(col,(.64,.53,.37),np.clip(lip*.70,0,1)); wrk=fbm(v*[1,1,1],.8,4,.6,2.1,seed+17,ridged=True); col=mix(col,(.30,.175,.075),sm(-.15,-.62,wrk)*.55); col=mix(col,(.66,.50,.27),tip*.55); col=mix(col,(.085,.052,.028),np.clip(crease*.75*sm(-.2,.4,b)+.30*sm(.38,.62,c_+.4*a),0,.85)); col=col*(1+.16*c_)[:,None]
    n_=np.zeros_like(v); t=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); [np.add.at(n_,f[:,q],t) for q in range(3)]; n_=nz(n_)
    # outward whatever the winding was
    c0_=np.array([F[i][0][J[i][x]] for x,i in enumerate(k)]); sg=np.sign(((v-c0_)*n_).sum(1).mean()); n_*=sg; f=f if sg>0 else f[:,::-1]; wet=np.zeros(len(v))
    if cut is not None:
        on=np.exp(-(np.abs((v-c0)@cn)/.42)**4)*(vr<-.25); q=-vr; ring=np.exp(-((q-1.75)/.32)**2); u1=nz(np.cross(cn,[.3,1,.2])); u2=np.cross(cn,u1); pc=np.stack([(v-c0)@u1,(v-c0)@u2,0*q],1); dots=sm(.30,.62,fbm(pc,1.25,2,.5,2.1,seed+20)); fibre=fbm(pc,.35,5,.62,2.1,seed+21); cc=mix((.80,.565,.150),(.88,.70,.30),sm(-.3,.4,fibre)); cc=mix(cc,(.50,.335,.085),ring*.62); cc=mix(cc,(.60,.40,.10),dots*.55*sm(1.,2.4,q)); cc=mix(cc,(.60,.43,.17),sm(.9,.2,q)); col=mix(col,cc,on); h=h*(1-on)+on*(.10*dots-.07*ring+.10*fibre); wet=on
    keep(name,v+n_*h[:,None],f,col,k=wet)
def gingers():
    ginger('gin0',[(((-36,0,2),(-14,1.5,-1),(10,.5,1.5),(33,1,-3)),10.6),(((-17,1,3),(-22,3,15),(-25,5,25)),8.2),(((8,1,2),(6,4,16),(9,6,29)),8.8),(((20,1,-2),(27,4,-14),(31,8,-22)),7.6),(((-3,6,0),(-5,13,-1),(-6,16.5,-1.5)),5.4)],11)
    ginger('gin1',[(((-24,0,0),(-4,1,2),(17,.5,-1)),9.6),(((-6,1,2),(-11,3,14),(-18,4,24)),7.8),(((12,1,0),(19,4,11),(28,7,17)),7.4),(((0,5,-2),(3,11,-6),(5,14,-9)),5.6)],23,((-23.,0,0),(-1.,.16,.38)))
    ginger('gin2',[(((-15,0,0),(2,1,1),(16,1,-2)),9.2),(((4,2,0),(6,8,8),(10,13,15)),6.8),(((-10,2,-1),(-15,5,-11),(-17,7,-17)),6.2)],37,((14.,0,0),(1.,.10,.55)))

# ── birch bark ──
def bark():
    W,H=2048,1024; U,V=128.,64.; r=np.random.default_rng(5); u,v=np.meshgrid(np.arange(W)/W*U,np.arange(H)/H*V); P=lambda a,b,o=0.: np.stack([u.ravel()*a,v.ravel()*b,np.full(u.size,o)],1); N=lambda a,b,o,oc=5,g=.55,rg=False: fbm(P(a,b,o),1.,oc,g,2.1,int(o),ridged=rg).reshape(H,W)
    s1=N(.022,.30,1,6,.6); s2=N(.07,1.5,2,5,.6); s3=N(.35,3.4,3,4,.6); blot=N(.05,.09,4,5,.6); pel=N(.018,.085,5,5,.55)+.20*N(.10,.55,6,4,.6)+.06*N(.6,2.,7,3,.6)
    col=mix((.60,.545,.455),(.795,.765,.70),sm(-.42,.38,s1+.35*s2)); col=mix(col,(.68,.52,.395),sm(.05,.55,blot+.25*s2)*.60); col=mix(col,(.42,.355,.29),sm(.24,.62,s2+.4*s3)*.42); h=.10*s1+.045*s2+.02*s3
    # the paper lies in sheets: where a sheet has gone the younger, pinker one looks out
    for i,(t,dp) in enumerate(((.10,.11),(.30,.12),(.47,.12))):
        e=pel+.05*i*s1-t; gone=sm(-.004,.004,e); edge=np.exp(-(np.minimum(e,0)/.018)**2)*(e<0.004); h=h-dp*gone+.09*edge; young=[(.74,.585,.44),(.64,.42,.265),(.52,.30,.165)][i]; col=mix(col,np.array(young)*(1),gone*.72)*(1-.10*np.exp(-(np.maximum(e,0)/.02)**2)*(e>0))[...,None]; col=mix(col,(.84,.80,.72),edge*.5)
    # lenticels run round the trunk
    ink=np.zeros((H,W),np.float32); rise=np.zeros((H,W),np.float32)
    for i in range(430):
        a,b=r.uniform(0,U),r.uniform(0,V); L=min(2.2*np.exp(r.normal()*.62)*1.35,17); t=.13+.055*L**.8*r.uniform(.6,1.25); x0,x1=int((a-L/2-1)/U*W),int((a+L/2+1)/U*W); y0,y1=int((b-t*2.4-.4)/V*H),int((b+t*2.4+.4)/V*H); x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,W),min(y1,H)
        if x1-x0<3 or y1-y0<3: continue
        X=u[y0:y1,x0:x1]-a; Y=v[y0:y1,x0:x1]-b-.10*np.sin(X*.9+i)-.018*X*r.normal(); w=np.sqrt(np.clip(1-(2*X/L)**2,0,1))*t*(1+.28*s3[y0:y1,x0:x1]*2); q=np.abs(Y)/np.maximum(w,1e-3); m=sm(1.12,.72,q)*(w>.02); ink[y0:y1,x0:x1]=np.maximum(ink[y0:y1,x0:x1],m); rise[y0:y1,x0:x1]=np.maximum(rise[y0:y1,x0:x1],np.exp(-((q-1.12)/.42)**2)*(w>.02)*min(1,t*1.8))
    col=mix(col,(.060,.042,.032),ink*(.80+.2*sm(-.3,.3,s3))); h=h+.16*rise-.05*ink
    scar=sm(.60,.70,blot*.9+.30*N(.03,.5,9,5,.6)); col=mix(col,(.040,.032,.026),scar*.9); h=h+.16*scar*(1+.8*s3); col=col*(1+.055*N(1.2,6.,10,3,.6))[...,None]
    # moss dust and lichen low on the trunk
    li=sm(.40,.62,N(.09,.12,12,6,.66)); col=mix(col,(.33,.36,.20),li*.38)
    inn=mix((.40,.185,.078),(.60,.335,.165),sm(-.4,.4,N(.02,.5,20,6,.6)+.3*N(.10,2.8,21,4,.6))); inn=mix(inn,(.70,.47,.27),sm(.22,.6,N(.03,.2,22,5,.6))*.55); inn=mix(inn,(.17,.070,.030),cv2.GaussianBlur(ink,(0,0),2.)*.62); hi=.05*N(.05,2.6,23,5,.6)-.05*cv2.GaussianBlur(ink,(0,0),1.5)
    enc=lambda a:np.where(a<=.0031308,12.92*a,1.055*np.maximum(a,1e-9)**(1/2.4)-.055); q=np.concatenate([col,inn],0); hh=np.concatenate([h,hi],0); cv2.imwrite(HERE+'/bark_c.png',np.round(np.clip(enc(np.clip(q,0,1)),0,1)*255).astype(np.uint8)[...,::-1]); hh=(hh-hh.min())/(np.ptp(hh)); cv2.imwrite(HERE+'/bark_h.png',np.round(hh*65535).astype(np.uint16)); print('bark drawn')
def sheet(name,seed,L,S,R,u_off,v_off,nu=460,nv=150,th=.42,inside_out=False,flaps=4):
    """one torn strip that has rolled itself up. R: how tight it is rolled along its length"""
    r=np.random.default_rng(seed); a=np.linspace(0,1,nu); b=np.linspace(0,1,nv); q=lambda x,o,f=1.,n=5: fbm(np.stack([x*f,0*x+o,0*x],1),1.,n,.6,2.1,seed)
    lo=3.2*q(b*L,1,.05)+1.5*q(b*L,2,.30)+.45*q(b*L,3,1.4); hi=S+4.6*q(b*L,4,.05)+2.0*q(b*L,5,.32)+.6*q(b*L,6,1.5); vl=-L/2+2.0*q(a*S,7,.05)+1.1*q(a*S,8,.26)+.40*q(a*S,9,1.3); vh=L/2+2.0*q(a*S,10,.05)+1.1*q(a*S,11,.26)+.40*q(a*S,12,1.3)
    uu=lo[None]*(1-a[:,None])+hi[None]*a[:,None]; vv=vl[:,None]*(1-b[None])+vh[:,None]*b[None]
    kap=np.interp(a,np.linspace(0,1,len(R)),1/np.array(R)); kv=kap[:,None]*(1+.22*fbm(np.stack([uu.ravel()*.045,vv.ravel()*.03,0*uu.ravel()],1),1.,3,.5,2.1,seed+3).reshape(uu.shape)); du=np.gradient(uu,axis=0); th_=np.cumsum(kv*du,0); x=np.cumsum(np.cos(th_)*du,0); y=np.cumsum(np.sin(th_)*du,0); x-=x.mean(); wav=.55*fbm(np.stack([uu.ravel()*.10,vv.ravel()*.13,0*uu.ravel()],1),1.,4,.55,2.1,seed+4).reshape(uu.shape)
    n=np.stack([-np.sin(th_),np.cos(th_),0*th_],-1); C=np.stack([x,y,vv],-1)+n*wav[...,None]; sgn=1. if inside_out else -1.; o_=C+n*sgn*th/2; i_=C-n*sgn*th/2; edge=lambda A:np.concatenate([A[0],A[1:,-1],A[-1,-2::-1],A[-2:0:-1,0]])
    uvp=np.stack([(uu+u_off)/128.,(vv+L/2+v_off)/128.],-1); f=grid(nu,nv); m=nu*nv; eo=edge(np.arange(m).reshape(nu,nv)); k=np.arange(len(eo)); k2=np.roll(k,-1); ef=np.stack([eo[k],eo[k2],eo[k2]+m,eo[k]+m],1); V=np.concatenate([o_.reshape(-1,3),i_.reshape(-1,3)]); uv=np.concatenate([uvp.reshape(-1,2)%[1e9,1],uvp.reshape(-1,2)+[0,.5]]); F_=[f if not inside_out else f[:,::-1],(f+m)[:,::-1] if not inside_out else f+m,ef]; Vs=[V]; Us=[uv]; Ks=[np.zeros(len(V))]; base=len(V)
    # papers coming off: they hold by one side and lift, thin enough for the light
    for j in range(flaps):
        ia=int(r.uniform(.04,.80)*nu); w=int(r.uniform(.07,.17)*nu); ia2=min(nu-2,ia+w); jb=int(r.uniform(.0,.62)*nv); jb2=min(nv-1,jb+int(r.uniform(.22,.5)*nv)); mu,mv=54,44; s=np.linspace(0,1,mu); t=np.linspace(0,1,mv); r1=3+j*7.; tip=1-.42*np.abs(q(t*20,30+j,.22))-.20*np.abs(q(t*20,40+j,.9)); I=ia+(ia2-ia)*s[:,None]*tip[None]; je=.10*q(s*20,50+j,.3); JJ=jb+(jb2-jb)*np.clip(t[None]*(1-.0*je[:,None])+je[:,None]*(2*t[None]-1)*-1*.6,0,1); g=lambda A:np.stack([nd.map_coordinates(A[...,c],[I.ravel(),JJ.ravel()],order=1) for c in range(A.shape[-1])],-1).reshape(mu,mv,-1)
        P0=g(o_); N0=nz(g(n*sgn)); T0=nz(np.gradient(P0,axis=0)); ds=np.linalg.norm(np.gradient(P0,axis=0),axis=-1); lift=r.uniform(.05,.16); ang=np.cumsum(ds*lift*(s[:,None]**.7)*(1+.5*q(t*9,60+j,.3))[None],0); ang=np.minimum(ang,3.9); st=T0[:1]*np.cos(ang)[...,None]+N0[:1]*np.sin(ang)[...,None]; pos=P0[:1]+np.cumsum(st*ds[...,None],0)-st[:1]*ds[:1][...,None]+N0*.10; follow=np.exp(-ang*3.)[...,None]; pos=pos*(1-follow)+(P0+N0*(.10+.0*ang)[...,None] if False else P0+N0*.10)*follow
        Vs.append(pos.reshape(-1,3)); uf=np.stack([nd.map_coordinates(uvp[...,c],[I.ravel(),JJ.ravel()],order=1) for c in range(2)],-1)+[.31+.07*j,0]; uf[:,1]=uf[:,1]%.5; Us.append(uf); Ks.append(np.ones(mu*mv)); F_.append(grid(mu,mv)+base); base+=mu*mv
    V=np.concatenate(Vs); keep(name,V,np.concatenate(F_),np.ones((len(V),3)),np.concatenate(Us),np.concatenate(Ks))
def barks():
    bark(); sheet('brk0',1,56,58,(8.6,8.0,7.0,6.4,5.8),4,2); sheet('brk1',2,46,44,(24,15,9.5,7.4,6.6),52,8,flaps=5); sheet('brk2',3,62,62,(9.2,8.4,7.6,7.0,6.2),20,1,inside_out=True,flaps=2); sheet('brk3',4,38,34,(60,34,22,14,9),70,14,flaps=6); sheet('brk4',6,50,48,(7.4,7.6,6.8,5.6,5.0),36,4,flaps=4)

# ── hibiscus: the fleshy calyx, dried ──
def hibiscus():
    for j in range(7):
        r=np.random.default_rng(300+j); b=Bag(); op=r.uniform(-.10,.55); nt,nw=74,33
        for k in range(5):
            t=np.linspace(0,1,nt); w=np.linspace(-1,1,nw); T,W=np.meshgrid(t,w,indexing='ij'); fr=.36+.05*r.normal(); hw=np.where(T<fr,.335+.10*np.sin(T/fr*1.5),.435*(1-((T-fr)/(1-fr))**1.55)**.86)+.004; bend=(op+.22*r.normal())*np.maximum(T-fr,0)**1.35*1.35; R=.13+.30*np.sin(np.minimum(T*2.7,1.42))+bend-.42*np.maximum(T-.72,0)**1.6*r.uniform(-.4,1.6); y=T*(1.02+.10*r.normal())-.24*np.maximum(bend,0)-.16*T**3*(op>.25); tw=.38*r.normal()*np.maximum(T-fr,0)**1.6; P3=np.stack([T.ravel()*3.1,W.ravel()*1.3,np.full(T.size,k*7.3+j*3.1)],1); cr=fbm(P3,1.25,5,.58,2.1,j*9+k,ridged=True).reshape(T.shape); lo=fbm(P3,.75,3,.5,2.1,j*9+k+50).reshape(T.shape); mid=np.exp(-(W/.105)**2); ed=np.exp(-((np.abs(W)-.90)/.085)**2); se=np.exp(-((np.abs(W)-.47)/.07)**2)*.45; dry=.45+.75*T
            out=R+.040*mid+.030*ed+.014*se-(.052*(1-mid)*(1-ed)*np.clip(.35+cr,0,1)+.050*lo)*dry; off=W*hw*(1+.09*lo*dry); a=k/5*2*np.pi+tw; ex=np.stack([np.cos(a),0*a,np.sin(a)],-1); ey=np.stack([-np.sin(a),0*a,np.cos(a)],-1); roll=.30*W**2*np.maximum(T-.25,0)*r.uniform(-.6,1.)
            p=ex*(np.cos(np.clip(off/np.maximum(R,.18),-1.05,1.05))*out-roll*hw)[...,None]+ey*(np.where(T<fr*1.2,np.sin(np.clip(off/np.maximum(R,.18),-1.05,1.05))*np.maximum(out,.18),off))[...,None]+np.array([0,1.,0])*(y+.030*lo*dry-.05*W**2*T)[...,None]
            c=mix((.050,.0030,.0085),(.150,.0065,.0165),np.clip(.35+.55*lo+.5*(mid+ed+.5*se)-.35*np.clip(cr,0,1),0,1)); c=mix(c,(.30,.038,.030),mid*sm(.30,.02,T)*.7); c=mix(c,(.022,.003,.006),sm(.86,1.,T)*.7); th=(1-.62*mid-.45*ed)*np.clip(.55-.35*cr,0.05,1); b.add(p.reshape(-1,3),grid(nt,nw),c.reshape(-1,3),th.ravel())
        for k in range(9):
            a=k/9*2*np.pi+r.normal()*.12; L=r.uniform(.36,.56); t=np.linspace(0,1,24); cu=r.uniform(.2,1.2); P=np.stack([np.cos(a+.3*t)*(.12+.30*np.sin(t*cu*1.5)*L*1.6),-.02+L*t*np.cos(t*cu)*.62,np.sin(a+.3*t)*(.12+.30*np.sin(t*cu*1.5)*L*1.6)],1); q=.036*np.sin(np.clip(t*.93+.07,0,1)*np.pi)**.6+.002; v,f=tube(P,q,7); T_,U_,W_=frame(P); v=v.reshape(24,7,3); v=P[:,None]+(v-P[:,None])*1.; b.add(v.reshape(-1,3),f,(.085,.005,.012),.15)
        v,f=tube(np.array([[0,-.20,0],[.004,-.12,0],[0,-.02,0],[0,.05,0]]),np.array([.050,.058,.085,.12]),14); b.add(v,f,(.17,.050,.030)); V=np.concatenate(b.v); V[:,1]-=.42; b.v=[V]; b.f=[np.concatenate(b.f)]; b.c=[np.concatenate(b.c)]; b.k=[np.concatenate(b.k)]; b.keep(f'hib{j}')

# ── chicory: slices of the roasted root ──
def face(rho,ph,sd,R):
    """what a cut root shows: core, rays, the ring, the flesh, the rind"""
    P=np.stack([np.cos(ph)*rho*R,np.sin(ph)*rho*R,np.full(rho.shape,sd*3.3)],-1).reshape(-1,3); n=fbm(P,.42,5,.62,2.1,sd).reshape(rho.shape); n2=fbm(P,1.6,4,.6,2.1,sd+1).reshape(rho.shape); w=.10*n; ray=np.clip(fbm(np.stack([np.cos(ph)*6.5,np.sin(ph)*6.5,rho*1.1],-1).reshape(-1,3),1.35,3,.55,2.1,sd+2).reshape(rho.shape)*1.6,-1,1); ring=np.exp(-((rho+w*.35-.52)/.030)**2); core=sm(.56,.46,rho+w*.35); star=np.clip(np.cos(ph*5+sd+.8*n)*.5+.5,0,1)**7*sm(.40,.05,rho)*sm(0,.05,rho+.02)
    c=mix((.128,.058,.023),(.235,.122,.052),sm(-.4,.5,n+.5*ray)); c=mix(c,mix((.225,.120,.052),(.355,.205,.095),sm(-.4,.5,ray+.3*n)),core); c=mix(c,(.052,.022,.010),ring*.78); c=mix(c,(.034,.014,.007),star*.85); c=mix(c,(.040,.018,.009),sm(.86,.985,rho)); c=c*(1+.22*n2)[...,None]; h=.30*n*.5+.16*ray*sm(.05,.3,rho)-.20*ring-.55*star+.07*n2-.30*sm(.55,.0,rho); return c,h
def chicory():
    for j in range(9):
        r=np.random.default_rng(500+j); R=r.uniform(5.4,9.6); th=r.uniform(2.2,3.6); nr,na=44,150; a=np.linspace(0,2*np.pi,na,endpoint=False); rim=1+.075*fbm(np.stack([np.cos(a)*2.,np.sin(a)*2.,0*a+j],1),1.,4,.6,2.1,j,ridged=True)+.10*np.cos(2*a+r.uniform(0,6))+.03*np.cos(3*a+r.uniform(0,6)); rho=np.concatenate([[0.0],np.linspace(.03,1,nr-1)]); RH,A=np.meshgrid(rho,a,indexing='ij'); X=np.cos(A)*RH*rim[None]*R; Z=np.sin(A)*RH*rim[None]*R; wx,wz=r.normal(size=2)*.16; warp=(r.uniform(.05,.20)*(np.cos(2*(A+r.uniform(0,3))))*RH**2+.05*fbm(np.stack([X.ravel()*.16,Z.ravel()*.16,0*X.ravel()+j],1),1.,3,.5,2.1,j+3).reshape(X.shape))*R; b=Bag()
        for s in(1,-1): c,h=face(RH,A*s+(0 if s>0 else 2.),500+j*2+(s>0),R); y=s*(th/2*(1-.30*sm(.80,1.,RH)**2)+h*.55)+warp; f=grid(nr,na); f=np.concatenate([f,np.stack([np.arange(nr-1)*na+na-1,(np.arange(nr-1)+1)*na+na-1,(np.arange(nr-1)+1)*na,np.arange(nr-1)*na],1)]); b.add(np.stack([X,y,Z],-1).reshape(-1,3),f if s<0 else f[:,::-1],c.reshape(-1,3))
        m=nr*na; e=np.arange((nr-1)*na,nr*na); e2=np.roll(e,-1); mid=np.stack([np.cos(a)*rim*R*1.035,warp[-1]+.0*a,np.sin(a)*rim*R*1.035],1); V=np.concatenate(b.v); q=len(V); F_=np.concatenate([np.concatenate(b.f),np.stack([e,e2,np.roll(np.arange(na),-1)+q,np.arange(na)+q],1),np.stack([np.arange(na)+q,np.roll(np.arange(na),-1)+q,e2+m,e+m],1)]); C=np.concatenate([np.concatenate(b.c),np.broadcast_to((.032,.015,.008),(na,3))*(1+.4*r.normal(size=(na,1)))]); keep(f'chi{j}',np.concatenate([V,mid]),F_,C)
    # two lengths of the root itself, wrinkled as it dried
    for j,(L,R0,R1) in enumerate(((44,8.2,6.4),(33,7.0,5.8))):
        r=np.random.default_rng(540+j); n,s=210,110; t=np.linspace(0,1,n); P=curve([(-L/2,0,0),(-L/6,1.6,1.2),(L/6,1.2,-1.),(L/2,0,.6)],n); a=np.linspace(0,2*np.pi,s,endpoint=False); T,A=np.meshgrid(t,a,indexing='ij'); q=np.stack([np.cos(A).ravel()*3.,np.sin(A).ravel()*3.,T.ravel()*L*.055],1); wr=fbm(q,1.,5,.6,2.1,540+j,ridged=True).reshape(n,s); q2=np.stack([np.cos(A).ravel()*2.2,np.sin(A).ravel()*2.2,T.ravel()*L*.42],1); rg=fbm(q2,1.,4,.6,2.1,550+j).reshape(n,s); h=.10*wr+.055*rg; rad=np.interp(t,[0,1],[R0,R1])*(1+.05*np.sin(t*9+j)); b=Bag(); v,f=tube(P,rad,s,h); c=mix((.030,.013,.007),(.135,.066,.030),np.clip(.5+.75*wr+.35*rg,0,1)); b.add(v,f,c.reshape(-1,3)); Tn,Un,Wn=frame(P)
        for e,sg in((0,-1),(n-1,1)):
            nr=40; rho=np.linspace(0,1,nr); RH,A2=np.meshgrid(rho,a,indexing='ij'); c,h2=face(RH,A2,560+j*2+(sg>0),rad[e]); edge_=rad[e]*(1+h[e]); pt=P[e]+RH[...,None]*edge_[None,:,None]*(np.cos(A2)[...,None]*Un[e]+np.sin(A2)[...,None]*Wn[e])+Tn[e]*sg*(h2*.7*sm(1,.93,RH)+.15*(1-RH**2))[...,None]; f=grid(nr,s); f=np.concatenate([f,np.stack([np.arange(nr-1)*s+s-1,(np.arange(nr-1)+1)*s+s-1,(np.arange(nr-1)+1)*s,np.arange(nr-1)*s],1)]); b.add(pt.reshape(-1,3),f if sg>0 else f[:,::-1],c.reshape(-1,3))
        b.keep(f'chr{j}')

# ── cocoa: beans and the thin shell around them ──
def beanshape(D,sd,sx=11.6,sy=3.7,sz=6.2):
    a=np.abs(D)**np.array([1.,.92,.95])*np.sign(D); p=a*[sx,sy,sz]; p=p*(1-.10*(D[:,:1]>0)*np.abs(D[:,:1]))
    p[:,1]+=.9*(D[:,0]**2); return p
def cocoa():
    from skimage.measure import marching_cubes
    def ball(n=5):
        import itertools
        g=(1+5**.5)/2; v=np.array([(-1,g,0),(1,g,0),(-1,-g,0),(1,-g,0),(0,-1,g),(0,1,g),(0,-1,-g),(0,1,-g),(g,0,-1),(g,0,1),(-g,0,-1),(-g,0,1)],float); f=np.array([(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]); v=nz(v)
        for _ in range(n):
            e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1); u,i=np.unique(e,axis=0,return_inverse=True); i=i.ravel(); m=nz(v[u].mean(1)); k=len(v); v=np.concatenate([v,m]); a,b,c=(i[:len(f)]+k,i[len(f):2*len(f)]+k,i[2*len(f):]+k); f=np.concatenate([np.stack([f[:,0],a,c],1),np.stack([f[:,1],b,a],1),np.stack([f[:,2],c,b],1),np.stack([a,b,c],1)])
        return v,f
    D,F_=ball(6); shell_rel=lambda p,sd:(.34*fbm(p*[.26,1.1,1.1],.62,5,.62,2.1,sd,ridged=True)+.17*fbm(p*[.5,1,1],1.5,4,.62,2.1,sd+1))
    for j in range(6):
        r=np.random.default_rng(700+j); k=r.uniform(.90,1.12,3); p=beanshape(D,j)*k; sd=700+j; lowf=.55*fbm(p,.10,3,.5,2.1,sd+5); rel=shell_rel(p,sd); gone=np.zeros(len(p))
        if j in(1,3,4): e=fbm(p,.085,3,.5,2.1,sd+7)+.10*fbm(p,.5,3,.6,2.1,sd+8)+(.10 if j!=4 else .22); gone=sm(-.006,.006,e)
        fold=fbm(p,.21,3,.5,2.1,sd+11,ridged=True); nib=-.62+.42*np.clip(fold-.2,0,1)*-1.6+.10*fbm(p,1.1,4,.6,2.1,sd+12); h=(lowf+rel)*(1-gone)+(lowf+nib)*gone; n=nz(D/(np.array([11.6,3.7,6.2]))); v=p+n*h[:,None]; st=fbm(p*[.30,1.,1.],.8,5,.6,2.1,sd+3); bl=fbm(p,.12,4,.6,2.1,sd+4); c=mix((.080,.030,.014),(.290,.125,.055),sm(-.40,.40,st+.7*bl)); c=mix(c,(.44,.275,.170),sm(.18,.52,fbm(p*[.5,1,1],.62,5,.68,2.1,sd+6))*.55); crk=np.exp(-(fbm(p*[.55,1,1],.26,3,.5,2.1,sd+9)/.016)**2)*sm(.0,.25,fbm(p,.10,2,.5,2.1,sd+10)); c=mix(c,(.020,.008,.005),crk*.9); v=v-n*(crk*(1-gone)*.30)[:,None]; cn=mix((.026,.010,.007),(.075,.030,.018),sm(-.3,.6,fold)); c=mix(c,cn,gone); keep(f'bea{j}',v,F_,c,k=gone)
    for j in range(16):
        # a shard: the part of a shell inside a crooked outline
        r=np.random.default_rng(760+j); a0=nz(r.normal(size=3)*[1.,.9,1.]); u=nz(np.cross(a0,[.2,.5,.8])); w=np.cross(a0,u); m=r.integers(4,8); an=np.sort(r.uniform(0,2*np.pi,m)); ra=r.uniform(.85,1.75,m); nr,na=30,96; ph=np.linspace(0,2*np.pi,na,endpoint=False); xy=np.stack([np.cos(an)*ra,np.sin(an)*ra],1); out=np.full(na,9.)
        for i in range(m):
            p0,p1=xy[i],xy[(i+1)%m]; e=p1-p0; d=np.stack([np.cos(ph),np.sin(ph)],1); den=d[:,0]*e[1]-d[:,1]*e[0]; s=(p0[0]*e[1]-p0[1]*e[0])/np.where(np.abs(den)<1e-6,1e-6,den); q=(p0[0]*d[:,1]-p0[1]*d[:,0])/np.where(np.abs(den)<1e-6,1e-6,-den)*-1; hit=d*s[:,None]; along=((hit-p0)@e)/(e@e); ok=(s>0)&(along>=-.001)&(along<=1.001); out=np.where(ok,np.minimum(out,s),out)
        out=np.where(out>5,ra.min(),out)*(1+.09*fbm(np.stack([np.cos(ph)*4,np.sin(ph)*4,0*ph+j],1),1.,4,.6,2.1,j)); rho=np.linspace(0,1,nr); RH,A=np.meshgrid(rho,ph,indexing='ij'); g=(a0+(np.cos(A)*RH*out)[...,None]*u+(np.sin(A)*RH*out)[...,None]*w); d=nz(g.reshape(-1,3)); p=beanshape(d,j); rel=shell_rel(p,900+j); n=nz(d/np.array([11.6,3.7,6.2])); curl=1.5*(RH.ravel()**2)*r.uniform(-.9,.5); o=p+n*(rel+curl)[:,None]; i_=o-n*(.26+.05*fbm(p,.8,3,.6,2.1,j))[:,None]; st=fbm(p*[.30,1.,1.],.8,5,.6,2.1,900+j); c=mix((.115,.044,.020),(.285,.128,.058),sm(-.45,.45,st)); ci=mix((.30,.165,.088),(.46,.29,.175),sm(-.4,.4,fbm(p*[.4,1,1],.9,4,.6,2.1,920+j))); f=grid(nr,na); f=np.concatenate([f,np.stack([np.arange(nr-1)*na+na-1,(np.arange(nr-1)+1)*na+na-1,(np.arange(nr-1)+1)*na,np.arange(nr-1)*na],1)]); m_=nr*na; e=np.arange((nr-1)*na,m_); e2=np.roll(e,-1); V=np.concatenate([o,i_]); V-=V.mean(0); cn=o.mean(0)-0; keep(f'hus{j}',V,np.concatenate([f,(f+m_)[:,::-1],np.stack([e,e2,e2+m_,e+m_],1)]),np.concatenate([c,ci]),k=np.full(len(V),1.))

# ── sarsaparilla: long thin roots, furrowed, tied in a bundle ──
def sarsaparilla():
    r=np.random.default_rng(41); b=Bag(); X=np.array([0,0,0.]); rows=[(7,0.),(6,1.),(5,2.),(4,3.),(2,4.)]; made=[]
    for cnt,lv in rows:
        for i in range(cnt):
            q=(i-(cnt-1)/2)*4.9+r.normal()*.5; y=2.3+lv*4.05; L=r.uniform(70,98); rad=r.uniform(1.85,2.65); n,s=300,40; t=np.linspace(-.5,.5,9); sq=lambda t:.62+.38*np.minimum(np.abs(t)*3.2,1)**1.5; off=r.normal()*7; P=np.stack([t*L+off,(y-1.8)*sq(t)+2.2+r.normal(size=9)*.55*np.abs(t)*2,q*sq(t)*(1+.35*np.abs(t))+np.cumsum(r.normal(size=9)*.75)*np.abs(t)*1.6],1); P=curve(P,n); a=np.linspace(0,2*np.pi,s,endpoint=False); T,A=np.meshgrid(np.linspace(0,1,n),a,indexing='ij'); sd=int(r.integers(1e4)); tw=r.normal()*1.5; k=r.integers(5,9); fur=np.cos(A*k+tw*T*3+1.6*fbm(np.stack([T.ravel()*L*.05,A.ravel()*0,0*T.ravel()+sd],1),1.,3,.5,2.1,sd).reshape(T.shape)); fine=fbm(np.stack([np.cos(A).ravel()*3.4,np.sin(A).ravel()*3.4,T.ravel()*L*.08],1),1.,4,.6,2.1,sd,ridged=True).reshape(T.shape); lump=fbm(np.stack([T.ravel()*L*.11,0*T.ravel(),0*T.ravel()+sd],1),1.,3,.55,2.1,sd+1).reshape(T.shape); crack=sm(.55,.72,fbm(np.stack([T.ravel()*L*.42,np.cos(A).ravel()*.4,np.sin(A).ravel()*.4+sd],1),1.,2,.5,2.1,sd+2).reshape(T.shape)); h=.15*np.sign(fur)*np.abs(fur)**.6+.09*fine+.12*lump-.10*crack; v,f=tube(P,rad*np.interp(np.linspace(0,1,n),[0,.03,.95,1],[.86,1,.82,.62]),s,h); tone=r.uniform(.75,1.25); c=mix((.050,.021,.011),(.255,.118,.054),np.clip(.48+.42*np.sign(fur)*np.abs(fur)**.6+.35*fine,0,1)); c=mix(c,(.36,.235,.145),sm(.25,.6,lump+.4*fine)*.35); c=mix(c,(.040,.018,.010),crack*.6)*tone; b.add(v,f,c.reshape(-1,3)); made.append(P)
            for e in(0,n-1):
                rr=np.linspace(0,1,7); RH,A2=np.meshgrid(rr,a,indexing='ij'); ring=v.reshape(n,s,3)[e]; cen=ring.mean(0); pt=cen+(ring[None]-cen)*RH[...,None]; cc=mix((.42,.27,.145),(.20,.10,.05),sm(.55,.75,RH)); cc=mix(cc,(.62,.44,.26),np.exp(-((RH-.42)/.12)**2)); g=grid(7,s); g=np.concatenate([g,np.stack([np.arange(6)*s+s-1,(np.arange(6)+1)*s+s-1,(np.arange(6)+1)*s,np.arange(6)*s],1)]); b.add(pt.reshape(-1,3),g if e else g[:,::-1],cc.reshape(-1,3))
            for z in range(r.integers(2,6)):
                i0=int(r.uniform(.05,.95)*n); d=nz(r.normal(size=3)+[0,.7,0]); q0=P[i0]; ln=r.uniform(5,17); Q=curve([q0,q0+d*ln*.35,q0+d*ln*.7+r.normal(size=3)*1.8+[0,-.4,0],q0+d*ln+r.normal(size=3)*3+[0,-1.6,0]],16); v,f=tube(Q,np.linspace(.30,.10,16),5); b.add(v,f,(.17,.085,.042))
    b.keep('sar');
    # the twine: three turns pulled tight, a knot and two ends
    b=Bag(); allp=np.concatenate([p[130:170] for p in made]); cy,cz=allp[:,1].mean(),allp[:,2].mean(); an=np.linspace(0,2*np.pi,160,endpoint=False); prof=np.array([(((allp[:,2]-cz)*np.cos(x)+(allp[:,1]-cy)*np.sin(x))).max()+3.0 for x in an]); prof=nd.gaussian_filter1d(prof,3.,mode='wrap')
    t=np.linspace(0,2*np.pi*3.15,900); R=np.interp(t%(2*np.pi),an,prof,period=2*np.pi); P=np.stack([2.+(t/(2*np.pi)-1.5)*2.1+.25*np.sin(t*1.7),cy+R*np.sin(t),cz+R*np.cos(t)],1); ends=[P]; top=P[np.argmax(P[:,1])]; ends+= [curve([top+[0,.4,0],top+[4,2.6,2.],top+[10,1.2,6],top+[17,-4.,9.5]],150),curve([top+[0,.4,0],top+[-3,2.4,3.],top+[-7,.6,8],top+[-10,-5.,12.]],130),curve([top+[-1.9,.2,-.7],top+[-.6,1.6,1.2],top+[1.7,1.2,.6],top+[1.6,.1,-1.4],top+[-.9,1.1,-1.2],top+[-1.8,.4,.6]],110)]
    for P in ends:
        s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); T,U_,W_=frame(P)
        for y in range(3): q=s*2.6+y*2.094; pp=P+.36*(np.cos(q)[:,None]*U_+np.sin(q)[:,None]*W_); v,f=tube(pp,.40,6); b.add(v,f,mix((.36,.235,.12),(.56,.41,.235),sm(-.4,.4,fbm(np.repeat(pp,6,0),.7,3,.6,2.1,y))))
        m=int(s[-1]*4.5); i=r.integers(0,len(P),m); d=nz(r.normal(size=(m,3)))
        for x in range(m): q=P[i[x]]; v,f=tube(np.array([q,q+d[x]*r.uniform(.6,1.2)+T[i[x]]*.5,q+d[x]*r.uniform(1.,2.4)+T[i[x]]*1.4]),np.array([.045,.035,.02]),3); b.add(v,f,(.60,.46,.28))
    b.keep('twi')

# ── sorrel ──
def sorrel():
    for j in range(8):
        r=np.random.default_rng(820+j); nt,nw=120,45; L=1.; t=np.linspace(0,1,nt); w=np.linspace(-1,1,nw); T,W=np.meshgrid(t,w,indexing='ij'); wid=.155*np.sin(np.clip(T,0,1)**.74*np.pi)**.72*(1+.10*np.sin(T*9+j))+.004; lobe=.085*np.exp(-((T-.045)/.035)**2); wd=np.maximum(wid,0)+lobe; P3=np.stack([T.ravel()*9,W.ravel()*1.1,np.full(T.size,j*5.)],1); und=fbm(P3,.55,4,.55,2.1,820+j).reshape(T.shape); wave=np.sin(T*(26+3*r.normal())+2.*r.normal()+W*1.2)*np.abs(W)**2.2*.017; arch=r.uniform(.6,1.5); th=1.15-arch*2.0*T+.18*np.sin(T*5+j); dy=np.cumsum(np.sin(th),0)/nt; dx=np.cumsum(np.cos(th),0)/nt; tw=(r.normal()*.55)*T+.35*r.normal(); y_=np.abs(W)*wd*.26+wave+.020*und; z_=W*wd
        vein=np.abs(np.sin((T*17-np.abs(W)*wd*13)*np.pi*1.0)); vn=np.exp(-(vein/.13)**2)*sm(1.,.80,np.abs(W))*sm(.0,.08,np.abs(W)); rib=np.exp(-(W*wd/.0075)**2); net=np.clip(fbm(np.stack([T.ravel()*42,W.ravel()*wd.ravel()*42,0*T.ravel()+j],1),1.,3,.6,2.1,j,ridged=True).reshape(T.shape),-1,1); y_=y_-.0035*vn-.006*rib+.0022*net*(1-vn)
        c_,s_=np.cos(tw),np.sin(tw); Y=y_*c_-z_*s_*1.; Z=y_*s_+z_*c_; nx,ny=-np.sin(th),np.cos(th); p=np.stack([dx+nx*Y,dy+ny*Y,Z],-1); blot=fbm(P3,.22,4,.6,2.1,830+j).reshape(T.shape); c=mix((.050,.118,.014),(.115,.210,.026),sm(-.45,.45,und+.6*blot)); c=mix(c,(.185,.265,.060),np.clip(vn*.62,0,1)); c=mix(c,(.30,.115,.065),rib*np.clip(1-T*1.1,0,1)**.7); c=mix(c,(.225,.300,.080),rib*sm(.35,.9,T)*.7); c=mix(c,(.27,.185,.035),sm(.34,.62,blot+.35*np.abs(W)**4+.25*sm(.86,1.,T))*.75); c=mix(c,(.16,.055,.030),np.exp(-((np.abs(W)-1)/.05)**2)*.45*sm(-.1,.4,und)); b=Bag(); b.add(p.reshape(-1,3),grid(nt,nw),c.reshape(-1,3),(1-.8*rib-.35*vn).ravel())
        d0=np.array([np.cos(1.15),np.sin(1.15),0]); st=curve([p[0,nw//2]-d0*.42+[-.05,-.02,0],p[0,nw//2]-d0*.20,p[0,nw//2],p[3,nw//2]],40); v,f=tube(st,np.linspace(.016,.012,40),10); b.add(v,f,mix((.36,.060,.045),(.24,.21,.075),np.repeat(np.linspace(0,1,40),10)),.2); b.keep(f'sor{j}')
        q=r.integers(6,nt-8,900),r.integers(4,nw-4,900); a,b_=np.gradient(p,axis=0),np.gradient(p,axis=1); nn=nz(np.cross(b_,a)); nn*=np.sign(nn[...,1:2]+1e-9); g=nn[q][:,1]>.45; OUT[f'sor{j}_dp']=p[q][g][:60].astype(np.float32); OUT[f'sor{j}_dn']=nn[q][g][:60].astype(np.float32)

# ── elderflower, juniper, meadowsweet ──
def flowers():
    for j in range(5):
        r=np.random.default_rng(860+j); b=Bag(); nt,nw=16,13
        for k in range(5):
            a=k/5*2*np.pi+r.normal()*.10; t=np.linspace(0,1,nt); w=np.linspace(-1,1,nw); T,W=np.meshgrid(t,w,indexing='ij'); wd=.46*np.sin(np.clip(T*.90+.055,0,1)*np.pi)**.62*(.45+.62*T); x=.10+T*(1-.10*np.abs(W)**2.5*(T>.7)); y=.30*T**1.7*r.uniform(.4,1.3)+.13*np.abs(W)**2*T+.030*np.sin(W*5+T*7+k)-.03; d=np.array([np.cos(a),0,np.sin(a)]); s=np.array([-np.sin(a),0,np.cos(a)]); v=d*x[...,None]+s*(W*wd)[...,None]+np.array([0,1.,0])*y[...,None]; c=mix((.80,.765,.60),(.885,.870,.775),sm(0,.6,T)); b.add(v.reshape(-1,3),grid(nt,nw),c.reshape(-1,3),1.)
            a2=a+np.pi/5; Q=curve([(0,.05,0),(np.cos(a2)*.28,.34,np.sin(a2)*.28),(np.cos(a2)*.58,.62,np.sin(a2)*.58)],7); v,f=tube(Q,.022,5); b.add(v,f,(.86,.85,.70),1.); q=nz(np.random.default_rng(3).normal(size=(60,3))); P=Q[-1]+np.array([0,.02,0]); u=np.linspace(0,np.pi,8); z=np.linspace(0,2*np.pi,9)[:-1]; UU,ZZ=np.meshgrid(u,z,indexing='ij'); v=P+np.stack([np.sin(UU)*np.cos(ZZ)*.085,np.cos(UU)*.060,np.sin(UU)*np.sin(ZZ)*.085],-1).reshape(-1,3); f=grid(8,8); f=np.concatenate([f,np.stack([np.arange(7)*8+7,(np.arange(7)+1)*8+7,(np.arange(7)+1)*8,np.arange(7)*8],1)]); b.add(v,f,(.80,.58,.12),0.)
        u=np.linspace(0,np.pi/1.6,8); z=np.linspace(0,2*np.pi,13)[:-1]; UU,ZZ=np.meshgrid(u,z,indexing='ij'); v=np.stack([np.sin(UU)*np.cos(ZZ)*.13,.02+np.cos(UU)*.13,np.sin(UU)*np.sin(ZZ)*.13],-1).reshape(-1,3); f=grid(8,12); f=np.concatenate([f,np.stack([np.arange(7)*12+11,(np.arange(7)+1)*12+11,(np.arange(7)+1)*12,np.arange(7)*12],1)]); b.add(v,f,(.62,.66,.30),.3); b.keep(f'eld{j}')
    # a juniper berry: three scales grown together, a dusty bloom rubbed off in places
    for j in range(6):
        r=np.random.default_rng(880+j); n,m=90,120; u=np.linspace(0,np.pi,n); z=np.linspace(0,2*np.pi,m,endpoint=False); UU,ZZ=np.meshgrid(u,z,indexing='ij'); d=np.stack([np.sin(UU)*np.cos(ZZ),np.cos(UU),np.sin(UU)*np.sin(ZZ)],-1); q=d.reshape(-1,3); lo=fbm(q,1.3,3,.5,2.1,880+j).reshape(n,m); wr=fbm(q,3.4,4,.6,2.1,890+j,ridged=True).reshape(n,m); tri=np.abs(np.cos(1.5*ZZ+.3)); seam=np.exp(-(tri/.10)**2)*sm(.52,.10,UU); tipc=np.exp(-(UU/.16)**2); R=1+.055*lo+.012*wr*(j%2)-.06*seam-.05*tipc+.03*np.exp(-((UU-.24)/.08)**2); v=(d*R[...,None]*[1,.95,1]).reshape(-1,3); fb=fbm(q,2.1,5,.62,2.1,900+j).reshape(n,m); bloom=sm(-.28,.32,fb+.25*lo); c=mix((.013,.011,.024),(.125,.150,.235),bloom*.85); c=mix(c,(.085,.030,.020),(sm(.35,.6,fbm(q,.9,3,.5,2.1,910+j).reshape(n,m))*.5)); c=mix(c,(.12,.085,.045),np.clip(seam*.7+tipc*.6,0,1)); f=grid(n,m); f=np.concatenate([f,np.stack([np.arange(n-1)*m+m-1,(np.arange(n-1)+1)*m+m-1,(np.arange(n-1)+1)*m,np.arange(n-1)*m],1)]); keep(f'jun{j}',v,f[:,::-1],c.reshape(-1,3),k=bloom.ravel())
    # meadowsweet: buds like beads and open flowers with a beard of stamens
    for j in range(4):
        r=np.random.default_rng(930+j); b=Bag(); u=np.linspace(0,np.pi,14); z=np.linspace(0,2*np.pi,18,endpoint=False); UU,ZZ=np.meshgrid(u,z,indexing='ij'); f0=grid(14,18); f0=np.concatenate([f0,np.stack([np.arange(13)*18+17,(np.arange(13)+1)*18+17,(np.arange(13)+1)*18,np.arange(13)*18],1)])
        if j<2: R=1+.05*np.cos(ZZ*5)*np.sin(UU); v=np.stack([np.sin(UU)*np.cos(ZZ)*R,np.cos(UU)*.92,np.sin(UU)*np.sin(ZZ)*R],-1); c=mix((.80,.765,.60),(.50,.55,.27),sm(2.1,2.7,UU)); b.add(v.reshape(-1,3),f0[:,::-1],c.reshape(-1,3),.6)
        else:
            for k in range(5): a=k/5*6.283+r.normal()*.12; t=np.linspace(0,1,9); w=np.linspace(-1,1,7); T,W=np.meshgrid(t,w,indexing='ij'); wd=.62*np.sin(np.clip(T*.86+.08,0,1)*np.pi)**.7; d=np.array([np.cos(a),0,np.sin(a)]); s=np.array([-np.sin(a),0,np.cos(a)]); v=d*(.12+1.45*T)[...,None]+s*(W*wd)[...,None]+np.array([0,1.,0])*(.50*T**1.6*r.uniform(.2,1.2)+.16*W**2)[...,None]; b.add(v.reshape(-1,3),grid(9,7),(.865,.845,.71),1.)
            for k in range(22): d=nz(np.array([r.normal(),r.uniform(.7,1.9),r.normal()])); l=r.uniform(1.2,1.9); v,f=tube(np.array([d*.08,d*l*.6,d*l+r.normal(size=3)*.05]),.030,4); b.add(v,f,(.88,.86,.72),1.); q=d*l; v,f=tube(np.array([q-[0,.055,0],q,q+[0,.055,0]]),np.array([.05,.095,.05]),6); b.add(v,f,(.80,.70,.36),.2)
        b.keep(f'mea{j}')
if __name__=='__main__':
    only=sys.argv[1:]; L=dict(ginger=gingers,bark=barks,hib=hibiscus,chi=chicory,cocoa=cocoa,sars=sarsaparilla,sorrel=sorrel,flowers=flowers)
    if only and os.path.exists(HERE+'/goods.npz'): OUT.update(np.load(HERE+'/goods.npz'))
    for k,f in L.items():
        if not only or k in only: f()
    np.savez_compressed(HERE+'/goods.npz',**OUT); Q={}
    for k,v in OUT.items():   # whole numbers, each as the step from the one before: a third of the weight
        if k[-2:] in('_v','_u'): lo,hi=v.min(0),v.max(0); s=(hi-lo)/65535; s[s==0]=1; Q[k+'q']=np.diff(np.round((v-lo)/s).astype(np.int32),axis=0,prepend=0).astype(np.int16); Q[k+'s']=np.stack([lo,s]).astype(np.float64)
        elif k[-2:]=='_f': Q[k+'q']=np.diff(v.astype(np.int64),axis=0,prepend=0).astype(np.int32)
        elif k[-2:]=='_c': Q[k+'q']=np.round(np.clip(v.astype(np.float32),0,1)**.5*255).astype(np.uint8)
        elif k[-2:]=='_k': Q[k+'q']=np.round(np.clip(v.astype(np.float32),0,1)*255).astype(np.uint8)
        else: Q[k]=v
    np.savez_compressed(HERE+'/goods_q.npz',**Q); print('%.1f MB'%(os.path.getsize(HERE+'/goods_q.npz')/1e6))
