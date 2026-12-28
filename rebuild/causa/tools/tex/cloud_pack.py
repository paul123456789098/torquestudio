# guide.f32 (painted layout) -> cloud.c -> cloud_a.webp (cover) and cloud_l.webp (light from the left, light from the right)
import numpy as np,cv2,os,subprocess
W,H=4096,2048; D=os.path.dirname(os.path.abspath(__file__))+'/c/'; O=os.environ.get('OUT','../app/assets/tex/')
g=np.fromfile(D+'guide.f32',np.float32).reshape(768,2048); w=np.concatenate([g[:,-128:],g,g[:,:128]],1)
s=cv2.GaussianBlur(w,(0,0),3.2)[:,128:-128]; m=cv2.GaussianBlur(w,(0,0),9)[:,128:-128]; np.clip(s*1.5+m*.5,0,1).astype(np.float32).tofile(D+'guide_s.f32')
subprocess.run(['./cloud','4096','.85','.085','1.05','1.2','big.f32'],cwd=D,env={**os.environ,'VEIL':'.42','RAMP':'.8'},check=True)
a=np.fromfile(D+'big.f32',np.float32).reshape(H,W,3); al=np.clip(a[...,0],0,1); w=al[...,None]+1e-4; L=np.clip((a[...,1:]-.36)/.58,0,1); num=L*w; den=w.copy(); acc=num.copy()
for s in (3,9,27): acc+=cv2.GaussianBlur(num,(0,0),s)*.02; den+=cv2.GaussianBlur(w[...,0],(0,0),s)[...,None]*.02
L=np.where(al[...,None]>.02,L,acc/den); L=cv2.resize(L,(2048,1024),interpolation=cv2.INTER_AREA)
cv2.imwrite(O+'cloud_a.webp',cv2.cvtColor((al*255+.5).astype(np.uint8),cv2.COLOR_GRAY2BGR),[cv2.IMWRITE_WEBP_QUALITY,84]); cv2.imwrite(O+'cloud_l.webp',(np.clip(np.dstack([L.mean(-1),L[...,1],L[...,0]]),0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,88])
