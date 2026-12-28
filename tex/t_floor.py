# power-floated floor, 3.2 m tile, 2048 px, 1.5625 mm/px
from texlib import *
H=W=2048; mm=3200/2048; r=rng(3)
cl=pn(H,W,2.4,lo=1,hi=30,seed=1); c2=pn(H,W,1.8,lo=6,hi=200,seed=2); fine=pn(H,W,.3,lo=160,hi=1000,seed=3); mid=pn(H,W,1.2,lo=30,hi=420,seed=4)
wx=pn(H,W,2.6,lo=1,hi=14,seed=5)*30; wy=pn(H,W,2.6,lo=1,hi=14,seed=6)*30; marb=warp(pn(H,W,2.0,lo=2,hi=80,seed=7),wx,wy)
sw=np.zeros((H,W),np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)          # trowel arcs
for _ in range(60):
    cx,cy=r.uniform(0,W),r.uniform(0,H); R=r.uniform(260,520)
    dx=(xx-cx+W/2)%W-W/2; dy=(yy-cy+H/2)%H-H/2; d=np.sqrt(dx*dx+dy*dy); a=np.arctan2(dy,dx); a0=r.uniform(-3.1,3.1); da=np.abs((a-a0+np.pi)%(2*np.pi)-np.pi)
    sw+=np.exp(-((d-R)/r.uniform(10,26))**2)*ss(1.3,.2,da)*r.uniform(-1,1)
agg=pn(H,W,.2,lo=90,hi=420,seed=8); sp=ss(1.6,2.6,agg); sp2=ss(1.7,2.8,-agg)
hgt=.06*cl+.05*mid+.03*fine+.05*sw; dens=np.clip(.2+.3*pn(H,W,2.4,lo=1,hi=9,seed=21),0,1); P=pits(H,W,mm,2600,1.4,8,22,2.8,dens); hgt-=P*.6
cr=np.abs(warp(pn(H,W,2.1,lo=2,hi=26,seed=31),wx,wy)); crack=np.exp(-(cr/.0045)**2)*ss(.55,1.3,pn(H,W,2.6,lo=1,hi=5,seed=32)); hgt-=crack*.5
drip=ss(1.5,2.6,pn(H,W,2.0,lo=8,hi=60,seed=33)); ring=np.exp(-((pn(H,W,2.2,lo=6,hi=40,seed=34)-1.5)/.06)**2)
v=1+.060*cl+.035*c2+.045*marb+.030*sw+.014*fine+.05*sp-.07*sp2-.42*crack-.08*drip-.05*ring
base=np.array([.372,.360,.340],np.float32); alb=base[None,None]*np.clip(v,.3,1.6)[...,None]; warm=np.tanh(cl*.5); alb*=np.dstack([1+.012*warm,1+.003*warm,1-.026*warm])
cav=cavity(hgt,mm); alb*=(.4+.6*cav)[...,None]
rough=np.clip(.40+.05*marb-.045*cl+.03*sw+.10*drip+.03*fine*.4+.25*crack+.16*(1-cav),.22,1)
n=normal(hgt,mm,.8); save_rgb('floor_a.png',alb); save_nr('floor_n.png',n,rough,cav)
cv2.imwrite('floor_h.png',((hgt+7)/11*65535).clip(0,65535).astype(np.uint16)); cv2.imwrite('floor_prev.jpg',cv2.cvtColor(preview(alb,n,rough,size=2048),cv2.COLOR_RGB2BGR),[1,88]); print('floor',alb.mean((0,1)))
