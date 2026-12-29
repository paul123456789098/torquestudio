"""All shots of the film. python shots.py --shot NAME --f 0:120 [--still 1] ..."""
import sys,os; _h=os.path.expanduser('~/claude-blend/assets/re_spiko/film'); sys.path.insert(0,_h if os.path.isdir(_h) else os.path.dirname(os.path.abspath(__file__)))
from week import *; import ways as W, year as Y, lock as K, porc as Q
SHOTS={}
def shot(n):
    def d(f): SHOTS[n]=f; return f
    return d
lerp=lambda a,b,t:a+(b-a)*t
def ss(a,b,x): t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
# ---------------------------------------------------------------- 1, 2: the coin, its edge, its back
def coinset(a,**k): reset(); M=materials(); MM=mats.movement(); rig,G=coin2(M,MM,a.geo); beat(G,.3,train=False); stage(M,**k); cam=camera((0,-3.9,.44),(0,0,.94),lens=29,focus=(-.42,-.58,.95),fstop=.24); return rig,G,cam
@shot('turn')
def turn(a):
    rig,G,cam=coinset(a); cam_at(cam,0.); beat(G,.3,rotor=math.radians(ROLL),train=False); N=80
    def pose(f): rig.matrix_basis=Matrix.Translation((0,0,1))@Matrix.Rotation(math.radians(YAW+f*360/N),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(SPIN),4,'Z')
    run(a,[rig],pose,crop=(.33,1.,0,1))
N1=104
@shot('take')
def take(a):
    rig,G,cam=coinset(a)
    def pose(f): coin_at(rig,f/N1,G); cam_at(cam,f/N1)
    run(a,[rig,cam,G['rotor']],pose,ev=lambda f:spline1(PATH['ev'],f/N1),steady=False)
def endpose(a): rig,G,cam=coinset(a); coin_at(rig,1.,G); cam_at(cam,1.); return rig,G,cam
@shot('days')
def days(a): # six steps from one day to the next
    rig,G,cam=endpose(a); run(a,[G['days']],lambda f:setz(G['days'],f/6*2*math.pi/7),ev=lambda f:spline1(PATH['ev'],1.))
@shot('beat')
def beatloop(a): # one full swing of the balance; too quick to be put together from single positions, so the shutter stays open
    rig,G,cam=endpose(a); NB=60
    def pose(f): beat(G,.3+f*2/NB,rotor=0.,train=False)
    pose(0); objs=[G['balance'],G['w_escape'],G['pallet']]; run(a,objs,pose,ev=lambda f:spline1(PATH['ev'],1.),crop=(.45,1.,0.,.60),blur=.92)
# ---------------------------------------------------------------- 3: four currencies
X3=[(i-1.5)*2.75 for i in range(4)]; YAW3=22.; ROLL3=[-3,4,-5,2]; WAYASP=800/1512
def wayset(a):
    reset(); M=materials(); F=mats.faces(); R=W.coins(M,F,a.geo,None); stage(M,cut=False,front=-90,bokeh=False,mix=dict(key=1.2,right=.30,front=.75,top=.9)); silk('fill',(0,-16,15),(30,7),(0,-4,0),k=1.5,fall=.8); camera((0,-15,2.05),(0,0,.72),lens=45.5,focus=(0,-.45,1),fstop=.15,shift=(0,.012)); return R
def put(R,w,i,p,rock=0.):
    L=12.5*(1-p)+rock; d=(math.cos(math.radians(YAW3)),math.sin(math.radians(YAW3))); W.place(R[w],X3[i]+d[0]*L,d[1]*L,YAW3,ROLL3[i]-math.degrees(L))
N3=72
@shot('ways')
def ways(a): # they roll in out of the blur and come to rest
    R=wayset(a)
    def pose(f):
        for i,w in enumerate(W.FACES):
            t=f/(N3-1)*1.62-.17*i; q=min(1,max(0,t/.80)); p=1-(1-q)**1.7; u=max(0,t-.74); put(R,w,i,p,.075*math.sin(u*17)*math.exp(-u*7.5) if u>0 else 0.)
    run(a,list(R.values()),pose,aspect=WAYASP)
