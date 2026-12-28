# light groups of the hall -> three 8-bit cube-root pictures with one range each
import sys,json,numpy as np,cv2,glob
from exrio import load
D=sys.argv[1]; Q=int(sys.argv[2]) if len(sys.argv)>2 else 88; meta={}
for m in ('base','m1','m2'):
    im=load(f'{D}/hall_{m}.exr')[...,:3]; hi=float(np.percentile(im,99.995)); hi=min(max(hi,1.),16.); im=np.clip(im,0,hi); v=np.cbrt(im/hi); meta[m]=dict(range=hi,w=im.shape[1],h=im.shape[0]); o=(np.clip(v,0,1)*255+.5).astype(np.uint8)[...,::-1]; cv2.imwrite(f'gen/hall_{m}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,Q]); print(m,im.shape,hi,im.mean())
json.dump(meta,open('gen/hall.json','w'))
