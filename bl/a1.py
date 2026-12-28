# Zone A1: roof terrace, canopy with the word cut out of it
from kit import *
from lmuv import kill
from shapely.geometry import box as sbox
from shapely.affinity import scale,translate
import pickle
W0,W1,H=-13.0,7.2,6.3
TXW=14.4; X0=-8.3; CAPD=2.15; D0=1.05; ZW=-5.0        # word on the plate: width, left end, depth of the letters, gap to the wall
CA=('cam',)
def mats(): return {k:M(k) for k in ('board','panel','floor','cut','steel')}
def build(with_plate=True):
    m=mats(); S=pickle.load(open(ROOT+'/letters.pkl','rb')); g,w=S['hero']; o=[]
    wall=box('a1_wall',W0,W1,0,H,ZW-.6,ZW,m['board'],.015); o.append(wall)
    fr=box('a1_canopy',W0,W1+1.4,H,H+.42,ZW-.6,0,m['panel']); cut(fr,box('c',X0-.5,X0+TXW+.5,H-.1,H+.6,ZW+D0-.35,ZW+D0+CAPD+.35)); chamfer(fr,.015); o.append(fr)
    fl=box('a1_floor',-19,24,-.05,0,-10.4,0,m['floor']); cut(fl,box('c',9.0,11.4,-1,1,-8.4,-6.0)); kill(fl,lambda c,n:n[1]<.5 or (c[2]<-5.05 and c[0]<W1 and False)); o.append(fl)
    sl=box('a1_cut',-19,24,-.45,0,-10.4,0,m['cut']); kill(sl,lambda c,n:n[2]<.5); o.append(sl)
    # steel edge of the tree pit and a low seat wall at the back of the terrace
    for a in ((9.0,9.015,-8.4,-6.0),(11.385,11.4,-8.4,-6.0),(9.0,11.4,-8.4,-8.385),(9.0,11.4,-6.015,-6.0)): o.append(box('a1_pit',a[0],a[1],-.25,.012,a[2],a[3],m['steel']))
    o.append(box('a1_seat',W1+1.9,24,0,.44,-10.4,-9.85,m['panel'],.012))
    for x in o:
        if x.name.startswith(('a1_wall','a1_canopy','a1_seat')): kill(x,lambda c,n:c[1]<.001 or n[2]<-.9 or n[0]<-.9)
    plate=None
    if with_plate:
        lt=translate(scale(g,TXW/w,CAPD,origin=(0,0)),X0,0); pl=sbox(X0-.5,-.35,X0+TXW+.5,CAPD+.35).difference(lt)
        plate=slab_poly('a1_plate',pl,0,1,lambda u,v,t:(u,H+.06*t,ZW+D0+(CAPD-v)),m['panel'])
    return o,plate
