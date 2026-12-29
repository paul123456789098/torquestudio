# the still that is there before the film: mkfirst.py  or  mkfirst.py pt
import sys,os,numpy as np; from PIL import Image
pt=len(sys.argv)>1; a=np.load('/home/claude/f/lab/%s/0014.npy'%('pt_hero' if pt else 'hero2')); b=(a/257+.5).astype(np.uint8); H,W=b.shape[:2]; w,h=int(W*.97),int(H*.97); x,y=(W-w)//2,(H-h)//2; o='/home/claude/f/site/%s/first.webp'%('data_pt' if pt else 'data'); Image.fromarray(b[y:y+h,x:x+w]).save(o,quality=80,method=6); print(o,(w,h),os.path.getsize(o)//1024,'KB')
