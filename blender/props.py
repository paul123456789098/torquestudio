"""Everything that is not the coin or its movement: the wall sleeve with its quills, the slot, the page gear and rack,
the calendar apertures, the struck wordmark and the light coins of the year ring."""
import numpy as np, math, geo, logo, re
from parts import *
from collections import defaultdict
from scipy.spatial import cKDTree
from movement import arc_text, line_text, Part
D2=math.sqrt(.5)

# ------------------------------------------------------------------ sleeve
RI,RO=1.30,1.66; ZB=.105; DEEP=-.46; NQ=24
def sleeve(font):
    S=Part('sleeve'); M=S.M
    # face: annulus with 24 sight windows, polished chamfers everywhere
    win=[]
    for i in range(NQ):
        a=2*np.pi*i/NQ; w=smooth_poly(Polygon([(1.375,-.030),(1.470,-.030),(1.470,.030),(1.375,.030)]),.016); win.append(affinity.rotate(w,math.degrees(a),origin=(0,0)))
    ring=circle((0,0),RO,720).difference(circle((0,0),RI,720)); holes=unary_union(win)
    plate(ring.difference(holes),-.02,ZB,.018,M['bez'],M['pol_b'],M['sideb'],step=.014,area=6e-4)
    for w in win: cap(M['dark'],[orient(np.array(w.buffer(.002).exterior.coords)[:-1],True)],-.045)
    # inner wall in three polished steps, then the floor
    q=geo.Mesh(); geo.revolve(q,[(RI-.075,DEEP),(.62,DEEP),(.0005,DEEP)],0,360); M['floorb'].add(*q.get())
    q=geo.Mesh(); geo.revolve(q,[(RI-.0,DEEP+.175),(RI-.045,DEEP+.13),(RI-.045,DEEP+.08),(RI-.075,DEEP+.05),(RI-.075,DEEP-.002)],[0,.004,.004,.004,0],480); M['pol_b'].add(*q.get())
    q=geo.Mesh(); geo.revolve(q,[(RI+.004,.040),(RI+.004,-.019),(RI,-.024),(RI,-.10),(RI,DEEP+.175)],0,720); M['wallb'].add(*q.get())
    # a fine blued bead between face and wall of the page
    q=geo.Mesh(); geo.revolve(q,[(RO+.032,.004),(RO+.032,.040),(RO+.002,.040),(RO+.002,.004)],[0,.012,.008,0],720); M['blue'].add(*q.get())
    for s,a in (('AUTHORISED IN THE EU',135),('DEPOSITARY BANK',45)): arc_text(M['ink'],font,s,.052,1.540,math.radians(a),ZB+.0006,.014)
    for s,a in (('SECURE ACCESS',225),('ESTABLISHED PARTNERS',315)): arc_text(M['ink'],font,s,.052,1.590,math.radians(a),ZB+.0006,.014,out=False)
    for a in (0,90,180,270): c=(1.565*math.cos(math.radians(a)),1.565*math.sin(math.radians(a))); ringprof(M['pol'],c,[(.047,ZB-.004),(.047,ZB+.003),(.041,ZB+.003),(.039,ZB-.004)],[0,.001,.001,0],56); screw(M,c,.034,ZB-.001,h=.010,ch=.007)
    # quill along +X, base at 0
    Q=Part('quill'); m=Q.M; L=.56
    prof=lambda P,rad,name: (lambda q:(geo.revolve(q,P,rad,40,5),turn(m[name],q)))(geo.Mesh())
    def turn(dst,q):
        v,f,n=q.get(); A=np.array([[0,0,1],[1,0,0],[0,1,0]],float).T  # z -> x
        A=np.array([[0,0,1.],[1.,0,0],[0,1.,0]]); dst.add(v@np.array([[0,1,0],[0,0,1],[1,0,0]],float),f,n@np.array([[0,1,0],[0,0,1],[1,0,0]],float))
    r=.0315
    prof([(.0004,.0),(r*.86,.0),(r,.012),(r,.290)],[0,.003,.004,0],'quills')
    prof([(r,.290),(r*1.0,.3000),(r*1.0,.3300),(r,.340)],[0,0,0,0],'blue')
    prof([(r,.340),(r,.395)],0,'quills')
    t=np.linspace(0,1,12); prof([(r,.395)]+[(r*(1-u**1.9)*1.0+.0022*u,.395+(L-.395)*u) for u in t[1:]]+[(.0003,L+.0012)],[0]+[.02]*11+[0],'blue')
    return [S,Q]

