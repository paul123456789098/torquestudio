import os,sys; sys.path.insert(0,'/home/claude/og/bl'); os.environ.setdefault('OG_ROOT','/home/claude/og/bl'); os.environ.setdefault('OG_OUT','/home/claude/og/out')
from kit import *; from bake import *; from lmuv import *; import a1, olive, pack
RES=2048; reset(); objs,plate=a1.build(); X=[]
X.append(mesh('sea',[(-6000,-42,-60),(6000,-42,-60),(6000,-42,-9000),(-6000,-42,-9000)],[(0,1,2,3)],M('sea')))
X.append(mesh('hill',[(-60,-.46,-10.4),(60,-.46,-10.4),(60,-42,-60),(-60,-42,-60)],[(0,1,2,3)],M('hill')))
t=olive.make(4); TX,TZ,TS=10.2,-7.2,1.18; tf=lambda v:(TX+v[0]*TS,-.12+v[1]*TS,TZ+v[2]*TS)
X.append(mesh('tr',[tf(v) for v in t.v],t.f,M('bark'),True)); lv=[];lf=[]
for p,d,n,L,fl in t.leaf:
    b=np.cross(d,n)*L*.145; i=len(lv); m=p+d*L*.45; lv+=[p,m+b+n*L*.03,p+d*L,m-b+n*L*.03]; lf+=[(i,i+1,i+2),(i,i+2,i+3)]
X.append(mesh('lf',[tf(v) for v in lv],lf,M('leaf')))
X.append(mesh('soil',[(9,-.12,-8.4),(11.4,-.12,-8.4),(11.4,-.12,-6),(9,-.12,-6)],[(0,1,2,3)],M('soil')))
o=join('A1',objs); lm_unwrap(o,RES); export('a1',o); lm_unwrap(plate,256); export('a1_plate',plate)
K=[(-14,38),(5,60),(14,72)]; cam=dict(eye=(0,1.84,7.6),look=(0,1.84,0),fov=53.13,shift=.18)
os.makedirs(ROOT+'/geo',exist_ok=True)
pack.dump(ROOT+'/geo/a1.npz',[o,plate]+X,dict(bake='A1',res=RES,keys=K,light=dict(power=7.0,color=(1,.87,.70),sky=.085),refs=[dict(az=a,el=e,**cam) for a,e in K]))
