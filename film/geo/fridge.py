# the fridge of two in the morning, with what one finds in it. the same place, size and colours as before; what was a row of blocks is now food
import sys,math,numpy as np; sys.path[:0]=['/home/claude/og/film/geo']
exec(open('/home/claude/og/film/geo/props.py').read().split('\ndef chair')[0])   # only the helpers: rev, bx, mv
G='/home/claude/og/film/geo/'; O={}
W,D,H,T=.74,.68,1.88,.055
def add(mat,V,F,U=None,s=False):
    V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); F=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]) if F.shape[1]==4 else F; U=np.asarray(U,np.float32) if U is not None else V[:,[0,2]]; O.setdefault((mat,int(s)),[]).append((V,F,U))
def tube(P,r,n=12):
    P=np.asarray(P,float); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); u=np.cross(T_[0],[0,0,1.]); u=u if np.linalg.norm(u)>.05 else np.cross(T_[0],[1.,0,0]); u/=np.linalg.norm(u); V=[]
    for i in range(len(P)): u=u-T_[i]*(u@T_[i]); u/=np.linalg.norm(u); v=np.cross(T_[i],u); a=np.arange(n)*2*math.pi/n; V.append(P[i]+r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v))
    V=np.concatenate(V); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]; return V,np.array(F),V[:,[0,2]]
def ring(w,h,r,n=9):
    """a rectangle with round corners, once round"""
    a=np.linspace(0,math.pi/2,n); q=[]
    for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))): t=a+i*math.pi/2; q.append(np.stack([sx*(w/2-r)+r*np.cos(t),sy*(h/2-r)+r*np.sin(t)],-1))
    return np.concatenate(q)
def skin(mat,L,flip=False,cap=True,s=True,rz=None,t=(0,0,0),seam=()):
    """loops (width, height, radius, depth) one after another; the last one is closed"""
    R=[np.stack([q[:,0],np.full(len(q),y),q[:,1]],-1) for w,h,r,y in L for q in [ring(w,h,r)]]; n=len(R[0]); V=np.concatenate(R); i=np.arange(len(R)*n).reshape(len(R),n); F=np.stack([i[:-1],np.roll(i[:-1],-1,1),np.roll(i[1:],-1,1),i[1:]],-1).reshape(-1,4)
    if cap: V=np.concatenate([V,[R[-1].mean(0)]]); c=len(V)-1; F=np.concatenate([F,np.stack([i[-1],np.roll(i[-1],-1),np.full(n,c),np.full(n,c)],-1)])
    F=F[:,::-1] if flip else F; q=(V+np.array([0,0,0]),F,V[:,[0,2]]); q=mv(q,(0,0,0),rz) if rz is not None else q; add(mat,q[0]+np.array(t),q[1],q[2],s)
hh=H-.06; cz=.06+hh/2; C=(0,0,cz)
# the body: a pressed steel case with soft corners, a white liner drawn from one sheet
skin('mint',[(W-.10,hh-.10,.02,D/2),(W-.02,hh-.02,.045,D/2-.003),(W,hh,.055,D/2-.014),(W,hh,.055,-D/2+.012),(W-.004,hh-.004,.053,-D/2+.004),(W-.014,hh-.014,.048,-D/2),(W-2*T+.030,hh-2*T+.030,.040,-D/2)],cap=False,t=C)
skin('liner',[(W-2*T+.030,hh-2*T+.030,.040,-D/2),(W-2*T+.010,hh-2*T+.010,.036,-D/2+.002),(W-2*T,hh-2*T,.034,-D/2+.012),(W-2*T-.024,hh-2*T-.020,.034,D/2-T-.03),(W-2*T-.034,hh-2*T-.030,.032,D/2-T-.012),(W-2*T-.070,hh-2*T-.066,.026,D/2-T)],t=C)
add('black',*bx((-W/2+.04,-D/2+.05,.0),(W/2-.04,-D/2+.06,.07),.002))
for x in(-1,1):
    for y in(-1,1): add('black',*mv(rev([(0,0),(.022,0),(.022,.02),(.012,.02),(.012,.065),(0,.065)],20),(x*(W/2-.07),y*(D/2-.08),0)),True)
