# the stand: a slope of folding seats that works as a probability board and as a screen
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_tx/film'))
import importlib, lib; importlib.reload(lib)
from lib import *
P=dict(W=1280,H=700,spp=48,pct=50,out='/home/claude/work/film/out/stand',cam='tele',flip=1.0,cols=(-34,34),rows=(0,44),sunel=11,seed=5,flipmap=None,exr=True,view=((-30,-22,9),(6,14,8.5),50,2.0,0),shade=(),sd=(-.80,.565),sunk=5.2,skyk=.16)
for a in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []:
    k,v=a.split('=',1); P[k]=type(P[k])(eval(v)) if not isinstance(P[k],str) and P[k] is not None else (v if isinstance(P[k],str) else eval(v))
RI,TR,SP=.42,.80,.52                       # riser, tread, seat pitch
BLK,AIS=26,1.25                            # seats between aisles, aisle width
s=reset(); rg=np.random.default_rng(P['seed'])
def colx(c):                               # x of a column, aisles included (block borders at c = 13, 39, -13 ...)
    return (c+.5)*SP+np.floor((c+BLK/2)/BLK)*AIS
# ---------------------------------------------------------------- materials
def plastic(name,base,faded,rough=.4,grain=1,dirt=1.0):
    m=M(name); v=m.inst(); r1,r2,r3=m.sep(v); o=m.co(); p=m.pos(); n=m.nor(); nx,ny,nz=m.sep(n); ox,oy,oz=m.sep(o)
    sh=m.vadd(o,m.scl(v,(31,17,53)))
    big=m.noise(sh,5,5,.6); fine=m.noise(sh,60,4,.65)
    fade=m.math('ADD',m.mul(m.pw(r1,2.2),.55),m.mul(m.rng(big,.42,.72),.28),clamp=True)
    c=m.mix(fade,base,faded); c=m.mix(m.mul(m.rng(r2,.0,1),.22),c,tuple(x*.55 for x in base))
    # dust lies on what looks up, water leaves streaks on what stands
    up=m.rng(nz,.25,.95,0,1,True); du=m.math('MULTIPLY',up,m.rng(m.noise(sh,9,6,.7),.35,.75),clamp=True); st=m.noise(m.scl(sh,(38,38,2.2)),1,5,.6); str_=m.mul(m.rng(st,.52,.78),m.sub(1,up))
    dm=m.math('MULTIPLY',m.add(m.mul(du,.62),m.mul(str_,.20)),m.mul(dirt,m.rng(r3,0,1,.45,1.15)),clamp=True)
    c=m.mix(dm,c,(.30,.255,.205))
    scr=m.rng(m.voro(m.scl(sh,(14,90,14)),1,'DISTANCE_TO_EDGE'),0,.012,1,0); c=m.mix(m.mul(scr,.10),c,(.4,.42,.46))
    ro=m.math('ADD',m.rng(m.add(m.mul(big,.6),m.mul(fine,.4)),.3,.7,rough-.12,rough+.16),m.mul(dm,.35),clamp=True)
    h=m.add(m.mul(m.noise(sh,900*grain,2,.5),.5),m.mul(m.noise(sh,34,3,.5),2.2))
    m.pbr(Base_Color=c,Roughness=ro,Specular_IOR_Level=.45,Normal=m.bump(h,.00022,.9)); return m.m
navy=plastic('navy',(.0075,.022,.083),(.050,.092,.205)); navyU=plastic('navyU',(.0085,.025,.092),(.055,.10,.215),.36)
def vinyl():
    m=M('coral'); v=m.inst(); r1,r2,r3=m.sep(v); o=m.co(); sh=m.vadd(o,m.scl(v,(13,7,29))); big=m.noise(sh,6,5,.6)
    c=m.mix(m.mul(m.pw(r1,1.6),.6),(.80,.112,.062),(.86,.235,.155)); c=m.mix(m.rng(big,.45,.8,0,.35),c,(.50,.075,.045)); c=m.mix(m.rng(m.noise(m.scl(sh,(30,30,3)),1,5,.6),.55,.85,0,.22),c,(.34,.22,.17))
    vo=m.voro(sh,420,'SMOOTH_F1'); m.pbr(Base_Color=c,Roughness=m.rng(big,.3,.7,.40,.62),Specular_IOR_Level=.4,Normal=m.bump(m.add(vo,m.mul(m.noise(sh,40,3),1.2)),.0005,.7),Sheen_Weight=.05); return m.m
