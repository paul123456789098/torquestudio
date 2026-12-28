import sys,os,io
from PIL import Image
import cv2,numpy as np
T='/home/claude/work/tex/'; O='/home/claude/torquestudio/re/undergrove/assets/'
def avif(a,n,q,wh=None,sub='4:4:4',sp=4):
    if wh and a.shape[1]!=wh[0]: a=cv2.resize(a,wh,interpolation=cv2.INTER_AREA)
    Image.fromarray(a[...,::-1]).save(O+n,'AVIF',quality=q,subsampling=sub,speed=sp,max_threads=2); print(n,a.shape,q,os.path.getsize(O+n)//1024,'KB',flush=True)
W=sys.argv[1].split(',')
r=lambda n:cv2.imread(T+n+'.png')
if 'skin' in W: avif(r('skin_a'),'skin_a.avif',62); avif(r('skin_n'),'skin_n.avif',56)
if 'face' in W: avif(r('face_a'),'face_a.avif',64); avif(r('face_n'),'face_n.avif',58)
if 'det' in W: avif(r('det'),'det.avif',66); avif(r('fib'),'fib.avif',68)
if 'h' in W:
    h=np.load(T+'skin_H.npy'); h=cv2.resize(h,(320,384),interpolation=cv2.INTER_AREA); print(h.min(),h.max()); Image.fromarray(((h+1.0)/2.4*255+.5).clip(0,255).astype(np.uint8)).convert('RGB').save(O+'skin_h.webp','WEBP',quality=92,method=6)
