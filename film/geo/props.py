# things people bring into a room. metres, z up, standing at the origin
import sys; sys.path[:0]=['/home/claude/og/film/geo']
from kit import *
S={}
def add(k,mat,V,F,uv=None,smooth=False):
    V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); F=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]) if F.shape[1]==4 else F; uv=np.asarray(uv,np.float32) if uv is not None else np.stack([V[:,0]+V[:,1]*.37,V[:,2]+V[:,1]*.61],-1); S.setdefault(k,[]).append((mat,V,F,uv,smooth))
def tube(P,r,n=10,close=False):
    P=np.asarray(P,float); r=np.broadcast_to(r,len(P)); T=np.gradient(P,axis=0) if not close else np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12; u=np.cross(T[0],[0,0,1.]); u=u if np.linalg.norm(u)>.05 else np.cross(T[0],[1.,0,0]); u/=np.linalg.norm(u); V=[]
    for i in range(len(P)): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); v=np.cross(T[i],u); a=np.arange(n)*2*math.pi/n; V.append(P[i]+r[i]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v))
    V=np.concatenate(V); m=len(P); F=[]
    for i in range(m if close else m-1):
        for j in range(n): a,b=i*n+j,i*n+(j+1)%n; c=((i+1)%m)*n; F.append((a,b,c+(j+1)%n,c+j))
    uv=np.stack([np.repeat(np.arange(m)*.05,n),np.tile(np.arange(n)/n*.2,m)],-1); return V,F,uv
def seg(a,b,k=2): a,b=np.array(a,float),np.array(b,float); return a+(b-a)*np.linspace(0,1,k)[:,None]
def bx(a,b,c=.004):
    """box with a small chamfer"""
    a,b=np.array(a,float),np.array(b,float); m=(a+b)/2; h=(b-a)/2; c=min(c,h.min()*.45); V=[]
    for s in np.stack(np.meshgrid([-1,1],[-1,1],[-1,1],indexing='ij'),-1).reshape(-1,3):
        for ax in range(3): q=h-c; q[ax]=h[ax]; V.append(m+s*q)
    from scipy.spatial import ConvexHull
    V=np.array(V); H=ConvexHull(V); F=H.simplices.copy(); n=H.equations[:,:3]; cr=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); F[(cr*n).sum(1)<0]=F[(cr*n).sum(1)<0][:,::-1]; f=V[F]; ax=np.abs(np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0])).argmax(1); W=f.reshape(-1,3); L=np.argsort(-h); uv=np.zeros((len(W),2)); 
    for i in range(len(F)):
        o=[k for k in L if k!=ax[i]]; uv[i*3:i*3+3]=f[i][:,o]
    return W,np.arange(len(W)).reshape(-1,3),uv
def rev(prof,n=48,ang=2*math.pi):
    p=np.asarray(prof,float); a=np.linspace(0,ang,n+1); V=np.stack([p[:,0][None]*np.cos(a)[:,None],p[:,0][None]*np.sin(a)[:,None],np.broadcast_to(p[:,1][None],(n+1,len(p)))],-1).reshape(-1,3); m=len(p); i=np.arange((n+1)*m).reshape(n+1,m); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); uv=np.stack([np.repeat(a*p[:,0].max(),m),np.tile(np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))]),n+1)],-1); return V,F,uv
def mv(q,t=(0,0,0),rz=0.,rx=0.,ry=0.):
    V,F,uv=q; V=np.asarray(V,float); c,s=math.cos(rx),math.sin(rx); V=V@np.array([[1,0,0],[0,c,s],[0,-s,c]]); c,s=math.cos(ry),math.sin(ry); V=V@np.array([[c,0,-s],[0,1,0],[s,0,c]]); c,s=math.cos(rz),math.sin(rz); V=V@np.array([[c,s,0],[-s,c,0],[0,0,1]]); return V+np.array(t),F,uv
