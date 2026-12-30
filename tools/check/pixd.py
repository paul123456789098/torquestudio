# pixd.py A B: how far two folders of frames are from each other, 0..255
import sys, glob, os, numpy as np
from PIL import Image
a,b=sys.argv[1:3]; T=[]
for f in sorted(glob.glob(b+'/*.png')):
    g=os.path.join(a,os.path.basename(f))
    if not os.path.exists(g): continue
    x=np.asarray(Image.open(g).convert('RGB')).astype(np.int16); y=np.asarray(Image.open(f).convert('RGB')).astype(np.int16); d=np.abs(x-y).max(2)
    print(f"{os.path.basename(f)[:-4]}  mean {d.mean():.3f}  p99.9 {np.percentile(d,99.9):.0f}  max {d.max()}  over8 {100*(d>8).mean():.4f}%")
