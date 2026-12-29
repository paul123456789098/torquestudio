import cv2,numpy as np,glob,re,sys
n=int(sys.argv[1]); w=int(sys.argv[2]); pat=sys.argv[3] if len(sys.argv)>3 else 'z_'
F=sorted(glob.glob('/home/claude/f/r/%s*.jpg'%pat),key=lambda f:int(re.findall(pat+r'(\d+)',f)[0])); R=[cv2.imread(f) for f in F]; h=int(R[0].shape[0]*w/R[0].shape[1]); R=[cv2.resize(r,(w,h),interpolation=cv2.INTER_AREA) for r in R]; g=np.full((h,6,3),255,np.uint8); rows=[]
for i in range(0,len(R),n):
    r=np.hstack([x for q in R[i:i+n] for x in (q,g)]); rows.append(cv2.copyMakeBorder(r,0,6,0,min(n,len(R))*(w+6)-r.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)))
cv2.imwrite('/home/claude/f/r/hz.jpg',np.vstack(rows),[1,90])
