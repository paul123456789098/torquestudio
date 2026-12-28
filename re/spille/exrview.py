import sys,os,cv2,numpy as np
from exrio import load
outs=[]
for p in sys.argv[2:]:
    im=load(p); print(p,im.shape,im.max(),im.mean((0,1)))
    e=float(os.environ.get('EXP','1')); x=im*e; x=x/(1+x*.6); x=np.clip(x,0,1)**(1/2.2); outs.append((x[...,::-1]*255).astype(np.uint8))
cv2.imwrite(sys.argv[1],np.vstack(outs),[cv2.IMWRITE_JPEG_QUALITY,88])
