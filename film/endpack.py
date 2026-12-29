# the last scene: three lamps, three exposures, kept as pictures with room for bright places. endpack.py folder [quality]
# the belt is wiped before it is packed: lint and dust go, of its weave a hint stays. on the page all that would read as grain
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,post
from PIL import Image
D=sys.argv[1]; Q=int(sys.argv[2]) if len(sys.argv)>2 else 88; K=[2.,2.02,1.5]; PEAK=[1.,1.9,1.9]; OUT=os.environ.get('OUT','/home/claude/work/assets')   # PEAK: the same numbers stand in end.js
E=[np.maximum(post.load(f'{D}/f000{i}.exr'),0).astype('f4')*K[i] if os.path.exists(f'{D}/f000{i}.exr') else None for i in range(3)]
W=np.array([.25,.65,.10],'f4'); A=E[0]@W+(E[1]@W if E[1] is not None else 0); h,w=A.shape; g=np.log2(A+.002).astype('f4')
u=((g-g.min())/(g.max()-g.min())*65535).astype('u2'); m=cv2.medianBlur(u,5); m=cv2.medianBlur(m,5); base=m.astype('f4')/65535*(g.max()-g.min())+g.min(); base=cv2.GaussianBlur(base,(0,0),1.6); det=g-base
lit=cv2.morphologyEx((m.astype('f4')/65535*(g.max()-g.min())+g.min()>np.log2(.09)).astype('u1'),cv2.MORPH_OPEN,np.ones((9,9),'u1'))
n,lb,st,_=cv2.connectedComponentsWithStats(lit); right=[i for i in range(1,n) if st[i,0]>w*.45 and st[i,4]>4000]; tray=np.isin(lb,right).astype('u1'); c,_=cv2.findContours(tray,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(tray,c,-1,1,-1); let=lit*(1-tray)
k=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
soft=lambda a,s: cv2.GaussianBlur(a.astype('f4'),(0,0),s)
belt=soft(1-cv2.dilate(np.maximum(let,tray),k(6)),1.8); inner=soft(cv2.erode(let,k(7)),1.8)
# on the belt: small unevenness is halved, whatever stands out (lint, dust, a scratch) is brought down to it. in the letters the weave is halved
def wipe(det): nb=np.where(det>0,np.minimum(det*.42,.085),np.maximum(det*.42,-.12)); ni=np.clip(det*.5,-.16,.10); return np.exp2((nb-det)*belt+(ni-det)*inner)[...,None]
def fine(A): g=np.log2(A+.002).astype('f4'); u=((g-g.min())/(g.max()-g.min())*65535).astype('u2'); m=cv2.medianBlur(cv2.medianBlur(u,5),5); return g-cv2.GaussianBlur(m.astype('f4')/65535*(g.max()-g.min())+g.min(),(0,0),1.6)
# the third lamp grazes the belt and shows the weave in its own way: it is wiped by its own light
for i in range(3):
    if E[i] is None: print('no picture',i); continue
    y=E[i]*(wipe(det) if i<2 else wipe(fine(E[i]@W))); print(i,'top',round(float(np.percentile(y,99.99)),2),'over',round(float((y>PEAK[i]).mean()),6),end=' '); c=(y/PEAK[i]).clip(0,1)**(1/2.2); r=np.random.default_rng(7).random(c.shape)-.5; Image.fromarray((c*255+.5+r*.7).clip(0,255).astype('u1')).save(f'{OUT}/end{i}.webp',quality=Q,method=6); print(os.path.getsize(f'{OUT}/end{i}.webp'))
