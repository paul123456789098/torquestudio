# studio panoramas -> web: what the metal mirrors, and the same very soft
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import os; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np, cv2, sys
p=sys.argv[1] if len(sys.argv)>1 else ROOT+'/bakes/env3.exr'; D=ROOT+'/web/data/tex'; K=6.0
try: a=cv2.imread(p,cv2.IMREAD_UNCHANGED)[...,:3][...,::-1].astype(np.float32)
except Exception:
    import OpenEXR; a=OpenEXR.File(p).channels()['RGB'].pixels.astype(np.float32)
print(a.shape,a.max(),a.mean((0,1))); a=a[::-1]; a=cv2.resize(a,(2048,1024),interpolation=cv2.INTER_AREA) if a.shape[1]!=2048 else a
e=np.clip(np.clip(a/K,0,1)**(1/2.6)*255+.5,0,255).astype(np.uint8)[...,::-1]; cv2.imwrite(D+'/env.webp',e,[cv2.IMWRITE_WEBP_QUALITY,92]); print(os.path.getsize(D+'/env.webp')//1024,'KB')
b=cv2.resize(a,(256,128),interpolation=cv2.INTER_AREA); ys=(np.arange(128)+.5)/128*np.pi-np.pi/2; o=np.zeros_like(b)
for y in range(128):
    s=5.5/max(.12,np.cos(ys[y])); r=np.concatenate([b]*3,1); o[y]=cv2.GaussianBlur(r,(0,0),sigmaX=min(s,90),sigmaY=5.5)[y,256:512]
cv2.imwrite(D+'/envb.png',np.clip(np.clip(cv2.resize(o,(128,64),interpolation=cv2.INTER_AREA)/K,0,1)**(1/2.6)*255+.5,0,255).astype(np.uint8)[...,::-1])