def onecoin(i):
    def go(a): # the finger turns one of them, 40 positions
        R=wayset(a); w=W.FACES[i]; bpy.data.objects.remove(bpy.data.objects['back'+w]); G=mount(mats.movement(),R[w],a.geo+'move.npz'); G['glass'].parent.matrix_basis=Matrix.Rotation(math.radians(ROLL-SPIN),4,'Z')@Matrix.Rotation(math.pi,4,'Y'); beat(G,.3,rotor=.6,train=False) # the back of every coin is at work
        def pose(f):
            for j,v in enumerate(W.FACES): W.place(R[v],X3[j],0,YAW3+(f*9. if j==i else 0),ROLL3[j])
        c=.5+X3[i]/11.87; run(a,[R[w]],pose,aspect=WAYASP,crop=(c-.112,c+.140,0.,.76))
    return go
for i,w in enumerate(W.FACES): SHOTS['spin_'+w]=onecoin(i)
# ---------------------------------------------------------------- 4: a year of interest
N4=100
@shot('year')
def year(a): # 365 coins fall one after another, about four a frame
    reset(); M=materials(); C=Y.scene(M,a.geo); Q_,A=Y.layout(); r=math.radians(a.set.get('rot',203.)); c,s=math.cos(r),math.sin(r); Q_=Q_@np.array([[c,s],[-s,c]]); A=A+r
    sweep(mats.lacquer('table'),y=64,front=-120); world((.03,.07,.25),.28); window('key',(-56,40,40),(70,56),(0,0,0),15,panes=(3,2),bar=.022); silk('right',(54,20,34),(26,14),(0,0,0),k=9,fall=2.4); silk('top',(10,20,62),(60,50),(0,0,0),k=3.6,fall=1.8); silk('front',(-10,-60,40),(70,20),(0,-14,0),k=1.6,fall=.8); fl=mats.flat('dark',(.004,.008,.03),.9); quad('flag',(0,-150,30),(400,200),(0,0,1),fl)
    cam=camera((-10.5,-34.5,25.5),(-10.2,-1.6,0),lens=39,focus=(-1,-12.5,1),fstop=.044)
    run(a,C,lambda f:Y.pose(C,Q_,A,f/(N4-1)*366.),ev=lambda f:-.62)
# ---------------------------------------------------------------- 5: the wall
N5=14
def bolt(t): # fired by a spring: out in a blink, a hair too far, back
    return 1-math.exp(-t*7.2)*(math.cos(t*15.)+.30*math.sin(t*15.)) if t>0 else 0.
@shot('lock')
def lock(a): # all 24 at once; the page gives every sector its own moment
    reset(); M=materials(); PM=mats.props(); PM['bez']=mats.turned('bez2',(.72,.735,.76),.20,58.,amp=8.,sm=.022,tone=.16); root,rig,E=K.scene(M,PM,a.geo,mats.brushed('wallm',(.024,.041,.094),.32,64.,'x',.10,.72,sm=.035,big=3.,amp=6.,tone=.22)); world((.03,.07,.25),.20)
    silk('key',(-9,-9,11),(12,9),(0,0,0),k=20,fall=2.2,hot=(.55,.45)); silk('strip',(12,-7,1),(2.2,14),(0,0,0),k=16,fall=2.2); silk('low',(-3,-12,-9),(14,4),(0,0,0),k=3.2,fall=1.6); silk('graze',(-14,-1.6,2),(3,12),(0,0,0),k=18,fall=1.5); silk('ring',(0,-13,8),(16,3),(0,0,0),k=4.,fall=1.2)
    camera((1.35,-9.2,-.95),(0,0,0),lens=46.5,focus=(-.5,-.12,-.3),fstop=.20)
    run(a,E,lambda f:K.fire(E,[bolt(f/N5*1.05)]*24),ev=lambda f:-.45)
