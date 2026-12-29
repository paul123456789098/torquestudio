from sdf import *
import sys
from slicer import cut as _cut, pack, struct
import slicer
def params(i):
    t=i/16.
    return dict(t=t,rx=1.32+1.12*t**1.15,rz=1.12+.62*t,h=1.72+.86*t,disc=.34+.56*t**1.3,lum=max(0.,min(1.,(i-10.5)/2.5)))
def vertebra(i):
    q=params(i); rx,rz,h,L,t=q['rx'],q['rz'],q['h'],q['lum'],q['t']; p=Prog(); H=h/2
    # body: drum with a waist and lips
    p.sup((0,0,0),(rx,H*1.06,rz),e=5.,op='set'); p.cone((0,H*.62,-.02),(0,H*.86,-.02),1.,1.,squash=(rx*1.02,.55,rz*1.02),k=.25); p.cone((0,-H*.62,-.02),(0,-H*.86,-.02),1.,1.,squash=(rx*1.03,.55,rz*1.03),k=.25)
    for sg in (-1,1): p.ell((sg*(rx+.52),0,.15),(.62,H*.72,1.2),op='ssub',k=.35)
    p.ell((0,0,rz+.55),(1.5,H*.72,.62),op='ssub',k=.35); p.plane((0,1,0),H,op='i'); p.plane((0,-1,0),H,op='i')
    p.ell((0,0,-rz-.42),(.7,3,.5),op='ssub',k=.2)
    a=Prog(); zc=-rz-.86; w=.62+.2*t
    for k,sg in enumerate((-1,1)):
        pe=(sg*(w+.42+.12*L),.18*H,zc+.05)
        a.cone((sg*(rx*.62),.26*H,-rz*.62),pe,.40+.14*L,.36+.12*L,op='set' if k==0 else 'su',k=.2,squash=(1,1.15,1))
        a.cone(pe,(0,-.12*H,zc-1.02-.1*L),.30,.36,squash=(1,1.45,1),k=.22)
        # transverse process
        if L<1: 
            tip=(sg*(w+1.95-.35*t),.38*H,zc-.92); a.cone(pe,tip,.40,.34,k=.22,squash=(1,1.05,1)); a.ell(tip,(.52,.5,.5),k=.2)
        else: a.cone(pe,(sg*(w+2.75),.1*H,zc-.15),.34,.24,k=.22,squash=(1,1.25,1))
        # articular pillars
        a.cone((sg*(w+.22),.2*H,zc-.35),(sg*(w+.25+.14*L),H*1.0,zc-.42),.34+.08*L,.30+.08*L,k=.2); a.cone((sg*(w+.1),-.2*H,zc-.62),(sg*(w+.02+.1*L),-H*1.02,zc-.78),.34+.08*L,.28+.08*L,k=.2)
    # spinous process
    if L<1: a.cone((0,-.12*H,zc-1.0),(0,-H*(.62+.42*np.sin(np.pi*min(1,t/.62))),zc-3.0-.35*np.sin(np.pi*t)),.36,.26,k=.25,squash=(.72,1.3,1)); 
    else: a.loft([(0,-.1*H,zc-.9),(0,-.16*H,zc-1.9),(0,-.2*H,zc-2.75)],[.62,.72,.66],squash=(.42,1.12,1),k=.22)
    p.absorb(a,1,8); p.comb(1,op='su',k=.16); p.ell((0,0,zc+.02),(w*.98,4,.64+.05*t),op='ssub',k=.12)
    p.h=h; return p
def sacrum():
    p=Prog(); n=12; prof=[]
    pts=[(0,2.6,.1),(0,1.2,-.25),(0,-.3,-.75),(0,-1.8,-1.05),(0,-3.0,-.85),(0,-3.8,-.35)]
    p.loft(pts,[1.,.96,.80,.56,.33,.17],squash=(2.75,1.,1.28),op='set')
    p.plane((0,1,-.12),2.5,op='i')
    for sg in (-1,1): p.cone((sg*1.3,2.2,-.35),(sg*2.75,1.2,-.75),.95,.75,k=.5,squash=(1,1,1.1)); p.cone((sg*.95,2.3,-1.35),(sg*1.0,2.95,-1.45),.36,.32,k=.2)
    for j,(y,z,x) in enumerate([(1.35,-.3,1.22),(.15,-.7,1.05),(-.95,-.95,.86),(-1.95,-1.02,.64)]):
        for sg in (-1,1): p.cone((sg*x,y,3),(sg*(x+.18),y,-4),.27-.03*j,.27-.03*j,op='ssub',k=.12)
        p.ell((0,y+.35,z-1.12+.12*j),(.2,.42,.36),k=.22)
    p.ell((0,2.2,-1.25),(.62,1.6,.42),op='ssub',k=.15); return p