# ------------------------------------------------------------------ slot on the dashboard (1 unit = coin radius)
def slot(font):
    S=Part('slot'); M=S.M; w,h=1.62,.235
    pl=smooth_poly(box(-w,-h,w,h),.11); plate(pl,0,.075,.030,M['brushx'],M['pol_b'],M['pol_b'],step=.012,area=5e-4)
    for s in (1,-1): c=(s*(w-.20),0); ringprof(M['pol'],c,[(.082,.071),(.082,.079),(.072,.079),(.068,.071)],[0,.002,.002,0],64); screw(M,c,.060,.074,28 if s>0 else 74,h=.016,ch=.012)
    line_text(M['ink'],font,'DEPOSIT',.150,(0,0),0,.0755,.028)
    return [S]

# ------------------------------------------------------------------ page gear and rack (pitch radius 1)
NT=60; PITCH=2*math.pi/NT
def wheel():
    S=Part('wheel'); M=S.M; rt,rr=1.040,.956
    bl=gear(NT,rt,rr,tip=.30,root=.58).difference(spokes(.845,.27,6,.075,.030,.10)); plate(bl,0,.075,.012,M['gsun'],M['pol_b'],M['sideb'],step=.010,area=4e-4)
    # recessed track with a blued ring
    q=geo.Mesh(); geo.revolve(q,[(.925,.074),(.925,.083),(.895,.083),(.895,.074)],[0,.004,.004,0],480); M['blue'].add(*q.get())
    # second wheel on top
    b2=gear(48,.520,.462,tip=.34,root=.62).difference(spokes(.385,.155,5,.045,.016,.05)); plate(b2,.075,.128,.009,M['flinb2'],M['blue'],M['blue'],step=.008,area=3e-4)
    plate(circle((0,0),.235,200),.128,.150,.007,M['gturn'],M['pol_b'],M['sideb'],step=.01,area=4e-4)
    for k in range(3): a=math.radians(90+k*120); screw(M,(.165*math.cos(a),.165*math.sin(a)),.030,.149,h=.013,ch=.006)
    jewel(M,(0,0),.058,.1500)
    return [S]
def rack(n=12):
    """one stretch of rack, n teeth, teeth towards -X; pitch line at x=0, body to the right"""
    S=Part('rack'); M=S.M; H=n*PITCH; p=PITCH; A=[]
    for i in range(-1,n+1):
        y=(i+.5)*p
        for u,x in ((-.29,.052),(-.255,.030),(-.205,-.004),(-.150,-.030),(-.06,-.040),(.06,-.040),(.150,-.030),(.205,-.004),(.255,.030),(.29,.052)): A.append((x,y+u*p))
    A=[(x,y) for x,y in A]; body=Polygon([(.30,-p)]+[(.30,H+p)]+A[::-1]); body=body.buffer(.004).buffer(-.004)
    ch=.012; clip=box(-1,0,1,H)
    # long pieces are cut square so stretches butt without a seam: build loops on the endless outline, keep the middle
    I=body.buffer(-ch,join_style=2)
    def keep(m0,m1):
        v,f,n=m0.get(); c=v[f].mean(1); k=(c[:,1]>0)&(c[:,1]<=H); m1.add(v,f[k],n[k])
    T,C,D=geo.Mesh(),geo.Mesh(),geo.Mesh(); R=orient(clean(np.array(body.exterior.coords)[:-1]),True)
    # split every edge at 0 and H so nothing straddles the cut
    def cuts(P):
        out=[]
        for a,b in zip(P,np.roll(P,-1,0)):
            out.append(a); ts=[]
            for y in (0,H):
                if (a[1]-y)*(b[1]-y)<-1e-14: ts.append((y-a[1])/(b[1]-a[1]))
            for t in sorted(ts): out.append(a+(b-a)*t)
        return np.array(out)
    R=cuts(R); J,a,b=offs(R,ch); wall(D,R,R,0,.075-ch,a,b,(1,0)); wall(C,R,J,.075-ch,.075,a,b,(D2,D2)); keep(D,M['sideb']); keep(C,M['pol_b'])
    top=body.buffer(-ch,join_style=2).intersection(clip)
    for g,Rg in rings(top): cap(M['brushy'],[orient(clean(q),i==0) for i,q in enumerate(Rg)],.075)
    return [S]

