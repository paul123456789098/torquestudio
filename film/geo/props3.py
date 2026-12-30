# more things people bring into a room (version 3): cloth, food, plants in pots, toys, lamps. metres, z up, at the origin
import sys; sys.path[:0]=['/home/claude/og/film/geo']
import props as Q; from props import add,tube,seg,bx,rev,mv,S; import numpy as np, math
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1
def grid(X,Y,Z,flip=False,U=None):
    n,m=X.shape; i=np.arange(n*m).reshape(n,m); F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); F=F[:,::-1] if flip else F; return np.stack([X,Y,Z],-1).reshape(-1,3),F,(np.stack(U,-1).reshape(-1,2) if U else np.stack([X,Y],-1).reshape(-1,2))
def noise2(n,m,s,seed): r=np.random.default_rng(seed); a=gf(r.normal(size=(n,m)),s,mode='wrap'); return a/a.std()
def pillow(k,mat,w,d,h,t=(0,0,0),rz=0.,rx=0.,ry=0.,seed=0):
    a=np.linspace(-1,1,44); X,Y=np.meshgrid(a,a,indexing='ij'); e=(np.clip(1-np.abs(X)**3.2,0,1)*np.clip(1-np.abs(Y)**3.2,0,1))**.42; wr=gf(np.random.default_rng(seed).normal(size=X.shape),2.2)*.12+.10*np.sin(X*9+Y*5+seed)*(np.abs(X)**2+np.abs(Y)**2)*.10; px=X*w/2*(1-.07*(1-np.abs(Y)**2)*0-.05*np.abs(Y)**2*0); py=Y*d/2; z=h/2*e*(1+wr)
    for s in (1,-1): add(k,mat,*mv(grid(px,py,s*z,s<0),t,rz,rx,ry),True)
def bed(k='bed',W=1.62,L=2.04):
    add(k,'oak',*bx((-W/2-.05,-L/2-.05,.10),(W/2+.05,L/2+.05,.24),.012)); 
    for x in (-W/2+.12,W/2-.12):
        for y in (-L/2+.2,L/2-.2): add(k,'oak',*bx((x-.04,y-.04,0),(x+.04,y+.04,.10)))
    add(k,'oak',*bx((-W/2-.05,L/2+.02,.10),(W/2+.05,L/2+.07,.98),.012)); add(k,'cotton',*bx((-W/2,-L/2,.24),(W/2,L/2,.46),.06),True)
    pillow(k,'cotton',.74,.50,.20,(-.42,L/2-.30,.56),.06,.42,0,1); pillow(k,'cotton',.74,.50,.20,(.42,L/2-.30,.56),-.10,.42,0,2); pillow(k,'sky',.52,.42,.16,(.05,L/2-.56,.58),.16,.50,0,3)
    # duvet thrown back: a sheet that hangs over both sides
    n,m=150,120; u=np.linspace(-1,1,n); v=np.linspace(0,1,m); U,V=np.meshgrid(u,v,indexing='ij'); ww=W/2+.42; x=U*ww; over=np.clip(np.abs(x)-W/2-.02,0,9); xx=np.sign(x)*np.minimum(np.abs(x),W/2+.05+.05*np.sin(V*9+U)); y=-L/2-.10+V*(L*.70)+.07*np.sin(U*4.+1.); f=gf(np.random.default_rng(6).normal(size=U.shape),(5,9)); f/=f.std(); f2=gf(np.random.default_rng(7).normal(size=U.shape),(2.4,5)); f2/=f2.std(); z=.50+.030*f+.012*f2+.05*np.exp(-((V-.93)/.05)**2)-over*.98; fold=.020*np.sin(V*30+f*1.3)*np.clip(over/.2,0,1); xx=xx+np.sign(x)*fold; end=np.clip((.06-V)/.06,0,1); z=z-end*.30; add(k,'sage',*grid(xx,y,z,False,[U*ww,V*L]),True)
def curtain(k,mat='voile',w=1.7,h=4.35,seed=1,blow=.35,folds=11):
    n,m=220,70; U,V=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m),indexing='ij'); r=np.random.default_rng(seed); ph=2*math.pi*folds*(U+.018*np.sin(U*17+seed)); am=.050*(1+.25*V)*(1-.25*np.sin(U*9+seed)); y=am*np.sin(ph+.5*np.sin(V*2.+U*5))+blow*V**2.2*(.65+.35*np.sin(U*5.+seed))*np.sin(math.pi*np.clip(V*.72+.02,0,1)); x=(U-.5)*w*(1-.10*V+.06*V**2)+.018*np.cos(ph); z=h*(1-V)+.10*blow*V**2*np.sin(U*7); add(k,mat,*grid(x,y,z,False,[U*w*1.7,V*h]),True); add(k,'black',*tube(seg((-w/2-.12,0,h+.02),(w/2+.12,0,h+.02)),.012,10),True)