def chair(k='chair'):
    for x in (-.2,.2): add(k,'oak',*bx((x-.017,-.21,0),(x+.017,-.176,.445))); add(k,'oak',*mv(bx((-.017,-.017,0),(.017,.017,.86)),(x,.185,0),rx=-.10))
    add(k,'oak',*bx((-.235,-.235,.445),(.235,.215,.468),.006)); 
    for z in (.62,.745): add(k,'oak',*mv(bx((-.205,-.008,-.045),(.205,.008,.045)),(0,.185+z*.10,z),rx=-.10))
    for x in (-.2,.2): add(k,'oak',*bx((x-.010,-.18,.18),(x+.010,.19,.205)))
    add(k,'oak',*bx((-.2,-.203,.39),(.2,-.183,.445)))
def table(k='table',L=2.3,W=.92):
    n=6; w=W/n
    for i in range(n): add(k,'oak',*bx((-L/2,-W/2+i*w+.001,.705),(L/2,-W/2+(i+1)*w-.001,.742),.003))
    for x in (-L/2+.12,L/2-.12):
        for y in (-W/2+.09,W/2-.09): add(k,'oak',*bx((x-.032,y-.032,0),(x+.032,y+.032,.705)))
        add(k,'oak',*bx((x-.022,-W/2+.09,.62),(x+.022,W/2-.09,.70)))
def cup(k='cup'): add(k,'glaze',*rev([(0,.004),(.030,.0),(.034,.006),(.041,.045),(.043,.082),(.040,.083),(.038,.046),(.030,.010),(0,.008)]),True); add(k,'glaze',*tube([(.041+.026*math.sin(t),0,.045-.026*math.cos(t)) for t in np.linspace(0,math.pi,10)],.0042,8),True)
def ball(k='ball',r=.115): t=np.linspace(-math.pi/2,math.pi/2,25); add(k,'red',*mv(rev(np.stack([r*np.cos(t),r*np.sin(t)],-1)),(0,0,r)),True)
def bicycle(k='bike'):
    R=.335; 
    for x in (-.51,.51):
        a=np.arange(64)*2*math.pi/64; add(k,'rubber',*tube(np.stack([x+R*np.cos(a),0*a,R+R*np.sin(a)],-1),.014,10,True),True); add(k,'steel',*tube(np.stack([x+(R-.018)*np.cos(a),0*a,R+(R-.018)*np.sin(a)],-1),.009,6,True),True); add(k,'steel',*tube(seg((x,-.045,R),(x,.045,R)),.016,10),True)
        for i in range(28): t=i*2*math.pi/28; s=(-1)**i; add(k,'steel',*tube(seg((x+.02*math.cos(t+.5*s),s*.026,R+.02*math.sin(t+.5*s)),(x+(R-.02)*math.cos(t),0,R+(R-.02)*math.sin(t))),.0011,4),True)
    bb=(-.06,0,.275); st=(-.20,0,.80); hd=(.335,0,.80); h2=(.36,0,.70); rx=(-.51,0,R); 
    for a,b,r in ((bb,st,.0155),(st,hd,.0145),(bb,h2,.0165),((.33,0,.84),(.37,0,.665),.0175)): add(k,'paint',*tube(seg(a,b),r,12),True)
    for y in (-.05,.05): add(k,'paint',*tube(seg((bb[0],y*.6,bb[2]),(rx[0],y,rx[2])),.0095,8),True); add(k,'paint',*tube(seg((st[0]+.01,y*.35,st[2]-.05),(rx[0],y,rx[2])),.008,8),True); add(k,'paint',*tube([(.37,y*.8,.665),(.39,y,.60),(.43,y,.47),(.51,y,R)],.011,8),True)
    add(k,'steel',*tube(seg((-.20,0,.80),(-.235,0,.93)),.0125,10),True); s=[(-.37,.0),(-.30,.07),(-.2,.055),(-.10,.022),(-.06,.012)]
    add(k,'leather',*mv(rev([(0,.03),(.05,.028),(.075,.012),(.078,-.005),(.06,-.018),(0,-.01)],24),(-.27,0,.955)),True); add(k,'leather',*tube([(-.27,0,.952),(-.18,0,.955),(-.09,0,.948)],[.055,.030,.014],12),True)
    add(k,'steel',*tube(seg((.33,0,.84),(.32,0,.95)),.012,10),True); add(k,'steel',*tube([(.20,-.27,.965),(.30,-.25,.965),(.355,-.16,.955),(.36,0,.95),(.355,.16,.955),(.30,.25,.965),(.20,.27,.965)],.0115,10),True)
    a=np.arange(40)*2*math.pi/40; add(k,'steel',*tube(np.stack([bb[0]+.092*np.cos(a),0*a-.045,bb[2]+.092*np.sin(a)],-1),.004,6,True),True)
    for s in (-1,1): add(k,'steel',*tube(seg((bb[0],s*.055,bb[2]),(bb[0]+s*.12,s*.062,bb[2]+s*.12)),.008,8),True); add(k,'rubber',*bx((bb[0]+s*.12-.045,s*.115-.045,bb[2]+s*.12-.01),(bb[0]+s*.12+.045,s*.115+.045,bb[2]+s*.12+.01)))