def rackend():
    S=Part('rackend'); M=S.M; plate(smooth_poly(box(-.075,-.085,.345,.085),.05),-.01,.105,.016,M['brushx'],M['pol_b'],M['pol_b'],step=.012,area=4e-4); c=(.135,0); ringprof(M['pol'],c,[(.052,.101),(.052,.108),(.046,.108),(.043,.101)],[0,.002,.002,0],56); screw(M,c,.038,.104,35,h=.012,ch=.008); return [S]
# ------------------------------------------------------------------ calendar apertures (1 unit = 100 px)
def rrect(w,h,r,n=28,step=.25):
    P=[];N=[]
    for cx,cy,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(n+1): a=math.radians(a0+90*k/n); P.append((cx+r*math.cos(a),cy+r*math.sin(a))); N.append((math.cos(a),math.sin(a)))
    P=np.array(P);N=np.array(N); 
    # subdivide long sides
    Q=[];O=[]
    for i in range(len(P)):
        j=(i+1)%len(P); L=np.linalg.norm(P[j]-P[i]); k=max(1,int(round((L)/step))) if L>.3 else 1
        for t in np.arange(k)/k: Q.append(P[i]+(P[j]-P[i])*t); O.append(N[i])
    return np.array(Q),np.array(O)
def aperture(name,W,H,r=.42):
    """applied frame: outer bevel, flat, wide polished inner bevel down to the disc"""
    S=Part(name); M=S.M; P,N=rrect(W,H,r)
    # keep the subdivision identical for all insets by moving points along their normals
    sec=[(0,-.02,None),(0,.10,None),(.035,.135,None),(.105,.135,None),(.330,-.075,None),(.330,-.20,None)]
    L=[np.concatenate([P-N*d,np.full((len(P),1),z)],1) for d,z,_ in sec]
    o=np.concatenate([N,np.zeros((len(N),1))],1); up=np.tile([0,0,1.],(len(N),1))
    def nr(a,b): # normal of the strip from a to b (moving inward)
        d=sec[b][0]-sec[a][0]; z=sec[b][1]-sec[a][1]; v=np.array([z,d]); 
        if d==0: v=np.array([1.,0]) if z>0 else np.array([-1.,0])
        v=v/np.linalg.norm(v); return o*v[0]+up*v[1]
    for a,b,m in ((0,1,'pol_f'),(1,2,'pol_f'),(2,3,'brusha'),(3,4,'pol_f'),(4,5,'pol_f')): n=nr(a,b); geo.strip(M[m],L[a],L[b],n,n)
    return [S]

