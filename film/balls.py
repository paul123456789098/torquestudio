import numpy as np, os
try: import ctypes as C
except Exception: C=None
from bowl import R0,TR,RI,Z0,ROWS,SP,colx
R=.46
def pour(n,frames,fps,slow=1.,x0=0,w=4.,rate=60.,spread=.05,rest=.42,seed=3,v0=(0,-4.2,1.2),top=None,collide=1,birth=None,xs=None):
    L=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ballsim.so')); r=np.random.default_rng(seed); cx=np.array([colx(c) for c in range(-73,73)],'f'); top=ROWS if top is None else top
    I=np.zeros((n,7),'f'); I[:,0]=x0+r.normal(0,1,n)*w/2; I[:,1]=R0+(top-1.2)*TR+r.random(n)*.9; I[:,2]=Z0+top*RI+1.9+r.random(n)*1.2; I[:,3]=r.normal(0,.5,n)+v0[0]; I[:,4]=v0[1]*(.8+.4*r.random(n)); I[:,5]=v0[2]*r.random(n); I[:,6]=np.sort(r.random(n))*n/rate if birth is None else birth
    I[:,0]=I[:,0] if xs is None else xs; out=np.zeros((frames,n,4),'f'); ev=np.zeros((n*90,4),'f'); f=lambda a:a.ctypes.data_as(C.POINTER(C.c_float)); fl=C.c_float
    k=L.sim(n,f(I),frames,fl(fps),fl(slow),fl(R),ROWS,fl(R0),fl(TR),fl(RI),fl(Z0),fl(SP),len(cx),f(cx),fl(9.81),fl(rest),fl(spread),fl(0.),fl(0.),C.c_uint(seed),f(out),f(ev),len(ev),collide); return out,ev[:k]
if __name__=='__main__':
    import time; t=time.time(); o,e=pour(2400,14*60,60,rate=260,spread=.055); print(o.shape,len(e),round(time.time()-t,1),'s')
    tr=o[:,300]; k=tr[:,3]>0; 
    for s in(2,4,6,8,10,13): a=o[s*60]; on=a[:,3]>0; y=a[on,1]; print(s,'alive',on.sum(),'front row',round((y.min()-R0)/TR,1),'on slope',(y>R0).sum(),'x sd',round(a[on&(a[:,1]<R0),0].std() if (on&(a[:,1]<R0)).any() else 0,1),'max lift',round(float((a[on,2]-(Z0+(np.maximum(y,R0)-R0)/TR*RI)).max()),2))