# ---------------------------------------------------------------- 6: the mascot bristles
N6=44
def spring(t,w=13.,z=5.2): return 1-math.exp(-z*t)*(math.cos(w*t)+z/w*math.sin(w*t)) if t>0 else 0.
# layers of quills hidden in the flat figure: (in plane, out of plane, length, thickness)
LAY=[(0.,0.,1.,1.),(9.,13.,.93,.55),(-9.,-13.,.93,.55),(4.5,-25.,.86,.50),(-4.5,25.,.86,.50),(13.,30.,.76,.42),(-13.,-30.,.76,.42)]
@shot('porc')
def porc(a):
    reset(); M=materials(); PM=mats.props(); PM['porc']=mats.brushed('pporc2',(.50,.49,.485),.10,150.,'y',5.,.62,film=32.2,sm=.05,amp=2.6,tone=.10); meta=json.load(open(a.geo+'set.json')); z=np.load(a.geo+'set.npz'); root=empty('p'); root.matrix_basis=Matrix.Rotation(math.radians(-24),4,'Z')@Matrix.Translation((0,0,-meta['low']*1.0+.002))@Matrix.Rotation(math.pi/2,4,'X')
    part=lambda k,par: mesh(k,z[k+'|v'],z[k+'|f'],z[k+'|n'],PM['porc'],par); part('body.porc',root); B=[]
    for i,b in enumerate(meta['blades']):
        me=None
        for k,(ip,op,ln,th) in enumerate(LAY):
            e=empty(f'b{i}{k}',(0,0,0),root); o=part(f'blade{i}.porc',e) if me is None else link(bpy.data.objects.new(f'bl{i}{k}',me)); me=o.data; o.parent=e; o.scale=(ln,ln,th); B.append((e,i,k,b))
    stage(M,cut=False,front=-90,bokeh=False,mix=dict(key=1.25,front=.8,right=.34)); K_=a.set; silk('over',(-9.3,-4.8,17.6),(9,6),(0,0,.7),k=K_.get('over',26.),fall=2.6,hot=(.4,.55)); silk('over2',(1.6,-14.4,14.),(9,4.5),(0,0,.7),k=K_.get('over2',26.),fall=2.6,hot=(.6,.5)); camera((-.35,-4.5,.58),(0,0,.74),lens=37,focus=(-.45,-.30,.80),fstop=.20,shift=(-.165,.03))
    def pose(f):
        t=f/(N6-1)*1.25
        for e,i,k,b in B: ip,op,ln,th=LAY[k]; A=spring(t-.040*i-.018*k); ang=math.atan2(b['ax'][1],b['ax'][0]); e.matrix_basis=Matrix.Translation((*b['C'],0))@Matrix.Rotation(ang+math.radians((i-3)*-3.0+ip)*A,4,'Z')@Matrix.Rotation(-math.radians(op)*A,4,'Y')
    run(a,[b[0] for b in B],pose)