coral=vinyl()
def metal(name,base,rough,rust=0,bumpk=1):
    m=M(name); o=m.pos(); a=m.noise(o,7,6,.65); b=m.noise(o,46,4,.6); c=m.mix(m.rng(a,.35,.7),base,tuple(x*.6 for x in base)); 
    met=1.0
    if rust: k=m.rng(m.add(a,m.mul(b,.35)),.74,.92,0,1); c=m.mix(k,c,(.14,.048,.016)); met=m.sub(1,k)
    m.pbr(Base_Color=c,Metallic=met,Roughness=m.rng(m.add(m.mul(a,.5),m.mul(b,.5)),.3,.7,rough-.1,rough+.18),Normal=m.bump(m.noise(o,160,4,.6),.0003*bumpk,.6)); return m.m
galv=metal('galv',(.46,.47,.47),.42,1); black=metal('black',(.03,.032,.036),.45,1)
def concrete(name='concrete',tone=(.235,.215,.19),paint=None):
    m=M(name); p=m.pos(); x,y,z=m.sep(p); nx,ny,nz=m.sep(m.nor()); up=m.rng(nz,.5,.9)
    a=m.noise(p,.55,7,.62); b=m.noise(p,3.4,8,.68); f=m.noise(p,42,5,.7); g=m.noise(p,260,3,.6)
    c=m.mix(m.rng(a,.32,.7),tuple(t*.62 for t in tone),tuple(t*1.22 for t in tone)); c=m.mix(m.rng(b,.4,.72,0,.55),c,tuple(t*.48 for t in tone)); c=m.mix(m.rng(f,.42,.72,0,.35),c,tuple(t*1.5 for t in tone))
    # rain runs down the risers, dirt gathers in the inner corner of every step
    st=m.noise(m.com(m.mul(x,9),m.mul(y,.6),m.mul(z,.8)),1,6,.62); c=m.mix(m.mul(m.sub(1,up),m.rng(st,.46,.74,0,.7)),c,(.045,.042,.038))
    fy=m.math('FRACT',m.math('DIVIDE',y,TR)); cor=m.mul(up,m.rng(fy,.74,1.0,0,1,True)); c=m.mix(m.mul(cor,m.rng(b,.3,.6,.35,.8)),c,(.05,.045,.038))
    cr=m.rng(m.voro(m.vadd(p,m.scl(m.n('TexNoise',{'Vector':p,'Scale':1.7,'Detail':6}).outputs[1],(.55,.55,.55))),.42,'DISTANCE_TO_EDGE'),0,.006,1,0); c=m.mix(m.mul(cr,.7),c,(.03,.028,.025))
    e=m.edge(.012); c=m.mix(m.rng(m.mul(e,m.rng(b,.35,.65,.5,1.6)),.05,.35,0,.6),c,tuple(t*1.75 for t in tone))
    wet=m.mul(up,m.rng(m.noise(p,.8,5,.55),.60,.68)); c=m.mix(m.mul(wet,.62),c,(.02,.018,.016))
    if paint:
        k=m.mul(m.rng(m.add(b,m.mul(f,.5)),.86,.66,0,1),.95); c=m.mix(k,c,paint)
    h=m.add(m.add(m.mul(f,1.0),m.mul(g,.35)),m.mul(cr,-3)); ro=m.mixf(wet,m.rng(b,.3,.7,.72,.95),.07)
    m.pbr(Base_Color=c,Roughness=ro,Specular_IOR_Level=.4,Normal=m.bump(m.mixf(wet,h,0),.0022,.9,m.bevel(.012))); return m.m
conc=concrete(); yel=concrete('yellow',paint=(.62,.36,.045))
# ---------------------------------------------------------------- one seat
def fb(x,y): return .024*(x/.2275)**2-.010*math.cos(math.pi*y/.40)
back=shell('back',rrect(.455,.40,(.105,.05),20),fb,9,(.007,.020),.004,navy)
def fpad(x,y):
    q=max(0,1-abs(x/.178)**5)*max(0,1-abs((y+.018)/.150)**5); return fb(x,y)+.004+.019*q**.6-.007*sum(math.exp(-((y+.018-k)/.0065)**2) for k in(-.05,.05))
