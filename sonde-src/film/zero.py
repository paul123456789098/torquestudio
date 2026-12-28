# CAUSE: the camera lies on the floor of the aisle. The orange zero has just fallen off the ledger plate
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUN0=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/trace.py').read(),'trace','exec'),g_)
import json
def drop(seed=0):
    """rigid body fall of the digit, 240 steps a second -> list of 4x4 (BU), 120 fps"""
    f=HERE+'/sim/zero.json'
    if os.path.exists(f): return [Matrix(m) for m in json.load(open(f))]
def zero_scene(slide=1.):
    P,L,B=build2(g_.get('LITE',0),slide); night(L=L,**g_.get('NIGHT',{})); al=hall.alarm(P,(60000,-9000),g_.get('AL',42.)); group('alarm',[l for _,l in al]); racks.WAVE['k'].outputs[0].default_value=g_.get('GLOW',7.); racks.WAVE['a'].outputs[0].default_value=-1e6
    B['ledger-db'][-1].hide_render=True                      # the zero is gone from the plate
    surf('orangeh',(.86,.105,.012),.27,smudge=.05,scr=.30,dust=.10,finger=.22,tile=120,orange=.25,coat=.25)
    z=rack.digit('0',HERE+'/SGX.ttf'); z.data=z.data.copy(); z.data.materials.clear(); z.data.materials.append(MATS['orangeh']); z.name='zero'; bb=[Vector(v) for v in z.bound_box]; c=sum(bb,Vector())/8; z.data.transform(Matrix.Translation(-c)); return z
O0=Vector((-960,5790,0))
def coil_near():
    """the coil it comes to rest against"""
    rnd=random.Random(12); G=Group('coiln')
    for k in range(8):
        r=152+rnd.uniform(-7,5); ph=rnd.random()*6; q=rnd.uniform(-2,2); G.add(tube([(30+math.cos(a)*r+2*math.sin(3*a+ph),196+math.sin(a)*r+2*math.cos(2*a+ph),max(5.2,4.6+k*9.4+(q*math.sin(a+ph)*1.6 if k else 0))) for a in [2*math.pi*i/96 for i in range(96)]],5.4,14,True),'cblack')
    G.add(tube(racks.cat([(176,150,8),(215,90,6),(330,30,6),(560,10,6),(900,60,6)],20),5.4,14),'cblack')
    for k in range(5): r=140+rnd.uniform(-6,6); G.add(tube([(30+math.cos(a)*r,196+math.sin(a)*r,5.2+k*9.4+4) for a in [2*math.pi*i/64 for i in range(64)]],5.4,10,True),'cblack')
    for a in(.5,2.7,4.6): G.add(tube([(30+math.cos(a)*(152+13*math.cos(t)),196+math.sin(a)*(152+13*math.cos(t)),39+42*math.sin(t)) for t in [2*math.pi*i/20 for i in range(20)]],1.6,8,True),'cwhite')
    o=G.build(angle=80); o.location=O0*U; return o
if RUN0:
    z=zero_scene(); coil_near(); M=drop(); fr=g_.get('FR',104); z.matrix_world=Matrix.Translation(O0*U)@M[fr]; ky=[area(O0+Vector((-420,-330,520)),O0+Vector((0,20,20)),(300,300),g_.get('KEY',80.),(1.,.80,.62)),area(O0+Vector((260,520,260)),O0+Vector((0,20,20)),(160,260),g_.get('RIM',16.),(.55,.74,1.))]; group('key',ky)
    A=dict(x=-1002,y=5512,z=42,mm=50,f=4.,shift=(-.15,.035),look=(-1002,5800,42)); A.update(g_.get('CAM',{})); o=camera(**A); o.data.dof.focus_distance=(O0+Vector((-20,18,20)))[1]*U-o.location.y
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    def pose(t):
        t=max(0,min(len(M)-1.001,t)); i=int(t); f=t-i; a,b=M[i],M[i+1]; q=a.to_quaternion().slerp(b.to_quaternion(),f); z.matrix_world=Matrix.Translation(O0*U+a.translation.lerp(b.translation,f))@q.to_matrix().to_4x4()
    FR=[8]+[24+k for k in range(39)]+[63+2*k for k in range(21)]
    if g_.get('CLIP'):
        ok=clip(out+TAG,FR if not g_.get('ONLY') else [FR[i] for i in g_['ONLY']],pose,(.56,.93,.0,1.),W_,H_,S_,[z],dt=1.,t_end=g_.get('T_END',0),**g_.get('SH',{}))
        if ok is False: raise SystemError('PAUSED')
    elif g_.get('PLATE'): pose(104); expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))
