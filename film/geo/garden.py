# where things grow, set by set. the same lists feed Blender (shadow, light) and the page (the leaves themselves)
import sys,os,numpy as np,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import plants as P
A3=lambda *a: np.array(a,float)
def hall():
    o1=P.olive(3,6.6,3.05,46000,12,.30,.30,1.5); o2=P.olive(11,5.8,1.95,26000,9,.22,-.18,1.5)
    return [('hall1',P.move(o1,(-10.6,-14.5,.30),.6)),('hall2',P.move(o2,(11.95,-7.6,.30),2.2))]
def slit():
    X=2.6; HR=6.4; up=lambda y0,y1: (lambda u: A3(X+.15,y0+u*(y1-y0),HR)); hump=lambda c,w,q=1.: (lambda u: q*math.exp(-((u-c)/w)**2))
    pr=lambda u: max(.95*math.exp(-((u-.55)/.30)**2),.55*math.exp(-((u-.15)/.10)**2),.5*math.exp(-((u-.92)/.07)**2))
    b1=P.bougain(up(7.5,18.5),(-1,0,0),5,140,(1.4,5.0),prof=pr,leaves=19000); b2=P.bougain(up(25.,36.5),(-1,0,0),9,110,(1.2,4.6),prof=lambda u: max(.9*math.exp(-((u-.35)/.22)**2),.6*math.exp(-((u-.8)/.14)**2)),leaves=12500)
    r=np.random.default_rng(3); tr=P.trail([((X+.05,y,HR),.45+.9*max(0,math.sin(y*.55+1.))) for y in np.concatenate([np.arange(-.5,7.5,.13),np.arange(18.3,25.,.13),np.arange(36.3,45.8,.13)])],lambda p:(-1,0,0),8,70,(.3,1.8))
    pts=[]; y=3.2
    while y<42.5: pts.append((1.25+r.uniform(-.16,.16),y,-.10,r.uniform(.5,1.25))); y+=r.choice([.28,.36,.5,1.9,3.1],p=[.30,.28,.22,.12,.08])
    rd=P.reeds(pts,12,(.55,1.35),22,plume=.42); L=[('slit_b',P.merge(b1,b2)),('slit_g',P.merge(tr,rd))]
    o=P.olive(7,5.4,2.6,11000,9,.2,.2,2.4); L.append(('slit_t',P.merge(P.move(o,(6.0,13.5,4.6),.4),P.move(o,(6.6,27.5,4.4),2.4,1.12),P.move(P.cypress(2,9.5,.9,5000,.27),(5.2,20.6,4.2)),P.move(P.cypress(5,11.,1.,5000,.27),(5.9,38.5,4.0)),P.move(P.cypress(8,8.,.8,4500,.27),(5.1,41.2,4.2))))); return L
def well():
    q=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'well_par.npz')); R,RW,PH,Z0,PI_,A0,E=[float(q[k]) for k in('R','RW','PH','Z0','P','A0','E')]; T=2*math.pi; r0=R-RW; hh=lambda a: Z0+PI_*(a-A0)/T; AN=[A0/T+.62+k*(1-.13) for k in range(6)]; r=np.random.default_rng(5); ed=[]
    # green hangs between the words, never on them
    for a in np.arange(A0+.10,E-.10,.021):
        t=a/T; d=min(abs(t-w) for w in AN); g=.5+.5*math.sin(a*2.3+1.1)*math.sin(a*.9+.4); k=max(0.,min(1.,(d-.155)/.07))*max(0.,g*1.7-.42)
        if k>.25: ed.append(((r0*math.sin(a),r0*math.cos(a),hh(a)+PH),min(k,(hh(a)+PH-.25)/2.9)))
    pool=[(3.4*math.sin(a)*q,3.4*math.cos(a)*q,-.10,k) for a,q,k in((-1.02,1.1,1.5),(-.88,.98,1.2),(-1.2,1.02,1.1),(-.72,1.12,.8),(.86,1.12,1.4),(1.02,1.0,1.2),(1.25,1.1,.9),(2.5,1.1,1.1),(2.7,1.15,.8),(3.9,1.1,1.0))]; rd=P.reeds(pool,33,(1.1,2.3),30,plume=.9,wid=.010)
    tr=P.trail(ed,lambda p:(-p[0]/math.hypot(p[0],p[1]),-p[1]/math.hypot(p[0],p[1]),0),21,62,(.6,2.7),(.085,.130),.14); return [('well_g',P.merge(tr,rd))]