# the lamp under its cover, the thermostat
top=H-T-.004; add('fridgel',*bx((-.15,-D/2+.11,top-.040),(.15,-D/2+.17,top-.022),.006)); add('liner',*bx((-.18,-D/2+.09,top-.026),(.18,-D/2+.20,top+.002),.008)); add('liner',*mv(rev([(0,0),(.022,0),(.024,.004),(.024,.016),(.020,.020),(0,.020)],28),(.235,-D/2+.15,top-.02)),True)
iw=W/2-T-.004
def shelf(z):
    add('cglass',*bx((-iw,-D/2+.075,z),(iw,D/2-T-.02,z+.006),.0008)); add('liner',*bx((-iw,-D/2+.058,z-.007),(iw,-D/2+.078,z+.011),.004)); add('steel',*bx((-iw+.002,-D/2+.0565,z-.003),(iw-.002,-D/2+.0585,z+.007),.0006))
for z in(.42,.76,1.10,1.44): shelf(z)
# the drawer for greens
def cup_(mat,x,y,z,w,d,h,t=.003,dr=.92,s=True):
    L=[(w*dr,d*dr,.018,0),(w,d,.022,h),(w+.012,d+.012,.026,h),(w+.012,d+.012,.026,h-.006),(w+.004,d+.004,.024,h-.006)]; R=[np.concatenate([ring(a,b,r),np.full((36,1),q)],1) for a,b,r,q in L]; I=[np.concatenate([ring(a,b,r),np.full((36,1),q)],1) for a,b,r,q in ((w-2*t,d-2*t,.020,h),(w*dr-2*t,d*dr-2*t,.016,t))]
    for q,f in ((R,0),(I,1)): n=36; V=np.concatenate(q+[[q[0].mean(0)] if not f else [q[-1].mean(0)]]); i=np.arange(len(q)*n).reshape(len(q),n); F=np.stack([i[:-1],np.roll(i[:-1],-1,1),np.roll(i[1:],-1,1),i[1:]],-1).reshape(-1,4); e=i[0] if not f else i[-1]; c=len(V)-1; F=np.concatenate([F,np.stack([np.roll(e,-1) if not f else e,e if not f else np.roll(e,-1),np.full(n,c),np.full(n,c)],-1)]); add(mat,V+np.array([x,y,z]),F,V[:,:2],s)
cup_('frost',0,.0,.135,2*iw-.03,D-2*T-.10,.215); add('liner',*bx((-.09,-D/2+.082,.290),(.09,-D/2+.094,.312),.004)); shelf(.365)
r=np.random.default_rng(5); ball=lambda m,R,c,n=26,sq=1.: add(m,*mv(rev(np.stack([R*np.cos(np.linspace(-math.pi/2,math.pi/2,n)),sq*R*np.sin(np.linspace(-math.pi/2,math.pi/2,n))],-1),n*2),c),True)
def leaf(c,R,seed):
    q=np.random.default_rng(seed); a=np.linspace(0,2*math.pi,70); t=np.linspace(.04,1,16); A,B=np.meshgrid(a,t); w=1+.10*np.sin(A*5+seed)+.07*np.sin(A*13+q.uniform(0,6))*B; x=np.cos(A)*B*w; y=np.sin(A)*B*w; z=.62*B**2.1+.10*np.sin(A*17+q.uniform(0,6))*B**4+.05*np.sin(A*31)*B**5; n=q.normal(0,1,3); n/=np.linalg.norm(n); n[1]-=.6; V=np.stack([x,y,z],-1).reshape(-1,3)*R; th,ph=q.uniform(-.9,.9),q.uniform(0,6.28); V=mv((V,None,None),(0,0,0),ph,th)[0]; i=np.arange(16*70).reshape(16,70); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); add('salad',V+np.array(c),F,None,True)
