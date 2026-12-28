# board-marked concrete: 16 vertical boards of 128 mm, 1 mm per pixel, 2048 x 2048
from texlib import *
H=W=2048; mm=1.0; NB=16; BW=W//NB
r=rng(7); y=np.arange(H,dtype=np.float32); hgt=np.zeros((H,W),np.float32); tone=np.zeros((H,W),np.float32); ring_all=np.zeros((H,W),np.float32); knot_all=np.zeros((H,W),np.float32)
fine=pn(H,W,0.6,lo=60,hi=700,seed=1); fib=pn(H,W,1.0,lo=30,hi=900,seed=2,ax=.10,ay=1.6)   # long fibres along y
T=2*np.pi*y/H
for b in range(NB):
    x0=b*BW; xs=(np.arange(BW)+.5)
    d0=r.uniform(6,70); pith=r.uniform(-.3,1.3)*BW
    px=pith+r.uniform(3,14)*np.sin(T+r.uniform(0,6.28))+r.uniform(1,5)*np.sin(3*T+r.uniform(0,6.28))
    dep=d0+r.uniform(.3,1.0)*d0*np.sin(T+r.uniform(0,6.28))+r.uniform(0,9)*np.sin(2*T+r.uniform(0,6.28))
    X=xs[None,:]-px[:,None]; R=np.sqrt(X*X+dep[:,None]**2)
    kn=np.zeros((H,BW),np.float32); kd=np.zeros((H,BW),np.float32)
    for _ in range(r.integers(0,3)):
        kx,ky=r.uniform(.12,.88)*BW,r.uniform(0,H); kr=r.uniform(5,15)
        dy=(y[:,None]-ky+H/2)%H-H/2; q=np.sqrt(((xs[None,:]-kx)/kr)**2+(dy/(kr*1.25))**2)
        R+=kr*2.6*np.exp(-(q/2.1)**2)*np.sign(xs[None,:]-kx+.01)*.0+kr*1.9*np.exp(-(q/2.3)**2)
        q2=q*(1+.10*np.sin(3*np.arctan2(dy,xs[None,:]-kx)+ky)); kn=np.maximum(kn,ss(1.25,.55,q2)); kd=np.maximum(kd,np.exp(-((q2-1.02)/.22)**2)*np.clip(.35+.65*np.sin(np.arctan2(dy,xs[None,:]-kx)*1.0+kx),0,1))
    sp=r.uniform(3.2,7.5); wob=pn(H,BW*1,2.2,lo=1,hi=40,seed=100+b,ax=.6,ay=1.0)*1.6
    ph=(R+wob)/sp; fr=ph-np.floor(ph); prof=np.where(fr<.72,fr/.72,(1-fr)/.28); prof=prof**1.6       # soft early wood, hard late wood line
    amp=r.uniform(.16,.46)*(1 if r.random()>.2 else .35)
    hb=-prof*amp*(1-.6*kn)-kd*.22+kn*.10
    if r.random()<.4:                                                            # band-saw marks
        hb+=.05*np.sin((y[:,None]+xs[None,:]*r.uniform(-.25,.25))*2*np.pi/r.uniform(4,7))*(.5+.5*pn(H,BW,1.5,lo=1,hi=12,seed=300+b))
    cup=r.uniform(-.35,.35)*(((xs-BW/2)/(BW/2))**2)[None,:]
    hgt[:,x0:x0+BW]=hb+cup+r.uniform(-1.3,1.3)
    ring_all[:,x0:x0+BW]=prof; knot_all[:,x0:x0+BW]=np.maximum(kn*.8,kd)
    tone[:,x0:x0+BW]=r.uniform(-1,1)*.085+.035*np.sin(T+r.uniform(0,6.28))[:,None]+r.uniform(-.04,.04)*(xs/BW)[None,:]
hgt=blur(hgt,.7); hgt+=fib*.070+fine*.045
# fins of paste where two boards met: broken, uneven
xx=np.arange(W,dtype=np.float32)[None,:].repeat(H,0); jx=pn(H,W,2.4,lo=1,hi=60,seed=9,ax=9.0)*1.1
dj=((xx+jx+BW/2)%BW)-BW/2; k=pn(H,W,1.6,lo=2,hi=90,seed=11,ax=12.0); kj=np.zeros((H,W),np.float32)
bid=(np.floor((xx+BW/2)/BW)%NB).astype(int); on=np.array([r.uniform(.0,1.0) for _ in range(NB)],np.float32)[bid]
strength=np.clip(.55+.5*k,0,1.6)*ss(.25,.6,on)
fin=np.exp(-(dj/1.25)**2)*strength*1.25; groove=np.exp(-(dj/1.6)**2)*ss(.6,.2,on)*.9*np.clip(.7+.4*k,0,1.5)
hgt+=fin-groove
dens=np.clip(.35+.35*pn(H,W,2.4,lo=1,hi=10,seed=21),0,1); P=np.maximum(pits(H,W,mm,11000,.9,9.0,22,2.7,dens),pits(H,W,mm,260,4,13,23,2.6,dens,1.4)); hgt-=P
big=pn(H,W,2.6,lo=1,hi=12,seed=31); mid=pn(H,W,2.0,lo=6,hi=90,seed=32); strk=pn(H,W,2.0,lo=2,hi=260,seed=33,ax=1.0,ay=.06)
stain=ss(.6,2.4,pn(H,W,2.2,lo=1,hi=26,seed=34))
base=np.array([.418,.404,.382],np.float32)
v=1+tone*1.15+.055*big+.040*mid+.036*strk+.030*(ring_all-.5)*-1+.012*fine
v*=1-.16*stain; v*=1-.17*np.exp(-(dj/3.2)**2)*np.clip(.6+.5*k,0,1.2); v*=1-.10*knot_all
alb=base[None,None]*v[...,None]; warm=.5+.5*np.tanh(pn(H,W,2.4,lo=1,hi=9,seed=41)*.8+tone*9)
alb*=np.dstack([1+.012*(warm-.5),1+.004*(warm-.5),1-.030*(warm-.5)])
alb*=np.dstack([1-.02*knot_all,1-.035*knot_all,1-.06*knot_all])
cav=cavity(hgt,mm); alb*=(.35+.65*cav)[...,None]
rough=np.clip(.84-.10*tone*4-.05*stain+.03*fine*.5+.05*(1-cav),.5,1)
n=normal(hgt,mm,1.0)
np.savez_compressed('board.npz',h=hgt.astype(np.float16)); save_rgb('board_a.png',alb); save_nr('board_n.png',n,rough,cav)
cv2.imwrite('board_prev.jpg',cv2.cvtColor(preview(alb,n,rough,size=2048),cv2.COLOR_RGB2BGR),[1,88]); print('board ok',alb.mean((0,1)),hgt.min(),hgt.max())
h16=((hgt+7)/11*65535).clip(0,65535).astype(np.uint16); cv2.imwrite('board_h.png',h16)   # -7..4 mm