def rug(k,mats,w=2.6,d=1.8,kind='stripe'):
    n=len(mats); 
    if kind=='stripe':
        e=np.linspace(-w/2,w/2,n+1)
        for i,m in enumerate(mats): add(k,m,*bx((e[i],-d/2,0),(e[i+1],d/2,.016),.002))
    elif kind=='round':
        R=np.linspace(w/2,0,n+1)
        for i,m in enumerate(mats): add(k,m,*rev([(R[i+1],.014),(R[i],.014),(R[i]+.004,.0)] if i==0 else [(R[i+1],.014+.0005*i),(R[i],.014+.0005*i)],96),True)
    else:
        add(k,mats[0],*bx((-w/2,-d/2,0),(w/2,d/2,.014),.002)); q=[(-.72,-.32,.42,.34),(.0,-.32,.36,.52),(.72,.10,.40,.36),(-.55,.42,.52,.34),(.55,-.52,.36,.22),(.22,.55,.44,.26)]
        for i,(x,y,a,b) in enumerate(q): add(k,mats[1+i%(n-1)],*bx((x*w/2-a*w/4,y*d/2-b*d/3,.010),(x*w/2+a*w/4,y*d/2+b*d/3,.0165+.0004*i),.001))
def pot(k,mat='terra',r=.24,h=.40,soil=True):
    add(k,mat,*rev([(0,0),(r*.70,0),(r*.74,.01),(r*.97,h*.82),(r*1.06,h*.83),(r*1.08,h*.99),(r*1.04,h),(r*.95,h),(r*.92,h*.9),(r*.90,h*.80)],64),True); add(k,'soil',*rev([(0,h*.86),(r*.92,h*.86)],48))
def bowl(k,fruit='orange',n=9,r=.17,mat='glaze',seed=1):
    add(k,mat,*rev([(0,.0),(.07,.0),(.08,.012),(r*.8,.055),(r,.105),(r*.97,.108),(r*.76,.064),(0,.022)],64),True); g=np.random.default_rng(seed)
    for i in range(n): a=i*2.4; q=(i/max(1,n-1))**.5*r*.60 if i else 0; z=.075+.052*(1-(i/n))+g.uniform(-.004,.006); ball_(k,fruit,g.uniform(.034,.040),(q*math.cos(a),q*math.sin(a),z if i>2 else .125+.01*i))
def ball_(k,mat,r,c,n=22): t=np.linspace(-math.pi/2,math.pi/2,n//2+1); add(k,mat,*mv(rev(np.stack([r*np.cos(t),r*np.sin(t)],-1),n),c),True)
def plate(k,t=(0,0,0),r=.13): add(k,'glaze',*mv(rev([(0,.006),(r*.62,.006),(r*.70,.012),(r,.020),(r,.023),(r*.70,.016),(0,.010)],56),t),True)
def bottle(k,mat='gglass',t=(0,0,0),s=1.): add(k,mat,*mv(rev([(0,0),(.036*s,0),(.038*s,.006),(.038*s,.18*s),(.030*s,.215*s),(.014*s,.25*s),(.0135*s,.30*s),(.0155*s,.302*s),(.0155*s,.312*s),(0,.312*s)],40),t),True)
def glass(k,t=(0,0,0)): add(k,'cglass',*mv(rev([(0,0),(.030,0),(.032,.004),(.036,.095),(.0345,.095),(.0305,.010),(0,.010)],36),t),True)
def vase(k,fl='coral',seed=2,n=11):
    add(k,'cobalt',*rev([(0,0),(.045,0),(.070,.05),(.075,.10),(.050,.17),(.030,.20),(.036,.225),(.031,.225),(.026,.20),(.044,.168),(0,.15)],56),True); g=np.random.default_rng(seed)
    for i in range(n):
        a=i*2.4+g.uniform(-.2,.2); e=g.uniform(.12,.62); L=g.uniform(.22,.40); p=np.array([(math.cos(a)*math.sin(e*t)*L*t*1.05,math.sin(a)*math.sin(e*t)*L*t*1.05,.17+L*t*math.cos(e*t*.8)) for t in np.linspace(0,1,8)]); add(k,'stem',*tube(p,.0024,5),True); c=p[-1]
        for j in range(3):
            R=.032-.009*j
            for q in range(7+2*(2-j)): b=q*2*math.pi/(7+2*(2-j))+j*.4; el=.25+.42*j; d=np.array([math.cos(b)*math.cos(el),math.sin(b)*math.cos(el),math.sin(el)]); s=np.array([-math.sin(b),math.cos(b),0]); V=[c,c+d*R*.6+s*R*.36+[0,0,.004],c+d*R*1.15,c+d*R*.6-s*R*.36+[0,0,.004]]; add(k,fl if g.random()>.25 else 'cotton',V,[(0,1,2),(0,2,3)])
        ball_(k,'lemon',.007,c+np.array([0,0,.010]),10)
        for h in (.35,.6):
            if g.random()<.7: b=g.uniform(0,6.28); o=p[int(h*7)]; d=np.array([math.cos(b),math.sin(b),.5]); s=np.array([-math.sin(b),math.cos(b),0]); add(k,'stem',[o,o+d*.035+s*.012,o+d*.075,o+d*.035-s*.012],[(0,1,2),(0,2,3)])
def loaf(k,t=(0,0,0),rz=0.):
    a=np.linspace(0,1,40); b=np.linspace(0,2*math.pi,28); A,B=np.meshgrid(a,b,indexing='ij'); r=.062*np.sin(math.pi*np.clip(A,.0,1))**.42; X=(A-.5)*.34; add(k,'bread',*mv(grid(X,r*np.cos(B)*1.15,r*np.sin(B)*.86+.05+.006*np.sin(X*70)*(np.sin(B)>0),True),t,rz),True)
def cloth_table(k='cloth',L=4.75,W=1.05,z0=.746,drop=.30,mat='cotton'):
    n,m=260,110; U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,m),indexing='ij'); x=U*(L/2+drop); y=V*(W/2+drop); ox=np.clip(np.abs(x)-L/2,0,9); oy=np.clip(np.abs(y)-W/2,0,9); o=np.maximum(ox,oy); xx=np.sign(x)*np.minimum(np.abs(x),L/2+.012); yy=np.sign(y)*np.minimum(np.abs(y),W/2+.012); f=np.sin(x*11+.7*np.sin(x*3))*.018*np.clip(oy/.12,0,1.4); yy=yy+np.sign(y)*(f+.02*np.clip(oy/.3,0,1)); g=np.sin(y*13)*.018*np.clip(ox/.12,0,1.4); xx=xx+np.sign(x)*(g+.02*np.clip(ox/.3,0,1)); z=z0+.0015*noise2(n,m,5,3)-o; add(k,mat,*grid(xx,yy,z,False,[x,y]),True)