for i in range(11): leaf((-.15+r.uniform(-.05,.05),-.07+r.uniform(-.04,.05),.25+r.uniform(-.03,.05)),r.uniform(.065,.092),i)
for x,y,z in((.06,-.14,.185),(.135,-.12,.183),(.10,-.05,.185),(.10,-.11,.246)): ball('tomato',.037,(x,y,z),sq=.88); add('stem',*mv(rev([(0,.001),(.012,.004),(.002,.005),(.0018,.014),(0,.014)],7),(x,y,z+.031)),True)
for x,y in((.20,-.13),(.215,-.05)): ball('orange',.040,(x,y,.186))
# ---- the food
def jar(x,y,z,R=.040,h=.105,food='jam',lid='gold',label=True,fill=.86,rz=0.):
    p=lambda *q: (np.array(q[0]),) and q
    add('cglass',*mv(rev([(0,0),(R*.90,0),(R,.006),(R,h*.80),(R*.86,h*.92),(R*.84,h),(R*.79,h),(R*.80,h*.92),(R*.93,h*.79),(R*.93,.010),(0,.008)],44),(x,y,z)),True); add(food,*mv(rev([(0,.009),(R*.915,.0105),(R*.918,h*fill*.90),(R*.80,h*fill),(0,h*fill)],40),(x,y,z)),True)
    a=np.linspace(0,2*math.pi,97); kn=.0012*np.sin(a*30)
    add(lid,*mv(rev([(0,h+.004),(R*.86,h+.004),(R*.93,h+.001),(R*.95,h-.003),(R*.95,h-.014),(R*.92,h-.0155)],60),(x,y,z)),True)
    if label: V,F,U=rev([(R+.0006,h*.20),(R+.0006,h*.62)],20,2.1); add('label',*mv((V,F,U),(x,y,z),-math.pi/2-1.05+rz),True); V,F,U=rev([(R+.0010,h*.30),(R+.0010,h*.40)],20,1.5); add('print1',*mv((V,F,U),(x,y,z),-math.pi/2-.75+rz),True)
def bottle(x,y,z,s=1.,mat='bglass',cap='gold',label=True,wine=.62):
    p=[(0,.004),(.018,.010),(.034,.0),(.038,.006),(.0385,.175),(.036,.198),(.024,.226),(.0155,.246),(.0145,.292),(.0165,.294),(.0165,.303),(.0145,.305)]; q=[(.0125,.305),(.0125,.246),(.021,.225),(.033,.196),(.0355,.174),(.035,.010),(0,.012)]
    add(mat,*mv(rev([(a*s,b*s) for a,b in p+q],48),(x,y,z)),True); add('wine',*mv(rev([(0,.0125*s),(.0345*s,.0112*s),(.0350*s,.174*s*min(1,wine/.6)),(0,.174*s*min(1,wine/.6))],40),(x,y,z)),True); add(cap,*mv(rev([(.0152*s,.262*s),(.0172*s,.300*s),(.0172*s,.309*s),(.015*s,.311*s),(0,.311*s)],36),(x,y,z)),True)
    if label: V,F,U=rev([(.0392*s,.060*s),(.0392*s,.140*s)],24,2.5); add('label',*mv((V,F,U),(x,y,z),-math.pi/2-1.25),True); V,F,U=rev([(.0396*s,.090*s),(.0396*s,.108*s)],20,1.6); add('print2',*mv((V,F,U),(x,y,z),-math.pi/2-.8),True)
