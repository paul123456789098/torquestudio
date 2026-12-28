# EXR -> webp plate: haze by depth, sqrt(light/2), straight alpha with colour carried under the edge
import numpy as np,cv2,sys; from see import load; from PIL import Image
src,dst,fog,dens,start,q,W=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7])
ch=load(src); ks=[k for k in ch if 'Combined' in k]; g=lambda c:ch[[k for k in ks if k.endswith('.'+c)][0]].astype(np.float32); rgb=np.stack([g(c) for c in 'RGB'],-1); a=np.clip(g('A'),0,1); z=ch[[k for k in ch if k.endswith('Depth.Z') or k.endswith('Depth.V')][0]].astype(np.float32); z=np.minimum(z,3000)
s=rgb/np.maximum(a,1e-3)[...,None]; lin=lambda h:np.array([((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in (1,3,5)],np.float32)
f=cv2.GaussianBlur((1-np.exp(-np.maximum(z-start,0)*dens)).astype(np.float32),(0,0),1.3)[...,None]; s=s*(1-f)+lin(fog)*f
# carry colour outwards
m=(a>.6).astype(np.uint8); c=np.where(m[...,None]>0,s,0).astype(np.float32); w=m.astype(np.float32); acc=c.copy(); aw=w.copy()
for r in (3,9,31,101): b=cv2.blur(c,(r,r)); bw=cv2.blur(w,(r,r)); fill=(aw<1e-3)&(bw>1e-4); acc[fill]=(b/np.maximum(bw,1e-5)[...,None])[fill]; aw[fill]=1
s=np.where((a>.6)[...,None],s,acc); e=np.sqrt(np.clip(s/2,0,1)); o=np.dstack([e,a]); 
if o.shape[1]!=W: o=cv2.resize(o,(W,round(o.shape[0]*W/o.shape[1])),interpolation=cv2.INTER_AREA if W<o.shape[1] else cv2.INTER_LINEAR)
Image.fromarray((o*255+.5).astype(np.uint8),'RGBA').save(dst,'WEBP',quality=q,method=6,exact=True); import os; print(dst,o.shape,os.path.getsize(dst)//1024,'KB')
