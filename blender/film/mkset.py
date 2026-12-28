"""more props for the film: mascot in parts, the terminal, the client drum"""
import sys,os,time,math,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import geo,props,parts,logo,movement
from parts import *
from export import fix_winding
from paths import font,ROOT
from collections import defaultdict
Z={}
def add(n,g): v,f,q=fix_winding(g); Z[n]=(v.astype(np.float32),f.astype(np.int32),q.astype(np.float32))
def mirror(g):
    v,f,n=g.get(); m=geo.Mesh(); m.add(v,f,n); m.add(v*np.array([1,1,-1]),f[:,::-1],(n*np.array([1,1,-1]))[:,::-1]); return m
# ---- mascot: body without blades, every blade a closed piece of its own
P,J,R=props.porc_frame(); g=geo.Mesh(); geo.chisel(g,P,J,0,.050,.62,step=.0050,bev=.0050,soft=.14); v,f,n=g.get(); w=props.porc_weights(v); keep=~((w[f][:,:,0]>.10).all(1)); b=geo.Mesh(); b.add(v,f[keep],n[keep]); add('body.porc',mirror(b))
for i,r in enumerate(R):
    q=np.concatenate([r['poly'],(r['C']-r['ax']*.055)[None]]); q=q-r['C']; c,s=r['ax']; q=np.stack([q[:,0]*c+q[:,1]*s,-q[:,0]*s+q[:,1]*c],1)      # blade along +X, base at the origin
    k=np.linalg.norm(q-np.roll(q,1,0),axis=1)>1e-5; q=q[k]; C=np.zeros(len(q),bool); C[[0,-1,-2]]=True; C[np.argmax(q[:,0])]=True; m=geo.Mesh(); geo.chisel(m,q,C,0,.050,.62,step=.0050,bev=.0050,soft=.14); add(f'blade{i}.porc',mirror(m))
meta=dict(blades=[dict(C=[float(x) for x in r['C']],ax=[float(x) for x in r['ax']],len=float(r['len'])) for r in R],low=float(P[:,1].min()))
rr=lambda w,h,r:box(-w/2+r,-h/2+r,w/2-r,h/2-r).buffer(r,32)
# ---- ten teeth of rack, one period of the wheel
for p in props.rack(10):
    for k,g in p.M.items(): add('rack10.'+k,g)
# ---- the slot: thick brushed plate lying down, blued mouth, lettering
M=defaultdict(geo.Mesh); sl=rr(2.200,.330,.120); o=rr(2.62,.70,.24); plate(rr(26,15,1.2).difference(rr(2.60,.68,.23)),-1.6,0,.05,M['brushx'],M['pol_b'],M['sideb'],step=.10,area=None)
plate(o.difference(sl),-.06,.075,.050,M['blue'],M['blue'],M['blue'],step=.02,area=None)
for q in rings(sl):
    L_=orient(clean(dens(q[1][0],.02)),True); I_,a_,b_=offs(L_,.0); wall(M['sideb'],L_[::-1],L_[::-1],-2.2,.03,-a_[::-1],-b_[::-1],(1,0))
cap(M['dark'],[orient(clean(np.array(sl.buffer(.02).exterior.coords)[:-1]),True)],-2.15)
G_,Lw=movement.text_poly(font(),'DEPOSIT',.235,.045)
for q,x,wd in G_: plate(affinity.translate(q,-Lw/2,-1.02),-.02,.0035,.0012,M['ink'],M['ink'],M['ink'],step=.03,area=None)
for sx in (1,-1): c=(sx*1.98,0); ringprof(M['pol'],c,[(.215,-.01),(.215,.010),(.190,.010),(.180,-.01)],[0,.004,.004,0],96); screw(M,c,.160,.004,24 if sx>0 else 71,h=.030,ch=.030)
for k,x in M.items(): add('chute.'+k,x)
# ---- drum: ten faces, ten clients
import svgelements as sv
C=[('pennylane',2024,.40),('malt',2026,.40),('bpifrance',2025,.42),('solana',2026,.37),('fleet',2025,.42),('ami',2026,.46),('indy',2025,.44),('sidecare',2024,.33),('jump',2024,.44),('harmattan',2024,.37)]; LG=json.load(open(os.path.join(ROOT,'src','logos.json'))); NF=10; AP=2.62; FH=2*AP*math.tan(math.pi/NF); LN=11.6
def shape(d):
    out=None
    for sp in sv.Path(d).as_subpaths():
        pts=[]; 
        for sg in sv.Path(sp):
            if isinstance(sg,sv.Move): pts.append((sg.end.x,sg.end.y)); continue
            k=1 if isinstance(sg,(sv.Line,sv.Close)) else 14
            for i in range(1,k+1):
                e=sg.point(i/k); pts.append((e.x,e.y))
        a=np.array(pts,float); a=a[np.concatenate([[True],np.linalg.norm(np.diff(a,axis=0),axis=1)>1e-6])]
        if len(a)<4: continue
        q=Polygon(a).buffer(0); out=q if out is None else out.symmetric_difference(q)
    return out
