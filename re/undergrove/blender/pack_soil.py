import cv2,numpy as np,os
from PIL import Image
d='/mnt/user-data/uploads/claude-blend/out/re_undergrove/'; o='/home/claude/work/assets/'; os.makedirs(o,exist_ok=True)
r=lambda n:cv2.imread(d+'soil_'+n+'.png',cv2.IMREAD_UNCHANGED)[:,:,:3][:,:,::-1].astype(np.float32)/65535
srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-9),1/2.4)-.055)
def save(a,n,size,q):
    a=cv2.resize(a,(size,size),interpolation=cv2.INTER_AREA); im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)); im.save(o+n,'WEBP',quality=q,method=6); print(n,size,q,os.path.getsize(o+n)//1024,'KB')
a=r('alb'); s=r('sky')/.32; l=r('dir')/.32; n=r('nrm'); print(s.mean(),s.max(),l.mean(),np.percentile(l,99.5),a.mean((0,1)))
# albedo is dark: store sqrt-like (srgb) with a gain so 8 bits are used well
g=2.2; print('p99.8 alb',np.percentile(a,99.8)); A=srgb(np.clip(a*g,0,1))
for q in(72,80): save(A,'soil_a.webp',2560,q)
L=np.sqrt(np.clip(l/1.15,0,1)); save(L,'soil_l.webp',2048,80); save(L,'soil_l.webp',2560,74)
N=np.stack([n[...,0],n[...,1],np.sqrt(np.clip(s[...,0]/1.1,0,1))],-1); save(N,'soil_n.webp',1536,82); save(N,'soil_n.webp',2048,78)