def sheet(k,w=2.2,h=1.75,seed=1,wind=.16,fold=.5):
    r=np.random.default_rng(seed); n,m=150,110; u=np.linspace(0,1,n); v=np.linspace(0,1,m); U,V_=np.meshgrid(u,v,indexing='ij'); y=0*U
    for i in range(7): f=r.uniform(3,13); y+=r.uniform(.3,1)*.030*fold*np.sin(2*math.pi*f*U+r.uniform(0,6)+V_*r.uniform(-1.5,1.5))*(.25+V_)**.8
    y+=wind*np.sin(math.pi*V_*.62)*(.6+.4*np.sin(U*4.+seed)); x=(U-.5)*w*(1-.03*V_); z=-h*V_*(1-.03*wind*6*V_)-.05*np.sin(math.pi*U)*(1-V_*.3); i=np.arange(n*m).reshape(n,m); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); add(k,'linen',np.stack([x,y,z],-1).reshape(-1,3),F,np.stack([U*w,V_*h],-1).reshape(-1,2),True)
    for t in (.03,.35,.66,.97): add(k,'oak',*bx(((t-.5)*w-.006,-.010,-.045-.05*math.sin(math.pi*t)),((t-.5)*w+.006,.010,.03-.05*math.sin(math.pi*t))))
def ladder(k='ladder',H=3.4):
    for x in (-.21,.21): add(k,'alu',*bx((x-.012,-.032,0),(x+.012,.032,H)))
    for i in range(int(H/.28)): add(k,'alu',*tube(seg((-.2,0,.25+i*.28),(.2,0,.25+i*.28)),.014,10),True)
def hammock(k='hammock',L=3.6,d=.95):
    n,m=90,28; U,V_=np.meshgrid(np.linspace(0,1,n),np.linspace(-1,1,m),indexing='ij'); w=.05+.62*np.sin(math.pi*U)**.55; x=(U-.5)*L; sag=-d*4*U*(1-U); y=V_*w; z=sag+ (np.abs(V_)**2.2)*.30*np.sin(math.pi*U)+.012*np.sin(V_*26+U*3)*np.sin(math.pi*U); i=np.arange(n*m).reshape(n,m); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); add(k,'canvas',np.stack([x,y,z],-1).reshape(-1,3),F,np.stack([U*L,V_*.6],-1).reshape(-1,2),True)
    for s in (-1,1): 
        for j in range(-3,4): add(k,'rope',*tube(seg((s*L/2,j*.016,-.0+abs(j)*.004),(s*(L/2+.75),0,.42)),.0035,5),True)
