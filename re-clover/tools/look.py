# look.py name frame [frame ...] : finals through the lab, one under another at full size (or --half)
import sys,subprocess; sys.path.insert(0,'/home/claude/film'); sys.path.insert(0,'/home/claude/w2/tools')
from grade import *; import media as m
half='--half' in sys.argv; a=[x for x in sys.argv[1:] if x!='--half']; n=a[0]; o=[]
for f in a[1:]:
    p,q=m.src(n,int(f)); d=grade(np.maximum(rexr(p),0),**m.REEL[n]['g']); d=m.cool_reds(d,m.REEL[n].get('red',0)); d=grain(d,.010,size=.9).astype(np.float32); o.append(cv2.resize(d,(960,525),interpolation=cv2.INTER_AREA) if half else d); print(f,q)
cv2.imwrite('/tmp/v.jpg',(cv2.vconcat(o)[...,::-1].clip(0,1)*255).astype(np.uint8),[1,91])