def carton(x,y,z,rz=0.,w=.070,h=.165,band='print3'):
    q=[]; A=lambda m,V,F,U=None: add(m,*mv((V,F,U if U is not None else np.asarray(V)[:,[0,2]]),(x,y,z),rz)); A('board',*bx((-w/2,-w/2,0),(w/2,w/2,h),.0012)[:2]); a=w/2; t=.030; V=np.array([(-a,-a,h),(a,-a,h),(a,a,h),(-a,a,h),(-a,0-.0015,h+t),(a,-.0015,h+t),(-a,.0015,h+t),(a,.0015,h+t),(-a,-.0015,h+t+.016),(a,-.0015,h+t+.016),(-a,.0015,h+t+.016),(a,.0015,h+t+.016)],float); V[[4,6],0]+=.0; F=np.array([(0,1,5,4),(2,3,6,7),(4,5,9,8),(7,6,10,11),(8,9,11,10)]); A('board',V,F)
    s=.016; V2=np.array([(-a,-a,h),(-a,a,h),(-a+s,0,h+t),(a,-a,h),(a,a,h),(a-s,0,h+t)],float); A('board',V2,np.array([(1,0,2),(3,4,5)]))
    for b0,b1,m in((.030,.118,band),(.052,.092,'board')): e=.0005 if m==band else .0009; A(m,*bx((-w/2-e,-w/2-e,b0),(w/2+e,w/2+e,b1),.0008)[:2]) if m==band else A(m,*bx((-w*.30,-w/2-e,b0),(w*.30,-w/2,b1),.0004)[:2])
def tub(x,y,z,w,d,h,food,lid,rz=0.):
    n0=[len(v) for v in O.values()]; before={k:len(v) for k,v in O.items()}; cup_('frost',0,0,0,w,d,h,.002,.90); a=w*.86; b=d*.86; q=np.concatenate([ring(a,b,.016),np.zeros((36,1))],1)
    g=np.random.default_rng(int(w*1e4)+int(x*1e3)%97); m=9; X,Y=np.meshgrid(np.linspace(-1,1,26),np.linspace(-1,1,20)); Z=h*(.70+.07*np.sin(X*5+1)*np.cos(Y*4)+.03*np.sin(X*13)*np.sin(Y*11)); V=np.stack([X*a/2,Y*b/2,Z],-1).reshape(-1,3); i=np.arange(520).reshape(20,26); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); add(food,V,F,None,True); add(food,*bx((-a/2,-b/2,.004),(a/2,b/2,h*.64),.012),True)
    L=[(w-.02,d-.02,.022,h+.0035),(w-.006,d-.006,.026,h+.0035),(w+.004,d+.004,.028,h+.007),(w+.016,d+.016,.030,h+.006),(w+.018,d+.018,.031,h-.002),(w+.016,d+.016,.030,h-.010)]; R=[np.concatenate([ring(p,q_,r_),np.full((36,1),c)],1) for p,q_,r_,c in L]; V=np.concatenate(R+[[R[0].mean(0)]]); i=np.arange(len(R)*36).reshape(len(R),36); F=np.stack([i[1:],np.roll(i[1:],-1,1),np.roll(i[:-1],-1,1),i[:-1]],-1).reshape(-1,4); F=np.concatenate([F,np.stack([i[0],np.roll(i[0],-1),np.full(36,len(V)-1),np.full(36,len(V)-1)],-1)]); add(lid,V,F,V[:,:2],True)
    for k,v in O.items():
        for j in range(before.get(k,0),len(v)): V,F,U=v[j]; v[j]=(np.asarray(mv((V,F,U),(x,y,z),rz)[0],np.float32),F,U)
