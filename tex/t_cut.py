# diamond-sawn section through reinforced concrete: aggregate in mortar. 0.8 m tile, 2048 px, .39 mm/px
from texlib import *
H=W=2048; mm=800/2048; r=rng(5)
mort=pn(H,W,1.4,lo=30,hi=900,seed=1); cl=pn(H,W,2.4,lo=1,hi=20,seed=2); fine=pn(H,W,.2,lo=300,hi=1000,seed=3)
alb=np.ones((H,W,3),np.float32)*np.array([.335,.328,.314],np.float32); alb*=(1+.05*mort+.05*cl+.03*fine)[...,None]
idx=np.zeros((H,W),np.int32); edge=np.full((H,W),9.,np.float32); stones=[]
pal=np.array([[.30,.29,.28],[.42,.41,.39],[.52,.49,.44],[.24,.235,.235],[.36,.31,.26],[.60,.58,.54],[.33,.35,.36],[.45,.38,.32]],np.float32)
occ=np.zeros((H,W),np.uint8); n=0; sizes=np.concatenate([r.uniform(20,32,260),r.uniform(12,20,900),r.uniform(6,12,3600),r.uniform(2.5,6,14000)])
for s in sizes:
    for t in range(6 if s>12 else 2):
        cx,cy=r.uniform(0,W),r.uniform(0,H); R=s/2/mm
        if occ[int(cy)%H,int(cx)%W]: continue
        m=int(R*1.5+3); yy,xx=np.mgrid[-m:m+1,-m:m+1].astype(np.float32); a=np.arctan2(yy,xx); e=r.uniform(.62,1); th=r.uniform(0,3.14)
        X=(xx*np.cos(th)+yy*np.sin(th)); Y=(-xx*np.sin(th)+yy*np.cos(th))/e; k=1+.10*np.sin(2*a+r.uniform(0,6))+.08*np.sin(3*a+r.uniform(0,6))+.05*np.sin(5*a+r.uniform(0,6))+.03*np.sin(8*a+r.uniform(0,6))
        q=np.sqrt(X*X+Y*Y)/(R*k); iy=(int(cy)+np.arange(-m,m+1))%H; ix=(int(cx)+np.arange(-m,m+1))%W; sub=occ[np.ix_(iy,ix)]
        if (sub&(q<1.12)).any(): continue
        n+=1; c=pal[r.integers(len(pal))]*r.uniform(.82,1.18); M=ss(1.03,.97,q)[...,None]; A=alb[np.ix_(iy,ix)]
        g=(1+.10*np.sin((X*.6+Y*.3)/max(R*.12,1.2)+r.uniform(0,6))*r.uniform(0,1)+.05*mort[np.ix_(iy,ix)])[...,None]
        alb[np.ix_(iy,ix)]=A*(1-M)+c*g*M; rim=np.exp(-((q-1.03)/.05)**2)[...,None]; alb[np.ix_(iy,ix)]*=1-.16*rim
        occ[np.ix_(iy,ix)]|=(q<1.05).astype(np.uint8); break
P=pits(H,W,mm,900,.6,5,22,2.4); hgt=.02*mort-P*.7; saw=pn(H,W,1.6,lo=3,hi=600,seed=9,ax=3.0,ay=.6); hgt+=.012*saw
cav=cavity(hgt,mm,(1.5,5,14)); alb*=(.3+.7*cav)[...,None]; nn=normal(hgt,mm,.8); rough=np.clip(.52+.08*mort*.4-.12*occ+.2*(1-cav),.25,1)
save_rgb('cut_a.png',alb); save_nr('cut_n.png',nn,rough,cav); cv2.imwrite('cut_h.png',((hgt+7)/11*65535).clip(0,65535).astype(np.uint16))
cv2.imwrite('cut_prev.jpg',cv2.cvtColor(preview(alb,nn,rough,size=2048),cv2.COLOR_RGB2BGR),[1,88]); print('cut',n,alb.mean((0,1)))
