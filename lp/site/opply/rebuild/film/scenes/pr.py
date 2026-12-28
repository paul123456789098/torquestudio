# print a folder of exr frames (over black or with the wall) into jpgs and a sheet
import sys,glob,os,cv2,numpy as np; sys.path.insert(0,'/home/claude/work/film'); from look import *
d,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sorted(glob.glob(d+'/*.exr')); sel=eval(sys.argv[4]) if len(sys.argv)>4 else None; T=[]
for p in fs:
    n=int(os.path.basename(p)[:4]) if os.path.basename(p)[:4].isdigit() else -1
    if sel is not None and n not in sel: continue
    a=film(load(p),ev=.35); q=(np.clip(a,0,1)[...,::-1]*255+.5).astype(np.uint8); cv2.imwrite(p[:-4]+'.jpg',q,[1,90]); q=cv2.resize(q,(w,int(w*q.shape[0]/q.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(q,str(n),(8,20),0,.5,(255,255,255),1,cv2.LINE_AA); T.append(q)
while len(T)%cols: T.append(np.zeros_like(T[0]))
cv2.imwrite('/home/claude/work/shots/v.jpg',np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]),[1,88])