# ---------------------------------------------------------------- 7: the coin goes in
N7=40
@shot('drop')
def drop(a):
    reset(); M=materials(); PM=mats.props(); PM['brushx']=mats.brushed('plate',(.74,.755,.78),.22,72.,'x',.12,.74,sm=.04,big=5.,amp=7.,tone=.20); ch=empty('chute'); load(a.geo+'set.npz',PM,ch,only=lambda k:k.startswith('chute.')); rig=empty('coin'); words(load(a.geo+'coin.npz',M,rig),M)
    v=np.array([(math.cos(q)*.89,math.sin(q)*.89,-.112) for q in np.arange(256)*2*np.pi/256]+[(0,0,-.112)]); mesh('back',v,np.array([(i,256,(i+1)%256) for i in range(256)]),None,M['pol'],rig)
    r=np.random.default_rng(9); P,N=dust.disc(r,500,.5,4.,.0); dust.dust('cd',P,N,.0022,M['dust'],5); P,N=dust.disc(r,90,0,.89,.0985); dust.dust('cd2',P,N,.0011,M['dust'],6,rig)
    G=stage(M,cut=False,front=-90,bokeh=False,mix=dict(key=1.25,front=.9,right=.4,top=1.1)); bpy.data.objects['sweep'].location=(0,3.,-1.7)
    camera((-2.3,-8.2,3.0),(0,0,.62),lens=45,focus=(-.30,-.30,.75),fstop=.17,shift=(-.18,.0)); TOP=.075
    def pose(f): # free fall, a knock on the lip, then down
        t=f/(N7-1)*.90; h0=3.7; g=26.; ti=math.sqrt(2*h0/g)
        if t<ti: z=h0-.5*g*t*t; roll=-30+27*(t/ti); lean=7.*(1-t/ti); y=0.
        else: u=t-ti; z=-(2.0*u+.5*24*u*u); roll=-3+5*math.sin(u*34)*math.exp(-u*13); lean=2.0*math.sin(u*41)*math.exp(-u*11)
        rig.matrix_basis=Matrix.Translation((0,0,TOP+1+z))@Matrix.Rotation(math.radians(lean),4,'X')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(roll),4,'Z')
    run(a,[rig],pose,aspect=620/1512)
# ---------------------------------------------------------------- 8: the page is a rack, the wheel runs along it
N8=40; PIT=2*math.pi/60
@shot('gear')
def gear(a):
    reset(); M=materials(); PM=mats.props(); PM['brushy']=mats.brushed('racky',(.74,.755,.78),.20,84.,'y',.12,.75,sm=.03,big=3.,amp=6.,tone=.20); root=empty('g'); root.matrix_basis=Matrix.Rotation(math.pi/2,4,'X'); w=empty('wheel',(0,0,0),root); load(a.geo+'props.npz',PM,w,only=lambda k:k.startswith('wheel.')); rk=empty('rack',(0,0,0),root)
    # the rack stands on the left side of the wheel, teeth towards it; one stretch is ten teeth, the period of the wheel
    for j in range(-3,4): e=empty(f'r{j}',(0,j*10*PIT,0),rk); load(a.geo+'set.npz',PM,e,only=lambda k:k.startswith('rack10.'),prefix=f'{j}_')
    stage(M,cut=False,front=-90,bokeh=False,mix=dict(key=1.2,front=.9,right=.5)); 
    bpy.data.objects['sweep'].location=(0,1.6,-3.4)
    camera((-1.35,-5.2,.55),(0,0,0),lens=43,focus=(-.98,-.10,0),fstop=.20,shift=(-.285,0))
    def pose(f): a_=f/N8*math.radians(60); w.matrix_basis=Matrix.Rotation(a_,4,"Z"); rk.matrix_basis=Matrix.Translation((-1.,0,0))@Matrix.Rotation(math.pi,4,'Z')@Matrix.Translation((0,((a_/PIT)%10+.042)*PIT,0))
    run(a,[w,rk],pose)
# ---------------------------------------------------------------- 9: clients on a drum
N9=60
@shot('drum')
def drum(a):
    reset(); M=materials(); PM=mats.props(); PM['brushx']=mats.brushed('drumx',(.66,.68,.72),.23,52.,'x',.11,.74,sm=.04,big=7.,amp=5.,tone=.16); r=empty('drum',(0,0,0)); load(a.geo+'set.npz',PM,r,only=lambda k:k.startswith('drum.')); world((.03,.07,.25),.18)
    silk('key',(-8,-11,12),(24,8),(0,0,0),k=13,fall=1.2); silk('low',(6,-14,-9),(26,3),(0,0,0),k=3.4,fall=1.2); silk('rim',(4,10,8),(26,3.4),(0,0,0),k=9,fall=1.2); silk('front',(-5,-24,1.2),(26,7),(0,0,0),k=5.2,fall=2.2,hot=(.62,.5)); quad('room',(0,40,0),(200,120),(0,0,0),emitter('room',lambda t,e:(setattr(e.inputs[0],'default_value',(.018,.085,.42,1)),setattr(e.inputs[1],'default_value',.05))),cam=True)
    camera((.6,-17.5,1.9),(0,0,.05),lens=46,focus=(0,-2.62,0),fstop=.12,shift=(0,.066))
    def pose(f): r.matrix_basis=Matrix.Rotation(f/N9*2*math.pi,4,'X')@Matrix.Rotation(math.pi/2,4,'X')
    run(a,[r],pose,ev=lambda f:-1.3,aspect=900/1512)