TPg=.075
def build():
    out='/home/claude/vera/data'; prof=[]; P=[]; y=0.; groups=[]
    seq=list(range(17))
    # bottom to top: sacrum first
    H=6.45; n=int(round(H/TPg)); org=sacrum(); lv=[]; g0=0
    ys=[(-3.95+(k+.5)*TPg) for k in range(n)]; P+=lay(org,ys); prof+=[(y+k*TPg,TPg,0,17) for k in range(n)]; y+=n*TPg; groups.append((g0,len(prof),17))
    for i in reversed(seq):
        q=params(i); g0=len(prof)
        # disc
        m=max(3,int(round(q['disc']/TPg))); d=Prog(); d.sup((0,0,0),(q['rx']*1.0,q['disc']*.62,q['rz']*1.0),e=3.2,op='set'); ys=[(k+.5-m/2)*TPg for k in range(m)]; P+=lay(d,ys); prof+=[(y+k*TPg,TPg,2,i) for k in range(m)]; y+=m*TPg
        v=vertebra(i); h=q['h']; tb=.2; m=int(round((h-2*tb)/TPg)); 
        pr=[(tb,1)]+[(TPg,0)]*m+[(tb,1)]; yy=-(m*TPg+2*tb)/2; ys=[];
        for (th,kd) in pr: ys.append(yy+th/2); prof.append((y,th,kd,i)); y+=th; yy+=th
        # processes may reach a little above/below the body: keep them inside the group by clamping
        P+=lay(v,ys,[k for _,k in pr]); groups.append((g0,len(prof),i))
    z=pack(P); open(f'{out}/spine.bin','wb').write(struct.pack('<I',len(z))+z)
    # profile: thickness*1000, kind, vertebra
    import json; json.dump({'t':[round(a[1],4) for a in prof],'k':''.join(str(a[2]) for a in prof),'v':[a[3] for a in prof],'g':groups},open(f'{out}/spine.json','w'),separators=(',',':'))
    print('levels',len(prof),'height',y,'bytes',len(z),'verts',sum(len(r) for o,h in P for r in o+h)); return P,prof
def lay(org,ys,kinds=None):
    from skimage.measure import find_contours, approximate_polygon
    h=.03; F,xs,zs=org.slices(np.array(ys),-4.6,4.6,-7.2,3.2,h); out=[]
    for j,f in enumerate(F):
        iso=.05 if kinds and kinds[j] else 0.; polys=[]
        for C in find_contours(f,iso):
            if len(C)<8 or np.linalg.norm(C[0]-C[-1])>1.5: continue
            Q=np.stack([xs[0]+C[:-1,1]*h,zs[0]+C[:-1,0]*h],1); Q=(np.roll(Q,1,0)+2*Q+np.roll(Q,-1,0))/4; a=slicer.area(Q)
            if abs(a)<.015: continue
            i=int(np.argmax(np.abs(Q-Q.mean(0)).sum(1))); Q=np.roll(Q,-i,0); Q=approximate_polygon(np.vstack([Q,Q[:1]]),.0045)[:-1]
            if len(Q)>3: polys.append((a,Q))
        if polys:
            sg=np.sign(max(polys,key=lambda q:abs(q[0]))[0]); O=[q[1] if sg>0 else q[1][::-1] for q in polys if np.sign(q[0])==sg]; Hh=[q[1][::-1] if sg>0 else q[1] for q in polys if np.sign(q[0])!=sg]
        else: O=Hh=[]
        out.append((O,Hh))
    return out
if __name__=='__main__':
    from preview import *
    class Col:
        def __init__(s): s.v=[(vertebra(i),params(i)) for i in range(17)]; s.s=sacrum()
        def eval(s,X,Y,Z):
            y=17.; o=np.full(np.asarray(X).size,1e3,np.float32)
            for v,q in s.v:
                y-=q['h']/2; o=np.minimum(o,v.eval(X,np.asarray(Y)-y,Z)); y-=q['h']/2+q['disc']
            y-=2.5; return np.minimum(o,s.s.eval(X,np.asarray(Y)-y,Z))
    if len(sys.argv)<2: sheet(Col(),[(0,6),(60,6),(150,6)],'/home/claude/work/sp1.jpg',center=(0,-8,-1.2),span=58,px=1400,asp=.26)
    if len(sys.argv)<2: sheet(vertebra(5),[(30,30),(150,25)],'/home/claude/work/sp2.jpg',center=(0,0,-1.2),span=8.5,px=440); sheet(vertebra(14),[(30,30),(150,25)],'/home/claude/work/sp3.jpg',center=(0,0,-1.2),span=9.5,px=440); sheet(sacrum(),[(20,8),(160,8)],'/home/claude/work/sp4.jpg',center=(0,-.5,0),span=9.5,px=440)
    build()
