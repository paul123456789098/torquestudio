import sys,glob,os,cv2,numpy as np; sys.path.insert(0,'/home/claude/work/film'); from look import *
d,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=[]
for p in sorted(glob.glob(d+'/*.exr')):
    a=film(load(p),ev=.35); q=(np.clip(a,0,1)[...,::-1]*255+.5).astype(np.uint8); q=cv2.resize(q,(w,int(w*q.shape[0]/q.shape[1])),interpolation=cv2.INTER_AREA if q.shape[1]>w else cv2.INTER_CUBIC); cv2.putText(q,os.path.basename(p)[:4],(6,16),0,.45,(255,255,255),1,cv2.LINE_AA); T.append(q)
while len(T)%cols: T.append(np.zeros_like(T[0]))
cv2.imwrite('/home/claude/work/shots/v.jpg',np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]),[1,88])
