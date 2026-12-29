"""the slick right in front of the lens: its light only (white, soft gloss, sharp gloss), one picture per lamp. The page puts the skin on and turns it."""
import sys,os,time,json
if 'ARG' in globals(): SRC=os.path.expanduser('~/claude-blend/assets/re_fspin/film.py'); GPU=True; A=dict(ARG)
else: SRC=os.path.abspath('film.py'); GPU=False; A=dict(q.split('=') for q in sys.argv[1:] if '=' in q)
HERE=os.path.dirname(SRC); exec(compile(open(SRC).read(),'film.py','exec')); exec(compile(open(os.path.join(HERE,'set2.py')).read(),'set2.py','exec')); F=lambda k,d:float(A.get(k,d)); O=A.get('o','/tmp/dr')
S=int(F('s',64)); sc=reset(GPU,S); sc.cycles.max_bounces=4; sc.cycles.adaptive_threshold=.004; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.0,.0,.0,1)
D_=F('d',.66); f=F('f',1417.5); HX,HY=816,944; k=F('k',.5); W,H=int(HX*2*k),int(HY*2*k)
T=np.load(os.path.join(HERE,'tyre.npz')); nr=M('neutral'); nr.set(Base_Color=(.018,.0175,.017),Roughness=.5); sw=Sw(nr.m); ty=mesh('tyre',T['ov']*.001,T['of'],T['on'],nr)
c=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',c); sc.collection.objects.link(cam); sc.camera=cam; cam.location=(0,-D_,0); cam.rotation_euler=(math.pi/2,0,0); c.sensor_fit='HORIZONTAL'; c.sensor_width=36.; c.lens=36.*f/(2*HX); c.clip_start=.02
W_=(.93,.965,1.)
def el(a,r,x=0.): a=math.radians(a); return(x,-r*math.cos(a),r*math.sin(a))      # above the camera side by an angle
# W: a long strip high over the tread draws the crown; E: a wide soft box before it lights the words; R: red strip behind, the horizon; Q: red floor under it; K: from the side
grp(area('W1',el(F('wa',92),1.15),(1.5,.16),F('we',26),W_,(0,0,0),130.),'W')
grp(area('E1',el(F('ea',44),1.45),(1.7,.80),F('ee',46),W_,(0,0,0),150.),'E')
grp(area('R1',(0,.95,.95),(1.9,.16),F('re',34),RED,(0,0,.1),150.),'R'); grp(area('R2',(-1.05,.10,.35),(.16,1.2),F('r2',10),RED,(0,0,.05),140.),'R'); grp(area('R3',(1.05,.10,.35),(.16,1.2),F('r2',10),RED,(0,0,.05),140.),'R')
grp(area('Q1',el(-58,.95),(2.2,1.1),F('qe',22),RED,(0,0,0),160.),'Q')
grp(area('K1',(-1.0,-.95,.30),(.22,1.1),F('ke',12),(1.,.90,.78),(0,0,.05),140.),'K')
PV=campv(cam,W,H); json.dump(dict(pv=[list(r) for r in PV],plate=[-HX,-HY,HX,HY],D=D_,f=f),open(O+'_j.json','w'))
sc.world.lightgroup=''
sw.white(); passes(O+'_w.exr',W,H,S)
sw.gloss(.50); passes(O+'_g.exr',W,H,S)
sw.gloss(.20); passes(O+'_h.exr',W,H,S)
