import cv2,sys
import numpy as np
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=[cv2.imread(f) for f in sys.argv[4:]]; fs=[f for f in fs if f is not None]
fs=[cv2.resize(f,(w,int(f.shape[0]*w/f.shape[1])),interpolation=cv2.INTER_AREA) for f in fs]; h=max(f.shape[0] for f in fs); g=8
fs=[cv2.copyMakeBorder(f,0,h-f.shape[0]+g,0,g,cv2.BORDER_CONSTANT,value=(90,0,255)) for f in fs]
while len(fs)%cols: fs.append(np.full_like(fs[0],60))
cv2.imwrite(out,cv2.vconcat([cv2.hconcat(fs[i:i+cols]) for i in range(0,len(fs),cols)]),[cv2.IMWRITE_JPEG_QUALITY,88])
