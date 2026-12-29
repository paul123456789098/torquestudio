# a quick look at frames counted here: pv.py out.jpg cols path…  (path[:ev])
import sys,numpy as np,cv2,json,os
sys.path.insert(0,'/home/claude/f'); sys.path.insert(0,'/home/claude/w/blend'); import lab
R=[]; lab.still_sea=(lambda f:lambda rgb,z,src,k:f(rgb,z,src,k) if os.path.exists(src+'%04d_b.exr'%k) else rgb)(lab.still_sea)
for a in sys.argv[3:]:
    p,*e=a.split(':'); src,k=os.path.split(p); m=json.load(open(p+'.json')); W,H=m['W'],m['H']; lab.SZ=(W,H); y=lab.one(src+'/',int(k)); 
    if e: y=np.clip(y*2**float(e[0]),0,1)
    R.append((np.clip(y[...,::-1],0,1)*255).astype(np.uint8))
c=int(sys.argv[2]); h,w=R[0].shape[:2]; R=[cv2.resize(r,(w,h)) for r in R]
while len(R)%c: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]),[1,90])
