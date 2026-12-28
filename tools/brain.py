from sdf import *
from heart import vessel
from scipy.ndimage import map_coordinates, gaussian_filter
def band(seed,n=176,L=20.,wl=1.25,bw=.22,squash=(1,1,1)):
    """periodic band-passed noise, unit rms: its zero set winds like sulci"""
    r=np.random.default_rng(seed); W=np.fft.rfftn(r.normal(size=(n,n,n)))
    k=np.fft.fftfreq(n,L/n); kz=np.fft.rfftfreq(n,L/n); K=np.sqrt((k[:,None,None]*squash[0])**2+(k[None,:,None]*squash[1])**2+(kz[None,None,:]*squash[2])**2)
    W*=np.exp(-((K*wl-1)/bw)**2/2); a=np.fft.irfftn(W,s=(n,n,n),axes=(0,1,2)); return (a/a.std()).astype(np.float32),L
def samp(vol,L,X,Y,Z):
    n=vol.shape[0]; c=[(q/L*n)%n for q in (X,Y,Z)]; return map_coordinates(vol,c,order=1,mode='grid-wrap')
def smax(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.maximum(a,b)+h*h*k/4
class Brain:
    """x: left-right, y: up, z: front (+) to back (-)"""
    def __init__(s):
        s.c=Prog(); p=s.c
        for sg,reg in ((-1,0),(1,1)):
            X=lambda x:sg*x
            p.sup((X(2.7),1.55,.1),(3.55,4.35,7.6),e=2.35,op='set',reg=reg)                 # hemisphere
            p.ell((X(2.2),1.6,4.2),(2.9,3.45,3.35),k=1.2,reg=reg)                             # frontal pole
            p.ell((X(2.1),1.2,-4.8),(2.8,3.3,2.95),k=1.2,reg=reg)                              # occipital pole
            p.cone((X(3.9),-2.05,3.3),(X(4.3),-1.65,-2.6),1.65,1.9,k=.5,reg=reg,squash=(1,.92,1))   # temporal lobe
            p.plane((X(-1),0,0),-.045,op='si',k=.3,reg=reg)                                    # midline
            p.ell((X(1.4),-3.6,-.2),(3.2,2.3,5.6),op='ssub',k=.8,reg=reg)                      # hollow base
            p.tube([(X(4.2),-.55,4.9),(X(6.0),-.35,3.2),(X(6.5),.25,.8),(X(6.35),.95,-1.4)],[.34,.32,.26,.1],op='ssub',k=.5,reg=reg)     # lateral fissure
        p.comb(1,op='u')
        s.b=Prog(); q=s.b                                                                  # cerebellum
        for sg in (-1,1): q.ell((sg*2.15,-2.95,-4.55),(2.75,1.85,2.35),op='set' if sg<0 else 'su',k=.35,R=frame((sg*-.12,1,.22)))
        q.ell((0,-2.8,-4.9),(1.0,1.75,1.9),k=.4)
        s.s=Prog(); t=s.s                                                                  # brainstem
        t.ell((0,-2.7,-1.35),(1.6,1.65,1.35),op='set'); vessel(t,[(0,-2.0,-1.7),(0,-4.2,-2.15),(0,-5.9,-2.75),(0,-7.6,-3.0)],[1.25,1.05,.82,.78],k=.6)
        t.ell((0,-.7,-1.4),(1.9,1.2,1.8),k=.6)
        s.inner=White(s)
        s.n,s.L=band(11,wl=1.42,bw=.2); s.n2,_=band(5,wl=2.9,bw=.3)
    def eval(s,X,Y,Z):
        X=np.asarray(X,np.float32).ravel();Y=np.asarray(Y,np.float32).ravel();Z=np.asarray(Z,np.float32).ravel()
        c=s.c.eval(X,Y,Z); n=samp(s.n,s.L,np.abs(X)+2.3+(X>0)*3.1,Y*1.06,Z*.9+samp(s.n2,s.L,X,Y,Z)*.18)
        # winding cuts .8 cm deep with rounded lips, plus the swelling of each gyrus
        c=c+.13*np.exp(-(n/.42)**2)*np.exp(-np.abs(c)/.7)-.05
        slab=np.abs(n)*.27-.040; slab=np.maximum(slab,-(c+1.05)); c=smax(c,-slab,.30)
        b=s.b.eval(X,Y,Z); f=np.abs(((Y*.93-Z*.34+.05*np.sin(X*1.3))/.34)%1-.5)*.34-.035; f=np.maximum(f,-(b+.65)); b=smax(b,-f,.09)
        st=s.s.eval(X,Y,Z); return np.minimum(np.minimum(c,b),st)
    def slices(s,ys,x0,x1,z0,z1,h):
        xs=np.arange(x0,x1+h/2,h); zs=np.arange(z0,z1+h/2,h); X,Z=np.meshgrid(xs,zs)
        with ThreadPoolExecutor(2) as ex: F=list(ex.map(lambda y:s.eval(X,np.full_like(X,y),Z).reshape(X.shape),ys))
        return np.array(F,np.float32),xs,zs
class White:
    def __init__(s,b): s.b=b
    def slices(s,*a): 
        F,x,z=s.b.slices(*a); return F+.30,x,z
class Gut:
    """large bowel frame with haustra, small bowel coils inside, stomach-free"""
    def __init__(s):
        p=s.p=Prog()
        col=[(-4.6,-5.0,.3),(-4.95,-3.0,.5),(-4.9,-.6,.35),(-4.75,1.9,.1),(-4.35,3.85,.0),(-2.7,4.35,1.15),(-.4,3.55,1.95),(1.9,3.95,1.6),(3.9,5.4,.45),(4.85,4.7,-.7),(5.0,2.4,-.6),(4.95,-.4,-.4),(4.75,-3.0,-.1),(3.7,-4.6,.5),(1.9,-4.55,1.05),(.9,-5.6,.6),(.35,-7.2,-.3)]
        r=[1.45,1.42,1.38,1.32,1.28,1.25,1.22,1.2,1.15,1.1,1.05,1.02,1.0,.98,.96,1.0,1.02]
        S=spline(np.hstack([np.array(col),np.array(r)[:,None]]),12); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S[:,:3],axis=0),axis=1))]
        t=np.arange(0,d[-1],.11); C=np.stack([np.interp(t,d,S[:,i]) for i in range(4)],1); s.C=C
        hau=np.abs(np.sin(np.pi*t/1.42))**.55; R=C[:,3]*(.74+.27*hau)
        for i in range(0,len(C)-1): p._add(0,'set' if i==0 else 'u',.05,0,[*C[i,:3],*C[i+1,:3],R[i],R[i+1]])
        # taenia: a cord along the front
        for i in range(0,len(C)-2,2): p.cone(C[i,:3]+V(0,0,C[i,3]*.9),C[i+2,:3]+V(0,0,C[i+2,3]*.9),.15,.15,op='su' ,k=.16) if False else None
        p.cone((-4.6,-5.2,.3),(-4.45,-5.9,.35),1.3,1.0,k=.4); p.tube([(-3.9,-6.0,.4),(-3.2,-6.6,.7),(-2.7,-7.2,.5)],[.36,.3,.24],k=.2)   # caecum + appendix
        # small bowel: a relaxed self-avoiding curve
        rg=np.random.default_rng(3); n=230; a=np.linspace(0,1,n); P=np.stack([3.0*np.sin(a*2*np.pi*3.1+.6)*np.cos(a*2.2),2.9-6.6*a+.75*np.sin(a*2*np.pi*7.2),.35+1.15*np.cos(a*2*np.pi*5.3+1)],1)+rg.normal(0,.05,(n,3))
        L=.33; rad=.72
        for it in range(700):
            D=P[:,None]-P[None]; dd=np.linalg.norm(D,axis=2)+1e-6; idx=np.abs(np.arange(n)[:,None]-np.arange(n)[None]); m=(dd<2*rad)&(idx>5)
            F=(D/dd[...,None]*((2*rad-dd)*m)[...,None]).sum(1)*.22
            Dc=P[:,None]-C[None,::4,:3]; dc=np.linalg.norm(Dc,axis=2)+1e-6; w=np.maximum(rad+C[None,::4,3]*.95-dc,0); F+=(Dc/dc[...,None]*w[...,None]).sum(1)*.18
            F-=(P-np.array((0,-.5,.4)))*np.array((.012,.01,.03)); F[1:-1]+=((P[:-2]+P[2:])/2-P[1:-1])*.25
            P=P+np.clip(F,-.12,.12)
            for k in range(3):
                e=P[1:]-P[:-1]; l=np.linalg.norm(e,axis=1,keepdims=True); c=e*(1-L/l)*.5; P[:-1]+=c; P[1:]-=c
        S=spline(P,3); u=np.arange(len(S)); Rr=rad*(.93+.07*np.sin(u*.9)); s.S=S; s.Rr=Rr
        for i in range(len(S)-1): p._add(0,'set' if i==0 else 'u',.05,2,[*S[i],*S[i+1],Rr[i],Rr[i+1]])
        p.comb(2,op='su',k=.05)
        c=Prog()
        for i in range(0,len(C)-1): c._add(0,'set' if i==0 else 'u',.05,0,[*C[i,:3],*C[i+1,:3],R[i]-.26,R[i+1]-.26])
        for i in range(len(S)-1): c._add(0,'u',.05,0,[*S[i],*S[i+1],Rr[i]-.2,Rr[i+1]-.2])
        p.mouths(c,[((.35,-7.5,-.3),1.2)]); p.plane((0,-1,0),7.55,op='i'); s.inner=c
        s.eval=p.eval; s.slices=p.slices
if __name__=='__main__':
    from preview import *
    sheet(Brain(),[(28,14),(75,12),(0,50)],'/home/claude/work/b1.jpg',center=(0,-.6,0),span=16.4,px=640,asp=1.05)
    sheet(Gut(),[(0,8),(30,14),(180,8)],'/home/claude/work/g1.jpg',center=(0,-1,0),span=16.4,px=640,asp=1.05)
