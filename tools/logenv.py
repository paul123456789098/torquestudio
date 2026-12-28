# exr panorama -> 8 bit log picture. matches ENVA/ENVB in gl.js
import sys; sys.path.insert(0,'/home/claude/work')
from exr import rd
import numpy as np, cv2
src,dst,W,q=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
a=rd(src); 
if a.shape[1]!=W: a=cv2.resize(a,(W,W//2),interpolation=cv2.INTER_AREA)
a=np.minimum(a,40.); v=np.log2(1+a*48.)/11.; rng=np.random.default_rng(1); d=(rng.random(v.shape[:2])-.5)[...,None]/255*.9
im=np.clip((v+d)*255+.5,0,255).astype('uint8'); 
from PIL import Image
Image.fromarray(im).save(dst,quality=q,method=6); import os; print(dst,im.shape,os.path.getsize(dst),'max',a.max())
