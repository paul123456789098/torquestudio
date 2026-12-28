# smooth fair-faced concrete cast against film-faced ply; 2.4 m tile, 2048 px, 1.172 mm/px
from texlib import *
H=W=2048; mm=2400/2048
cl=pn(H,W,2.6,lo=1,hi=40,seed=1); c2=pn(H,W,2.2,lo=2,hi=140,seed=2); wx=pn(H,W,2.6,lo=1,hi=16,seed=3)*38; wy=pn(H,W,2.6,lo=1,hi=16,seed=4)*38
marb=warp(pn(H,W,2.0,lo=2,hi=60,seed=5,ax=1.3,ay=.8),wx,wy); marb2=warp(pn(H,W,1.7,lo=5,hi=220,seed=6),wx*.6,wy*.6)
run=pn(H,W,2.2,lo=2,hi=300,seed=7,ax=.9,ay=6.0); fine=pn(H,W,.5,lo=120,hi=900,seed=8); mid=pn(H,W,1.4,lo=20,hi=300,seed=9); spk=pn(H,W,.8,lo=60,hi=500,seed=12)
ply=pn(H,W,1.4,lo=10,hi=700,seed=10,ax=.8,ay=9.0)
hgt=.10*cl+.045*mid+.016*fine+.012*ply
dens=np.clip(.25+.45*pn(H,W,2.6,lo=1,hi=9,seed=21),0,1)
P=np.maximum(pits(H,W,mm,9000,.9,7,22,2.7,dens),pits(H,W,mm,170,4,14,23,2.5,dens,1.35)); hgt-=P
# hairline crazing
cr=np.abs(warp(pn(H,W,2.0,lo=5,hi=30,seed=31),wx*.4,wy*.4)); craze=np.exp(-(cr/.012)**2)*ss(.3,1.4,pn(H,W,2.4,lo=1,hi=8,seed=32))
dark=ss(.35,2.0,marb+.35*marb2); light=ss(.7,2.3,-marb+.25*cl)
v=1+.050*cl+.032*c2+.030*marb2+.026*run+.012*fine+.020*spk+.008*ply-.15*dark+.07*light-.10*craze
base=np.array([.432,.420,.400],np.float32); alb=base[None,None]*np.clip(v,.4,1.5)[...,None]
warm=np.tanh(pn(H,W,2.4,lo=1,hi=8,seed=41)*.7); alb*=np.dstack([1+.010*warm,1+.003*warm,1-.020*warm])
rust=ss(1.9,3.0,pn(H,W,1.6,lo=8,hi=80,seed=42)); alb*=np.dstack([1-.02*rust,1-.09*rust,1-.20*rust])
cav=cavity(hgt,mm); alb*=(.32+.68*cav)[...,None]
rough=np.clip(.66-.16*dark+.08*light+.05*cl*.5+.03*fine*.4+.1*(1-cav),.34,1)
n=normal(hgt,mm,1.0); save_rgb('panel_a.png',alb); save_nr('panel_n.png',n,rough,cav)
cv2.imwrite('panel_prev.jpg',cv2.cvtColor(preview(alb,n,rough,size=2048),cv2.COLOR_RGB2BGR),[1,88]); print('panel',alb.mean((0,1)))

h16=((hgt+7)/11*65535).clip(0,65535).astype(np.uint16); cv2.imwrite('panel_h.png',h16)