def pan(x,y,z,R=.078,h=.075,m='redpan'):
    add(m,*mv(rev([(0,.0),(R*.86,.0),(R*.96,.010),(R,.030),(R,h),(R*1.03,h+.002),(R*1.03,h+.006),(R*.97,h+.006),(R*.965,.030),(R*.86,.010),(0,.008)],60),(x,y,z)),True); add(m,*mv(rev([(0,h+.026),(R*.35,h+.024),(R*.75,h+.016),(R*.97,h+.008),(R*.98,h+.005),(R*.90,h+.004)],60),(x,y,z)),True); add('gold',*mv(rev([(0,h+.050),(.012,h+.050),(.0155,h+.046),(.0155,h+.042),(.007,h+.036),(.006,h+.024)],28),(x,y,z)),True)
    for s in(-1,1): t=np.linspace(0,math.pi,15); P=np.stack([s*(R*.98+.026*np.sin(t)),.034*np.cos(t),np.full(15,h*.78)],-1)+np.array([x,y,z]); add(m,*tube(P,.0055),True)
def cheese(x,y,z,rz=0.,R=.125,h=.052,a=.92):
    n=14; q=np.linspace(0,a,n); V=[(0,0,0),(0,0,h)]+[(R*math.cos(b),R*math.sin(b),c) for b in q for c in(0,h)]; F=[(1,2+2*i+1,2+2*i+3,2+2*i+3) for i in range(n-1)]+[(0,1,3,2),(0,2*n,2*n+1,1)]+[(0,2+2*i+2,2+2*i,2+2*i) for i in range(n-1)]; V=np.array(V,float); V[1:,:2]*=1.; add('cheese',*mv((V,np.array(F),V[:,:2]),(x,y,z+.012),rz)); V=np.array([(R*k*math.cos(b),R*k*math.sin(b),c) for b in q for k,c in((1.0,-.0005),(1.012,.001),(1.012,h-.001),(1.0,h+.0005))]); i=np.arange(4*n).reshape(n,4); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); add('rind',*mv((V,F,V[:,:2]),(x,y,z+.012),rz),True)
    c=np.array([.060*math.cos(rz+a/2),.060*math.sin(rz+a/2)]); add('glaze',*mv(rev([(0,.004),(.055,.004),(.062,.006),(.088,.012),(.089,.0135),(.062,.0095),(0,.008)],56),(x+c[0],y+c[1],z)),True)
def butter(x,y,z,rz=0.):
    add('glaze',*mv(bx((-.085,-.050,.0),(.085,.050,.010),.005),(x,y,z),rz)); add('butter',*mv(bx((-.055,-.030,.010),(.040,.030,.050),.004),(x,y,z),rz)); add('butter',*mv(bx((.044,-.029,.010),(.053,.030,.049),.003),(x,y,z),rz,0.,.22)); add('foil',*mv(bx((-.0565,-.0315,.0095),(-.012,.0315,.0515),.002),(x,y,z),rz))
def eggs(x,y,z,n=(3,2)):
    for i in range(n[0]):
        for j in range(n[1]): t=np.linspace(-math.pi/2,math.pi/2,20); R=.0215*np.cos(t)*(1-.10*np.sin(t)); add('egg' if (i+j)%3 else 'egg2',*mv(rev(np.stack([R,.028*np.sin(t)],-1),28),(x+i*.050,y+j*.046,z+.030)),True); add('frost',*mv(rev([(.0235,.0),(.0245,.012),(.0225,.013)],28),(x+i*.050,y+j*.046,z)),True)
