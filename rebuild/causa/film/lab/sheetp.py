import cv2,numpy as np,glob,sys
n=int(sys.argv[1]) if len(sys.argv)>1 else 6; w=int(sys.argv[2]) if len(sys.argv)>2 else 330
F=sorted(glob.glob('/home/claude/f/r/p_*.jpg')); R=[cv2.imread(f) for f in F]; h=int(R[0].shape[0]*w/R[0].shape[1]); R=[cv2.resize(r,(w,h),interpolation=cv2.INTER_AREA) for r in R]; g=np.full((h,8,3),255,np.uint8); rows=[np.hstack([x for r in R[i:i+n] for x in (r,g)]) for i in range(0,len(R),n)]
W=max(r.shape[1] for r in rows); rows=[cv2.copyMakeBorder(r,0,8,0,W-r.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)) for r in rows]; cv2.imwrite('/home/claude/f/r/hz.jpg',np.vstack(rows),[1,90])