pad=shell('pad',rrect(.352,.296,.055,18)+np.array([0,-.018]),fpad,14,(.005,.012),.003,coral,back=False)
badge=shell('badge',rrect(.058,.030,.0149,8)+np.array([0,.165]),lambda x,y:fb(x,y)+.0035,3,(.001,.003),.001,None,back=False)
mb=M('badge'); oo=mb.co(); bx,by,bz=mb.sep(oo); dg=mb.mul(mb.rng(mb.math('ABSOLUTE',mb.sub(by,.165)),.008,.0075),mb.rng(mb.noise(mb.vadd(mb.scl(oo,(150,60,1)),mb.scl(mb.inst(),(90,90,0))),1,1),.50,.51)); dg=mb.mul(dg,mb.rng(mb.math('ABSOLUTE',bx),.018,.0175)); mb.pbr(Base_Color=mb.mix(dg,(.62,.62,.58),(.02,.03,.07)),Roughness=.35); badge.data.materials.append(mb.m)
for q in (back,pad,badge): q.rotation_euler=(math.radians(80),0,0); q.location=(0,.065,.665)
bpy.context.view_layer.update()
arms=[box('arm',(.007,.115,.105),(sx*.242,.035,.445),.003,2,black) for sx in(-1,1)]+[box('foot',(.03,.07,.30),(sx*.242,.085,.30),.004,2,black) for sx in(-1,1)]+[box('br',(.05,.012,.16),(sx*.12,.100,.52),.003,2,black) for sx in(-1,1)]
bolts=[]
for sx in(-1,1):
    for zz in(.60,.735):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.009,depth=.006,location=(sx*.198,.0445 if zz<.65 else .068,zz),rotation=(math.radians(80),0,0)); b=bpy.context.object; b.data.materials.append(galv); bolts.append(b)
bpy.context.view_layer.update(); seat=join([back,pad,badge]+arms+bolts,'seat')
def fp(x,y): return -.013*(1-(x/.22)**2)*(1-((y+.19)/.23)**2)-.034*max(0,(-y-.29)/.11)**2
top=shell('ptop',rrect(.436,.415,(.05,.075),20)+np.array([0,-.195]),fp,9,(.008,.024),.004,navy,back=False)
def fu(x,y):
    q=min(1,max(0,(.165-abs(x))/.018))*min(1,max(0,(.145-abs(y))/.018)); q=q*q*(3-2*q); g=min(1,max(0,(.030-abs(x))/.006))*min(1,max(0,(.105-abs(y))/.006)); return .004-.0085*q+.0045*g*g*(3-2*g)
und=shell('pund',rrect(.436,.415,(.075,.05),20),fu,16,(.007,.018),.004,navyU,back=False); und.rotation_euler=(math.pi,0,0); und.location=(0,-.195,-.030)
hg=[box('hg',(.02,.05,.03),(sx*.205,-.012,-.018),.004,2,black) for sx in(-1,1)]
bpy.context.view_layer.update(); pan=join([top,und]+hg,'pan')
# ---------------------------------------------------------------- the slope
c0,c1=P['cols']; r0,r1=P['rows']; C=np.arange(c0,c1); RR=np.arange(r0,r1); cc,rr=np.meshgrid(C,RR); cc=cc.ravel(); rr=rr.ravel(); X=colx(cc); n=len(cc)
var=rg.random((n,3)); jit=rg.normal(0,1,(n,4)); PT=np.c_[X+jit[:,0]*.003,rr*TR+.60+jit[:,1]*.003,rr*RI+0*X]
scatter('seats',seat,PT,rot=np.c_[jit[:,2]*.006,jit[:,3]*.004,jit[:,1]*.006],var=var)
fl=np.full(n,P['flip'],float) if P['flipmap'] is None else np.asarray(P['flipmap'],float).ravel()   # 1 folded, 0 down
ang=-math.radians(80)*fl-jit[:,0]*.022*fl+jit[:,2]*.012*(1-fl); scatter('pans',pan,PT+[0,.018,.448],rot=np.c_[ang,jit[:,3]*.006,jit[:,1]*.005],var=np.roll(var,1,1)*.5+var*.5)
xa,xb=colx(c0)-1.2,colx(c1-1)+1.2
def slope(name,xa,xb,sub,mat):
    # treads and risers as one skin, sampled along x so that the edge can be uneven
    nx=max(2,int((xb-xa)/.16)); xs=np.linspace(xa,xb,nx); V=[];F=[]; prof=[]
    for r in range(r0,r1+1):
        y=r*TR; z=r*RI
        for k in range(sub): prof+=[(y+k*TR/sub-TR*0, z-RI+RI*(k+1)/sub*0+RI*0+0)] if False else []
        if sub==1: prof+=[(y,z-RI),(y,z)]
        else: prof+=[(y-TR/2,z-RI),(y-TR/2,z-RI/2),(y,z-RI/2),(y,z)]
    prof.append((r1*TR+TR,r1*RI)); m=len(prof)
    for (y,z) in prof: V+= [(x,y,z) for x in xs]
    for i in range(m-1):
        for j in range(nx-1): a=i*nx+j; F.append((a,a+1,a+nx+1,a+nx))
    ob=mesh_obj(name,V,F,mat,smooth=False); return ob
