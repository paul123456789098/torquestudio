# bakes -> web textures. row 0 of every file is v=0 (textures are uploaded without flipping)
import os; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np, cv2, json, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC=sys.argv[1] if len(sys.argv)>1 else ROOT+'/bakes'; D=ROOT+'/web/data/tex'; os.makedirs(D,exist_ok=True)
def wr(n,a,q=None):
    a=np.clip(a*255+.5,0,255).astype(np.uint8)
    if a.ndim==3: a=a[...,::-1]
    cv2.imwrite(f'{D}/{n}',a,[cv2.IMWRITE_WEBP_QUALITY,q] if q else []); print(n,a.shape,os.path.getsize(f'{D}/{n}')//1024,'KB')
def E(n): return np.load(f'{SRC}/E_{n}.npz')['a'].astype(np.float32)
def ring_blur(a,su,sv):      # periodic round the wheel
    k=int(su*4)+2; b=np.concatenate([a[:,-k:],a,a[:,:k]],1); b=cv2.GaussianBlur(b,(0,0),sigmaX=su,sigmaY=max(sv,.01),borderType=cv2.BORDER_REPLICATE); return b[:,k:-k]
for n,su,sv in (('cone',5,1.2),('num',3,.6),('apron',2.2,.8),('rimwood',3,.7)):
    a=E(n); a=np.stack([cv2.medianBlur(a[...,c],3) for c in range(3)],-1); a=ring_blur(a,su*a.shape[1]/1024,sv); wr(f'E_{n}.png',np.sqrt(np.clip(a/5,0,1)))
a=E('floors'); a=np.stack([cv2.medianBlur(a[...,c],3) for c in range(3)],-1); h,w,_=a.shape; t=w//37; a=np.concatenate([cv2.GaussianBlur(a[:,i*t:(i+1)*t],(0,0),1.1,borderType=cv2.BORDER_REPLICATE) for i in range(37)],1); wr('E_floors.png',np.sqrt(np.clip(a/5,0,1)))
a=E('cloth'); a=np.stack([cv2.medianBlur(a[...,c],3) for c in range(3)],-1); a=cv2.GaussianBlur(a,(0,0),1.3*a.shape[1]/512); a=cv2.resize(a,(256,640),interpolation=cv2.INTER_AREA); wr('E_cloth.png',np.sqrt(np.clip(a/5,0,1)))
# the studio round the wheel (env.webp, envb.png) comes from packenv.py, the blurred backdrop from packback.py
J=json.load(open('web/data/wheel.json')); pr=np.array(J['prof']['turret']).reshape(-1,2); z=np.linspace(91,261,256); o=np.argsort(pr[:,1],kind='stable'); R=np.zeros(256)
for i in range(256):
    m=np.abs(pr[:,1]-z[i])<1.2; R[i]=pr[m,0].max() if m.any() else np.interp(z[i],pr[o,1],pr[o,0])
wr('turret.png',np.repeat((R/60)[None],2,0))
