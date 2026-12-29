import sys,pickle,time,numpy as np; sys.path[:0]=['/home/claude/og/film/tex','/home/claude/og/film/geo']
from conc import *; from kit import polys
O='/home/claude/og/film/tex/out/'; import os; os.makedirs(O,exist_ok=True); Q=float(sys.argv[1]) if len(sys.argv)>1 else 1.; only=sys.argv[2:] 
def go(n,f,**k):
    if only and n not in only: return
    t=time.time(); q=f(); save(O+n,*q[:3],water=q[3] if len(q)>3 else None,**k); print(n,q[0].shape,'%.0fs'%(time.time()-t),flush=True)
def sills(g):
    out=[]
    for p in polys(g):
        c=np.array(p.exterior.coords); c=c if p.exterior.is_ccw else c[::-1]
        for a,b in zip(c[:-1],c[1:]):
            if b[0]-a[0]>.12 and abs(b[1]-a[1])<.35*(b[0]-a[0]): out.append((a[0]+15,b[0]+15,(a[1]+b[1])/2))
    return out
for m in ('tall',):
    g=pickle.load(open('/home/claude/og/film/geo/hero_%s.pkl'%m,'rb')); go('lw_'+m,lambda: concrete(30,17.4,270*Q,21,'panel',sills=sills(g),stain=1.1))
go('bw',lambda: concrete(46,17.4,215*Q,22,'board',stain=1.3)); go('fin',lambda: concrete(8,17.4,220*Q,23,'board',stain=1.2)); go('ceil',lambda: concrete(27.7,46,170*Q,24,'boardh',stain=.0,holes=.6)); go('g8',lambda: concrete(8,8,300*Q,25,'panel',stain=.5)); go('floor',lambda: floor(30,76,130*Q,26,puddle=.30))

go('sl',lambda: concrete(46,19,255*Q,31,'panel',stain=1.5)); go('rib',lambda: concrete(26,1.8,330*Q,32,'panel',pw=2.6,ph=1.8,lift=9,stain=.8,holes=1.2)); go('sf',lambda: floor(12,24,220*Q,33,puddle=.004,joint=6.)); go('sfw',lambda: floor(20,20,200*Q,34,puddle=.01,joint=0,damp=2.))
go('fa',lambda: concrete(72,31,150*Q,41,'panel',pw=2.4,ph=1.2,lift=7.2,stain=1.6,wear=1.2)); go('bk',lambda: concrete(32,12.6,270*Q,42,'panel',lift=6.1,stain=.35)); go('cf',lambda: floor(82,64,90*Q,43,puddle=.02,joint=7.))
