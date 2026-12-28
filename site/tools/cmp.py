import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1])[...,::-1].astype(float); b=cv2.imread(sys.argv[2])[...,::-1].astype(float)
R=eval(sys.argv[3])
for k,(x0,y0,x1,y1) in R.items(): print(k.ljust(12),a[y0:y1,x0:x1].mean((0,1)).round(0),b[y0:y1,x0:x1].mean((0,1)).round(0))