def bucket(k,mat='white',col='cobalt',r=.135,h=.27):
    add(k,mat,*rev([(0,0),(r*.86,0),(r*.88,.006),(r,h),(r*1.03,h),(r*1.03,h-.014),(r*.985,h-.012),(r*.86,.02),(0,.02)],56),True); add(k,col,*rev([(0,h*.72),(r*.955,h*.72)],48)); add(k,'steel',*tube([(r*1.02*math.cos(t),r*.15*math.sin(t)+0*t,h-.01-.10*math.sin(t)) for t in np.linspace(0,math.pi,20)],.0028,6),True); add(k,col,*bx((r*.75,-.02,h*.55),(r*1.05,.02,h+.004),.004))
def roller(k,col='cobalt'): add(k,col,*mv(rev([(0,-.115),(.024,-.115),(.026,-.11),(.026,.11),(.024,.115),(0,.115)],32),(0,0,.026),0,0,math.pi/2),True); add(k,'steel',*tube([(.12,0,.026),(.14,0,.026),(.14,.09,.05),(.0,.10,.06),(0,.16,.07)],.0035,8),True); add(k,'red',*tube(seg((0,.16,.07),(0,.29,.11)),.014,12),True)
def pool(k='pool',R=1.25):
    a=np.linspace(0,2*math.pi,97); 
    for i,(z,m) in enumerate(((.085,'cobalt'),(.235,'white'),(.385,'cobalt'))): p=np.stack([R*np.cos(a[:-1]),R*np.sin(a[:-1]),0*a[:-1]+z],-1); add(k,m,*tube(p,.088,18,True),True)
    add(k,'poolw',*rev([(0,.36),(R-.06,.36)],96),True); add(k,'poolb',*rev([(0,.01),(R-.05,.01)],64))
def parasol(k='parasol',R=1.25,H=2.45,cols=('coral','cotton')):
    n=8; add(k,'white',*tube(seg((0,0,0),(0,0,H+.06)),.021,16),True)
    for g in range(n):
        A,T=np.meshgrid(np.linspace(g/n,(g+1)/n,10)*2*math.pi,np.linspace(0,1,16),indexing='ij'); f=(A*n/(2*math.pi))%1; sc=1-.055*np.sin(math.pi*np.where(np.isclose(f,0)&(A>g/n*2*math.pi+.01),1,f))*T**2; r=R*T*sc; z=H-.50*T**1.55; V,F,u=grid(r*np.cos(A),r*np.sin(A),z,False,[A*R,T*R]); add(k,cols[g%2],V,F,u,True)
        e=np.linspace(g/n,(g+1)/n,24)*2*math.pi; rr=R*(1-.055*np.sin(math.pi*np.linspace(0,1,24))); fr=np.concatenate([np.stack([rr*np.cos(e),rr*np.sin(e),0*e+H-.50],-1),np.stack([rr*np.cos(e),rr*np.sin(e),0*e+H-.62+.030*np.abs(np.sin(np.linspace(0,3*math.pi,24)))],-1)]); i=np.arange(23); add(k,cols[g%2],fr,np.stack([i,i+1,i+25,i+24],1),None,True)
    add(k,'terra',*rev([(0,0),(.24,0),(.24,.05),(.06,.09),(.03,.18),(0,.18)],40),True)