Y=-D/2
# shelf by shelf, each thing where its block stood
z=1.4465; tub(-.215,Y+.17,z,.140,.115,.078,'lentil','lidY',.05); jar(-.085,Y+.165,z,.040,.105,'jam','gold'); carton(.022,Y+.17,z,.10); butter(.175,Y+.165,z,.10)
z=1.1065; cheese(-.195,Y+.110,z,1.44); tub(-.075,Y+.17,z,.115,.100,.082,'pesto','lidY',-.06); pan(.098,Y+.175,z); bottle(.245,Y+.17,z)
z=.7665; tub(-.205,Y+.17,z,.145,.110,.085,'jam','lidR',.04); bottle(-.055,Y+.165,z,.96,label=True); jar(.055,Y+.16,z,.043,.092,'mustard','lidY',True,.80); carton(.180,Y+.17,z,-.12,band='print1')
z=.4265; carton(-.235,Y+.17,z,.06,.074,.150,'print3'); ball('orange',.042,(-.120,Y+.155,z+.042)); ball('citrus',.036,(-.045,Y+.170,z+.036),sq=1.12); tub(.065,Y+.17,z,.120,.105,.074,'lentil','lidY',.03); jar(.215,Y+.165,z,.043,.118,'tomato','gold')
# ---- the door, open: soft edges, a panel pressed out of one sheet, three racks with a rail
a=math.radians(112); hinge=np.array([-W/2,Y,0]);
def door(f):
    b={k:len(v) for k,v in O.items()}; f()
    for k,v in O.items():
        for j in range(b.get(k,0),len(v)): V,F,U=v[j]; v[j]=(np.asarray(mv((V,F,U),(0,0,0),-a)[0]+hinge,np.float32),F,U)
def leafs():
    c=(W/2,0,cz); skin('mint',[(W-.09,hh-.09,.02,-.066),(W-.03,hh-.03,.05,-.062),(W-.008,hh-.008,.058,-.050),(W,hh,.060,-.034),(W,hh,.060,-.010),(W-.004,hh-.004,.058,-.003),(W-.014,hh-.014,.052,0),(W-.080,hh-.080,.040,0)],cap=False,t=c); skin('mint',[(W-.09,hh-.09,.02,-.066),(W-.14,hh-.14,.02,-.067)],flip=True,t=c)
    skin('mintp',[(W-.090,hh-.090,.036,0),(W-.100,hh-.100,.034,.010),(W-.112,hh-.112,.032,.020),(W-.130,hh-.130,.028,.024),(W-.170,hh-.170,.022,.024),(W-.182,hh-.182,.020,.020)],t=c)
    q=ring(W-.060,hh-.060,.040); P=np.stack([q[:,0]+W/2,np.full(len(q),.006),q[:,1]+cz],-1); add('gasket',*tube(np.concatenate([P,P[:2]]),.0085,8),True)
    for z in(.42,.80,1.18):
        add('mintp',*bx((.075,.018,z),(W-.075,.122,z+.014),.005)); add('cglass',*bx((.078,.116,z+.012),(W-.078,.1195,z+.078),.0008)); add('steel',*tube([(.075,.024,z+.088),(.075,.110,z+.088),(.080,.119,z+.088),(.088,.1205,z+.088),(W-.088,.1205,z+.088),(W-.080,.119,z+.088),(W-.075,.110,z+.088),(W-.075,.024,z+.088)],.0038,10),True)
        for x in(.075,W-.075): add('steel',*tube([(x,.112,z+.008),(x,.112,z+.088)],.0030,8),True)
door(leafs)
def racks():
    bottle(.150,.068,.434,.98); carton(.245,.066,.434,.05,.066,.175); jar(.335,.066,.434,.036,.120,'mustard','lidY');
    jar(.150,.066,.814,.036,.090,'jam','gold'); jar(.235,.066,.814,.034,.075,'pesto','gold'); jar(.325,.066,.814,.037,.105,'mustard','lidR')
    eggs(.140,.046,1.194,(4,2))
door(racks)
names=[];o={}
for (m,s),q in O.items():
    n=0;VV=[];FF=[];UU=[]
    for V,F,U in q: VV.append(V); FF.append(F+n); UU.append(np.asarray(U,np.float32)); n+=len(V)
    j=len(names); names.append('fridge|%s|%d'%(m,s)); o['V%d'%j]=np.concatenate(VV); o['F%d'%j]=np.concatenate(FF).astype(np.int32); o['U%d'%j]=np.concatenate(UU)
np.savez_compressed(G+'fridge.npz',names=np.array(names),**o); print(len(names),'parts',sum(len(o[k]) for k in o if k[0]=='F'),'faces',sorted({m for m,_ in O}))
