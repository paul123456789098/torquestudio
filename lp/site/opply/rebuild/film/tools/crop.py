# python3 crop.py name count x0 y0 x1 y1 cols width : pieces of the shots side by side
import sys,cv2,numpy as np
n,c=sys.argv[1],int(sys.argv[2]); x0,y0,x1,y1=map(float,sys.argv[3:7]); k,W=int(sys.argv[7]),int(sys.argv[8]); r=[]
for i in range(c):
    a=cv2.imread(f'/home/claude/work/shots/{n}_{i}.jpg'); h,w=a.shape[:2]; p=a[int(h*y0):int(h*y1),int(w*x0):int(w*x1)]; r.append(cv2.resize(p,(W,round(W*p.shape[0]/p.shape[1])),interpolation=cv2.INTER_AREA if p.shape[1]>W else cv2.INTER_CUBIC))
while len(r)%k: r.append(np.zeros_like(r[0]))
cv2.imwrite('/home/claude/work/shots/v.jpg',np.vstack([np.hstack(r[i:i+k]) for i in range(0,len(r),k)]),[1,90])