# ---------------------------------------------------------------- 10: the movement at night, a lamp in the hand
N10=54; ST=[(.196,-.112),(.330,-.318),(.182,-.436),(.014,-.468),(-.108,-.452),(-.305,-.385),(.043,.428),(.602,-.012)]
@shot('night')
def night(a):
    reset(); M=materials(); MM=mats.movement(); rig,G=coin2(M,MM,a.geo); beat(G,.3,train=False); G['glass'].parent.matrix_basis=Matrix.Rotation(math.pi,4,'Y'); rig.matrix_basis=Matrix.Translation((0,0,.13))@Matrix.Rotation(math.pi,4,'Y')
    mesh('floor',np.array([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],float),np.array([(0,1,2),(0,2,3)]),None,mats.brushed('nfloor',(.012,.020,.050),.30,240.,'x',.5,.6)); world((.02,.05,.20),.16)
    silk('rim',(-7,9,3.2),(9,3),(0,0,0),k=2.6,fall=1.5,col=(.35,.55,1.)); silk('sky',(3,9,8),(13,6),(0,0,0),k=1.15,fall=1.5,col=(.45,.62,1.)); r=np.random.default_rng(5)
    for i in range(26): az=math.radians(r.uniform(38,150)); d=r.uniform(16,30); q=r.uniform(.05,.17); c=(.45,.65,1.) if r.random()<.78 else (1.,.86,.7); m=emitter(f'b{i}',lambda t,e,c=c,k=r.uniform(1.5,9):(setattr(e.inputs[0],'default_value',(*c,1)),setattr(e.inputs[1],'default_value',k))); quad(f'b{i}',(d*math.cos(az),d*math.sin(az),r.uniform(.2,6)),(q,q),(0,0,.5),m,cam=True)
    # a round diffuser on a rail above the bridges
    n=48; q=np.arange(n)*2*np.pi/n; v=np.concatenate([np.stack([.15*np.cos(q),.15*np.sin(q),np.zeros(n)],1),[[0,0,0]]]); L=mesh('lamp',v,np.array([(n,(i+1)%n,i) for i in range(n)]),None,emitter('lamp',lambda t,e:(setattr(e.inputs[0],'default_value',(1.,.965,.92,1)),setattr(e.inputs[1],'default_value',78.)))); L.visible_camera=False
    camera((.02,-1.86,1.24),(.02,.03,.12),lens=33.5,focus=(-.02,-.16,.2),fstop=.27,shift=(-.175,.035))
    P=[(0,(-1.05,.10)),(.14,(-.62,-.10)),(.28,(-.305,-.30)),(.40,(-.06,-.40)),(.52,(.14,-.34)),(.64,(.30,-.20)),(.76,(.42,.05)),(.88,(.62,.10)),(1,(1.05,.28))]
    def pose(f): x,y=spline1(P,f/(N10-1)); L.matrix_basis=Matrix.Translation((x,y,.78))
    run(a,[],pose,ev=lambda f:-.25) if a.still else runlamp(a,L,pose)
