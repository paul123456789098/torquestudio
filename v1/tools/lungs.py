from sdf import *
from heart import vessel, poly
rng=np.random.default_rng(7)
def lung_side(p,sg,reg):
    """sg=-1 viewer's left (right lung), +1 viewer's right (left lung)"""
    X=lambda x:sg*x
    q=(1,1,1.3)
    p.loft([(X(4.05),-6.6,-.35),(X(4.0),-3.6,-.35),(X(3.75),-.4,-.45),(X(3.3),2.6,-.6),(X(2.75),5.0,-.75),(X(2.45),6.15,-.8)],[3.0,3.12,2.95,2.5,1.72,1.15],squash=q,op='set',reg=reg,n=14)
    p.cone((X(2.35),-3.4,1.5),(X(2.0),1.6,1.1),1.35,1.05,k=1.1,reg=reg)          # anterior edge reaching the midline
    p.ell((X(3.9),-11.1,.2),(4.7,5.0,5.0),op='ssub',k=.55,reg=reg)               # diaphragm
    p.ell((0,.2,-.7),(1.45,10.5,2.7),op='ssub',k=.6,reg=reg)                      # mediastinum
    if sg>0:
        p.ell((1.35,-3.2,2.4),(2.35,2.75,2.5),op='ssub',k=.6,reg=reg)             # cardiac notch
        p.cone((4.3,-5.6,2.2),(2.7,-5.45,2.75),.8,.5,k=.8,reg=reg)            # lingula
    else: p.ell((-1.2,-2.6,1.6),(1.7,2.6,2.0),op='ssub',k=.5,reg=reg)
def fissure(p,reg,c,n,depth,th=.055):
    """groove along a plane, only `depth` deep: slab minus the shrunken lung"""
    n=np.array(n,float);n/=np.linalg.norm(n)
    p.box(c,(9,th,9),.02,op='set',reg=5,R=frame(n)); p._add(100,'set',0,6,[],src=reg); p.grow(-depth,reg=6)      # reg6 = lung shrunk by depth
    p.comb(6,op='sub',reg=5); p.comb(5,op='ssub',k=.3,reg=reg)
def tree(inside,start,d,r,L,gen,out,maxg=8):
    d=d/np.linalg.norm(d); e=start+d*L
    if inside(e)>-(r+.22) and gen>1: return
    mid=(start+e)/2+rng.normal(0,.05*L,3); out.append((start,mid,e,r))
    if gen>=maxg or r<.1: return
    a=np.cross(d,rng.normal(size=3)); a/=np.linalg.norm(a); b=np.cross(d,a)
    for s in (1,-1):
        th=np.radians(rng.uniform(24,46)); nd=d*np.cos(th)+a*s*np.sin(th)+b*rng.normal(0,.12); tree(inside,e,nd,r*rng.uniform(.74,.84),L*rng.uniform(.78,.92),gen+1,out,maxg)
    if rng.random()<.45: tree(inside,e,d+b*rng.normal(0,.35),r*.72,L*.8,gen+1,out,maxg)
def lungs(cav=True,air=True):
    p=Prog(); lung_side(p,-1,0); lung_side(p,1,1)
    solo=[]
    for sg in (-1,1): q=Prog(); lung_side(q,sg,0); solo.append(q)
    # fissures
    fissure(p,0,(-4.2,-1.0,.2),(0,.80,.62),1.7); fissure(p,0,(-4.2,.75,2.4),(.05,1,-.05),1.5)
    fissure(p,1,(4.3,-.9,.2),(0,.78,.64),1.7)
    p.comb(1,op='u')
    # airway
    TR=[(0,9.6,-.55),(0,7.0,-.75),(0,4.6,-1.0),(0,3.35,-1.1)]
    BRr=[(0,3.55,-1.1),(-.9,2.7,-1.1),(-2.2,1.75,-1.05),(-3.1,.9,-1.0)]; BRl=[(0,3.55,-1.1),(1.0,2.55,-1.15),(2.3,1.55,-1.15),(3.2,.85,-1.1)]
    p.tube(TR,[.98,.95,.95,.98],n=10,op='set',reg=2); 
    for i in range(13):                                                          # cartilage rings
        y=9.25-i*.46; z=np.interp(y,[3.35,4.6,7,9.6],[-1.1,-1.0,-.75,-.55]); a=np.linspace(-.72*np.pi,.72*np.pi,16)
        ring=np.stack([np.sin(a)*.97,np.full_like(a,y),np.cos(a)*.97+z],1); poly(p,ring,.15,.15,k=.1,reg=2)
    p.plane((0,1,0),9.45,op='i',reg=2)
    p.tube(BRr,[.9,.78,.72,.6],n=8,k=.35,reg=2); p.tube(BRl,[.9,.72,.66,.56],n=8,k=.35,reg=2)
    for (a,b,c) in [((-1.0,2.62,-1.1),(-1.9,2.9,-.9),(-2.9,3.4,-.8)),((1.9,1.85,-1.15),(2.5,2.4,-.9),(3.1,3.1,-.8))]: p.tube([a,b,c],[.55,.48,.4],k=.2,reg=2)
    p.comb(2,op='su',k=.12)
    c=Prog(); q=lambda L,d:[x-d for x in L]
    c.tube([(0,10.5,-.5)]+TR,q([.98,.98,.95,.95,.98],.26),n=8,op='set'); c.tube(BRr,q([.9,.78,.72,.6],.2),n=8,k=.2); c.tube(BRl,q([.9,.72,.66,.56],.2),n=8,k=.2)
    for (a,b,e) in [((-1.0,2.62,-1.1),(-1.9,2.9,-.9),(-2.9,3.4,-.8)),((1.9,1.85,-1.15),(2.5,2.4,-.9),(3.1,3.1,-.8))]: c.tube([a,b,e],[.4,.35,.3],k=.1)
    T=[]; f=[lambda e,q=q_: float(q.eval([e[0]],[e[1]],[e[2]])[0]) for q_ in solo]
    S=[(-1,np.array((-3.05,.95,-1.0)),[(-.75,-.55,.1),(-.8,.1,.45),(-.35,-1,-.25)]),(-1,np.array((-2.8,3.35,-.8)),[(-.6,.9,0),(-.8,.15,.6),(-.8,.2,-.7)]),(1,np.array((3.15,.9,-1.1)),[(.7,-.75,.0),(.85,-.1,.4),(.35,-1,-.35)]),(1,np.array((3.05,3.05,-.8)),[(.5,.9,0),(.8,.15,.6),(.8,.2,-.7)])]
    for sg,o,ds in S:
        for d in ds: tree(f[0] if sg<0 else f[1],o,np.array(d,float),.36,1.55,1,T,7)
    for a,m,b,r in T: c.cone(a,m,r,r*.95,op='su',k=.05); c.cone(m,b,r*.95,r*.88,op='su',k=.05)
    p.mouths(c,[((0,9.4,-.55),1.9)])
    return p
