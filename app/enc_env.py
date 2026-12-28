# EXR panorama -> log-coded WebP (2^-7..2^6), mirrored so that u grows to the viewer's right
import sys,numpy as np,OpenEXR
from PIL import Image
src,dst,w=sys.argv[1],sys.argv[2],int(sys.argv[3])
f=OpenEXR.File(src); c=f.channels(); a=c['RGB'].pixels if 'RGB' in c else np.stack([c[k].pixels for k in 'RGB'],-1)
a=np.asarray(a,np.float32)[...,:3]; print(a.shape,a.max(),a.mean((0,1)),np.percentile(a,[1,50,90,99]))
import cv2
a=cv2.resize(a,(w,w//2),interpolation=cv2.INTER_AREA); a=a[:,::-1]
l=(np.log2(np.maximum(a,2**-7.))+7)/13.; q=(np.clip(l,0,1)*255+.5).astype(np.uint8)
Image.fromarray(q).save(dst,quality=92,method=6); import os; print(os.path.getsize(dst))
t=np.clip(a*.55,0,None); t=t/(1+t*.25); Image.fromarray((np.clip(t,0,1)**(1/2.2)*255).astype(np.uint8)).save(dst.replace('.webp','_view.jpg'),quality=88)
