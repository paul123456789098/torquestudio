# tall previews side by side: pdev.py name out.jpg [height] [frames]
import os,sys; n,out=sys.argv[1:3]; h=int(sys.argv[3]) if len(sys.argv)>3 else 900; A='/home/claude/w/bh/claude-blend/out/re_causa/film/%s/'%n; F=sorted(f[:4] for f in os.listdir(A) if f.endswith('.json'))
if len(sys.argv)>4: F=['%04d'%int(k) for k in sys.argv[4].split(',')]
os.environ['SZ']='%dx%d'%(h//2,h); import numpy as np,cv2; from lab import one
R=[(np.clip(one(A,int(k)),0,1)[...,::-1]*255+.5).astype(np.uint8) for k in F if os.path.exists(A+k+'.exr')]; [cv2.putText(r,k,(8,22),0,.6,(0,0,255),2) for r,k in zip(R,F)]; g=np.full((h,6,3),255,np.uint8); cv2.imwrite(out,np.hstack([x for r in R for x in (r,g)]),[1,90]); print(len(R))