def umbrella(k='umb',R=.56):
    n=8; a=np.linspace(0,2*math.pi,n*12+1); t=np.linspace(0,1,16); A,T=np.meshgrid(a,t,indexing='ij'); ph=(A*n/(2*math.pi))%1; sc=1-.10*np.sin(math.pi*ph)*T**2; r=R*np.sin(T*1.12)/math.sin(1.12)*sc; z=.30*np.cos(T*1.12)-.30*math.cos(1.12)-.03*np.sin(math.pi*ph)*T; i=np.arange(A.size).reshape(A.shape); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); add(k,'yellow',np.stack([r*np.cos(A),r*np.sin(A),z],-1).reshape(-1,3),F,np.stack([A*R,T*R],-1).reshape(-1,2),True)
    for j in range(n): q=j*2*math.pi/n; add(k,'steel',*tube([(R*math.sin(s*1.12)/math.sin(1.12)*math.cos(q),R*math.sin(s*1.12)/math.sin(1.12)*math.sin(q),.30*math.cos(s*1.12)-.30*math.cos(1.12)-.006) for s in np.linspace(0,1,10)],.0022,5),True)
    add(k,'steel',*tube(seg((0,0,.22),(0,0,-.56)),.0055,8),True); add(k,'oak',*tube([(0,0,-.55),(0,0,-.66),(.02,0,-.70),(.06,0,-.70),(.075,0,-.66)],.011,10),True)
def swing(k='swing',H=4.6,a=0.):
    L=H-.55; add(k,'oak',*mv(bx((-.24,-.10,-.015),(.24,.10,.015)),(0,-L*math.sin(a),H-L*math.cos(a)),rx=-a))
    for x in (-.21,.21): add(k,'rope',*tube(seg((x,0,H),(x,-L*math.sin(a),H-L*math.cos(a)-.02),12),.009,8),True)
def deck(k='deck'):
    for x in (-.29,.29): add(k,'oak',*mv(bx((-.014,-.02,-.62),(.014,.02,.74)),(x,0,.40),rx=.98)); add(k,'oak',*mv(bx((-.014,-.02,-.50),(.014,.02,.52)),(x*.93,.03,.34),rx=-.92))
    p=[(-.52,.27),(-.40,.255),(-.2,.215),(0,.20),(.16,.26),(.32,.42),(.46,.62),(.58,.83)]; q=np.array(p); t=np.linspace(0,len(q)-1,60); y=np.interp(t,range(len(q)),q[:,0]); z=np.interp(t,range(len(q)),q[:,1]); from scipy.ndimage import gaussian_filter1d as g1; y=g1(y,3,mode='nearest'); z=g1(z,3,mode='nearest'); X=np.linspace(-.255,.255,14); V=np.stack([np.tile(X,60),np.repeat(y,14),np.repeat(z,14)-.02*np.tile(1-(X/.255)**2,60)],-1); i=np.arange(60*14).reshape(60,14); add(k,'canvas',V,np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),np.stack([np.tile(X,60),np.repeat(t*.03,14)],-1),True)
    for a in ((-.56,.28),(.62,.86)): add(k,'oak',*tube(seg((-.30,a[0],a[1]),(.30,a[0],a[1])),.014,10),True)
