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
    rig,G,cam=coinset(a); cam_at(cam,0.); beat(G,.3,rotor=math.radians(ROLL),train=False); N=120
    def pose(f): rig.matrix_basis=Matrix.Translation((0,0,1))@Matrix.Rotation(math.radians(YAW+f*360/N),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(math.radians(SPIN),4,'Z')
    run(a,[rig],pose,crop=(.33,.98,0,1))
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
def beatloop(a): # one full swing of the balance
    rig,G,cam=endpose(a); NB=24
    def pose(f): beat(G,.3+f*2/NB,rotor=0.,train=False)
    pose(0); objs=[G['balance'],G['w_escape'],G['pallet']]; run(a,objs,pose,ev=lambda f:spline1(PATH['ev'],1.),crop=(.45,1.,0.,.60))
# ---------------------------------------------------------------- 3: four currencies
X3=[(i-1.5)*2.75 for i in range(4)]; YAW3=22.; ROLL3=[-3,4,-5,2]; WAYASP=800/1512
def wayset(a):
    reset(); M=materials(); F=mats.faces(); R=W.coins(M,F,a.geo,None); stage(M,cut=False,front=-90,bokeh=False,mix=dict(key=1.2,right=.30,front=.75,top=.9)); silk('fill',(0,-16,15),(30,7),(0,-4,0),k=1.5,fall=.8); camera((0,-15,2.05),(0,0,.72),lens=45.5,focus=(0,-.45,1),fstop=.15,shift=(0,.012)); return R
def put(R,w,i,p,rock=0.):
    L=12.5*(1-p)+rock; d=(math.cos(math.radians(YAW3)),math.sin(math.radians(YAW3))); W.place(R[w],X3[i]+d[0]*L,d[1]*L,YAW3,ROLL3[i]-math.degrees(L))
N3=60
@shot('ways')
def ways(a): # they roll in out of the blur and come to rest
    R=wayset(a)
    def pose(f):
        for i,w in enumerate(W.FACES):
            t=f/(N3-1)*1.62-.17*i; q=min(1,max(0,t/.80)); p=1-(1-q)**2.5; u=max(0,t-.74); put(R,w,i,p,.075*math.sin(u*17)*math.exp(-u*7.5) if u>0 else 0.)
    run(a,list(R.values()),pose,aspect=WAYASP)
def onecoin(i):
    def go(a): # the finger turns one of them, 60 positions
        R=wayset(a); w=W.FACES[i]
        def pose(f):
            for j,v in enumerate(W.FACES): W.place(R[v],X3[j],0,YAW3+(f*6. if j==i else 0),ROLL3[j])
        c=.5+X3[i]/11.87; run(a,[R[w]],pose,aspect=WAYASP,crop=(c-.112,c+.112,.20,.78))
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
    reset(); M=materials(); PM=mats.props(); root,rig,E=K.scene(M,PM,a.geo,mats.brushed('wallm',(.030,.050,.115),.34,300.,'x',.5,.7)); world((.03,.07,.25),.20)
    silk('key',(-9,-9,11),(12,9),(0,0,0),k=20,fall=2.2,hot=(.55,.45)); silk('strip',(12,-7,1),(2.2,14),(0,0,0),k=16,fall=2.2); silk('low',(-3,-12,-9),(14,4),(0,0,0),k=3.2,fall=1.6); silk('graze',(-14,-1.6,2),(3,12),(0,0,0),k=18,fall=1.5); silk('ring',(0,-13,8),(16,3),(0,0,0),k=4.,fall=1.2)
    camera((1.35,-9.2,-.95),(0,0,0),lens=46.5,focus=(-.5,-.12,-.3),fstop=.20)
    run(a,E,lambda f:K.fire(E,[bolt(f/N5*1.05)]*24),ev=lambda f:-.45)
from hero_move import setz
if __name__=='__main__': a=cli(); SHOTS[a.shot](a)
