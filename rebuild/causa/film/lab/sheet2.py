import cv2,glob,numpy as np,sys
n=int(sys.argv[1]) if len(sys.argv)>1 else 2; w=int(sys.argv[2]) if len(sys.argv)>2 else 960
F=sorted(glob.glob('/home/claude/f/r/w_*.jpg')); T=[cv2.imread(f) for f in F]; T=[cv2.resize(t,(w,round(t.shape[0]*w/t.shape[1])),interpolation=cv2.INTER_AREA) for t in T]
cv2.imwrite('/home/claude/f/r/w.jpg',np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T)//n*n,n)]),[1,88])
