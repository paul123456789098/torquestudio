import sys,os; sys.path.insert(0,os.environ.get('OG_ROOT') or os.path.expanduser('~/claude-blend/assets/re_obragris'))
import importlib, kit; importlib.reload(kit); from kit import *
import pickle
reset(); gpu(96)
board=mat('board','board'); panel=mat('panel','panel'); floor=mat('floor','floor'); cutm=mat('cut','cut')
S=pickle.load(open(ROOT+'/letters.pkl','rb'))
W0,W1=-13.0,7.2; H=6.3
wall=box('wall',W0,W1,0,H,-5.6,-5.0,board,.015)
# canopy: a frame with a thin plate where the letters are
from shapely.geometry import box as sbox
g,w=S['hero']; capd=2.15; txw=14.4; sx=txw/w; x0=-8.3; d0=1.05       # letter tops 1.05 m from the wall
from shapely.affinity import scale,translate
lt=translate(scale(g,sx,capd,origin=(0,0)),x0,0)
plate=sbox(x0-.5,-.35,x0+txw+.5,capd+.35).difference(lt)
def xf(u,v,t): return (u, H+.06*t, -5.0+d0+(capd-v))     # v up the letter = toward the wall
slab_poly('plate',plate,0,1,xf,panel)
fr=box('canopy',W0,W1+1.4,H,H+.42,-5.6,0,panel); cut(fr,box('c',x0-.5,x0+txw+.5,H-.1,H+.6,-5.0+d0-.35,-5.0+d0+capd+.35)); chamfer(fr,.015)
box('floor',-30,30,-.02,0,-14,0,floor); box('slab',-30,30,-.45,-.021,-14,0,cutm)
box('parapet',W1+.6,30,0,.45,-9.6,-9.2,panel,.015)
sea=mat('sea',color=(.012,.05,.095),rough=.12); mesh('sea',[(-6000,-40,-14),(6000,-40,-14),(6000,-40,-9000),(-6000,-40,-9000)],[(0,1,2,3)],sea)
AZ,EL=float(os.environ.get('AZ',4)),float(os.environ.get('EL',60)); sun(AZ,EL,float(os.environ.get('SP',7)),(1,.87,.70)); sky(AZ,EL,float(os.environ.get('SK',.085)))
D=7.6; fov=2*math.degrees(math.atan(3.8/D)); camera((0,1.84,D),(0,1.84,0),fov,shift_y=(.68-.5))
render(os.environ.get('NAME','hero_poc'),int(os.environ.get('PCT',60)),int(os.environ.get('SPP',96)),exposure=float(os.environ.get('EXPO',-.3)))
