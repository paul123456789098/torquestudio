# every room of the building, in site coordinates (x right, y up, z toward the viewer of shaft A), metres
import sys,os,pickle; sys.path.insert(0,'/home/claude/og/bl'); sys.path.insert(0,'/home/claude/og/src'); os.environ.setdefault('OG_ROOT','/home/claude/og/bl'); os.environ.setdefault('OG_OUT','/home/claude/og/out')
from kit import *; from bake import *; from lmuv import *; from props import *; import olive, pack
from letters import line,polys
from shapely.geometry import box as sbox, Polygon, MultiPolygon
from shapely.affinity import scale as sc_,translate as tr_
from shapely.ops import unary_union
SUNC=(1,.87,.70)
class Zone:
    def __init__(s,name,res,keys,**k): s.name=name; s.res=res; s.keys=keys; s.o=[]; s.nc=set(); s.s=Soup(); s.k=Soup(); s.x=[]; s.plates=[]; s.refs=[]; s.light=dict(power=7.0,color=SUNC,sky=.085); s.__dict__.update(k)
    def add(s,o,cast=True):
        if not cast: s.nc.add(len(s.o))
        s.o.append(o); return o
    def ref(s,eye,look,fov=53.13,shift=0,sun=None,expo=.8): a,e=sun or s.keys[len(s.keys)//2]; s.refs.append(dict(eye=eye,look=look,fov=fov,shift=shift,az=a,el=e,expo=expo))
    # shadow only: thick roofs and walls behind the thin visible faces, so no light creeps in along the joints
    def roof(s,g,xf,y,ext=(.45,.45,.45,.45),t=.3,holes=None):
        a,b,c,d=g.bounds; q=sbox(a-ext[0],b-ext[1],c+ext[2],d+ext[3]); holes=q.intersection(sbox(a,b,c,d)).difference(g) if holes is None else holes; s.k.poly(q.difference(holes),lambda u,v,w:xf(u,v,y-.012+t*w),'block')
    def wallx(s,x,out,y0,y1,z0,z1,doors=(),t=.25):
        q=sbox(z0-.3,y0-.35,z1+.3,y1+.3)
        for d in doors: q=q.difference(sbox(*d))
        s.k.poly(q,lambda u,v,w:(x+out*(.012+t*w),v,u),'block')
    def wallz(s,z,out,y0,y1,x0,x1,doors=(),t=.25):
        q=sbox(x0-.3,y0-.35,x1+.3,y1+.3)
        for d in doors: q=q.difference(sbox(*d))
        s.k.poly(q,lambda u,v,w:(u,v,z+out*(.012+t*w)),'block')
    def blocker(s,x0,x1,y0,y1,z0,z1,only='sun'): o=box(f'{s.name}_blk{len(s.x)}',x0,x1,y0,y1,z0,z1,M('block')); o['only']=only; s.x.append(o); return o
    def plate(s,name,geom,rect,o,u,v,w,th,wpx=1024,rng=.08,soft=1.0,solid=True):
        """a stencil the sun reads: geom in metres on the axes u,v from point o. solid: also a real sheet for the bake"""
        s.plates.append(dict(name=name,geom=geom,rect=rect,o=o,u=u,v=v,w=w,th=th,wpx=wpx,rng=rng,soft=soft))
        if solid:
            O,U,W_,V_=[np.array(q,float) for q in (o,u,w,v)]; pl=sbox(*rect).difference(geom); m=slab_poly(f'{s.name}_pl{len(s.plates)}',pl,0,1,lambda a,b,t:tuple(O+U*a+V_*b+W_*th*t),M('panel')); m['only']='sun' if solid=='sun' else ''; s.x.append(m); return m
def txt(t,cap,k='sge',width=None,track=0,x=0,y=0,h=None):
    g,w=line(t,k,1.0,track=track); sx=(width/w) if width else cap; sy=h or cap; return tr_(sc_(g,sx,sy,origin=(0,0)),x,y),w*sx
def tree(z,pos,sc,seed=4,rot=0,only=''):
    t=olive.make(seed); c,q=math.cos(rot),math.sin(rot); f=lambda v:(pos[0]+(v[0]*c+v[2]*q)*sc,pos[1]+v[1]*sc,pos[2]+(-v[0]*q+v[2]*c)*sc)
    a=mesh(z.name+'_tr',[f(v) for v in t.v],t.f,M('bark'),True); lv=[];lf=[]
    for p,d,n,L,fl in t.leaf: b=np.cross(d,n)*L*.145; i=len(lv); m=p+d*L*.45; lv+=[p,m+b+n*L*.03,p+d*L,m-b+n*L*.03]; lf+=[(i,i+1,i+2),(i,i+2,i+3)]
    b=mesh(z.name+'_lf',[f(v) for v in lv],lf,M('leaf')); a['only']=only; b['only']=only; z.x+=[a,b]; z.__dict__.setdefault('trees',[]).append(dict(pos=pos,s=sc,rot=rot,only=only))
def quadf(name,a,b,c,d,m): return mesh(name,[a,b,c,d],[(0,1,2,3)],M(m) if isinstance(m,str) else m)
def flip_to(o,n):
    p=o.data.polygons[0]
    if np.dot(unP(p.normal),n)<0: o.data.flip_normals()
    return o
def face(name,a,b,c,d,n,m): return flip_to(quadf(name,a,b,c,d,m),n)
def sill(S,x0,x1,z0,z1,L,m='floor'):
    """a slab 4 mm under a doorstep: nothing dark or bright shows through the joints there"""
    S.box(((x0+x1)/2,L-.014,(z0+z1)/2),(abs(x1-x0)/2,.010,abs(z1-z0)/2),m,ch=0)
def profile(name,pts,x0,x1,m,ch=0):
    """closed (z,y) outline pushed along x"""
    o=slab_poly(name,Polygon(pts),0,1,lambda a,b,t:(x0+(x1-x0)*t,b,a),M(m)); return chamfer(o,ch) if ch else o
# ------------------------------------------------------------------ A1 terrace
def a1():
    import a1 as T
    z=Zone('a1',2048,[(-14,38),(5,60),(14,72)]); m=T.mats(); objs,plate=T.build()
    for o in objs: z.add(o)
    b=box('a1_bench',T.W0,-9.15,0,.43,-5,-4.44,M('cast'),.012); kill(b,lambda c,n:c[1]<.001 or n[2]<-.9 or n[0]<-.9); z.add(b)
    z.add(plate,False); z.s.box((-11.1,.45,-4.72),(1.93,.02,.25),'oakX',ch=.004); z.s.box((10.2,-.125,-7.2),(1.186,.02,1.186),'gravel',ch=0)
    # the joint round the plate with the letters: filled 3 mm deep, so it reads as a joint and not as a black hair
    for (x0,x1,z0,z1) in ((-8.8145,-8.79,-4.3145,-1.4355),(6.59,6.6145,-4.3145,-1.4355),(-8.8145,6.6145,-1.46,-1.4355),(-8.8145,6.6145,-4.3145,-4.29)): z.s.box(((x0+x1)/2,6.3165,(z0+z1)/2),((x1-x0)/2,.0135,(z1-z0)/2),'panel',ch=0)
    z.x+= [mesh('sea',[(-6000,-42,-60),(6000,-42,-60),(6000,-42,-9000),(-6000,-42,-9000)],[(0,1,2,3)],M('sea')),mesh('hill',[(-60,-.46,-10.4),(60,-.46,-10.4),(60,-42,-60),(-60,-42,-60)],[(0,1,2,3)],M('hill')),mesh('soil',[(9,-.12,-8.4),(11.4,-.12,-8.4),(11.4,-.12,-6),(9,-.12,-6)],[(0,1,2,3)],M('soil'))]
    tree(z,(10.2,-.12,-7.2),1.18,4); tree(z,(-9.6,-.2,1.75),1.25,4,rot=2.1,only='sun')
    g,w=pickle.load(open(ROOT+'/letters.pkl','rb'))['hero']; z.plates.append(dict(name='hero',geom=tr_(sc_(g,T.TXW/w,T.CAPD,origin=(0,0)),T.X0,0),rect=(T.X0-.5,-.35,T.X0+T.TXW+.5,T.CAPD+.35),o=(0,T.H,T.ZW+T.D0+T.CAPD),u=(1,0,0),v=(0,0,-1),w=(0,1,0),th=.06,wpx=2048,rng=.10,soft=1))
    for k in z.keys: z.ref((0,1.84,7.6),(0,1.84,0),shift=.18,sun=k)
    z.probe=(-13,12,.1,6.2,-10,1,6,3,4); return z
# ------------------------------------------------------------------ A2 tribune
A2T=['Obra gris is Spanish for the moment','a building stands and nobody has','finished it yet. We stop right there.','You live in the part','we don’t pour.']
def a2():
    z=Zone('a2',2048,[(14,58),(18,66),(22,70)]); F,L=-7.6,-4.3; lock=(18,66)
    st=[(-1.9-1.25*k,F+.66*(k+1)) for k in range(5)]; pts=[(-1.9,F-.02)]
    for k,(zz,y) in enumerate(st): pts+=[(zz,y),(st[k+1][0] if k<4 else -10.2,y)]
    pts+=[(-10.2,F-.02)]; Pt=Polygon(pts); o=profile('a2_trib',pts,-9.5,5.4,'cast',.012); kill(o,lambda c,n:n[1]<-.5 or n[2]<-.5 or n[0]<-.5); paint(o,lambda c,n:n[1]>.7,'floor'); z.add(o)
    pts=[(-1.9,F-.02)]; n=20
    for k in range(n): zz=-1.9-.25*k; pts+=[(zz,F+.165*(k+1)),(zz-.25,F+.165*(k+1))]
    pts=pts[:-1]+[(-10.2,L),(-10.2,F-.02)]; z.s.poly(Polygon(pts),lambda a,b,t:(5.393+.0134*t,b,a),'cast'); sill(z.s,6.1,8.9,-10.12,-10.40,L); o=profile('a2_stair',pts,5.4,9.5,'cast',.006); kill(o,lambda c,n:n[1]<-.5 or n[2]<-.5 or abs(n[0])>.5); paint(o,lambda c,n:n[1]>.7,'floor'); z.add(o)
    z.add(face('a2_floor',(-9.5,F,0),(9.5,F,0),(9.5,F,-1.9),(-9.5,F,-1.9),(0,1,0),'floor'))
    z.add(face('a2_cut',(-19,F-.45,0),(24,F-.45,0),(24,F,0),(-19,F,0),(0,0,1),'cut')); z.add(face('a2_earth',(-19,F-3.2,-.01),(24,F-3.2,-.01),(24,F-.45,-.01),(-19,F-.45,-.01),(0,0,1),'earth'))
    w=box('a2_back',-9.9,9.9,L-.3,-.2,-10.6,-10.2,M('board')); cut(w,box('c',6.2,8.8,L-.1,L+3.1,-11,-9.8)); chamfer(w,.012); kill(w,lambda c,n:n[2]<-.9 or abs(c[0])>9.8 or c[1]>-.3 or (n[1]>.9 and c[1]<L+.01) or n[1]<-.9 and c[1]<L); z.add(w)
    z.add(face('a2_sill',(6.2,L,-10.2),(8.8,L,-10.2),(8.8,L,-10.6),(6.2,L,-10.6),(0,1,0),'floor'))
    z.add(face('a2_wl',(-9.5,F,0),(-9.5,F,-10.2),(-9.5,-.45,-10.2),(-9.5,-.45,0),(1,0,0),'board')); z.add(face('a2_wr',(9.5,F,0),(9.5,F,-10.2),(9.5,-.45,-10.2),(9.5,-.45,0),(-1,0,0),'panel'))
    # ceiling with one slot per line of text and a rooflight over the stair
    Ls=sun_dir(*lock); slab=sbox(-9.5,-10.2,9.5,0); holes=[]; T=[]
    for k in range(5):          # k=0 the lowest riser, last line of the text
        yc=F+.66*(k+.5); zz=-1.9-1.25*k; t=(-.45-yc)/Ls[1]; T.append((k,yc,zz,t,zz+Ls[2]*t)); 
        if zz+Ls[2]*t+.3<0: holes.append(sbox(-9.3+Ls[0]*t-.15,zz+Ls[2]*t-.17,5.0+Ls[0]*t,zz+Ls[2]*t+.42))
    holes.append(sbox(6.1,-8.6,9.0,-3.4)); c=slab_poly('a2_ceil',slab.difference(unary_union(holes)),0,1,lambda a,b,t:(a,-.45+.45*t,b),M('panel')); kill(c,lambda c,n:n[1]>.7 or n[2]>.5 and c[2]>-.01 or c[2]<-10.19 or abs(c[0])>9.49); z.add(c)
    CAP=.44; hs=1/(Ls[2]/Ls[1])
    for k,yc,zz,t,zp in T:      # text plane: x and height on the riser, sheared along the ray up to the ceiling
        g,wd=txt(A2T[4-k],CAP,'sge'); x0=-8.05; r=(-.25,-.12,14.6,CAP+.12)
        z.plates.append(dict(name=f'a2_{k}',geom=g,rect=r,o=(x0+Ls[0]*t+(CAP/2)*Ls[0]/Ls[1],-.45,zp+(CAP/2)*Ls[2]/Ls[1]),u=(1,0,0),v=(-Ls[0]/Ls[1],0,-Ls[2]/Ls[1]),w=(0,1,0),th=0,wpx=2048,rng=.06,soft=.32,yc=yc))
        O=np.array(z.plates[-1]['o']); V_=np.array([-Ls[0]/Ls[1],0,-Ls[2]/Ls[1]]); pm=slab_poly(f'a2_pl{k}',sbox(-.6,-.5,15.4,CAP+.9).difference(g.simplify(.004)),0,1,lambda a,b,t:tuple(O+np.array([a,0,0])+V_*b+np.array([0,.004*t,0])),M('block')); pm['only']='sun'; z.x.append(pm)
    for i in range(1,5): y=F+.66*i; z0=-1.9-1.25*(i-1); z.s.box((-1.9,y+.022,z0-.36),(7.35,.022,.20),'oakX',ch=.004)
    z.roof(slab.difference(unary_union(holes)),lambda a,b,y:(a,y,b),-.45,(.4,.4,.4,0),t=.4); z.wallx(-9.5,-1,F,-.45,-10.2,0); z.wallx(9.5,1,F,-.45,-10.2,0); z.wallz(-10.2,-1,L,-.45,-9.5,9.5,[(6.2,L,8.8,L+3.1)])
    rail(z.s,(5.52,-6.95),(5.52,-10.1),L,1.0,1.5,5)
    z.s.path([(9.44,F+.95,-1.7),(9.44,F+.95,-1.95),(9.44,L+.95,-6.95),(9.44,L+.95,-9.6)],.021,'steel',12)
    for q in (-1.95,-3.6,-5.3,-6.95,-9.4): yy=F+.95+(max(0,min(5,-1.95-q))/5)*3.3; z.s.tube((9.5,yy-.05,q),(9.44,yy-.02,q),.008,'steel',8)
    z.ref((0,-5.76,7.6),(0,-5.76,0),shift=.18,sun=lock); z.ref((7.3,-3.2,-5.2),(7.45,-2.75,-10),sun=(24,64)); z.probe=(-9,9,-7,-.8,-9.8,0,5,3,4); return z
# ------------------------------------------------------------------ Z1 ground
def z1():
    z=Zone('z1',2048,[(26,64),(40,60),(52,56)]); L,F=-4.3,-6.4; A,B,Z0,Z1=-3.0,9.2,-10.6,-20.0
    g,w=txt('GROUND',1,'sge',width=8.9,h=3.9); g=tr_(g,-1.5,14.95); g=g.simplify(.02)        # u=x, v=-z
    area=sbox(A,12.3,B,19.6); gr=area.difference(g); o=slab_poly('z1_pit',gr,0,1,lambda a,b,t:(a,F-.55+.55*t,-b),M('gravel')); kill(o,lambda c,n:n[1]<-.5 or abs(c[2]+12.3)<.01 or abs(c[2]+19.6)<.01 or c[0]<A+.01 or c[0]>B-.01); paint(o,lambda c,n:n[1]<.5,'earth'); z.add(o)
    z.add(face('z1_blind',(-2.3,F-.55,-14.3),(7.7,F-.55,-14.3),(7.7,F-.55,-19.1),(-2.3,F-.55,-19.1),(0,1,0),'blind'))
    s=box('z1_gal',A,B,L-.25,L,-12.8,Z0,M('cast'),.012); paint(s,lambda c,n:n[1]>.7,'floor'); kill(s,lambda c,n:c[2]>Z0-.01 or abs(c[0]-A)<.01 or abs(c[0]-B)<.01); z.add(s)
    z.add(face('z1_ug',(A,F,-12.35),(B,F,-12.35),(B,L-.25,-12.35),(A,L-.25,-12.35),(0,0,-1),'board'))
    t=box('z1_kick',A,B,L,L+.14,-12.8,-12.62,M('cast'),.01); kill(t,lambda c,n:n[1]<-.5); z.add(t)
    # earth face with a slightly uneven top, a ring wall in front of it, concrete side walls
    r=np.random.default_rng(3); xs=np.linspace(A,B,30); vs=[];fs=[]
    for i,x in enumerate(xs): top=-1.35+.10*math.sin(i*.9)+r.uniform(-.05,.05); vs+=[(x,-4.6,Z1),(x,top,Z1-.12+r.uniform(-.03,.03)),(x,top+.03,Z1-1.8)]
    for i in range(len(xs)-1): a=i*3; fs+=[(a,a+3,a+4,a+1),(a+1,a+4,a+5,a+2)]
    e=mesh('z1_earth',vs,fs,M('earth'))
    if unP(e.data.polygons[0].normal)[2]<0: e.data.flip_normals()
    paint(e,lambda c,n:n[1]>.7 or c[2]<Z1-.5,'gravel'); z.add(e)
    k=box('z1_ret',A,B,F,-4.5,-20.05,-19.6,M('panel'),.012); kill(k,lambda c,n:n[2]<-.5 or n[1]<-.5 or abs(c[0]-A)<.01 or abs(c[0]-B)<.01); z.add(k)
    e=box('z1_east',B,B+.4,F,-1.0,-20.4,Z0,M('board'),.012); kill(e,lambda c,n:n[0]>.5 or n[1]<-.5 or n[2]<-.5 or c[2]>Z0-.01); z.add(e)
    w=box('z1_west',A-.35,A,F,-.45,-20.4,Z0,M('panel')); cut(w,box('c',A-1,A+1,L,L+3.2,-12.55,-10.85)); chamfer(w,.012); kill(w,lambda c,n:n[0]<-.5 or n[1]<-.5 and c[1]<F+.1 or n[2]<-.5 and c[2]<-20.3 or c[2]>Z0-.01 or (n[1]>.7 and abs(c[1]-L)<.01)); z.add(w); z.add(face('z1_wsill',(A,L,-10.85),(A,L,-12.55),(A-.35,L,-12.55),(A-.35,L,-10.85),(0,1,0),'floor'))
    # south wall = back of the tribune, seen when you look around
    q=box('z1_south',A,B,L,-.05,Z0,Z0+.05,M('board')); cut(q,box('c',6.2,8.8,L-.1,L+3.1,Z0-1,Z0+1)); kill(q,lambda c,n:n[2]>-.5); z.add(q)
    z.wallx(A,-1,F,-.45,Z1,Z0,[(-12.55,L,-10.85,L+3.2)]); z.wallx(B,1,F,-1.0,Z1,Z0); z.wallz(Z0,1,F,-.05,A,B,[(6.2,L,8.8,L+3.1)])
    S=z.s
    for i in range(int((B-A)/.3)): x=A+.15+.3*i; rebar(S,[(x,-4.52,-19.82),(x+r.uniform(-.02,.02),-3.95+r.uniform(-.05,.05),-19.82+r.uniform(-.02,.02))],.008)
    for i in range(int(7/.3)): zz=-19.8+.3*i; rebar(S,[(B+.2,-1.05,zz),(B+.2+r.uniform(-.02,.02),-.45+r.uniform(-.05,.05),zz)],.008)
    # the bed of gravel runs on under the walls: nothing shines through the joint
    S.box(((A+B)/2,F-.022,-19.67),((B-A)/2+.2,.021,.08),'gravel'); S.box((A-.07,F-.022,-16),(.08,.021,4),'gravel'); S.box((B+.07,F-.022,-16),(.08,.021,4),'gravel')
    sill(S,6.1,8.9,-10.40,-10.68,L); sill(S,-2.92,-3.17,-12.65,-10.75,L); S.box(((A+B)/2,L+.035,-12.71),((B-A)/2,.05,.083),'cast',ch=0)
    # setting-out boards and strings round the word
    X0,X1,ZA,ZB=-1.5,7.4,-14.95,-18.85
    for x,sg in ((X0-.55,-1),(X1+.55,1)):
        for zz in (ZA,ZB):
            for d in (-.32,.32): S.bar((x,F-.1,zz+d),(x+r.uniform(-.01,.01),F+.62,zz+d),.045,.045,'pine',up=(1,0,0))
            S.bar((x+sg*.03,F+.50,zz-.45),(x+sg*.03,F+.50,zz+.45),.022,.10,'pineZ')
    for zz in (ZA,ZB): S.path([(X0-.55,F+.56,zz),((X0+X1)/2,F+.545,zz),(X1+.55,F+.56,zz)],.0035,'rope',5)
    ladder(S,(-1.5,F,-13.55),(-1.5,L+.9,-12.72),.42,(1,0,0))
    for i in range(16): S.path([(7.9+r.uniform(0,.35),F+.02+.012*(i//5),-13.2+r.uniform(-.1,.1)),(8.0+r.uniform(0,.35),F+.02+.012*(i//5),-19.0+r.uniform(-.3,.3))],.008,'rust',6)
    # heap of gravel, a barrow
    n=26; vs=[];fs=[]; cx,cz,R0,H0=-1.6,-19.0,.0,0
    tree(z,(1.2,-1.35,-21.4),1.35,4,rot=1.0)
    import kit
    barrow(S,(6.6,F,-13.35),2.5)
    z.x.append(mesh('z1_far',[(-40,-1.3,-21.7),(40,-1.3,-21.7),(40,-1.3,-60),(-40,-1.3,-60)],[(0,1,2,3)],M('hill')))
    z.ref((3.4,-2.65,-11.5),(2.9,-4.9,-16.5)); z.ref((7.4,-2.65,-9.4),(6.4,-3.4,-14.5)); z.probe=(-2.8,9,-6.2,-1,-19.5,-10.8,5,3,4); return z
def barrow(S,p,rot,m='zinc'):
    B=Soup(); top=[(-.33,.62,-.42),(.33,.62,-.42),(.28,.62,.48),(-.28,.62,.48)]; bot=[(-.20,.34,-.22),(.20,.34,-.22),(.18,.34,.22),(-.18,.34,.22)]
    for i in range(4): j=(i+1)%4; B.quad(top[i],top[j],bot[j],bot[i],m); a=[np.array(q)*[.985,1,.985] for q in (top[i],top[j],bot[j],bot[i])]; B.quad(a[3],a[2],a[1],a[0],m)
    B.quad(*bot,m); B.path([(q[0],q[1],q[2]) for q in top],.010,m,8,close=True)
    B.box((0,.42,.02),(.21,.075,.24),'plaster',ch=.03)
    for x in (-.24,.24): B.path([(x*.35,.21,-.74),(x*.62,.30,-.30),(x,.33,.25),(x*1.12,.52,.95),(x*1.12,.53,1.08)],.014,'redpaint',10); B.path([(x*.9,.33,.22),(x*1.0,.02,.36),(x*1.0,.02,.52),(x*1.0,.36,.46)],.012,'redpaint',10); B.tube((x*1.12,.525,.96),(x*1.12,.53,1.12),.019,'black',10)
    a=np.arange(20)/20*2*np.pi; B.path([(0,.20+.155*math.sin(q),-.74+.155*math.cos(q)) for q in a],.042,'black',10,close=True); B.tube((-.03,.20,-.74),(.03,.20,-.74),.115,'zinc',16); B.tube((-.09,.20,-.74),(.09,.20,-.74),.012,'zinc',8)
    c,q=math.cos(rot),math.sin(rot); S.merge(B,np.array([[c,0,q],[0,1,0],[-q,0,c]]).T,p)

# ------------------------------------------------------------------ Z2 formwork
def z2():
    z=Zone('z2',2048,[(66,54),(76,49),(84,46)]); L=-4.3; X0,X1,Z0,Z1=-3.35,-15.0,-10.6,-15.1; H=-.9; S=z.s
    z.add(face('z2_floor',(X0,L,Z0),(X1,L,Z0),(X1,L,Z1),(X0,L,Z1),(0,1,0),'floor'))
    # shutter deck: 1.2 x 2.4 sheets with a few left out
    out={(1,0),(1,1),(4,1),(5,1),(7,0),(7,1)}; hol=[]; n=10
    for i in range(n):
        for j in range(2):
            if (i,j) in out: a=X0-.12-1.2*i; hol.append(sbox(a-1.2+.03,Z1+2.25*j+.03,a-.03,Z1+2.25*(j+1)-.03))
    d=sbox(X1,Z1,X0,Z0).difference(unary_union(hol)); o=slab_poly('z2_deck',d,0,1,lambda a,b,t:(a,H+.021*t,b),M('ply')); kill(o,lambda c,nn:nn[1]>.5 or abs(c[0]-X0)<.01 or abs(c[0]-X1)<.01 or abs(c[2]-Z0)<.01 or abs(c[2]-Z1)<.01); z.add(o)
    x=X0-.35
    while x>X1+.2: h20(S,(x,H,Z0-.12),(x,H,Z1+.12)); x-=.5
    for zz in (-11.42,-14.30):
        h20(S,(X0-.15,H-.2,zz),(X1+.12,H-.2,zz))
        for k in range(8): xx=X0-.75-1.5*k; 
        for k in range(8):
            xx=X0-.75-1.5*k
            if xx>X1+.5 and not (zz<-14 and -13.9<xx<-11.1): shore(S,xx,zz,L,H-.4)
    # south side: shutter panels on studs and walers. north side: shutters half struck, then the bare wall
    w=box('z2_s',X1,X0,L,H-.02,Z0-.06,Z0+.1,M('ply')); kill(w,lambda c,nn:nn[2]>-.5); z.add(w)
    x=X0-.3
    while x>X1+.1: S.bar((x,L+.04,Z0-.10),(x,H-.24,Z0-.10),.08,.08,'pine'); x-=.6
    for yy in (L+.45,L+1.5,L+2.55):
        for q in (-.055,.055): S.bar((X0-.1,yy+q,Z0-.19),(X1+.3,yy+q,Z0-.19),.05,.09,'redpaint',up=(0,0,1),ch=.004)
        x=X0-.9
        while x>X1+.4: S.tube((x,yy,Z0-.13),(x,yy,Z0-.36),.0085,'zinc',8); S.tube((x,yy,Z0-.245),(x,yy,Z0-.265),.055,'zinc',12); S.tube((x,yy,Z0-.265),(x,yy,Z0-.29),.026,'zinc',6); x-=1.2
    w=box('z2_n',X1-.4,X0+.4,L-.1,H+.25,Z1-.4,Z1,M('panel')); cut(w,box('c',-13.8,-11.0,L-.2,L+3.1,Z1-1,Z1+1)); chamfer(w,.012); kill(w,lambda c,nn:nn[2]<-.9 or c[0]>X0+.3 or c[0]<X1-.3 or c[1]>H+.2 or c[1]<L-.05 or nn[1]>.9 and c[1]<L+.01); z.add(w)
    z.add(face('z2_nsill',(-13.8,L,Z1),(-11,L,Z1),(-11,L,Z1-.4),(-13.8,L,Z1-.4),(0,1,0),'floor'))
    for k in range(3):
        xa=X0-.12-1.22*k; S.box((xa-.6,L+1.42,Z1+.075),(.595,1.40,.010),'ply',ch=.002)
        for q in (0,.3,.6,.9,1.19): S.bar((xa-.005-q*.995,L+.03,Z1+.135),(xa-.005-q*.995,L+2.81,Z1+.135),.012 if 0<q<1.1 else .02,.10,'redpaint',up=(0,0,1),ch=.002)
        for q in (0,.5,1.1,1.7,2.3,2.78): S.bar((xa,L+.03+q,Z1+.135),(xa-1.19,L+.03+q,Z1+.135),.10,.012,'redpaint',ch=.002)
    sill(S,-3.17,-3.43,-12.65,-10.75,L); sill(S,-13.9,-10.9,-15.02,-15.30,L)
    # west wall: the word is boxed out of the pour and still wears its yellow lining
    a,wa=txt('FORM',1,'sge',width=3.85,h=.92); b,wb=txt('WORK',1,'sge',width=3.85,h=.92); g=unary_union([tr_(a,10.92,-2.02),tr_(b,10.92,-3.08)]).simplify(.004)       # u=-z
    pl=sbox(10.2,L-.1,15.5,H+.25).difference(g); o=slab_poly('z2_w',pl,0,1,lambda a,b,t:(X1-.24+.24*t,b,-a),M('panel')); kill(o,lambda c,nn:c[1]>H+.2 or c[1]<L-.05 or -c[2]<10.25 or -c[2]>15.45); paint(o,lambda c,nn:abs(nn[0])<.5,'ply'); z.add(o)
    S.box((-14.3,L+.09,-11.2),(.30,.09,.40),'pineZ'); 
    for k in range(7): S.box((-14.3,L+.19+.021*k,-11.2),(.31,.0095,.60),'ply',ch=.001)
    bucket(S,-10.4,L,-14.62); S.bar((-10.05,L+.02,-14.5),(-10.12,L+1.25,-14.98),.022,.022,'pine'); S.box((-10.05,L+.02,-14.45),(.16,.015,.03),'pineX')
    for k in range(9): S.bar((-4.2-.02*k,L+.03+.05*(k//3),-14.75+.11*(k%3)),(-7.0-.05*k,L+.03+.05*(k//3),-14.75+.11*(k%3)),.10,.045,'pineX')
    z.x+= [mesh('sea',[(-20,-42,-6000),(-20,-42,6000),(-9000,-42,6000),(-9000,-42,-6000)],[(0,1,2,3)],M('sea'))]
    z.roof(d,lambda a,b,y:(a,y,b),H+.02,t=.02); z.wallz(Z0,1,L,H,X1,X0); z.wallz(Z1-.4,-1,L,H,X1,X0,[(-13.8,L,-11.0,L+3.1)]); z.wallx(X0,1,L,H,Z1,Z0,[(-12.55,L,-10.85,L+3.2)]); z.k.box(((X0+X1)/2,L-.2,(Z0+Z1)/2),((X0-X1)/2+.4,.15,(Z0-Z1)/2+.4),'block')
    z.blocker(-3.3,9,H,H+.3,-16,-9); z.blocker(-16,-3,H-.3,H+4,-10.55,-10.3); z.blocker(-13.9,-3,H,H+.3,-19,-15.12)
    z.blocker(-14.2,-10.6,L-.3,H,-16.2,-15.9,'bake')
    z.ref((-4.6,-2.65,-12.75),(-15,-2.62,-12.86)); z.ref((-9.6,-2.65,-12.8),(-15,-2.62,-12.9)); z.probe=(-14.8,-3.5,-4.1,-1.1,-14.9,-10.8,8,3,3); return z
# ------------------------------------------------------------------ Z3 structure
def z3():
    z=Zone('z3',2048,[(86,48),(92,46),(97,44)]); F,L,H=-7.6,-4.3,.4; X0,X1,Z0,Z1=-10.0,-33.0,-15.5,-37.0; XG=-13.6; S=z.s; lock=(92,46); Ls=sun_dir(*lock)
    z.add(face('z3_floor',(X0,F,Z0),(X1,F,Z0),(X1,F,Z1),(X0,F,Z1),(0,1,0),'floor'))
    g,w=txt('STRUCTURE',1,'sge',width=9.6,h=7.4); gx,gz=-25.0,21.4; T=.35; t=(H-F)/Ls[1]; dx,dz=Ls[0]*t,Ls[2]*t; g=tr_(g,gx+dx,gz-dz).simplify(.01)
    r=g.bounds; hol=[sbox(r[0]-.4,r[1]-.4,r[2]+.4,r[3]+.4)]+[sbox(-20.0,16.7+2.6*k,-10.4,17.2+2.6*k) for k in range(8)]
    c=slab_poly('z3_ceil',sbox(X1,-Z0,X0,-Z1).difference(unary_union(hol)),0,1,lambda a,b,t:(a,H+T*t,-b),M('panel')); kill(c,lambda c,n:n[1]>.7 or abs(c[0]-X0)<.01 or abs(c[0]-X1)<.01 or abs(c[2]-Z0)<.01 or abs(c[2]-Z1)<.01); z.add(c)
    p=slab_poly('z3_plate',sbox(r[0]-.4,r[1]-.4,r[2]+.4,r[3]+.4).difference(g),0,1,lambda a,b,t:(a,H+.03*t,-b),M('steel')); z.add(p,False)
    z.plates.append(dict(name='z3',geom=g,rect=(r[0]-.4,r[1]-.4,r[2]+.4,r[3]+.4),o=(0,H,0),u=(1,0,0),v=(0,0,-1),w=(0,1,0),th=.03,wpx=1400,rng=.20,soft=.6))
    # gallery along the east wall, columns at its edge
    s=box('z3_gal',XG,X0,L-.35,L,Z1,Z0,M('panel'),.012); paint(s,lambda c,n:n[1]>.7,'floor'); kill(s,lambda c,n:n[0]>.5 or abs(n[2])>.5); z.add(s)
    for k in range(7): zz=-18.0-3.0*k; o=box(f'z3_c{k}',X1-.1,X1+.75,F,H,zz-.16,zz+.16,M('cast'),.015); kill(o,lambda c,n:abs(n[1])>.5 or n[0]<-.5); z.add(o)
    e=box('z3_e',X0,X0+.3,F,H,Z1,Z0,M('board')); kill(e,lambda c,n:n[0]>-.5); z.add(e); e=box('z3_wst',X1-.45,X1,F-.1,H+.1,Z1-.1,Z0+.1,M('board'))
    for k in range(6): cut(e,box('c',X1-1,X1+1,-5.0,-1.9,-18.0-3.0*k-2.62,-18.0-3.0*k-.38))
    kill(e,lambda c,n:n[0]<-.5 or c[1]>H or c[1]<F or c[2]<Z1 or c[2]>Z0); z.add(e)
    w=box('z3_n',X1-.4,X0+.4,F-.2,H+.2,Z1-.4,Z1,M('board')); cut(w,box('c',-13.3,-10.7,L-.0,L+3.1,Z1-1,Z1+1)); chamfer(w,.012); kill(w,lambda c,n:n[2]<-.9 or c[0]>X0+.3 or c[0]<X1-.3 or c[1]>H+.1 or c[1]<F-.1); z.add(w)
    w=box('z3_s',X1-.4,X0+.4,F-.2,H+.2,Z0,Z0+.3,M('panel')); cut(w,box('c',-13.8,-11.0,L-.0,L+3.1,Z0-1,Z0+1)); kill(w,lambda c,n:n[2]>.9 or c[0]>X0+.3 or c[0]<X1-.3 or c[1]>H+.1 or c[1]<F-.1 or n[1]>.9 and abs(c[1]-L)<.02); z.add(w)
    z.roof(sbox(X1,-Z0,X0,-Z1).difference(unary_union(hol)),lambda a,b,y:(a,y,-b),H); z.wallx(X0,1,F,H,Z1,Z0); z.wallz(Z1,-1,F,H,X1,X0,[(-13.3,L,-10.7,L+3.1)]); z.wallz(Z0,1,F,H,X1,X0,[(-13.8,L,-11.0,L+3.1)]); z.wallx(X1-.45,-1,F,H,Z1,Z0,[(-18.0-3.0*k-2.62,-5.0,-18.0-3.0*k-.38,-1.9) for k in range(6)],t=.05)
    rail(S,(XG+.05,Z0-.1),(XG+.05,Z1+.1),L,1.0,1.9,5)
    sill(S,-13.9,-10.9,-15.30,-15.58,L); sill(S,-13.4,-10.6,-36.92,-37.20,L,'lime')
    # still being built: cages waiting for concrete, a scaffold, stacks
    for k in range(5): xx=-27.6+2.6*k; cage(S,xx,-35.3,F,F+3.6-.0,.42,.42,3,.16,.011); o=box(f'z3_k{k}',xx-.32,xx+.32,F,F+.12,-35.62,-34.98,M('cast'),.01); kill(o,lambda c,n:n[1]<-.5); z.add(o)
    scaffold(S,(-31.4,F,-33.0),2.1,1.1,3,1.9)
    for k in range(12): S.bar((-31.4+.0*k,F+.12+.05*(k//4),-19.0-.24*(k%4)),(-27.5-.05*(k%3),F+.12+.05*(k//4),-19.0-.24*(k%4)),.2,.045,'pineX')
    for q in (-30.7,-28.5): S.bar((q,F+.045,-18.8),(q,F+.045,-20.0),.09,.09,'pineZ')
    for k in range(14): S.box((-30.5,F+.13+.021*k,-22.2),(1.2,.0098,.6),'ply',ch=.001)
    for q in (-31.4,-30.5,-29.6): S.bar((q,F+.05,-21.6),(q,F+.05,-22.8),.09,.10,'pineZ')
    ladder(S,(-23.6,F,-36.0),(-23.6,F+4.6,-36.85),.42,(1,0,0),'zinc')
    z.blocker(-14.2,-10.6,L-.3,L+3.4,-14.6,-14.4,'bake')
    z.ref((-13.2,-2.65,-17.6),(-18.6,-6.9,-26.5),expo=1.5); z.ref((-12.4,-2.65,-24),(-14.2,-3.0,-37),expo=1.5); z.probe=(-32.5,-10.4,-7.3,0,-36.5,-16,7,4,7); return z
def scaffold(S,p,w,d,n,h):
    x,y,zz=p
    for a in (0,w):
        for b in (0,d): S.tube((x+a,y,zz-b),(x+a,y+n*h+1.0,zz-b),.024,'zinc',10); S.box((x+a,y+.005,zz-b),(.07,.005,.07),'zinc',ch=.001)
    for k in range(1,n+1):
        yy=y+k*h
        for b in (0,d): S.tube((x-.08,yy-.05,zz-b),(x+w+.08,yy-.05,zz-b),.024,'zinc',8); S.tube((x-.08,yy+.95,zz-b),(x+w+.08,yy+.95,zz-b),.024,'zinc',8)
        for a in (0,w): S.tube((x+a,yy-.05,zz+.08),(x+a,yy-.05,zz-d-.08),.024,'zinc',8)
        for q in range(4): S.box((x+w/2,yy,zz-.15-.26*q),(w/2+.06,.022,.12),'pineX')
        S.tube((x,yy-h+.05,zz+.03),(x+w,yy-.1,zz+.03),.020,'zinc',8)

# ------------------------------------------------------------------ Z4 envelope
def z4():
    z=Zone('z4',2048,[(140,27),(148,24.5),(156,22)],light=dict(power=6.6,color=(1,.80,.58),sky=.085)); L,H=-4.3,-.3; ZI,ZO=-37.4,-40.3; X0,X1=-9.4,-50.6; S=z.s; lock=(148,24.5); Ls=sun_dir(*lock)
    z.add(face('z4_floor',(X0,L,ZI),(X1,L,ZI),(X1,L,-41.6),(X0,L,-41.6),(0,1,0),'lime')); 
    s=face('z4_edge',(X0,L-.4,-41.6),(X1,L-.4,-41.6),(X1,L,-41.6),(X0,L,-41.6),(0,0,-1),'cast'); z.add(s)
    c=box('z4_ceil',X1,X0,H,H+.45,-41.6,ZI,M('panel'),.012); kill(c,lambda c,n:n[1]>.7 or n[2]>.5 or abs(n[0])>.5); z.add(c)
    w=box('z4_in',X1-.2,X0+.2,L-.2,H+.2,ZI,ZI+.4,M('board')); cut(w,[box('c',-13.3,-10.7,L-.0,L+3.1,ZI-1,ZI+1),box('c',-50.2,-47.2,L-.0,L+3.2,ZI-1,ZI+1)]); chamfer(w,.012); kill(w,lambda c,n:n[2]>.9 or c[0]>X0+.1 or c[0]<X1-.1 or c[1]>H+.1 or c[1]<L-.1 or n[1]>.9 and abs(c[1]-L)<.02); z.add(w); z.add(face('z4_sill2',(-47.2,L,ZI),(-50.2,L,ZI),(-50.2,L,ZI+.4),(-47.2,L,ZI+.4),(0,1,0),'terrazzo'))
    e=box('z4_east',X0,X0+.3,L-.1,H+.1,-41.6,ZI,M('board')); kill(e,lambda c,n:n[0]>-.5); z.add(e)
    e=box('z4_west',X1-.3,X1,L-.1,H+.1,-41.6,ZI,M('panel')); kill(e,lambda c,n:n[0]<.5); z.add(e)
    for k in range(9):
        x=-16-4*k; 
        if x<X1+.3: continue
        o=box(f'z4_c{k}',x-.17,x+.17,L,H,-41.25,ZO,M('cast'),.015); kill(o,lambda c,n:abs(n[1])>.5); z.add(o)
    sill(S,-13.4,-10.6,-37.20,-37.48,L,'lime'); sill(S,-50.3,-47.1,-37.48,-37.20,L,'terrazzo')
    d=3.1; t=(-40.62-ZI)/Ls[2]; dx,dy=Ls[0]*t,Ls[1]*t; W='ENVELOPE'; CAP=1.55
    PW,PB=1.32,-3.05; cy=(PB+H)/2; hh=(H-PB)/2
    for k in range(8):
        g,w=txt(W[k],CAP*1.02,'sge',h=CAP); xc=-18-4*k; g2=tr_(g,-w/2,-CAP/2-.02); pn=sbox(-PW,-hh,PW,hh)
        o=slab_poly(f'z4_p{k}',pn.difference(g2.simplify(.004)),0,1,lambda a,b,t:(xc-a,cy+b,-40.58-.07*t),M('cast')); kill(o,lambda c,n:n[1]>.9 and c[1]>H-.01); z.add(o,False)
        z.plates.append(dict(name=f'z4_{k}',geom=g2,rect=(-PW,-hh,PW,hh),o=(xc,cy,-40.58),u=(-1,0,0),v=(0,1,0),w=(0,0,-1),th=.07,wpx=420,rng=.12,soft=.7,edge=1))
    for k in range(8): xc=-18-4*k; [S.tube((xc+q,H,-40.615),(xc+q,PB-.04,-40.615),.009,'zinc',8) for q in (-1.42,1.42)] if 0 else None
    S.tube((-16,L+1.02,-41.12),(X1,L+1.02,-41.12),.022,'zinc',12)
    for k in range(8):
        for q in range(3): S.tube((-17-4*k-q,L,-41.12),(-17-4*k-q,L+1.02,-41.12),.009,'zinc',8)
    z.x+=[mesh('sea',[(-6000,-42,-60),(6000,-42,-60),(6000,-42,-9000),(-6000,-42,-9000)],[(0,1,2,3)],M('sea')),mesh('hill',[(-90,-4.8,-41.7),(60,-4.8,-41.7),(60,-42,-60),(-90,-42,-60)],[(0,1,2,3)],M('hill'))]
    z.roof(sbox(X1,-41.6,X0,ZI),lambda a,b,y:(a,y,b),H,(.4,0,.4,.5)); z.wallz(ZI,1,L,H,X1,X0,[(-13.3,L,-10.7,L+3.1),(-50.2,L,-47.2,L+3.2)]); z.wallx(X0,1,L,H,-41.6,ZI); z.wallx(X1,-1,L,H,-41.6,ZI)
    z.blocker(X1-1,X0+1,H+.45,H+.5,-41.6,ZI+3)
    z.blocker(-13.8,-10.2,L-.3,L+3.4,ZI+1.4,ZI+1.6,'bake'); z.blocker(-50.8,-46.6,L-.3,L+3.4,ZI+1.4,ZI+1.6,'bake')
    z.ref((-12.3,-2.65,-38.2),(-12.6,-2.7,-45),expo=.8); z.ref((-14.0,-2.65,-39.2),(-24,-2.72,-38.35),expo=1.0); z.probe=(-50,-10,-4,-.6,-41,-37.8,12,3,3); return z
# ------------------------------------------------------------------ Z5 finish
def z5():
    z=Zone('z5',2048,[(172,25),(178,23),(183,21.5)],light=dict(power=6.5,color=(1,.78,.55),sky=.085)); L,H=-4.3,-.8; X0,X1,Z0,Z1=-46.2,-50.6,-37.0,-25.6; S=z.s; lock=(178,23); Ls=sun_dir(*lock)
    z.add(face('z5_floor',(X0,L,Z0),(X1,L,Z0),(X1,L,Z1),(X0,L,Z1),(0,1,0),'terrazzo'))
    # word on the end wall: 3.6 wide, sheared back along the ray into the roof
    CAPF=1.22; yb=-2.72; g,w=txt('FINISH',1,'sge',width=3.62,h=CAPF); xt=X0-.42; k_=1/Ls[1]; t=(H-yb)*k_; O=(xt+Ls[0]*t,H,Z1+Ls[2]*t); V_=(-Ls[0]*k_,0,-Ls[2]*k_)
    r=(-.3,-.12,3.95,CAPF+.12); zz=[O[2]+V_[2]*q for q in (r[1],r[3])]; T=.04; R=sbox(-O[0]-.42,min(zz)-.35,-O[0]+4.02,max(zz)+.12)
    c=slab_poly('z5_ceil',sbox(-X0,Z0,-X1,Z1).difference(R),0,1,lambda a,b,t:(-a,H+.16*t,b),M('cast')); kill(c,lambda c,n:n[1]>.7 or abs(c[0]-X0)<.01 or abs(c[0]-X1)<.01 or abs(c[2]-Z0)<.01 or abs(c[2]-Z1)<.01); z.add(c)
    OO,VV=np.array(O),np.array(V_); gs=g.simplify(.004); from shapely.affinity import affine_transform
    gw=affine_transform(gs,[-1*-1,-V_[0],0,V_[2],-O[0],O[2]]); p=slab_poly('z5_plate',R.difference(gw),0,1,lambda a,b,t:(-a,H+T*t,b),M('steel')); z.add(p,False)
    z.plates.append(dict(name='z5',geom=g,rect=r,o=O,u=(-1,0,0),v=V_,w=(0,1,0),th=T,wpx=1024,rng=.08,soft=.55))
    w=box('z5_oak',X1-.5,X1,L-.1,H+.1,Z0-.1,Z1+.1,M('oak')); cut(w,[box('c',X1-.42,X1+1,L+.45,L+1.95,-35.4,-30.2),box('c',X1-1,X1+1,L,L+2.9,-28.2,-25.9)]); chamfer(w,.006); kill(w,lambda c,n:n[0]<-.5 and c[0]<X1-.45 or c[1]>H+.05 or c[1]<L-.05 or c[2]<Z0-.05 or c[2]>Z1+.05 or n[1]>.9 and abs(c[1]-L)<.02); z.add(w)
    e=box('z5_e',X0,X0+.3,L-.1,H+.1,Z0-.1,Z1+.1,M('lime')); kill(e,lambda c,n:n[0]>-.5); z.add(e)
    n=box('z5_n',X1-.6,X0+.4,L-.1,H+.1,Z1,Z1+.35,M('lime')); kill(n,lambda c,n:n[2]>-.9); z.add(n)
    q=box('z5_s',X1-.6,X0+.4,L-.1,H+.1,Z0-.05,Z0,M('board')); cut(q,box('c',-50.2,-47.2,L-.2,L+3.2,Z0-1,Z0+1)); kill(q,lambda c,n:n[2]<.5); z.add(q)
    z.add(face('z5_sill',(X1,L,-28.2),(X1-.5,L,-28.2),(X1-.5,L,-25.9),(X1,L,-25.9),(0,1,0),'oakX'))
    z.roof(sbox(-X0,Z0,-X1,Z1).difference(R),lambda a,b,y:(-a,y,b),H,t=.13); z.wallx(X0,1,L,H,Z0,Z1); z.wallx(X1-.42,-1,L,H,Z0,Z1,[(-28.2,L,-25.9,L+2.9)]); z.wallz(Z1,1,L,H,X1,X0); z.wallz(Z0,-1,L,H,X1,X0,[(-50.2,L,-47.2,L+3.2)])
    sill(S,-50.3,-47.1,-37.20,-36.92,L,'terrazzo'); sill(S,-50.52,-50.85,-28.3,-25.8,L,'oakX')
    S.path([(X0-.02,L+.92,-36.4),(X0-.075,L+.92,-36.4),(X0-.075,L+.92,-26.4),(X0-.02,L+.92,-26.4)],.0165,'brass',16)
    for k in range(6): zz=-36.0+1.88*k; S.path([(X0,L+.84,zz),(X0-.05,L+.84,zz),(X0-.075,L+.905,zz)],.006,'brass',10); S.tube((X0,L+.84,zz),(X0-.004,L+.84,zz),.024,'brass',20)
    S.box((X1-.2,L+.52,-34.4),(.13,.06,.17),'linen',ch=.02); S.box((X1-.21,L+.466,-31.9),(.11,.016,.15),'white',ch=.002); S.box((X1-.20,L+.496,-31.92),(.10,.013,.14),'black',ch=.002); S.tube((X1-.2,L+.45,-31.2),(X1-.2,L+.53,-31.2),.036,'white',24)
    z.blocker(X1-2.2,X1-2.0,L-.2,H,-28.8,-25.2,'bake')
    z.ref((-48.6,-2.65,-36.4),(-48.5,-2.9,-28),expo=1.3); z.ref((-48.3,-2.65,-30.6),(-48.6,-2.75,-25),expo=1.3); z.probe=(-50.3,-46.5,-4,-1.1,-36.7,-25.9,3,3,6); return z
# ------------------------------------------------------------------ Z6 handover
def z6():
    z=Zone('z6',2048,[(178,22.5),(184,21),(189,20)],light=dict(power=6.4,color=(1,.77,.53),sky=.085)); L,H=-4.3,-.95; X0,X1,Z0,Z1=-51.1,-61.6,-29.3,-22.0; S=z.s; lock=(184,21); Ls=sun_dir(*lock); XW=(-59.45,-54.95)
    z.add(face('z6_floor',(X0,L,Z0),(X1,L,Z0),(X1,L,Z1),(X0,L,Z1),(0,1,0),'lime'))
    g,w=txt('HANDOVER',1,'sge',width=3.0,h=.42); xt,yt=-51.62,-2.02; k_=1/Ls[1]; t=(H-yt)*k_; O=(xt+Ls[0]*t,H,Z1+Ls[2]*t); V_=(-Ls[0]*k_,0,-Ls[2]*k_)
    zz=[O[2]+V_[2]*q for q in (-.10,.54)]; hol=[sbox(-61.2,-28.9,-55.0,-23.1),sbox(O[0]-3.4,min(zz)-.05,O[0]+.35,max(zz)+.05)]
    c=slab_poly('z6_ceil',sbox(X1,Z0,X0,Z1).difference(unary_union(hol)),0,1,lambda a,b,t:(a,H+.14*t,b),M('cast')); kill(c,lambda c,n:n[1]>.7 or abs(c[0]-X0)<.01 or abs(c[0]-X1)<.01 or abs(c[2]-Z0)<.01 or abs(c[2]-Z1)<.01); z.add(c)
    z.plates.append(dict(name='z6',geom=g,rect=(-.25,-.12,3.3,.55),o=O,u=(-1,0,0),v=V_,w=(0,1,0),th=0,wpx=1024,rng=.05,soft=.35,yc=yt))
    OO=np.array(O); VV=np.array(V_); pm=slab_poly('z6_pl',sbox(-.8,-.4,3.9,.9).difference(g.simplify(.003)),0,1,lambda a,b,t:tuple(OO+np.array([-a,0,0])+VV*b+np.array([0,.004*t,0])),M('block')); pm['only']='sun'; z.x.append(pm)
    w=box('z6_n',X1-.4,X0+.4,L-.2,H+.2,Z1,Z1+1.05,M('lime')); cut(w,box('c',XW[0],XW[1],-3.86,-1.42,Z1-1,Z1+2)); chamfer(w,.008); kill(w,lambda c,n:n[2]>.9 or c[0]>X0+.3 or c[0]<X1-.3 or c[1]>H+.1 or c[1]<L-.1); z.add(w)
    r=.03; o=slab_poly('z6_reveal',sbox(XW[0],-3.86,XW[1],-1.42).difference(sbox(XW[0]+r,-3.86+r,XW[1]-r,-1.42-r)),0,1,lambda a,b,t:(a,b,Z1-.02+1.09*t),M('oakZ')); chamfer(o,.003); z.add(o)
    o=box('z6_w',X1-.3,X1,L-.1,H+.1,Z0-.1,Z1+.1,M('cast')); kill(o,lambda c,n:n[0]<.5); z.add(o)
    o=box('z6_e',X0,X0+.05,L-.1,H+.1,Z0-.1,Z1+.1,M('oak')); cut(o,box('c',X0-1,X0+1,L-.2,L+2.9,-28.2,-25.9)); kill(o,lambda c,n:n[0]>-.5); z.add(o)
    s=box('z6_s',X1-.4,X0+.4,L-.1,H+.1,Z0-.05,Z0,M('board')); kill(s,lambda c,n:n[2]<.5); z.add(s)
    b=box('z6_bench',X1,X1+.5,L,L+.42,-27.0,-22.8,M('oak'),.008); kill(b,lambda c,n:n[0]<-.5 or n[1]<-.5); z.add(b)
    z.roof(sbox(X1,Z0,X0,Z1).difference(unary_union(hol)),lambda a,b,y:(a,y,b),H,t=.12); z.wallz(Z1+1.05,1,L,H,X1,X0,[(XW[0],-3.86,XW[1],-1.42)],t=.02); z.wallx(X1,-1,L,H,Z0,Z1); z.wallx(X0+.05,1,L,H,Z0,Z1,[(-28.2,L,-25.9,L+2.9)]); z.wallz(Z0,-1,L,H,X1,X0)
    sill(S,-50.85,-51.18,-28.3,-25.8,L,'oakX')
    from shapely.geometry import Point
    k=np.array([-56.15,-3.826,Z1+.52]); a=np.arange(28)/28*2*np.pi; S.path([k+np.array([.021*math.cos(q),.0016,.021*math.sin(q)]) for q in a],.0011,'brass',8,close=True)
    for (an,m,ln) in ((.5,'brass',.054),(1.25,'zinc',.050),(2.3,'brass',.046)):
        d=np.array([math.cos(an),0,math.sin(an)]); u=np.array([-d[2],0,d[0]]); c0=k+d*.030; head=Point(0,0).buffer(.0115,24).difference(Point(-.0055,0).buffer(.0028,12)); blade=[(0.010,-.0040),(0.010+ln,-.0040),(0.0125+ln,-.0012),(0.010+ln,.0014)]
        for q in range(6): x=.010+ln-.0045-q*.0062; blade+=[(x,.0040-.0018*((q*7)%3)/2),(x-.0031,.0012+.0012*((q*5)%3)/2)]
        blade+=[(.010,.0042)]; ge=unary_union([head,Polygon(blade).buffer(0)]); S.poly(ge,lambda a,b,t:tuple(c0+d*a+u*b+np.array([0,.0002+.0021*t+.0022*(an>1)+.002*(an>2),0])),m)
    z.add(face('z6_yard',(X1-5,-4.35,Z1+1.05),(X0+3,-4.35,Z1+1.05),(X0+3,-4.35,-17.3656),(X1-5,-4.35,-17.3656),(0,1,0),'floor'))
    z.x.append(mesh('z6_out',[(-80,-7,-14.5),(-40,-7,-14.5),(-40,3,-14.5),(-80,3,-14.5)],[(0,1,2,3)],M('cast')))
    z.blocker(X0+1.4,X0+1.6,L-.2,H,-28.8,-25.2,'bake')
    z.ref((-52.6,-2.65,-27.0),(-57.5,-2.75,-23.2),expo=1.3); z.ref((-57.0,-2.62,-26.2),(-57.2,-2.72,-20),expo=1.3); z.probe=(-61.3,-51.4,-4.1,-1.1,-29,-21.6,4,3,4); return z

# ------------------------------------------------------------------ shaft B: 100vh = 2.5 m on the cut plane, eye 20% below the top edge, looking +z (right = -x)
ZC=-20.8; DB=2.5/2/math.tan(math.radians(20)); ZP=ZC+DB; YT=-1.85; EB=YT-.5; XM=-57.2; PITCH=7.4; YB=-3.78
NAMES=['CASA PUJADES','BLOC SANT MARTÍ','CASES TRAMUNTANA','PATI OLOT','TORRE MATARÓ','CAN SITGES']
NAMES2=[['CASA','PUJADES'],['BLOC','SANT MARTÍ'],['CASES','TRAMUNTANA'],['PATI','OLOT'],['TORRE','MATARÓ'],['CAN','SITGES']]
MS=[1.45,1.5,1.5,1.5,1.36,1.5]; MZ=-16.42; MA=[208,206,207,206,205,205]
def bref(z,x,y,expo=.8,sun=None): z.refs.append(dict(eye=(x,y,ZC),look=(x,y,0),fov=40,shift=-.30,az=(sun or z.keys[1])[0],el=(sun or z.keys[1])[1],expo=expo))
def b1():
    z=Zone('b1',2048,[(190,19.5),(197,17.5),(204,15.5)],light=dict(power=6.3,color=(1,.755,.50),sky=.085)); S=z.s; XA,XB=XM+8.8,XM-5*PITCH-6.4; ZW=-15.1; F=YT-2.5
    w=box('b1_wall',XB,XA,F,YT+2.2,ZW,ZW+.4,M('board'),.015); kill(w,lambda c,n:n[2]>.5 or abs(n[0])>.5 or n[1]<-.5); z.add(w)
    b=box('b1_bench',XB,XA,F-.06,YB-.055,-17.12,-15.62,M('cast'),.012); kill(b,lambda c,n:n[2]>.5 or abs(n[0])>.5 or abs(n[1])>.5); z.add(b)
    x=XA; r=np.random.default_rng(5); k=0
    t=box('b1_top',XB,XA,YB-.055,YB,-17.16,-15.60,M('oakX'),.005); kill(t,lambda c,n:abs(n[0])>.5 or n[1]<-.9 and c[2]>-17.1); z.add(t)
    z.add(face('b1_fl',(XA,F,-17.12),(XB,F,-17.12),(XB,F,ZP),(XA,F,ZP),(0,1,0),'floor')); z.add(face('b1_fb',(XA,F,-15.6),(XB,F,-15.6),(XB,F,ZW),(XA,F,ZW),(0,1,0),'floor')); z.add(face('b1_cut',(XA,F-.28,ZP),(XB,F-.28,ZP),(XB,F,ZP),(XA,F,ZP),(0,0,-1),'cut'))
    for i,ls in enumerate(NAMES2):
        gg=[line(q,'sge',1.0) for q in ls]; cp=min(.385,3.25/max(q[1] for q in gg)); gap=cp*.36; hgt=len(ls)*cp+(len(ls)-1)*gap; wd=max(q[1] for q in gg)*cp; g=unary_union([tr_(sc_(q[0],cp,cp,origin=(0,0)),0,(len(ls)-1-k)*(cp+gap)) for k,q in enumerate(gg)])
        lk=(191.5+2.3*i,19.0-.72*i); Ls=sun_dir(*lk); xl=XM-PITCH*i+3.42; y0=-2.26-hgt; zpl=-19.0; tt=(zpl-ZW)/Ls[2]; O=(xl+Ls[0]*tt,y0+Ls[1]*tt,zpl); ac=.12*cp if not any(c in 'ÍÓ' for c in ls[0]) else .42*cp
        z.plates.append(dict(name=f'b1_{i}',geom=g,rect=(-.12,-.1,wd+.12,hgt+.12+ac),o=O,u=(-1,0,0),v=(0,1,0),w=(0,0,1),th=0,wpx=1024,rng=.045,soft=.42,lock=lk,frame=.22,size=(xl,y0,wd,hgt)))
        O=np.array(O); pm=slab_poly(f'b1_pl{i}',sbox(-.34,-.32,wd+.34,hgt+.34+ac).difference(g.simplify(.003)),0,1,lambda a,b,q:(O[0]-a,O[1]+b,O[2]+.004*q),M('block')); pm['only']='sun'; z.x.append(pm)
    S.box(((XA+XB)/2,YB-.062,-16.4),((XA-XB)/2,.034,.703),'cast',ch=0)
    bench_things(S,XM)
    tree(z,(XM+3.1,YB-1.9,-19.3),1.0,4,rot=.6,only='sun'); tree(z,(XM-4*PITCH+3.0,YB-1.9,-19.4),1.05,4,rot=2.6,only='sun')
    z.blocker(XB,XA,-7,-3.9,-21.5,-21.0); 
    for i in (0,3): bref(z,XM-PITCH*i,EB,sun=(191.5+2.3*i,19.0-.72*i))
    z.probe=(XA-.5,XB+.5,YB+.06,YB+1.5,-17.0,-15.5,20,3,3); return z
def bench_things(S,XM):
    r=np.random.default_rng(8); y=YB
    def rot(a): c,q=math.cos(a),math.sin(a); return np.array([[c,0,-q],[0,1,0],[q,0,c]])
    # between the models: sample blocks, a mallet, chisels, a folding rule, a bowl, pencils, a try square, offcuts
    x=XM-PITCH*.5
    for k,(m,h) in enumerate((('board',.10),('cut',.10),('cast',.10),('lime',.10),('oakX',.10))): S.box((x+.38-.19*k,y+h/2,-16.35+.03*math.sin(k*2.1)),(.07,h/2,.07),m,rot(.08*math.sin(k*3)),ch=.003)
    x=XM-PITCH*1.5
    S.tube((x+.2,y+.045,-16.5),(x+.02,y+.045,-16.62),.045,'oakX',24); S.tube((x+.14,y+.045,-16.54),(x-.12,y+.038,-16.20),.012,'oakX',12)
    for k in range(4): a=-.35+.05*k; d=np.array([math.sin(a),0,math.cos(a)]); p=np.array([x-.22-.075*k,y+.011,-16.72]); S.tube(p,p+d*.13,.0125,'oakX',12); S.tube(p+d*.13,p+d*.145,.0095,'brass',12); S.box(p+d*.235,(.007+.002*k,.002,.09),'zinc',np.array([[d[2],0,-d[0]],[0,1,0],d]),ch=.0006)
    x=XM-PITCH*2.5; p=np.array([x+.42,y+.0045,-16.55]); dirs=[.12,2.75,.30,2.95,.45]
    for k,a in enumerate(dirs): d=np.array([-math.cos(a),0,math.sin(a)]); q=p+d*.20; S.bar(p+np.array([0,.0032*k,0]),q+np.array([0,.0032*k,0]),.016,.0030,'rope',ch=.0004); S.tube(q+np.array([0,.0032*k-.001,0]),q+np.array([0,.0032*k+.005,0]),.004,'brass',12); p=q
    bowl(S,(x-.30,y,-16.30),.105)
    x=XM-PITCH*3.5
    for k in range(5): a=.25+.09*k; d=np.array([-math.cos(a),0,math.sin(a)]); p=np.array([x+.22,y+.004,-16.62+.035*k]); S.tube(p,p+d*.165,.0038,['ply','oakX','redpaint','ply','black'][k],6); S.tube(p+d*.165,p+d*.183,.0038,'pineX',8,r1=.0006)
    S.box((x-.25,y+.009,-16.35),(.012,.009,.075),'oakX',rot(.4),ch=.001); d=rot(.4); S.box(np.array([x-.25,y+.009,-16.35])+np.array([-.10,0,.062])@d,(.10,.0012,.018),'zinc',d,ch=.0003)
    x=XM-PITCH*4.5
    for k in range(9): S.box((x+r.uniform(-.35,.35),y+.012,-16.35+r.uniform(-.3,.3)),(r.uniform(.03,.09),.012,r.uniform(.012,.03)),'pineX',rot(r.uniform(-1.5,1.5)),ch=.001)
    S.tube((x+.1,y,-15.95),(x+.1,y+.22,-15.95),.05,'cut',32); S.tube((x+.26,y,-15.92),(x+.26,y+.15,-15.92),.05,'cut',32)
def bowl(S,p,r):
    n=36; x,y,zz=p; prof=[(.42,0),(.50,.02),(.80,.28),(.98,.60),(1,.66),(.955,.66),(.93,.60),(.74,.30),(.42,.10),(0,.075)]
    P=[];N=[];F=[]
    for i,(a,b) in enumerate(prof):
        for k in range(n): q=k/n*2*np.pi; P.append((x+a*r*math.cos(q),y+b*r,zz+a*r*math.sin(q)))
    P=np.array(P)
    for i in range(len(prof)-1):
        a0,b0=prof[i]; a1,b1=prof[i+1]; nr,ny=(b1-b0),-(a1-a0); L=math.hypot(nr,ny)+1e-9
        for k in range(n):
            j=(k+1)%n; q0,q1=k/n*2*np.pi,(k+1)/n*2*np.pi; v=[P[i*n+k],P[i*n+j],P[(i+1)*n+j],P[(i+1)*n+k]]; nn=[(nr/L*math.cos(q),ny/L,nr/L*math.sin(q)) for q in (q0,q1,q1,q0)]; S.add(v,nn,[(0,1,2),(0,2,3)],'plaster')
def b2():
    z=Zone('b2',2048,[(208,15.0),(212,14.2),(216,13.4)],light=dict(power=6.0,color=(1,.72,.44),sky=.085)); S=z.s; xc=XM-5*PITCH; XA,XB=xc+4.2,xc-4.2; T,F=YT-2.5,YT-5.0; ZW=-16.9
    c=face('b2_soffit',(XA,T-.28,ZP),(XB,T-.28,ZP),(XB,T-.28,ZW),(XA,T-.28,ZW),(0,-1,0),'panel'); z.add(c)
    w=box('b2_wall',XB,XA,F-.1,T-.2,ZW,ZW+.5,M('panel')); cut(w,box('c',xc-1.62,xc-.42,T-1.62,T-.92,ZW-.1,ZW+.34)); chamfer(w,.01); kill(w,lambda c,n:n[2]>.5 or abs(c[0]-XA)<.02 or abs(c[0]-XB)<.02 or c[1]<F-.08 or c[1]>T-.22); z.add(w)
    s=box('b2_sill',xc-1.66,xc-.38,T-1.655,T-1.62,ZW-.05,ZW+.34,M('lime'),.004); kill(s,lambda c,n:n[2]>.5); z.add(s)
    p=box('b2_plinth',XB,XA,F,F+.16,ZW-.10,ZW+.02,M('cast'),.008); kill(p,lambda c,n:n[2]>.5 or abs(n[0])>.5 or n[1]<-.5); z.add(p)
    z.add(face('b2_fl',(XA,F,ZP),(XB,F,ZP),(XB,F,ZW),(XA,F,ZW),(0,1,0),'floor')); z.add(face('b2_cut',(XA,F-.28,ZP),(XB,F-.28,ZP),(XB,F,ZP),(XA,F,ZP),(0,0,-1),'cut'))
    S.box((xc-1.02,T-1.27,ZW+.30),(.575,.33,.004),'glass',ch=0); 
    for q in (-1.60,-1.02,-.44): S.box((xc+q,T-1.27,ZW+.285),(.018,.35,.022),'steel',ch=.002)
    for q in (-1.61,-.93): S.box((xc-1.02,T+q,ZW+.285),(.60,.018,.022),'steel',ch=.002)
    S.path([(xc+1.55,T-.62,ZW+.05),(xc+1.55,T-.62,ZW-.09),(xc+1.55,T-.635,ZW-.12)],.026,'zinc',16); S.tube((xc+1.55,T-.62,ZW-.002),(xc+1.55,T-.62,ZW-.008),.05,'zinc',24)
    for j,ls in enumerate((('YEAR','ONE'),('YEAR','THREE'),('YEAR','TEN'))):
        cp=.42; gap=.15; lk=(211,14.4); Ls=sun_dir(*lk); gg=[line(q,'sge',1.0) for q in ls]; wd=max(q[1] for q in gg)*cp; g=unary_union([tr_(sc_(q[0],cp,cp,origin=(0,0)),0,(1-k)*(cp+gap)) for k,q in enumerate(gg)]); y0=T-2.12; zpl=-18.6; tt=(zpl-ZW)/Ls[2]; O=(xc+2.03+Ls[0]*tt,y0+Ls[1]*tt,zpl)
        z.plates.append(dict(name=f'b2_{j}',geom=g,rect=(-.12,-.1,2.45,2*cp+gap+.12),o=O,u=(-1,0,0),v=(0,1,0),w=(0,0,1),th=0,wpx=700,rng=.045,soft=.42,frame=.20,lock=lk,size=(xc+2.03,y0,2.4,2*cp+gap)))
    bref(z,xc,EB-2.5); z.probe=(XA-.4,XB+.4,F+.1,T-.4,ZP,ZW-.06,6,4,3); return z
def b3():
    """next morning: a wall standing alone by the sea, and whatever you want left open in it"""
    z=Zone('b3',2048,[(352,18),(353,23),(354,28)],light=dict(power=6.2,color=(1,.74,.47),sky=.085)); S=z.s; xc=XM-5*PITCH; XA,XB=xc+9.5,xc-9.5; T,F=YT-5.0,YT-7.12; ZW=-14.2; z.xc=xc
    w=box('b3_wall',xc-3.35,xc+3.35,F-.25,F+2.06,ZW,ZW+.26,M('board'),.012); kill(w,lambda c,n:n[1]<-.5); z.add(w,False)
    nx,nzz=120,34; vs=[];fs=[]; pn_=lambda x,q:.016*math.sin(x*1.3+q*.9)+.012*math.sin(x*2.9-q*2.1+1)+.008*math.sin(x*6.1+q*4.3)+.004*math.sin(x*13+q*9)
    zz=[ZP+(-10.6-ZP)*(j/nzz) for j in range(nzz+1)]; fall=lambda q:-.9*max(0,(q+12.4)/1.8)**1.6
    for q in zz:
        for i in range(nx+1): x=XB+(XA-XB)*i/nx; vs.append((x,F+pn_(x,q)+fall(q),q))
    for j in range(nzz):
        for i in range(nx): a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1))
    g=mesh('b3_ground',vs,fs,M('gravel'),True)
    if unP(g.data.polygons[0].normal)[1]<0: g.data.flip_normals()
    g['soft']=1; z.add(g); z.ground=(XB,XA,ZP,-10.6)
    e=mesh('b3_edge',[v for i in range(nx+1) for v in ((XB+(XA-XB)*i/nx,F+pn_(XB+(XA-XB)*i/nx,ZP),ZP),(XB+(XA-XB)*i/nx,F-2.2,ZP))],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nx)],M('earth')); 
    if unP(e.data.polygons[0].normal)[2]>0: e.data.flip_normals()
    e['soft']=1; z.add(e)
    tree(z,(xc-4.35,F-.03,-15.15),.92,4,rot=.8)
    z.x+=[mesh('sea',[(-6000,-42,-10),(6000,-42,-10),(6000,-42,9000),(-6000,-42,9000)],[(0,1,2,3)],M('sea')),mesh('hill',[(-160,F-1.4,-10.7),(60,F-1.4,-10.7),(60,-42,20),(-160,-42,20)],[(0,1,2,3)],M('hill'))]
    bref(z,xc,EB-5.0,expo=1.0); z.probe=(XA-1,XB+1,F+.1,F+2.2,ZP,-13.2,9,3,5); return z
def stone(x,y,zz,w,h,d,seed=2,n=26):
    """quarry block: sawn top, split faces with real relief"""
    from mathutils import noise
    o=box(f'b3_stone{seed}',x-w/2,x+w/2,y,y+h,zz-d/2,zz+d/2,M('lime')); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=n,use_grid_fill=True)
    for v in bm.verts:
        q=unP(v.co); top=q[1]>y+h-.002; ex=max(abs(q[0]-x)/(w/2),0); ez=max(abs(q[2]-zz)/(d/2),0); side=max(ex,ez)>.999
        if side and not (top and 0):
            p=Vector((q[0]*3.1,q[1]*3.1,q[2]*3.1+seed)); sz=min(w,h,d)/.5; f=(noise.noise(p)*.050+abs(noise.noise(p*2.3))*.040-.02+noise.noise(p*6.1)*.012)*sz; k=min(1,(y+h-q[1])/(.05*sz)+.2); dx=(1 if q[0]>x else -1)*(ex>.999); dz=(1 if q[2]>zz else -1)*(ez>.999); v.co=P(q[0]+dx*f*k,q[1],q[2]+dz*f*k)
    bm.to_mesh(o.data); bm.free(); kill(o,lambda c,n:n[1]<-.8)
    for p in o.data.polygons: p.use_smooth=True
    return o
