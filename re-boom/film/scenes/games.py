import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from machine import *
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d))
W=int(a.get('w',756));H=int(a.get('h',round(W*827/1512)));SPP=int(a.get('spp',32));DEV=a.get('dev','CPU');OUT=a.get('out',HERE+'out/games.exr');STEP=F('step',.011);ENV=a.get('env','env8.hdr')
reset();wa=water();pu=puddle();asp=asphalt();mt=kit();C='/home/claude/work/boom/assets/covers/'
PU=[(.2,-1.75,2.9,.62,.085),(-3.2,-1.1,1.0,.4,.06),(3.8,-.9,1.1,.45,.07),(-1.2,3.2,2.4,.8,.07)]
rg=np.random.default_rng(4);ground(x0=-6.5,x1=6.5,y0=-6.2,y1=3.,step=STEP,mat=asp,wat=pu,pud=PU,rings=[(rg.uniform(-2.,2.8),rg.uniform(-2.6,-1.2),.03+.40*rg.random()**1.5,.0016*(.5+rg.random())) for _ in range(30)])
mt['body']=scanpaint('body','paint_red.jpg' if a.get('red','1')=='1' else 'paint_violet.jpg');machine(mt,(0,0,.0),lamps=F('lamp',.30),covers=[C+'vampires.png',C+'goldline.png',C+'express.png'] if a.get('art','1')=='1' else None,reels=('art',None));arm(mt)
world(TEX+ENV,F('env_k',.66),rot=F('rot',-2.545),seen=F('seen',.56))
area((-2.4,4.2,5.2),(0,0,1.),4.2,1.4,(.62,.50,1.),F('top',3.6),'top','top');area((-6.6,-2.6,1.8),(-.6,0,1.),.5,3.0,(1.,.13,.18),F('nl',7.),'neonL','left');area((6.8,-2.2,2.2),(.8,0,1.),.5,3.2,(.36,.20,1.),F('nr',9.),'neonR','right');area((-3.4,-6.0,4.6),(.0,-.0,1.3),3.4,1.8,(.80,.72,1.),F('key',3.2),'key','top');area((-2.2,-3.0,6.2),(0,0,1.6),5.5,.7,(1.,.93,.88),F('strip',2.6),'chr','top');area((3.9,-4.6,3.4),(2.9,0.3,1.8),1.0,1.0,(1.,.55,.50),F('armk',3.),'armk','top')
CAM=Vector((F('cx',.0),F('cy',-8.2),F('cz',.95)));FV=2*math.degrees(math.atan(F('hh',1.96)/8.2*F('over',1.)*(1 if W/H>1.6 else (H/W)*1.828)))
camera(CAM,(0,0,F('aim',1.36)),FV,W,H,focus=F('focus',-CAM.y-.0),ap=F('ap',.075),ratio=1.3)
OV=F('over',1.);import json;json.dump({'at':list(CAM),'to':[0,0,F('aim',1.36)],'fov':FV,'focus':F('focus',-CAM.y-.0),'ap':F('ap',.075),'over':OV,'win':[list(w) for w in WIN]},open(OUT[:-4]+'.json','w'))
GR=['env','left','right','sign','run0','run1','run2','reelC','reelL','reelR'] if a.get('lg')=='1' else None
if GR: bpy.context.scene.world.lightgroup='env'
for o in bpy.data.objects:
    if o.lightgroup=='top': o.lightgroup='env'
if a.get('armg')=='0': bpy.data.objects['armk'].visible_glossy=False
print('built',round(time.time()-T0,1),'s',flush=True);b=[float(v) for v in a['border'].split(',')] if 'border' in a else None
render(OUT,SPP,DEV,border=b,groups=GR,dn=a.get('dn','1')=='1',thr=F('thr',.02));print('done',round(time.time()-T0,1),'s')
