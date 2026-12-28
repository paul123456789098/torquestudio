import sys;sys.path.insert(0,'.')
from lib import *
import shapes,logo
from shapely import affinity as af
OUT='../assets/mesh/'
METAL,ENAMEL,GOLD,GOLDF,WHITE,COVER,LED,BODY,INLAY=range(9)   # material groups shared by all objects

# ================= bomb shell =================
R=1.0;RI=.89;GAP=.011
def plate(lon,lat0,lat1,rc=.07,ne=30,nc=12):
    """one shell plate, width lon (deg) between two latitudes; centred on +Z, Y up. Outline sampled once, insets follow it"""
    if Q.edge: ne=max(4,int(round(Q.edge*max(lon,lat1-lat0)/92)));nc=Q.corner
    W=math.radians(lon);a,b=math.radians(lat0),math.radians(lat1);g=GAP/2
    def ringpts(s):
        r=max(rc-s,1e-5);out=[]
        def cx(lat,k): return k*(W/2-(g+rc)/math.cos(lat))
        ya,yb=a+g+rc,b-g-rc
        def P(x,y): return (x,y)
        # right edge up, top edge left, left edge down, bottom edge right
        for i in range(ne):
            y=ya+(yb-ya)*i/ne;out.append((W/2-(g+s)/math.cos(y),y))
        for i in range(nc):
            t=math.pi/2*i/nc;y=yb+r*math.sin(t);out.append((cx(yb,1)+r*math.cos(t)/math.cos(y),y))
        xr,xl=cx(yb,1),cx(yb,-1)
        for i in range(ne): out.append((xr+(xl-xr)*i/ne,b-g-s))
        for i in range(nc):
            t=math.pi/2*(1+i/nc);y=yb+r*math.sin(t);out.append((cx(yb,-1)+r*math.cos(t)/math.cos(y),y))
        for i in range(ne):
            y=yb+(ya-yb)*i/ne;out.append((-W/2+(g+s)/math.cos(y),y))
        for i in range(nc):
            t=math.pi/2*(2+i/nc);y=ya+r*math.sin(t);out.append((cx(ya,-1)+r*math.cos(t)/math.cos(y),y))
        xl,xr=cx(ya,-1),cx(ya,1)
        for i in range(ne): out.append((xl+(xr-xl)*i/ne,a+g+s))
        for i in range(nc):
            t=math.pi/2*(3+i/nc);y=ya+r*math.sin(t);out.append((cx(ya,1)+r*math.cos(t)/math.cos(y),y))
        return np.array(out)
    def d3(q): lo,la=q[:,0],q[:,1];return np.c_[np.cos(la)*np.sin(lo),np.sin(la),np.cos(la)*np.cos(lo)]
    m=Mesh();n=len(ringpts(0));i=np.arange(n);j=(i+1)%n
    def piece(gid,rows):
        V=[];N=[];A=[]
        for s,r,ns,nr in rows:
            d=d3(ringpts(s));t=d3(ringpts(s+.004))-d3(ringpts(max(s-.004,0)));t-=(t*d).sum(1,keepdims=True)*d;t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-12
            V.append(d*r);N.append(t*ns+d*nr);A.append(np.full((n,2),[s,r-1]))
        I=[]
        for k in range(len(rows)-1):
            p,q=k*n,(k+1)*n;I+= [np.c_[p+i,p+j,q+j],np.c_[p+i,q+j,q+i]]
        m.add(np.concatenate(V),np.concatenate(N),np.concatenate(I),gid,np.concatenate(A))
    def fill(gid,s,r,nr,rows=15):
        rows=max(3,int(round(rows*Q.rows)))
        q=ringpts(s);c=np.array([0,(a+b)/2]);V=[];
        ks=np.linspace(1,0,rows+1)[:-1]
        for k in ks: V.append(d3(c+(q-c)*k))
        V.append(d3(c[None]));D=np.concatenate(V);I=[]
        for k in range(len(ks)-1):
            p,z=k*n,(k+1)*n;I+=[np.c_[p+i,p+j,z+j],np.c_[p+i,z+j,z+i]]
        p=(len(ks)-1)*n;I.append(np.c_[p+i,p+j,np.full(n,len(ks)*n)])
        m.add(D*r,D*nr,np.concatenate(I),gid,np.tile([s+.05,r-1],(len(D),1)))
    rb=.009
    # outside: wall, polished lip, groove, poured enamel with a meniscus
    piece(METAL,line(0,0,RI+rb,0,R-rb,2)[1])
    piece(METAL,arc(0,rb,R-rb,rb,180,90,5)[1])
    piece(METAL,line(0,rb,R,.021,R)[1])
    piece(METAL,arc(0,.021,R-.004,.004,90,0,3)[1])
    piece(METAL,line(0,.025,R-.004,.0255,R-.014)[1])
    mr=.030;e=arc(0,.0255+mr*.86,R-.014-mr*.52,mr,149,92,8)[1];piece(ENAMEL,e)
    fill(ENAMEL,e[-1][0],e[-1][1],1)
    # inside: gold lip and gold field
    piece(GOLD,arc(0,rb,RI+rb,rb,270,180,5)[1])
    piece(GOLD,np.array([[.055,RI,0,-1],[rb,RI,0,-1]]))
    piece(GOLD,np.array([[.059,RI+.012,.95,-.3],[.055,RI,.95,-.3]]))
    fill(GOLDF,.059,RI+.012,-1,8)
    return m