def balloon(k,mat,c,r=.15,L=1.6,anchor=None):
    t=np.linspace(-math.pi/2,math.pi/2,26); p=np.stack([r*np.cos(t)*(1-.10*np.sin(t)*-1*.9),r*1.18*np.sin(t)],-1); add(k,mat,*mv(rev(p,30),c),True); add(k,mat,*mv(rev([(0,.012),(.006,.010),(.013,-.006),(0,-.004)],10),(c[0],c[1],c[2]-r*1.19)),True); a=np.array(anchor if anchor else (c[0],c[1],c[2]-L),float); s=np.array([c[0],c[1],c[2]-r*1.19]); q=np.linspace(0,1,14)[:,None]; w=np.sin(q*math.pi)*np.array([[.05*math.sin(c[0]*9),.05*math.cos(c[1]*7),-.02]]); add(k,'cotton',*tube(s+(a-s)*q+w,.0016,4),True)
def balloons(k='balloons',seed=4,n=26):
    g=np.random.default_rng(seed); P=[]; cols=['coral','lemon','sky','cobalt','cotton','sage','red','orange']
    while len(P)<n:
        c=np.array([g.uniform(-2.9,1.2),g.uniform(-1.6,1.3),g.uniform(3.55,4.36)])
        if all(np.linalg.norm(c-q)>.30 for q in P): P.append(c)
    for i,c in enumerate(P): balloon(k,cols[i%8],tuple(c),g.uniform(.125,.165),g.uniform(.9,1.9))
def cake(k='cake'):
    add(k,'glaze',*rev([(0,0),(.09,0),(.09,.01),(.02,.03),(.02,.09),(.19,.10),(.19,.108),(0,.108)],56),True); add(k,'cotton',*mv(rev([(0,0),(.155,0),(.158,.01),(.158,.085),(.150,.095),(0,.095)],64),(0,0,.108)),True); add(k,'coral',*mv(rev([(0,0),(.105,0),(.108,.01),(.108,.07),(.10,.08),(0,.08)],64),(0,0,.203)),True)
    for i in range(7): a=i*2*math.pi/7; add(k,['sky','lemon','sage'][i%3],*mv(rev([(0,0),(.004,0),(.004,.07),(0,.07)],10),(.075*math.cos(a),.075*math.sin(a),.283)),True); add(k,'flame',*mv(rev([(0,0),(.0045,.008),(.003,.020),(0,.030)],10),(.075*math.cos(a),.075*math.sin(a),.357)),True)
def garland(k='garland',L=8.,sag=.55,n=26):
    cols=['coral','lemon','sky','cotton','cobalt','sage']; x=np.linspace(-L/2,L/2,80); z=-sag*4*(.25-(x/L)**2); add(k,'cotton',*tube(np.stack([x,0*x,z],-1),.003,5),True)
    for i in range(n): t=(i+.5)/n; X=(t-.5)*L; Z=-sag*4*(.25-(X/L)**2); w=.105; add(k,cols[i%6],[(X-w,0,Z+(-.02 if 1 else 0)),(X+w,0,Z-.02),(X+.01,.02*math.sin(i*2.),Z-.27)],[(0,2,1)])
def crate(k,fruit='orange',seed=1,fill=True):
    for z in (.02,.11,.20):
        for s in (-1,1): add(k,'pine',*bx((-.26,s*.17-.006,z),(.26,s*.17+.006,z+.07),.002)); add(k,'pine',*bx((s*.26-.006,-.17,z),(s*.26+.006,.17,z+.07),.002))
    for x in (-.25,.25):
        for y in (-.16,.16): add(k,'pine',*bx((x-.014,y-.014,0),(x+.014,y+.014,.30),.002))
    add(k,'pine',*bx((-.26,-.17,.010),(.26,.17,.022),.002)); g=np.random.default_rng(seed)
    if fill:
        for j,z in enumerate((.20,.262)):
            for ix in range(6-j):
                for iy in range(4-j): ball_(k,fruit,g.uniform(.037,.042),(-.205+.082*ix+.04*j+g.uniform(-.006,.006),-.125+.083*iy+.04*j+g.uniform(-.006,.006),z+g.uniform(-.008,.01)),18)
def scatter(k,fruit='orange',n=60,seed=3,rx=1.6,ry=.9):
    g=np.random.default_rng(seed); P=[]
    while len(P)<n:
        c=np.array([g.normal(0,rx*.55),g.normal(0,ry*.55)])
        if all(np.hypot(*(c-q))>.088 for q in P): P.append(c); r=g.uniform(.037,.042); ball_(k,fruit,r,(c[0],c[1],r),18)
def player(k='player'):
    add(k,'walnut',*bx((-.23,-.18,.03),(.23,.18,.12),.012)); add(k,'black',*mv(rev([(0,0),(.15,0),(.152,.004),(.150,.012),(0,.012)],64),(-.04,0,.12)),True); add(k,'red',*mv(rev([(0,0),(.05,0),(0,.0006)],40),(-.04,0,.1325)),True); add(k,'steel',*tube([(.18,.12,.13),(.18,.12,.165),(.17,.0,.16),(.075,-.05,.140)],.0045,8),True); add(k,'steel',*mv(rev([(0,0),(.022,0),(.022,.03),(0,.03)],24),(.18,.12,.12)),True)
    for x in (-.19,.19):
        for y in (-.14,.14): add(k,'black',*mv(rev([(0,0),(.018,0),(.018,.03),(0,.03)],20),(x,y,0)),True)