def kidneys(cav=True):
    p=Prog()
    for sg,dy,t in ((-1,-.35,.16),(1,.35,.14)):
        c=V(sg*3.95,dy+.2,-.2); R=frame((sg*-.2,1,-.08)); 
        reg=0 if sg<0 else 1
        up=V(sg*.55,2.55,0); lo=V(sg*.5,-2.6,.05); mid=V(sg*.62,0,0)
        p.loft([c+lo+V(sg*-.35,-.55,0),c+lo,c+mid,c+up,c+up+V(sg*-.45,.5,0)],[1.7,1.95,2.0,1.9,1.62],squash=(1,1,.9),op='set',reg=reg,n=12)
        p.ell(c+V(sg*-1.95,0,.1),(1.35,1.5,1.7),op='ssub',k=.9,reg=reg)
    p.comb(1,op='u')
    # aorta, cava, renal vessels, ureters
    A=[(.75,8.6,-.7),(.72,4,-.75),(.7,0,-.8),(.7,-3.4,-.75),(.7,-7.4,-.7)]; C=[(-.95,8.6,-.35),(-.95,3.5,-.4),(-.92,0,-.45),(-.9,-3.6,-.5),(-.9,-7.4,-.5)]
    p.tube(A,[.82,.8,.78,.74,.72],k=.2); p.tube(C,[.92,.92,.95,.9,.85],k=.2)
    p.tube([(.7,1.3,-.5),(1.6,1.25,-.1),(2.6,.95,-.1),(3.2,.9,-.15)],[.4,.36,.34,.32],k=.18); p.tube([(.5,1.2,-.9),(-1.2,1.0,-1.45),(-2.5,.55,-.7),(-3.1,.4,-.3)],[.38,.36,.34,.32],k=.18)
    p.tube([(-.7,1.7,.15),(.9,1.75,.45),(2.1,1.45,.45),(3.1,1.15,.25)],[.5,.46,.44,.4],k=.2); p.tube([(-1.2,.55,.05),(-2.2,.45,.25),(-3.05,.25,.15)],[.5,.46,.42],k=.2)
    for sg,dy in ((-1,-.35),(1,.35)):
        x=sg*2.95; p.tube([(sg*3.35,dy+.0,.05),(sg*2.5,dy-.75,.2),(sg*2.15,dy-2.4,.25),(sg*2.0,-5.0,.3),(sg*1.75,-7.0,.45)],[.75,.42,.27,.25,.24],n=8,k=.2)
        # adrenal caps
        p.ell((sg*3.55,dy+5.35,-.2),(1.35,.7,.6),k=.2,R=frame((sg*-.45,1,0)))
        # lobulated cortex lines are left to the page cuts
    c=Prog(); c.tube(A,[.64,.62,.6,.57,.55],n=6,op='set'); c.tube(C,[.74,.74,.77,.72,.68],n=6,k=.1)
    for sg,dy in ((-1,-.35),(1,.35)):
        e0=V(sg*3.95,dy+.2,-.2); pel=e0+V(sg*-.75,0,.1); c.ell(pel,(.75,1.25,.5),k=.2)
        for a in np.radians([-72,-44,-16,14,42,70]):
            e=e0+V(sg*(.12+.62*np.cos(a)),2.95*np.sin(a),0)
            for z in (-.42,.42): c.cone(pel+V(sg*.15,1.1*np.sin(a),0),e+V(0,0,z),.17,.3,k=.18)
    p.mouths(c,[((.75,7.6,-.7),1.7),((-.95,7.5,-.35),1.7),((.7,-6.7,-.7),1.5),((-.9,-6.7,-.5),1.5)])
    p.plane((-.12,1,.02),7.5,op='i'); p.plane((0,-1,0),6.7,op='i')
    return p
if __name__=='__main__':
    from preview import *
    sheet(lungs(),[(0,8),(35,14),(-150,10)],'/home/claude/work/lungs1.jpg',center=(0,1.2,0),span=18.4,px=700,asp=.92)
    sheet(kidneys(),[(0,8),(35,14)],'/home/claude/work/kid1.jpg',center=(0,.2,0),span=16.6,px=600,asp=.95)
    