def shell():
    plate(92,-22,22).save(OUT+'p_front.npz')
    plate(268/6,-22,22).save(OUT+'p_mid.npz')
    plate(45,22,66).save(OUT+'p_up.npz')
    plate(45,-62,-22).save(OUT+'p_low.npz')
    # neck: heavy gunmetal collar with a knurled band
    m=Mesh();L=rline;A_=rarc
    pr=[L(METAL,.412,.895,.412,.930),A_(METAL,.400,.930,.012,0,90,4),L(METAL,.400,.942,.350,.952),A_(METAL,.350,.990,.038,270,180,8,True),
        L(METAL,.312,.990,.312,1.000),A_(METAL,.318,1.000,.006,180,90,2),L(METAL,.318,1.006,.330,1.006),A_(METAL,.330,1.014,.008,-90,0,4)]
    pr2=[A_(METAL,.330,1.112,.008,0,90,4),L(METAL,.330,1.120,.314,1.120),L(METAL,.314,1.120,.312,1.132),L(METAL,.312,1.132,.318,1.138),A_(METAL,.318,1.152,.014,-90,0,5),L(METAL,.332,1.152,.332,1.176),A_(METAL,.314,1.176,.018,0,90,8),
         L(METAL,.314,1.194,.185,1.194),A_(METAL,.185,1.182,.012,90,180,5),L(METAL,.173,1.182,.168,1.140),L(METAL,.168,1.140,.125,1.136),
         A_(GOLD,.109,1.136,.016,0,90,5),L(GOLD,.109,1.152,.098,1.152),A_(GOLD,.098,1.136,.016,90,180,4),L(GOLD,.082,1.136,.082,1.0)]
    def fixn(p):  # rline normal points to the right of travel; travelling up on the outside needs +r, already true
        return p
    revolve(m,pr,224);revolve(m,pr2,224)
    if Q.lod:
        revolve(m,[(10,np.array([[.3225,1.014,1,0],[.330,1.020,1,0],[.330,1.106,1,0],[.3225,1.112,1,0]]))],160)
        o=Mesh();o.merge(m,rot('x',-90));o.save(OUT+'neck.npz');plug_();return
    # knurl: diamond cut band as real geometry
    n=104;k=6;th=np.linspace(0,2*np.pi,n*k,endpoint=False);zs=np.linspace(1.014,1.112,19)
    def rad(t,z):
        u=(t*n/(2*np.pi));v=(z-1.014)/.098*4.0
        f=lambda q: 1-np.abs(((q)%1)*2-1)
        h=np.minimum(f(u+v),f(u-v));e=np.clip(np.minimum(z-1.014,1.112-z)/.008,0,1);return .3225+.0155*np.minimum(h*1.55,.92)*e
    T,Z=np.meshgrid(th,zs);RR=rad(T,Z);e=1e-4
    dt=(rad(T+e,Z)-rad(T-e,Z))/(2*e);dz=(rad(T,np.clip(Z+e,1.014,1.112))-rad(T,np.clip(Z-e,1.014,1.112)))/(2*e)
    er=np.stack([np.cos(T),np.sin(T),0*T],-1);et=np.stack([-np.sin(T),np.cos(T),0*T],-1);ez=np.zeros_like(er);ez[...,2]=1
    N=er-et*(dt/RR)[...,None]-ez*dz[...,None];N/=np.linalg.norm(N,axis=-1,keepdims=True)
    V=er*RR[...,None]+ez*Z[...,None];cols=n*k;i=np.arange(cols);j=(i+1)%cols;I=[]
    for r in range(len(zs)-1): p,q=r*cols,(r+1)*cols;I+=[np.c_[p+i,p+j,q+j],np.c_[p+i,q+j,q+i]]
    m.add(V.reshape(-1,3),N.reshape(-1,3),np.concatenate(I),METAL,np.tile([0,1.],(V.size//3,1)))
    o=Mesh();o.merge(m,rot('x',-90));o.save(OUT+'neck.npz')
    plug_()
def plug_():
    # bottom plug
    m=Mesh();revolve(m,[rline(METAL,.462,.86,.462,.878),rarc(METAL,.452,.878,.010,0,72,4)],160)
    a=np.radians(np.linspace(62.6,90,14))
    revolve(m,[(METAL,np.c_[np.cos(a)*.996,np.sin(a)*.996,np.cos(a),np.sin(a)])],160)
    o=Mesh();o.merge(m,rot('x',90));o.save(OUT+'plug.npz')
def sph(rad0,off=0):
    """planar (x,y)+height -> sphere, azimuthal equidistant around +Z"""
    def f(V,N):
        x,y,z=V.T;r=np.hypot(x,y)+1e-9;c,s=np.cos(r),np.sin(r)/r
        d=np.c_[x*s,y*s,c];er=np.c_[x/r*c,y/r*c,-np.sin(r)];et=np.c_[-y/r,x/r,0*x]
        nr=(N[:,0]*x+N[:,1]*y)/r;nt=(-N[:,0]*y+N[:,1]*x)/r
        return d*(rad0+z)[:,None],er*nr[:,None]+et*nt[:,None]+d*N[:,2:3]
    return f
def subdivide(sh,step=.05):
    return sh
def badge():
    """white enamel logo sitting in the front plate"""
    sh=af.scale(logo.full(),1.17,1.17,origin=(0,0));sh=soften(sh,.0035,.003,24);m=Mesh();h=.0075;rb=.0035
    pr=[line(WHITE,0,-.004,0,h-rb),arc(WHITE,rb,h-rb,rb,180,90,4)]
    X=sph(.9965)
    for rs in rings(sh,ang=6,maxlen=.03):
        for P,nx in rs: sweep(m,P,nx,pr,0,X)
        # cap: refine so it follows the sphere
        pts=[P+nx*rb for P,nx in rs];ends=np.cumsum([len(p) for p in pts]).astype(np.uint32);V2=np.concatenate(pts);T=earcut.triangulate_float64(V2,ends).reshape(-1,3)
        V2,T=refine(V2,T.astype(int),.075)
        V,N=X(np.c_[V2,np.full(len(V2),h)],np.tile([0,0,1.],(len(V2),1)));m.add(V,N,T,WHITE,np.tile([rb,h],(len(V),1)))
    m.save(OUT+'badge.npz')
def refine(V,T,maxe):
    V=[tuple(v) for v in V];mid={};T=[tuple(t) for t in T];out=[]
    st=T[:]
    while st:
        a,b,c=st.pop();e=[(math.dist(V[a],V[b]),a,b,c),(math.dist(V[b],V[c]),b,c,a),(math.dist(V[c],V[a]),c,a,b)];L,p,q,r=max(e)
        if L<=maxe: out.append((a,b,c));continue
        k=(min(p,q),max(p,q))
        if k not in mid: V.append(((V[p][0]+V[q][0])/2,(V[p][1]+V[q][1])/2));mid[k]=len(V)-1
        o=mid[k];st+=[(p,o,r),(o,q,r)]
    return np.array(V),np.array(out)
# ================= coin =================
CH=.098   # half thickness, radius 1
def coin_body():
    m=Mesh();f=.060
    half=[rline(GOLD,.985,0,.985,CH-.014,1),rarc(GOLD,.971,CH-.014,.014,0,90,5),rline(GOLD,.971,CH,.885,CH),rarc(GOLD,.885,CH-.012,.012,90,180,5),
          rline(GOLD,.873,CH-.012,.866,f+.012),rarc(GOLD,.854,f+.012,.012,360,270,5,True)]
    half=[(g,r) for g,r in half]
    fld=(GOLDF,np.array([[.854,f,0,1],[.6,f,0,1],[.3,f,0,1],[1e-4,f,0,1]]))
    t=Mesh();revolve(t,half[1:]+[fld],192)
    if Q.lod:
        s=Mesh();revolve(s,[(GOLD,np.array([[.985,-(CH-.014),1,0],[.985,CH-.014,1,0]]))],192);s.A=[np.tile([.990,0],(len(a),1)) for a in s.A];m.merge(s);m.merge(t);m.merge(t,rot('x',180));return m
    # reeded edge
    n=132;k=6;th=np.linspace(0,2*np.pi,n*k,endpoint=False);w=lambda t:.985-.011*(np.abs(np.sin(t*n/2))**.7<.42)*1.0
    prof=np.array([0,.55,.95,.95,.55,0])*.012;rr_=np.tile(.985-prof,n);d=(np.roll(rr_,-1)-np.roll(rr_,1))/(2*(th[1]-th[0]))
    er=np.c_[np.cos(th),np.sin(th),0*th];et=np.c_[-np.sin(th),np.cos(th),0*th];N=er-et*(d/rr_)[:,None];N/=np.linalg.norm(N,axis=1,keepdims=True)
    z=CH-.014;V=np.concatenate([er*rr_[:,None]+[0,0,-z],er*rr_[:,None]+[0,0,z]]);c=n*k;i=np.arange(c);j=(i+1)%c
    s=Mesh();s.add(V,np.concatenate([N,N]),np.concatenate([np.c_[i,j,c+j],np.c_[i,c+j,c+i]]),GOLD,np.tile([.985,0],(2*c,1)))
    # beads
    nb=72;b=Mesh();rb=.0265;ph=np.linspace(0,np.pi/2,5);tt=np.linspace(0,2*np.pi,10,endpoint=False)
    P=[];Nn=[]
    for p in ph:
        for a in tt: v=np.array([np.cos(p)*np.cos(a),np.cos(p)*np.sin(a),np.sin(p)]);Nn.append(v)
    Nn=np.array(Nn);I=[]
    for r in range(4):
        for a in range(10): p,q=r*10,(r+1)*10;I+=[(p+a,p+(a+1)%10,q+(a+1)%10),(p+a,q+(a+1)%10,q+a)]
    for q in range(nb):
        a=2*np.pi*q/nb;c0=np.array([.815*np.cos(a),.815*np.sin(a),f-.004]);b.add(c0+Nn*rb,Nn,I,GOLD,np.tile([.815,.08],(len(Nn),1)))
    m.merge(s);m.merge(t);m.merge(b);m.merge(t,rot('x',180));m.merge(b,rot('x',180));return m
def relief(sh,g=GOLD,z=.060,h=.034,rb=.013,ang=5):
    m=Mesh();pr=[line(g,0,-.004,0.004,h-rb),arc(g,.004+rb,h-rb,rb,180,90,5)]
    emboss(m,sh,pr,INLAY,(.004+rb,h),z0=z,ang=ang,maxlen=.09);return m
def fit(sh,r):
    k=max(math.hypot(x,y) for p in polys(sh) for x,y in p.exterior.coords);return af.scale(sh,r/k,r/k,origin=(0,0))
def coins():
    coin_body().save(OUT+'coin.npz')
    L=fit(shapes.loop(),.66);relief(L).save(OUT+'r_loop.npz')
    S=fit(shapes.loop(),.70);m=Mesh();m.merge(relief(S));m.save(OUT+'r_loop_s.npz')
    for k,s in shapes.icons().items(): relief(fit(s,.64 if k!='support' else .70)).save(OUT+f'r_{k}.npz')
# ================= casino chip =================
def chip():
    m=Mesh();h=.088
    half=[rline(BODY,1.0,0,1.0,h-.022),rarc(BODY,.978,h-.022,.022,0,90,6),rline(BODY,.978,h,.70,h),rarc(BODY,.70,h-.006,.006,90,180,3),rline(BODY,.694,h-.006,.692,h-.012),
          (INLAY,np.array([[.692,h-.012,0,1],[.4,h-.012,0,1],[1e-4,h-.012,0,1]]))]
    t=Mesh();revolve(t,half,144);m.merge(t);m.merge(t,rot('x',180));m.save(OUT+'chip.npz')
# ================= game plaque =================
def plaque():
    W,H,RC,h=1.5,1.0,.085,.038;sh=rrect(W,H,RC,24);m=Mesh();rb=.010
    pr=[line(GOLD,0,0,0,h-rb),arc(GOLD,rb,h-rb,rb,180,90,5),line(GOLD,rb,h,.026,h),arc(GOLD,.026,h-.004,.004,90,0,3),line(GOLD,.030,h-.004,.0304,h-.014)]
    mr=.022;e=arc(COVER,.0304+mr*.86,h-.014-mr*.52,mr,149,91,7)
    F=Mesh();emboss(F,sh,pr+[e],COVER,(e[1][-1][0],e[1][-1][1]),ang=5,maxlen=.25)
    eb=(ENAMEL,e[1]);B=Mesh();emboss(B,sh,pr+[eb],ENAMEL,(e[1][-1][0],e[1][-1][1]),ang=5,maxlen=.25)
    lo=af.scale(shapes.loop(),.62,.62,origin=(0,0));rl=Mesh();q=.0055
    emboss(rl,lo,[line(GOLD,0,-.003,.001,q-.002),arc(GOLD,.003,q-.002,.002,180,90,2)],GOLD,(.003,q),z0=e[1][-1][1],ang=6,maxlen=.12);B.merge(rl)
    m.merge(F);m.merge(B,rot('y',180));m.save(OUT+'plaque.npz')
if __name__=='__main__':
    shell();badge();coins();chip();plaque()
def panel(W=3.3,H=2.25):
    """big enamel board for text, same gold rim as the plaque, slightly heavier"""
    RC,h=.13,.075;sh=rrect(W,H,RC,32);m=Mesh();rb=.016
    pr=[line(GOLD,0,-.06,0,h-rb),arc(GOLD,rb,h-rb,rb,180,90,6),line(GOLD,rb,h,.042,h),arc(GOLD,.042,h-.006,.006,90,0,3),line(GOLD,.048,h-.006,.0485,h-.020)]
    mr=.030;e=arc(ENAMEL,.0485+mr*.86,h-.020-mr*.52,mr,149,91,8);emboss(m,sh,pr+[e],ENAMEL,(e[1][-1][0],e[1][-1][1]),ang=4,maxlen=.25);m.save(OUT+'panel.npz')
def plaque_far():
    """a plaque a few dozen pixels wide: rim, face, sign on the back"""
    W,H,RC,h=1.5,1.0,.085,.038;m=Mesh();sh=rrect(W,H,RC,2);P=np.array(sh.exterior.coords)[:-1];
    from shapely.geometry.polygon import orient
    P=np.array(orient(sh,1.).exterior.coords)[:-1];n=len(P);c=P/np.linalg.norm(P,axis=1,keepdims=True);nx=-c;i=np.arange(n);j=(i+1)%n
    def side(f,z):
        M=Mesh();a=P;b=P*[1-.030/.75,1-.030/.5];o=.62
        V=np.r_[np.c_[a,np.full(n,z*0.)],np.c_[a,np.full(n,h-.004)],np.c_[b,np.full(n,h)]];N=np.r_[np.c_[c,np.zeros(n)],np.c_[c*.55,np.full(n,.83)],np.c_[np.zeros((n,2)),np.ones(n)]]
        I=[];
        for r in(0,1): p,q=r*n,(r+1)*n;I+=[np.c_[p+i,p+j,q+j],np.c_[p+i,q+j,q+i]]
        M.add(V,N,np.concatenate(I),GOLD,np.tile([0.,h],(3*n,1)))
        T=earcut.triangulate_float64(b,np.array([n],np.uint32)).reshape(-1,3);M.add(np.c_[b,np.full(n,h-.012)],np.tile([0,0,1.],(n,1)),T,f,np.tile([.08,h],(n,1)));return M
    F=side(COVER,1);B=side(ENAMEL,1);lo=af.scale(shapes.loop(),.62,.62,origin=(0,0)).simplify(.012)
    for p in polys(lo):
        rs=[np.array(orient(p,1.).exterior.coords)[:-1]]+[np.array(r.coords)[:-1] for r in p.interiors];V=np.concatenate(rs);T=earcut.triangulate_float64(V,np.cumsum([len(r) for r in rs]).astype(np.uint32)).reshape(-1,3);B.add(np.c_[V,np.full(len(V),h-.006)],np.tile([0,0,1.],(len(V),1)),T,GOLD,np.tile([.1,h],(len(V),1)))
    m.merge(F);m.merge(B,rot('y',180));m.save(OUT+'plaque.npz')
