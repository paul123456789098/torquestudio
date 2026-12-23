# strip.py <dir> [names…] : on pictures of the real-iPhone frame (390x745), is there a hard horizontal edge at y=664 (end of a 100svh scene)?
import sys,glob,os,re
import numpy as np
from PIL import Image
d=sys.argv[1]; want=sys.argv[2:]
fs=sorted(f for f in glob.glob(d+'/*.png') if 'sheet' not in f)
for f in fs:
    n=os.path.basename(f)[:-4]
    if want and not any(n.startswith(w) for w in want): continue
    a=np.asarray(Image.open(f).convert('RGB')).astype(int)
    h,w=a.shape[:2]; k=w/390
    y=int(round(664*k))
    if y+4>=h: continue
    up=a[y-3:y-1].mean(0); dn=a[y+2:y+4].mean(0)
    diff=np.abs(up-dn).max(1)
    share=(diff>10).mean()
    # how flat is the area below (rows 664..745)
    below=a[y+2:h-2]; flat=(np.abs(below-np.median(below.reshape(-1,3),axis=0)).max(2)<6).mean()
    if share>.45: print(f'{n:34s} edge {share*100:3.0f}%  mean step {diff.mean():5.1f}  below {tuple(np.median(below.reshape(-1,3),axis=0).astype(int))} flat {flat*100:3.0f}%  above {tuple(np.median(up,axis=0).astype(int))} spread {int(up.max(0).max()-up.min(0).min())}')