slope('steps',xa,xb,1,conc)
# joints between the cast units
for k in range(int(xa//7.8),int(xb//7.8)+1):
    pass
beams=[]
for r in RR:
    for b in range(int(np.floor((c0+BLK/2)/BLK)),int(np.floor((c1-1+BLK/2)/BLK))+1):
        a=max(c0,b*BLK-BLK//2); e=min(c1-1,b*BLK-BLK//2+BLK-1); xl,xr=colx(a)-.27,colx(e)+.27; beams.append(((xl+xr)/2,r*TR+.70,r*RI+.40,xr-xl))
bm=box('beam',(1,.045,.055),(0,0,0),.004,2,black); 
for i,(x,y,z,l) in enumerate(beams): o=bm.copy(); o.location=(x,y,z); o.scale=(l,1,1); s.collection.objects.link(o)
hide(bm)
# aisles: half steps, worn yellow edges, bent rails
for b in range(int(np.floor((c0+BLK/2)/BLK)),int(np.floor((c1-1+BLK/2)/BLK))+2):
    x=(b*BLK-BLK/2)*SP+(b-.5)*AIS
    if x<xa or x>xb: continue
    for r in range(r0,r1):
        box('hs',(AIS-.10,.40,RI/2),(x+rg.normal()*.004,r*TR+TR-.20,r*RI+RI/4),.010,2,conc)
        for yy,zz in((r*TR+.025,r*RI+.0015),(r*TR+TR-.375,r*RI+RI/2+.0015)): box('ye',(AIS-.12,.05,.003),(x,yy,zz),0,1,yel)
    for r in range(r0+1,r1,4):
        y0,z0=r*TR+.35,r*RI; pts=[]
        for t in np.linspace(0,1,34):
            # a hoop that follows the slope: two posts and a rounded top
            L=2*TR; h=.92; d=t*(2*h+L); R_=.12
            if d<h: q=(0,d)
            elif d<h+L: q=(d-h,h)
            else: q=(L,h-(d-h-L))
            pts.append((x,y0+q[0],z0+q[1]+q[0]/TR*RI))
        o=tube('rail',pts,.021,galv)
# ---------------------------------------------------------------- shade: the roof edge and the far corner of the bowl cut the sun
SD=np.array([*(np.array(P['sd'])/np.hypot(*P['sd'])*math.cos(math.radians(P['sunel']))),-math.sin(math.radians(P['sunel']))]); SD/=np.linalg.norm(SD)
sky_w,sk,bg=sky(P['sunel'],0,P['skyk'],False,1.1,1.9,1.4); az=math.atan2(-SD[0],-SD[1]); sk.sun_rotation=az
sun(SD,P['sunk'],(1.0,.47,.235),.6)
def shade(pts,dist):
    # a black polygon given in the plane of the picture (x,z at the depth of row z/RI), pushed back along the sunbeam
    V=[tuple(np.array([x,z/RI*TR,z])-SD*dist) for x,z in pts]; o=mesh_obj('shade',V,[tuple(range(len(V)))],None,False); mm=M('blk'); mm.pbr(Base_Color=(.02,.02,.02),Roughness=1); o.data.materials.append(mm.m); o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False; return o
zc=9.0
if P.get('shade'): shade(P['shade'],38)
loc,look,lens,fst,foc=P['view']; camera(loc,look,lens,36,foc or (Vector(look)-Vector(loc)).length,fst)
setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=6)
print('objects',len(s.objects),'seats',n,'lens',round(s.camera.data.lens),flush=True)
render()