# ------------------------------------------------------------------ struck wordmark
def medial2(P,C,tree,ccw,fan=7.0):
    P=P.copy(); area=0.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])
    if (area<0)==ccw: P=P[::-1].copy(); C=C[::-1].copy()
    e1=np.roll(P,-1,0)-P; e0=np.roll(e1,1,0); e1/=np.linalg.norm(e1,axis=1,keepdims=True); e0/=np.linalg.norm(e0,axis=1,keepdims=True)
    n1=np.stack([-e1[:,1],e1[:,0]],1); n0=np.stack([-e0[:,1],e0[:,0]],1); turn=e0[:,0]*e1[:,1]-e0[:,1]*e1[:,0]; dot=(e0*e1).sum(1); B=[];N=[];TIP=[]
    for i in range(len(P)):
        ang=math.degrees(math.atan2(turn[i],dot[i]))
        if C[i] and ang<-8:
            k=max(2,int(math.ceil(-ang/fan)))+1; a0=math.atan2(n0[i,1],n0[i,0]); d=math.radians(ang)
            for q in range(k): a=a0+d*q/(k-1); B.append(P[i]); N.append((math.cos(a),math.sin(a)))
        elif C[i] and ang>8: TIP+=[len(B),len(B)+1]; B+=[P[i],P[i]]; N+=[n0[i],n1[i]]
        else: v=n0[i]+n1[i]; B.append(P[i]); N.append(v/np.linalg.norm(v))
    B=np.array(B);N=np.array(N); R=np.full(len(B),2.); Q=tree.data
    for _ in range(60):
        c=B+N*R[:,None]; d,q=tree.query(c); hit=d<R-1e-6
        if not hit.any(): break
        w=Q[q]-B; den=2*(w*N).sum(1); num=(w*w).sum(1); rr=np.where((den>1e-9)&(num>1e-13),num/np.maximum(den,1e-9),R); R=np.where(hit,np.minimum(R,rr),R)
    R[TIP]=1e-5; return B,N,R
def densify(P,K=12):
    n=np.roll(P,-1,0); t=np.arange(K)/K; return (P[:,None]*(1-t)[None,:,None]+n[:,None]*t[None,:,None]).reshape(-1,2)
def chisel2(m,loops,z0,ped,slope,step,cap_=9.,bev=.006,soft=.08):
    """loops: [(P,J)], first outer, the rest holes"""
    LL=[geo.resample(P,J,step) for P,J in loops]; tree=cKDTree(np.concatenate([densify(P) for P,_ in LL])); up=np.array([0,0,1.]); zt=z0+ped
    pg=Polygon(LL[0][0],[h[0] for h in LL[1:]]).buffer(-.002)
    from shapely import constrained_delaunay_triangles
    for g in (pg.geoms if hasattr(pg,'geoms') else [pg]):
        for t in constrained_delaunay_triangles(g).geoms: v=np.array(t.exterior.coords)[:3]; m.add(np.concatenate([v,np.full((3,1),zt)],1),[[0,1,2]],np.tile([0,0,1.],(3,1)))
    for i,(P,C) in enumerate(LL):
        B,N,R=medial2(P,C,tree,i==0)
        for _ in range(3):
            a=np.roll(R,1); b=np.roll(R,-1); ok=(np.abs(a-R)<step)&(np.abs(b-R)<step); R=np.where(ok,(a+2*R+b)/4,R)
        R=np.maximum(R,1e-6); rc=np.minimum(R,cap_); N3=np.concatenate([N,np.zeros((len(N),1))],1); B3=np.concatenate([B,np.zeros((len(B),1))],1); side=-N3
        nf=np.stack([-N[:,0]*slope,-N[:,1]*slope,np.ones(len(N))],1); nf/=np.linalg.norm(nf,axis=1,keepdims=True); b=np.minimum(bev,rc*.35)[:,None]
        L0=B3+up*z0; L1=B3+up*zt-up*b; L2=B3+N3*b+up*zt+up*b*slope; ks=1-soft; Lk=B3+N3*(rc[:,None]*ks)+up*zt+up*(rc[:,None]*ks*slope); Lm=B3+N3*rc[:,None]+up*zt+up*(rc[:,None]*(1-soft*.35)*slope)
        nr=nf*.25+up*.75; nr/=np.linalg.norm(nr,axis=1,keepdims=True)
        geo.strip(m,L0,L1,side,side); geo.strip(m,L1,L2,side*.9+nf*.1,nf)
        for a,c in ((0,.34),(.34,.67),(.67,1.)): geo.strip(m,L2+(Lk-L2)*a,L2+(Lk-L2)*c,nf,nf)
        geo.strip(m,Lk,Lm,nf,nr)