def records(k='records',n=9,seed=5):
    g=np.random.default_rng(seed); cols=['coral','cobalt','lemon','cotton','black','sage','sky','red','orange']
    for i in range(n): x,y=g.uniform(-.55,.55),g.uniform(-.35,.35); add(k,cols[i%9],*mv(bx((-.157,-.157,0),(.157,.157,.004),.001),(x,y,.001+i*.0045),g.uniform(-1,1))); 
    for i in range(3): x,y=g.uniform(-.7,.7),g.uniform(-.5,.4); add(k,'black',*mv(rev([(0,0),(.151,0),(.151,.002),(0,.0025)],56),(x,y,.045+i*.004)),True); add(k,cols[i],*mv(rev([(0,0),(.05,0),(0,.0005)],32),(x,y,.0480+i*.004)),True)
def plamp(k,r=.32,L=1.2,seed=0):
    """a paper ball on a cord"""
    t=np.linspace(-math.pi/2*.93,math.pi/2*.93,60); rr=r*np.cos(t)*(1-.020*np.abs(np.sin(t*15))); add(k,'paperlamp',*mv(rev(np.stack([rr,r*.94*np.sin(t)],-1),72),(0,0,-L-r)),True); add(k,'black',*tube(seg((0,0,0),(0,0,-L)),.0025,6),True)
def strings(k='strings',L=8.,sag=.6,n=22):
    x=np.linspace(-L/2,L/2,90); z=-sag*4*(.25-(x/L)**2); add(k,'black',*tube(np.stack([x,0*x,z],-1),.004,6),True)
    for i in range(n): X=((i+.5)/n-.5)*L; Z=-sag*4*(.25-(X/L)**2); add(k,'black',*mv(rev([(0,0),(.012,0),(.012,-.03),(0,-.03)],12),(X,0,Z)),True); ball_(k,'bulb2',.026,(X,0,Z-.052),14)
def shelf(k='shelf',W=2.9,H=3.05,D=.30,rows=7,seed=6):
    g=np.random.default_rng(seed); cols=['coral','cobalt','lemon','cotton','black','sage','sky','red','orange','terra','paper','navy','paper','cotton']; 
    for x in np.linspace(-W/2,W/2,4): add(k,'oak',*bx((x-.014,-D/2,0),(x+.014,D/2,H)))
    zz=np.linspace(.02,H-.02,rows+1)
    for z in zz: add(k,'oak',*bx((-W/2,-D/2,z-.012),(W/2,D/2,z+.012)))
    for i in range(rows):
        for j in range(3):
            x=-W/2+j*W/3+.02; end=x+W/3-.05; stop=x+(end-x)*g.choice([1.,1.,.78,.55,.9]); lean=0
            while x<stop:
                t=g.uniform(.016,.048); h=g.uniform(.20,.345); d=g.uniform(.16,.235); c=cols[g.integers(0,len(cols))]
                if x+t>end: break
                add(k,c,*bx((x,-D/2+.01,zz[i]+.012),(x+t-.0015,-D/2+.01+d,zz[i]+.012+min(h,zz[i+1]-zz[i]-.04)),.002)); x+=t
            if stop<end-.18 and g.random()<.8:
                c=(x+(end-x)*.5,-.02,zz[i]+.012)
                if g.random()<.5: add(k,['terra','glaze','cobalt'][g.integers(0,3)],*mv(rev([(0,0),(.05,0),(.075,.06),(.06,.13),(.028,.17),(.034,.20),(0,.19)],40),c),True)
                else: ball_(k,['lemon','coral','glaze'][g.integers(0,3)],.065,(c[0],c[1],c[2]+.065),30)
def tent(k='tent',W=2.3,D=1.9,H=1.75):
    n,m=80,60; 
    for s in (-1,1):
        U,V=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,m),indexing='ij'); x=s*(V*W/2); z=H*(1-V)-.10*np.sin(math.pi*V)*(1+.25*np.sin(U*5+s))+.012*np.sin(U*31+V*7)*V; y=U*D/2*(1+.04*V); z=np.maximum(z,.006); add(k,'tentc',*grid(x,y,z,s>0,[y,V*2]),True)
    for y in (-D/2-.05,D/2+.05):
        for s in (-1,1): add(k,'pine',*tube(seg((-s*.10,y,H+.16),(s*(W/2+.02),y,0)),.016,10),True)
    add(k,'pine',*tube(seg((0,-D/2-.12,H+.02),(0,D/2+.12,H+.02)),.015,10),True); g=np.random.default_rng(3)
    for i,(c,x,y) in enumerate((('coral',-.45,.2),('lemon',.3,.45),('sky',.05,-.25),('cotton',.55,-.1))): pillow(k,c,.46,.46,.17,(x,y,.10),g.uniform(-1,1),0,0,i)
    # flaps drawn aside
    for s in (-1,1): U,V=np.meshgrid(np.linspace(0,1,40),np.linspace(0,1,50),indexing='ij'); z=H*(1-V); hw=W/2*V; x=s*(hw-(hw*.42)*U*(.35+.65*V)); y=-D/2-.03-.05*np.sin(U*14)*V; add(k,'tentc',*grid(x,y,np.maximum(z,.008),s<0),True)