def pendant(k='pend',L=2.3): add(k,'black',*tube(seg((0,0,0),(0,0,-L)),.003,6),True); add(k,'enamel',*mv(rev([(.02,.0),(.035,-.01),(.05,-.06),(.12,-.13),(.21,-.20),(.245,-.245),(.242,-.246),(.205,-.198),(.115,-.127),(.045,-.058),(.0,-.05)],64),(0,0,-L)),True); add(k,'bulb',*mv(rev([(0,.045),(.03,.034),(.045,0),(.03,-.034),(0,-.045)],24),(0,0,-L-.16)),True)
def flamp(k='flamp'): add(k,'black',*rev([(0,.0),(.14,0),(.14,.012),(.012,.02),(.0,.02)],40),True); add(k,'black',*tube([(0,0,.02),(0,0,1.35),(.02,0,1.48),(.10,0,1.56),(.20,0,1.55)],.009,10),True); add(k,'enamel',*mv(rev([(.012,.03),(.035,.02),(.09,-.06),(.115,-.12),(.112,-.12),(.085,-.058),(.0,.015)],48),(.22,0,1.53),ry=.35),True); add(k,'bulb',*mv(rev([(0,.03),(.02,.022),(.028,0),(.02,-.022),(0,-.03)],20),(.20,0,1.47)),True)
def projector(k='proj'): add(k,'black',*bx((-.13,-.17,.62),(.13,.15,.80),.012)); add(k,'steel',*mv(rev([(0,0),(.045,0),(.045,.09),(.036,.09),(.034,.03),(0,.03)],40),(.02,.15,.715),rx=-math.pi/2),True); 
def stool(k='stool'):
    add(k,'oak',*mv(rev([(0,0),(.165,0),(.17,.006),(.17,.026),(.163,.032),(0,.032)],48),(0,0,.585)),True)
    for i in range(3): a=i*2*math.pi/3+.4; add(k,'oak',*tube(seg((.10*math.cos(a),.10*math.sin(a),.59),(.19*math.cos(a),.19*math.sin(a),0)),[.016,.012],10),True)
def books(k='books'):
    r=np.random.default_rng(4); z=0
    for i in range(6): t=r.uniform(.018,.042); add(k,['paper','red','paper','yellow','black','paper'][i],*mv(bx((-.105-.02*r.random(),-.15,0),(.105,.15,t),.002),(r.uniform(-.015,.015),r.uniform(-.015,.015),z),rz=r.uniform(-.25,.25))); z+=t
def plane(k='plane'): add(k,'paper',[(0,.16,0),(-.075,-.13,.02),(-.008,-.13,.0),(0,-.13,-.045),(.008,-.13,0),(.075,-.13,.02)],[(0,1,2),(0,2,3),(0,3,4),(0,4,5)])
def tub(k='tub'):
    t=np.linspace(0,1,14); a=np.linspace(0,2*math.pi,73); A,T=np.meshgrid(a,t,indexing='ij')
    for o,s in ((0,1),(.03,-1)): h=.56-o; X=(.60+.22*T**.6-o)*np.sign(np.cos(A))*np.abs(np.cos(A))**.72; Y=(.26+.12*T**.6-o)*np.sign(np.sin(A))*np.abs(np.sin(A))**.86; Z=o+T**1.0*(h)+.10*T*np.cos(A)**4; i=np.arange(A.size).reshape(A.shape); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); add(k,'glaze',np.stack([X,Y,Z],-1).reshape(-1,3),F if s>0 else F[:,::-1],None,True)
def tv(k='tv'): add(k,'black',*bx((-.30,-.21,.0),(.30,.21,.44),.03)); add(k,'black',*bx((-.2,.2,.06),(.2,.34,.36),.05))
for f in (chair,table,cup,ball,bicycle,ladder,hammock,umbrella,swing,deck,pendant,flamp,projector,stool,books,plane,tub,tv): f()
swing('swing2',4.6,.42); sheet('sheetA',2.3,1.8,1); sheet('sheetB',1.9,1.7,5,.12); sheet('sheetC',1.5,1.1,9,.2)
o={}; names=[]
for k,L in S.items():
    for i,(m,V,F,uv,s) in enumerate(L): pass
    by={}
    for (m,V,F,uv,s) in L: by.setdefault((m,s),[]).append((V,F,uv))
    for (m,s),q in by.items():
        n=0; VV=[];FF=[];UU=[]
        for V,F,uv in q: VV.append(V); FF.append(F+n); UU.append(uv); n+=len(V)
        j=len(names); names.append('%s|%s|%d'%(k,m,s)); o['V%d'%j]=np.concatenate(VV).astype(np.float32); o['F%d'%j]=np.concatenate(FF).astype(np.int32); o['U%d'%j]=np.concatenate(UU).astype(np.float32)
np.savez_compressed('/home/claude/og/film/geo/props.npz',names=np.array(names),**o); print(len(S),'props',sum(len(o[k]) for k in o if k[0]=='F'),'faces')
