import sys,cv2,numpy as np
n,cnt,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); T=[cv2.imread(f'/home/claude/work/shots/{n}_{i}.jpg') for i in range(cnt)]; T=[cv2.resize(t,(w,int(w*t.shape[0]/t.shape[1])),interpolation=cv2.INTER_AREA) for t in T if t is not None]
while len(T)%cols: T.append(np.zeros_like(T[0]))
cv2.imwrite('/home/claude/work/shots/v.jpg',np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]),[1,88])