def applique(p,m,hi,ch):
    """a mark cut from sheet and set on the steel: as high and as bevelled as its thinnest stroke allows, corners rounded so the bevel never folds"""
    n=lambda q:0 if q.is_empty else (len(q.geoms) if hasattr(q,'geoms') else 1); t=next((w for w in np.arange(.004,.2,.002) if n(p.buffer(-w))!=n(p)),.2); ch=min(ch,.4*t); q=p.buffer(-1.7*ch,16).buffer(1.7*ch,16).simplify(.0002); plate(q,-.01,min(hi,.012+2.2*t),ch,m,m,m,step=.03,area=None)
def onface(dst,S,i):
    """flat relief (x along the drum, y up the face, z out) wrapped to face i"""
    a=-i*2*math.pi/NF; c,s_=math.cos(a),math.sin(a)
    for k,g in S.items():
        v,f,n=g.get(); 
        # face 0 looks to +Z, up is +Y; the drum axis is X
        T=np.array([[1,0,0],[0,c,-s_],[0,s_,c]]); v=(v+np.array([0,0,AP]))@T.T; n=n@T.T; dst[k].add(v,f,n)
M=defaultdict(geo.Mesh); 
prof=Polygon([(AP/math.cos(math.pi/NF)*math.sin((j+.5)*2*math.pi/NF),AP/math.cos(math.pi/NF)*math.cos((j+.5)*2*math.pi/NF)) for j in range(NF)]); prof=prof.buffer(-.09,join_style=2).buffer(.09,24); L=np.array(prof.exterior.coords)[:-1]; L=orient(clean(dens(L,.40)),True); I,a_,b_=offs(L,.10,60.)
for sg in (1,-1):
    pass
e1=np.roll(L,-1,0)-L; e1/=np.linalg.norm(e1,axis=1,keepdims=True); e0=np.roll(e1,1,0); nn=np.stack([e1[:,1],-e1[:,0]],1)+np.stack([e0[:,1],-e0[:,0]],1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
xs=np.linspace(-LN/2+.08,LN/2-.08,30); G3=[np.stack([np.full(len(L),x),L[:,0],L[:,1]],1) for x in xs]; N3=np.stack([np.zeros(len(L)),nn[:,0],nn[:,1]],1); m=geo.Mesh()
for A_,B_ in zip(G3[:-1],G3[1:]): geo.strip(m,A_,B_,N3,N3)
M['brushx']=m
for sg in (1,-1):
    x=sg*LN/2; A_=np.stack([np.full(len(L),x-sg*.08),L[:,0],L[:,1]],1); k=1-.08/AP; B_=np.stack([np.full(len(L),x),L[:,0]*k,L[:,1]*k],1); nb=(N3+np.array([sg,0,0]))/math.sqrt(2); geo.strip(M['pol_b'],A_,B_,nb,nb); cen=np.array([[x,0,0]]); j=np.arange(len(L)); M['gturn'].add(np.concatenate([B_,cen]),np.stack([j,(j+1)%len(L),np.full(len(L),len(L))],1),np.tile([float(sg),0,0],(len(L)+1,1)))
for i,(k,yr,ww) in enumerate(C):
    o=LG[k]; p=shape(o['d']); sc=ww*6.3/math.sqrt(o['w']*o['h'])*.70; p=affinity.translate(p,-o['w']/2,-o['h']/2); p=affinity.scale(p,sc,-sc,origin=(0,0)); p=affinity.translate(p,-1.55,0); S=defaultdict(geo.Mesh)
    applique(p.simplify(.0012),S['word'],.050,.015)
    G,Lw=movement.text_poly(font(),f'Client since {yr}',.200,.005)
    for q,x,wd in G: applique(affinity.translate(q,3.55-Lw/2,-.10),S['word'],.026,.008)
    onface(M,S,i)
for k,x in M.items(): add('drum.'+k,x)
np.savez_compressed(sys.argv[1],**{f'{k}|{q}':Z[k][i] for k in Z for i,q in enumerate('vfn')}); json.dump(meta,open(sys.argv[1][:-4]+'.json','w')); print({k:len(Z[k][1]) for k in Z},os.path.getsize(sys.argv[1])//1024,'KB face',round(FH,3))