def armchair(k='armchair',mat='mustard'):
    add(k,mat,*bx((-.40,-.38,.17),(.40,.34,.31),.05),True); pillow(k,mat,.66,.70,.24,(0,-.05,.40),0,0,0,1); add(k,mat,*mv(bx((-.40,-.07,0),(.40,.09,.62),.07),(0,.34,.22),rx=-.20),True); pillow(k,mat,.64,.50,.24,(0,.27,.64),0,1.22,0,2)
    for s in (-1,1): add(k,mat,*bx((s*.40-.075,-.40,.17),(s*.40+.075,.36,.60),.07),True)
    for x in (-.36,.36):
        for y in (-.32,.32): add(k,'oak',*tube(seg((x,y,.18),(x*1.10,y*1.10,0)),[.022,.014],12),True)
def sofa(k='sofa',mat='sage',W=2.2):
    add(k,mat,*bx((-W/2,-.42,.14),(W/2,.40,.32),.05),True); add(k,mat,*mv(bx((-W/2,-.08,0),(W/2,.12,.62),.08),(0,.36,.20),rx=-.14),True)
    for s in (-1,1): add(k,mat,*bx((s*W/2-.10,-.44,.14),(s*W/2+.10,.44,.58),.08),True)
    for i in (-1,1): pillow(k,mat,W/2-.09,.78,.26,(i*(W/4-.02),-.06,.42),0,0,0,3+i); pillow(k,mat,W/2-.14,.52,.24,(i*(W/4-.03),.26,.68),0,1.25,0,7+i)
    pillow(k,'coral',.46,.46,.18,(-W/2+.34,.05,.70),.2,1.0,.1,9); pillow(k,'cotton',.46,.46,.18,(W/2-.36,.06,.70),-.2,1.0,-.1,11)
    for x in (-W/2+.14,W/2-.14):
        for y in (-.34,.32): add(k,'oak',*tube(seg((x,y,.15),(x,y,0)),.020,12),True)
def piano(k='piano'):
    a=np.linspace(0,1,120); # outline of the lid, keys look to -y
    P=np.array([(-.74,0),(.74,0),(.74,.62),(.70,.92),(.50,1.20),(.26,1.42),(.10,1.66),(-.12,1.86),(-.42,1.92),(-.66,1.82),(-.74,1.58)]); t=np.arange(len(P)); 
    from scipy.interpolate import splprep,splev
    q=P[2:]; tck,u=splprep([q[:,0],q[:,1]],s=0,k=3); c=np.stack(splev(np.linspace(0,1,70),tck),-1); O=np.concatenate([[P[0]],[P[1]],c]); from shapely.geometry import Polygon; from kit import tri; g=Polygon(O).buffer(0); v,T=tri(g)
    def body(z0,z1,mat): n=len(O); W=np.concatenate([np.c_[O,np.full(n,z0)],np.c_[O,np.full(n,z1)]]); i=np.arange(n); j=(i+1)%n; add(k,mat,W,np.stack([i,j,j+n,i+n],1)); add(k,mat,np.c_[v,np.full(len(v),z1)],T); add(k,mat,np.c_[v,np.full(len(v),z0)],T[:,::-1])
    body(.62,.96,'lacquer'); th=1.0; h=np.array([-.74,0]); co,si=math.cos(.62),math.sin(.62)
    for dz,fl in ((.985,False),(1.005,True)): x=O[:,0]+.74; w=np.c_[-.74+x*co,O[:,1],dz+x*si]; vv=v[:,0]+.74; W2=np.c_[-.74+vv*co,v[:,1],dz+vv*si]; add(k,'lacquer',W2,T if fl else T[:,::-1])
    n=len(O); x=O[:,0]+.74; A=np.c_[-.74+x*co,O[:,1],.985+x*si]; B=np.c_[-.74+x*co,O[:,1],1.005+x*si]; i=np.arange(n); j=(i+1)%n; add(k,'lacquer',np.concatenate([A,B]),np.stack([i,j,j+n,i+n],1))
    add(k,'steel',*tube(seg((.52,.55,.96),(.20,.55,.985+.94*si*1.0)),.010,8),True); add(k,'lacquer',*bx((-.76,-.20,.60),(.76,.02,.70),.008)); add(k,'ivory',*bx((-.62,-.175,.70),(.62,-.02,.722),.002)); add(k,'lacquer',*bx((-.76,-.02,.70),(.76,.03,.90),.006))
    for s in (-1,1): add(k,'lacquer',*bx((s*.69-.07,-.20,.70),(s*.69+.07,.02,.79),.006))
    p=[0,1,3,4,5]
    for o in range(7):
        for d in p: x0=-.62+(o*7+d+1)*.02385; add(k,'black',*bx((x0-.0062,-.115,.722),(x0+.0062,-.02,.733),.001)) if x0<.60 else None
    for x,y in ((-.60,.16),(.60,.16),(-.28,1.52)): add(k,'lacquer',*tube(seg((x,y,.62),(x,y,.07)),[.062,.040],20),True); add(k,'steel',*mv(rev([(0,-.02),(.028,-.02),(.028,.02),(0,.02)],20),(x,y,.035),0,0,math.pi/2),True)
    add(k,'lacquer',*bx((-.30,.02,.98),(.30,.05,1.22),.004)); add(k,'paper',*bx((-.21,.005,1.0),(.0,.016,1.28),.001)); add(k,'paper',*bx((.005,.005,1.0),(.215,.016,1.28),.001))
