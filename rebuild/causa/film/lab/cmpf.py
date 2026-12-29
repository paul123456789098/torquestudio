# the page between two pictures beside the picture that really was there: cmpf.py shot "k1,k2" (r/w_NN.jpg against lab/shot/k.npy)
import cv2,numpy as np,sys
W,H=1920,1048; s=max(1512/(W*.97),827/(H*.97)); cw,ch=1512/(s*W),827/(s*H); R=[]; sh=sys.argv[1]
for i,k in enumerate(int(v) for v in sys.argv[2].split(',')):
    a=cv2.imread('/home/claude/f/r/w_%02d.jpg'%i); t=(np.load('/home/claude/f/lab/%s/%04d.npy'%(sh,k))[...,::-1]/257).astype(np.uint8); x0,y0=int((.5-cw/2)*W),int((.5-ch/2)*H); t=t[y0:y0+int(ch*H),x0:x0+int(cw*W)]; t=cv2.resize(t,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC); R.append(np.hstack([cv2.resize(a,(1000,547),interpolation=cv2.INTER_AREA),cv2.resize(t,(1000,547),interpolation=cv2.INTER_AREA)]))
cv2.imwrite('/home/claude/f/r/hz.jpg',np.vstack(R),[1,90])