def wordmark(svg):
    d=re.findall(r'<path d="([^"]+)"',open(svg).read()); out=[]; k=.1; S=Part('word'); M=S.M
    for q,path in enumerate(d):
        subs=[logo.sample(s,.10) for s in logo.parse(path)]; subs=[(np.stack([(P[:,0]-54)*k,-(P[:,1]-16)*k],1),J) for P,J in subs]; polys=[Polygon(P).buffer(0) for P,_ in subs]
        ar=[p.area for p in polys]; used=set()
        for i in np.argsort(ar)[::-1]:
            if i in used: continue
            H=[j for j in range(len(subs)) if j!=i and j not in used and polys[i].contains(polys[j].representative_point()) and ar[j]<ar[i]]
            used|={i,*H}; chisel2(M['word'],[subs[i]]+[subs[j] for j in H],0,.085 if q==0 else .10,.56,.030 if q==0 else .035)
    return [S]

# ------------------------------------------------------------------ the mascot, big: seven blades that can lift from the back
QT=(316,716,1270,1915,2538,3146,3709); QN=(478,933,1555,2195,2812,3386,3912)
def porc_frame():
    P,J=logo.porcupine(width=2.0,cx=0,cy=0,step=.05)[0]; R=[]
    for i,(t,n1) in enumerate(zip(QT,QN)):
        T=P[t]; b=P[n1]
        if i==0: a=P[np.argmin(np.abs((P[:t]-b)@((T-b)/np.linalg.norm(T-b))-.0))]  # the outer edge at the height of the first notch
        else: a=P[QN[i-1]]
        k0=(int(np.argmin(np.linalg.norm(P-a,axis=1))) if i==0 else QN[i-1]); C=(a+b)/2; ax=T-C; ln=np.linalg.norm(ax); ax=ax/ln; R.append(dict(poly=P[k0:n1+1],C=C,ax=ax,len=ln,w=np.linalg.norm(a-b)))
    return P,J,R
def porc_weights(v):
    """for every vertex: how far along its blade (0 at the back, 1 at the tip) and which blade"""
    from matplotlib.path import Path
    P,J,R=porc_frame(); g=np.zeros(len(v)); b=np.full(len(v),7.)
    for i,r in enumerate(R):
        q=Path(r['poly']); m=q.contains_points(v[:,:2],radius=.0015)|q.contains_points(v[:,:2],radius=-.0015); s=((v[:,:2]-r['C'])@r['ax'])/r['len']; m&=(s>0); g[m]=np.clip(s[m],0,1); b[m]=i
    return np.stack([g,b/8.],1)
def mascot():
    S=Part('porc'); P,J,R=porc_frame(); geo.chisel(S.M['porc'],P,J,0,.050,.62,step=.0060,bev=.0045); return [S]

# ------------------------------------------------------------------ light coin for the ring
def ringcoin(name,seg):
    S=Part(name); q=geo.Mesh(); geo.revolve(q,[(.0004,-.100),(.40,-.100),(.886,-.100),(.900,-.128),(.984,-.128),(1.,-.114),(1.,.114),(.984,.128),(.900,.128),(.886,.100),(.40,.100),(.0004,.100)],0,seg); S.M['lod'].add(*q.get()); return [S]
def build(font,svg): return sleeve(font)+slot(font)+wheel()+rack()+rackend()+aperture('winA',10.70,3.30)+aperture('winB',2.90,3.30)+wordmark(svg)+mascot()+ringcoin('rc0',72)+ringcoin('rc1',36)