def pstool(k='pstool'): add(k,'leather',*bx((-.36,-.17,.44),(.36,.17,.52),.03),True); [add(k,'lacquer',*bx((sx*.30-.022,sy*.13-.022,0),(sx*.30+.022,sy*.13+.022,.44))) for sx in(-1,1) for sy in(-1,1)]
def fridge(k='fridge',W=.74,D=.68,H=1.88):
    t=.055; add(k,'mint',*bx((-W/2,-D/2,.06),(-W/2+t,D/2,H),.02)); add(k,'mint',*bx((W/2-t,-D/2,.06),(W/2,D/2,H),.02)); add(k,'mint',*bx((-W/2,D/2-t,.06),(W/2,D/2,H),.02)); add(k,'mint',*bx((-W/2,-D/2,H-t),(W/2,D/2,H),.02)); add(k,'mint',*bx((-W/2,-D/2,.06),(W/2,D/2,.06+t),.02)); add(k,'fridgel',*bx((-W/2+t,D/2-t-.012,.12),(W/2-t,D/2-t,H-t),.001)); add(k,'fridgel',*bx((-W/2+t,-D/2+.03,H-t-.012),(W/2-t,D/2-t,H-t),.001))
    g=np.random.default_rng(8); 
    for i,z in enumerate((.42,.76,1.10,1.44)):
        add(k,'cglass',*bx((-W/2+t,-D/2+.04,z),(W/2-t,D/2-t,z+.008),.001)); x=-W/2+t+.06
        while x<W/2-t-.05:
            q=g.integers(0,6); y=-D/2+g.uniform(.12,.22); w=.10
            if q==0: bottle(k,['gglass','milk','orange'][g.integers(0,3)],(x,y,z+.008),.92); w=.095
            elif q==1: bowl2=g.uniform(.05,.06); ball_(k,['orange','lemon','red'][g.integers(0,3)],.040,(x,y,z+.048),18); ball_(k,['orange','lemon','sage'][g.integers(0,3)],.040,(x+.075,y+.02,z+.048),18); w=.17
            elif q==2: add(k,['coral','lemon','sky'][g.integers(0,3)],*bx((x-.05,y-.05,z+.008),(x+.07,y+.09,z+.10),.006)); w=.15
            elif q==3: add(k,'glaze',*mv(rev([(0,0),(.05,0),(.055,.06),(.05,.09),(0,.09)],30),(x,y,z+.008)),True); w=.12
            elif q==4: add(k,'milk',*bx((x-.036,y-.036,z+.008),(x+.036,y+.036,z+.21),.004)); w=.10
            else: add(k,'cglass',*mv(rev([(0,0),(.045,0),(.045,.12),(.038,.13),(0,.13)],30),(x,y,z+.008)),True); add(k,['coral','lemon','sage'][g.integers(0,3)],*mv(rev([(0,.004),(.040,.004),(.040,.09),(0,.09)],30),(x,y,z+.008)),True); w=.11
            x+=w+g.uniform(.0,.03)
    # the door stands open
    a=math.radians(112); V,F,u=bx((0,-.05,.06),(W,0,H),.02); V2,F2,u2=mv((V,F,u),(0,0,0),-a); add(k,'mint',V2+np.array([-W/2,-D/2,0]),F2,u2)
    for z in (.42,.80,1.18): V,F,u=mv(bx((.06,0,z),(W-.06,.10,z+.012),.002),(0,0,0),-a); add(k,'cotton',V+np.array([-W/2,-D/2,0]),F,u); V,F,u=mv(bx((.06,.092,z+.012),(W-.06,.10,z+.07),.002),(0,0,0),-a); add(k,'cglass',V+np.array([-W/2,-D/2,0]),F,u)
def candles(k='candles',n=26,seed=2,rx=1.5,ry=.9,hole=(.95,.52)):
    g=np.random.default_rng(seed); P=[]
    while len(P)<n:
        c=np.array([g.uniform(-rx,rx),g.uniform(-ry,ry)])
        if (c[0]/hole[0])**2+(c[1]/hole[1])**2<1 or any(np.hypot(*(c-q))<.13 for q in P): continue
        P.append(c); h=g.choice([.05,.09,.14,.22]); r=g.uniform(.026,.040); add(k,'wax',*mv(rev([(0,0),(r,0),(r,h),(r*.86,h+.003),(r*.7,h-.004),(0,h-.006)],28),(c[0],c[1],0)),True); add(k,'flame',*mv(rev([(0,0),(.0065,.012),(.0045,.030),(0,.046)],12),(c[0],c[1],h+.006)),True)
    return P