def court():
    # a garden on the roof, a little of it comes over the edge; reeds in the long pool
    Z=24.4; o=P.olive(3,4.6,2.1,5200,10,.18,.22,2.9); q=P.olive(12,3.7,1.7,3800,8,.15,-.2,2.9); L=[]
    for i,(x,s,t,k) in enumerate(((-24.6,1.1,.4,o),(-18.4,.9,2.2,q),(-9.8,1.2,1.2,o),(-3.9,.85,3.9,q),(5.4,1.05,5.0,o),(12.6,1.2,.2,q),(21.9,1.15,2.9,o),(26.2,.8,1.,q))): L.append(P.move(k,(x,2.3+.5*math.sin(i*2.),Z-.05),t,s))
    for i,(x,h) in enumerate(((-21.6,6.4),(-14.9,5.2),(-13.6,7.4),(1.1,6.9),(2.3,5.4),(9.0,6.2),(17.2,7.6),(18.4,5.6),(24.4,6.2))): L.append(P.move(P.cypress(2+i,h,.62+.03*h,4200,.23),(x,3.1+.4*math.cos(i*1.7),Z-.05)))
    r=np.random.default_rng(9); pts=[(x+r.uniform(-.2,.2),.9+r.uniform(-.25,.5),Z-.03,r.uniform(.6,1.4)) for x in np.arange(-27,27,.62) if r.random()<.62]; L.append(P.reeds(pts,15,(.7,1.5),7,plume=.5,wid=.022,seg=3,pl_n=36))
    for c,w,m,sd,n in ((-22.2,5.4,3.4,5,4600),(9.3,7.0,4.4,9,6000),(26.2,2.6,2.6,13,2100)): L.append(P.bougain(lambda u,c=c,w=w: A3(c+(u-.5)*w,.02,Z),(0,-1,0),sd,int(16*w),(.7,m),leaves=n))
    L.append(P.trail([((x,.02,Z),.35+.8*max(0,math.sin(x*.7+2.))) for x in np.arange(-27.4,27.4,.27) if not(-25<x<-19.4 or 5.6<x<13 or x>24.8)],lambda p:(0,-1,0),8,36,(.3,1.7),(.11,.17),.13))
    w=[]; x=-26.
    while x<26: w.append((x,-3.45+r.uniform(-.2,.2),-.1,r.uniform(.7,1.4))); x+=r.choice([.5,.8,3.4,5.5],p=[.45,.3,.15,.10])
    L.append(P.reeds(w,41,(.8,1.7),9,plume=.6,wid=.020,seg=3,pl_n=36)); return [('court_t',P.merge(*L))]
def room():
    """what stands in pots; every plant at the origin, its foot on the soil"""
    o=P.olive(5,2.75,1.05,8000,7,.055,.10,1.15); l=P.lemon(6,2.15,.78,3600,26,1.35); a=P.bigleaf(4,15,1.35,.46,.60); b=P.bigleaf(9,19,1.75,.52,.62); c=P.bigleaf(2,11,.80,.30,.60)
    f=P.Plant(14); r=f.r
    for i in range(46): e=r.uniform(0,6.283); L=r.uniform(.45,.85); t=np.linspace(0,1,14); q=r.uniform(.25,1.); X=np.stack([np.cos(e)*L*q*np.sin(t*1.5)*.95,np.sin(e)*L*q*np.sin(t*1.5)*.95,L*(np.sin(t*2.3)*.75*(1.2-q*.5)-t**2*.35*q)],1); d=P.nrm(np.gradient(X,axis=0)); s=np.cross(d,[0,0,1.]); s=P.nrm(s); [f.leaf(X[1:],P.nrm(s[1:]*k+d[1:]*.35),np.cross(s[1:],d[1:])*k*0+[0,0,1.],.115*np.sin(np.pi*np.clip(t[1:]*.92+.06,0,1))**.7+.012,.30,np.clip(r.normal(.55,.15,13),0,1),P.KIND['ivy']) for k in(1,-1)]
    h=P.trail([((.16*math.cos(q),.16*math.sin(q),0.),1.) for q in np.linspace(0,6.283,40)],lambda p:(p[0],p[1],0),31,70,(.5,1.5),(.05,.085),.07)
    bo=P.Plant(17); w=[P.bougain(lambda u: A3((u-.5)*.5,0,1.95),(0,-1,0),19,30,(.5,1.6),leaves=5200),P.bougain(lambda u: A3((u-.5)*.5,.05,2.0),(0,1,0),23,14,(.3,1.0),leaves=1800)]; bo.tube(np.array([(0,0,0),(.03,.02,.5),(-.02,.0,1.1),(.02,.02,1.7),(0,.02,2.05)]),[.035,.032,.028,.022,.015],9,.1)
    return [('olive',o),('lemon',l),('big1',a),('big2',b),('big3',c),('fern',f),('hang',h),('boug',P.merge(bo,*w))]
SETS=dict(hall=hall,slit=slit,well=well,court=court,room=room)
if __name__=='__main__':
    for k,f in SETS.items():
        for n,q in f(): L,V,F=q.out() if hasattr(q,'out') else q; print(k,n,len(L),'leaves',len(V),'wood',L[:,:3].min(0).round(1),L[:,:3].max(0).round(1))
