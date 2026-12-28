import sys,cv2,numpy as np
sys.path.insert(0,'/home/claude/work/film')
import develop as d, pack
W=720;H=390
def im(src,ev,**k):
    L=pack.parts(src); a=sum(L[n]*v for n,v in k.items() if n in L) if k else sum(v for v in L.values()); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA); o=d.film(a,ev=ev,vig=.2); o=(o*255).astype(np.uint8)[...,::-1].copy(); cv2.putText(o,src,(8,20),0,.5,(255,255,255),1); return o
z=dict(night=1,lamp=1,led=.85)
o=[im('f1_h0',1.4,**z),im('f1_h1',1.4,**z,glow=0),im('f1_h2',1.4,**z),im('f1_h3',1.4,**z),im('f1_h4',1.4,**z,z0=1),im('f1_o4',1.4,**z,z0=1),im('f1_zero',1.25),im('f1_fix',.85),im('bb',.45,sun=1,sky=1,led=1),im('wa',.6,sun=1,sky=1,led=1,glow=1),im('wb',.6,sun=1,sky=1,led=1,glow=.3),im('dq0',.55),im('dq3',.55) if False else im('cc',.45),im('pp0',.32,sun=1,sky=1,led=1,glow=.1),im('pp1',.32,sun=1,sky=1,led=1,glow=.4),im('ff',.9)]
r=[np.hstack(o[i:i+3]) for i in range(0,15,3)]; cv2.imwrite('/tmp/sheet1.jpg',np.vstack(r[:3]),[1,88]); cv2.imwrite('/tmp/sheet2.jpg',np.vstack(r[3:]+[np.hstack([o[15],o[15]*0,o[15]*0])]),[1,88])