def cartons(k='cartons',seed=3):
    g=np.random.default_rng(seed); B=[(-.62,.10,0,.62,.46,.42,.05),(.12,.02,0,.56,.44,.48,-.08),(-.58,.08,.42,.50,.42,.36,.16),(.10,.06,.48,.52,.40,.34,-.22),(.95,-.12,0,.50,.40,.36,.32),(-.50,.10,.78,.40,.34,.30,-.12),(.92,-.10,.36,.42,.34,.28,.10),(1.75,.25,0,.60,.44,.40,-.15)]
    for x,y,z,w,d,h,a in B: add(k,'carton',*mv(bx((-w/2,-d/2,0),(w/2,d/2,h),.004),(x,y,z),a)); add(k,'tape',*mv(bx((-w/2-.001,-.028,h*.70),(w/2+.001,.028,h+.0012),.0004),(x,y,z),a)); add(k,'tape',*mv(bx((-w/2+.002,-.028,h),(w/2-.002,.028,h+.0014),.0004),(x,y,z),a))
def basket(k='basket'):
    for i in range(13): z=.02+i*.024; r=.20+.05*(i/12); a=np.linspace(0,2*math.pi,61)[:-1]; add(k,'rope',*tube(np.stack([r*np.cos(a),r*np.sin(a),0*a+z],-1),.013,7,True),True)
    add(k,'rope',*rev([(0,.012),(.2,.012)],40)); pillow(k,'cotton',.42,.40,.24,(0,0,.28),.4,0,0,3)
def towel(k,mat='stripe'): 
    n,m=60,40; U,V=np.meshgrid(np.linspace(-.5,.5,n),np.linspace(-.5,.5,m),indexing='ij'); z=.010+.004*noise2(n,m,4,5)*.5; add(k,mat,*grid(U*1.7,V*.85,z,False,[U*1.7,V*.85]),True)
def rolled(k='rolled',mat='coral'): add(k,mat,*mv(rev([(0,0),(.02,0),(.085,0),(.088,.004),(.088,1.70),(.085,1.704),(0,1.704)],40),(0,0,0),0,-.22),True)
def easel(k='easel'): pass
bed(); curtain('curtainA','voile',2.1,4.40,1,.55,13); curtain('curtainB','voile',1.5,4.40,4,.30,10); rug('rugA',['coral','cotton','coral','cotton','lemon','cotton','coral','cotton','coral'],2.9,1.9); rug('rugB',['navy','cotton','coral','lemon','sage','sky'],3.1,2.1,'patch'); rug('rugC',['terra','cotton','terra','mustard','cotton','terra'],2.5,2.5,'round'); pot('potL','terra',.30,.46); pot('potM','terra',.21,.34); pot('potW','glaze',.25,.42); pot('potS','cobalt',.14,.20)
bowl('oranges'); bowl('lemons','lemon',8,.16,'cobalt',3); [plate('plates',(x,y,0)) for x in (-1.75,-.6,.55,1.7) for y in (-.33,.33)]; [glass('glasses',(x+.17,y*.62,0)) for x in (-1.75,-.6,.55,1.7) for y in (-.33,.33)]; bottle('bottles','gglass',(-.95,.04,0)); bottle('bottles','cglass',(.98,-.05,0),1.05); bottle('bottles','gglass',(.18,.10,0),.96); vase('vase'); vase('vaseY','lemon',7,9); loaf('loaf',(0,0,0),.3); loaf('loaf',(.05,.13,0),-.1); cloth_table(); cloth_table('cloth1',2.32,.94,.744,.26,'cotton')
bucket('bucketA'); bucket('bucketB','white','cobalt',.12,.23); roller('roller'); pool(); parasol(); balloons(); cake(); garland(); crate('crateA'); crate('crateB','orange',4); crate('crateL','lemon',6); scatter('scatter'); player(); records(); plamp('plampA',.36,.75); plamp('plampB',.26,1.35); plamp('plampC',.20,1.0); strings(); shelf(); tent(); armchair(); sofa(); piano(); pstool(); fridge(); CP=candles(); cartons(); basket(); towel('towel','stripe'); rolled()
for i,c in enumerate(('coral','sky','sage','cobalt','red','cotton')):
    k='umb%d'%i; Q.umbrella(k); S[k]=[(c if m=='yellow' else m,V,F,uv,s) for m,V,F,uv,s in S[k]]
np.save('/home/claude/og/film/geo/candles.npy',np.array(CP))
o={}; names=[]
for k,L in S.items():
    by={}
    for (m,V,F,uv,s) in L: by.setdefault((m,s),[]).append((V,F,uv))
    for (m,s),q in by.items():
        n=0; VV=[];FF=[];UU=[]
        for V,F,uv in q: VV.append(V); FF.append(F+n); UU.append(uv); n+=len(V)
        j=len(names); names.append('%s|%s|%d'%(k,m,s)); o['V%d'%j]=np.concatenate(VV).astype(np.float32); o['F%d'%j]=np.concatenate(FF).astype(np.int32); o['U%d'%j]=np.concatenate(UU).astype(np.float32)
np.savez_compressed('/home/claude/og/film/geo/props.npz',names=np.array(names),**o); print(len(S),'props',sum(len(o[k]) for k in o if k[0]=='F'),'faces'); print(sorted({n.split('|')[1] for n in names}))