def runlamp(a,L,pose): run(a,[L],pose,ev=lambda f:-.25)
# ---------------------------------------------------------------- 11: a coin rolling along the top of the pictures
N11=45
@shot('roll')
def roll(a):
    reset(); M=materials(); rig=coin(M,(0,0,1.),24,4.,src=a.geo+'coin.npz'); stage(M,cut=False,front=-90,bokeh=False,mix=dict(key=1.3,front=1.,right=.42,top=1.3)); silk('white',(0,-8,16),(26,12),(0,0,0),k=4.,fall=.6); camera((0,-11.5,1.25),(0,0,1.0),lens=140,focus=(-.2,-.35,1),fstop=.16); bpy.data.objects['sweep'].visible_camera=False; bpy.context.scene.render.film_transparent=True; bpy.context.scene['alpha']=1
    for n in ('td','tl'): bpy.data.objects[n].visible_camera=False
    def pose(f): rig.matrix_basis=Matrix.Translation((0,0,1))@Matrix.Rotation(math.radians(24),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(4-f*360/N11),4,'Z')
    run(a,[rig],pose,aspect=1.)
# ---------------------------------------------------------------- 12: it spins down and lies still
N12=96
def settle(t):
    """rolling ring of a dropped coin: tilt shrinks as a power of the time left while the contact point runs faster and faster; returns tilt, azimuth of the contact, own turn"""
    T=1.; u=max(1e-4,1-t/T); th=math.radians(56)*u**.62 if t<T else 0.; ph=2*math.pi*(5.4*(1-u**.62)/.62*.62+0.)*1.55; return th,ph,-ph*math.cos(th)
@shot('fin')
def fin(a):
    reset(); M=materials(); rig,G=coin2(M,mats.movement(),a.geo); beat(G,.3,rotor=.6,train=False); stage(M,cut=False,front=-90,bokeh=False,mix=dict(key=1.25,front=.7,right=.5,top=1.2)); camera((0,-6.4,3.1),(0,0,.42),lens=47,focus=(0,-.45,.35),fstop=.20,shift=(-.205,.030))
    def pose(f):
        th,ph,own=settle(f/(N12-1)*1.04)
        # contact at azimuth ph on a circle of radius cos(th); the coin leans towards the inside
        c=Vector((math.cos(ph),math.sin(ph),0)); R=Matrix.Rotation(ph,4,'Z')@Matrix.Rotation(-th if False else th,4,'Y')@Matrix.Rotation(own,4,'Z'); low=(Matrix.Rotation(ph,4,'Z')@Matrix.Rotation(th,4,'Y'))@Vector((1.,0,-.13)); cen=Vector((0,0,-low.z)); end=Matrix.Rotation(math.radians(-14),4,'Z'); rig.matrix_basis=Matrix.Translation(cen)@end@R
    run(a,[rig],pose)
# ---------------------------------------------------------------- 13: the name in steel, the light goes over it
N13=36
@shot('word')
def word(a):
    reset(); M=materials(); PM=mats.props(); PM['word']=mats.polished('wordp',(.70,.72,.76),.11,.5); root=empty('w'); root.matrix_basis=Matrix.Rotation(math.pi/2,4,'X'); load(a.geo+'word.npz',PM,root); mesh('back',np.array([(-60,-40,0),(60,-40,0),(60,40,0),(-60,40,0)],float),np.array([(0,1,2),(0,2,3)]),None,mats.brushed('nwall',(.010,.022,.075),.30,130.,'x',.30,.7,sm=.03,big=8.),root); world((.03,.07,.25),.10)
    silk('amb',(0,-20,14),(40,4),(0,0,0),k=1.0,fall=1.,col=(.5,.7,1.)); L=silk('lamp',(0,0,0),(1.5,6.),(0,0,1),k=30,fall=1.); L.visible_camera=False; camera((0,-24,.4),(0,0,0),lens=66,focus=(0,-.1,0),fstop=.10)
    def pose(f): x=-9+18*f/(N13-1); L.matrix_basis=look_matrix((x,-4.2,2.6),(x*.93,0,-.2))@Matrix.Rotation(math.pi,4,'Y')
    run(a,[L],pose,ev=lambda f:-.5,aspect=560/1512)
from hero_move import setz
if __name__=='__main__': a=cli(); SHOTS[a.shot](a)
