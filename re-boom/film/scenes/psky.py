# the wide shot: the square by the river, the word small in the middle, the whole sky free for fireworks
import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sign import *
import fx
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
W=int(a.get('w',756));H=int(a.get('h',round(W*827/1512)));SPP=int(a.get('spp',32));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/psky.exr');ENV=a.get('env','env8b.hdr')
reset();red=paint();ins=paint('inside',((.28,.0038,.0165,1),(.48,.010,.040,1)),.7,1.6);side=paint('side',((.020,.013,.050,1),(.040,.024,.090,1)),1.25,1.5);st=steel();gd=gold();wh=whitep();pu=puddle();asp=asphalt();wire=filament('wire',2500,150)
PU=[(.1,-3.6,2.6,2.4,.10),(-5.,-3.6,2.6,.8,.08),(5.4,-3.9,2.4,.9,.08),(-3.6,2.8,3.2,.8,.07),(4.2,3.4,3.6,1.,.08),(0.,7.,6.,1.6,.08),(-9.,-.5,3.,1.,.08),(9.,.2,3.,1.1,.08)]
ground(x0=-9.,x1=9.,y0=-9.5,y1=5.,step=F('step',.022),mat=asp,wat=pu,pud=PU)
GZ=.030
# the tall word: two rows on a steel frame, as on the first screen of a phone
from machine import tube
SL=1.14;ZT=1.33
for i,(k,x,y,z,ry,sc_) in enumerate((('B',-1.12,.30,ZT,.02,SL),('O',-.17,.32,ZT+.012,-.02,SL),('M',.05,.10,GZ-.004,-.05,1.14))): sign_letter(k,(side,ins,wire),(x,y,z),ry,s=sc_,seed=i+3,group='lamps',lamp=F('lamp',.42),dead={'B':(20,),'O':(),'M':(9,)}[k])
ds=steel('dark',.55)
for n_,pts_,r_ in(('p1',[(-.86,.44,.0),(-.86,.44,2.44)],.026),('p2',[(.66,.44,.0),(.66,.44,2.44)],.026),('h1',[(-1.24,.38,1.265),(1.12,.38,1.265)],.030),('h2',[(-1.24,.52,1.265),(1.12,.52,1.265)],.022),('h3',[(-.86,.44,2.42),(.66,.44,2.42)],.020),('d1',[(-.86,.44,.10),(.66,.44,1.22)],.014),('d2',[(.66,.44,.10),(-.86,.44,1.22)],.014)): tube(n_,pts_,r_,ds,False)
bm={0:st,1:red,2:gd,3:gd,4:wh};bomb(bm,(-.62,-.30,.615+GZ-.006),rot=(.06,-.10,-.10),R=.615)
world(TEX+ENV,F('env_k',.60),rot=F('rot',-2.545),seen=F('seen',.8));bpy.context.scene.world.lightgroup='env'
# fireworks light the square from five places in the sky, white; the page paints them
FW=[(-6.,22.,12.),(-2.5,26.,19.),(.8,24.,14.),(3.8,25.,20.),(6.5,22.,12.5)]
for i,p in enumerate(FW): q=point(p,(1.,1.,1.),F('fw',5200.),1.3,'fw%d'%i,'fw%d'%i)
CAM=Vector((F('cx',.06),F('cy',-12.6),F('cz',.66)));OV=F('over',1.);FV=2*math.degrees(math.atan(math.tan(math.radians(F('fov',47.)/2))*OV));TO=(.06,0,F('aim',4.25))
camera(CAM,TO,FV,W,H,focus=12.4,ap=F('ap',.018),ratio=1.2)
import json;json.dump({'at':list(CAM),'to':list(TO),'fov':FV,'focus':12.4,'ap':F('ap',.018),'fw':FW,'over':OV},open(OUT[:-4]+'.json','w'))
GR=['env','lamps']+['fw%d'%i for i in range(5)] if a.get('lg')=='1' else None
print('built',round(time.time()-T0,1),'s',flush=True);render(OUT,SPP,DEV,groups=GR,dn=a.get('dn','1')=='1',thr=F('thr',.02));print('done',round(time.time()-T0,1),'s')
