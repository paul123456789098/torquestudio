import sys,os; sys.path.insert(0,os.environ.get('OG_ROOT') or os.path.expanduser('~/claude-blend/assets/re_obragris'))
import importlib, kit, bake, lmuv, a1, olive
for x in (kit,bake,lmuv,a1,olive): importlib.reload(x)
from kit import *; from bake import *; from lmuv import *
Q=float(os.environ.get('Q','1')); RES=int(os.environ.get('RES','2048')); WHAT=os.environ.get('WHAT','geo,ref,bake')
reset(); gpu(64); objs,plate=a1.build()
sea=mat('sea',color=(.010,.045,.09),rough=.15); mesh('sea',[(-6000,-42,-60),(6000,-42,-60),(6000,-42,-9000),(-6000,-42,-9000)],[(0,1,2,3)],sea)
hill=mat('hill',color=(.16,.15,.11),rough=1); mesh('hill',[(-60,-.46,-10.4),(60,-.46,-10.4),(60,-42,-60),(-60,-42,-60)],[(0,1,2,3)],hill)
t=olive.make(4); bark=mat('bark',color=(.20,.17,.14),rough=.9); leaf=mat('leaf',color=(.085,.11,.055),rough=.45); TX,TZ,TS=10.2,-7.2,1.18
mesh('tr',[(TX+v[0]*TS,-.12+v[1]*TS,TZ+v[2]*TS) for v in t.v],t.f,bark,True); lv=[];lf=[]
for p,d,n,L,fl in t.leaf:
    b=np.cross(d,n)*L*.145; i=len(lv); m=p+d*L*.45; lv+=[p,m+b+n*L*.03,p+d*L,m-b+n*L*.03]; lf+=[(i,i+1,i+2),(i,i+2,i+3)]
mesh('lf',[(TX+v[0]*TS,-.12+v[1]*TS,TZ+v[2]*TS) for v in lv],lf,leaf)
soil=mat('soil',color=(.13,.10,.075),rough=1); mesh('soil',[(9,-.12,-8.4),(11.4,-.12,-8.4),(11.4,-.12,-6),(9,-.12,-6)],[(0,1,2,3)],soil)
SUNC=(1,.87,.70); SUNP=7.0; SKY=.085; KEYS=[(-14,38),(5,60),(14,72)]
if 'ref' in WHAT:
    for i,(az,el) in enumerate(KEYS):
        s=sun(az,el,SUNP,SUNC); sky(az,el,SKY); camera((0,1.84,7.6),(0,1.84,0),53.13,shift_y=.18); render(f'a1_ref{i}',int(100*min(1,Q*1.0)) if Q>=1 else 40,int(160*Q),exposure=.8,fmt='PNG'); bpy.data.objects.remove(s,do_unlink=True)
o=join('A1',objs); lm_unwrap(o,RES); export('a1',o)
lm_unwrap(plate,256); export('a1_plate',plate)
if 'bake' in WHAT: bake_zone('a1',o,RES,KEYS,SUNP,SUNC,SKY,spp=(int(512*Q),int(384*Q)))
