# the depth pass -> 240x131: real distances for the focus puller, then a soft map of nearness (10/cm) for the moving camera
import numpy as np,cv2,OpenEXR
from scipy import ndimage as nd
f=OpenEXR.File('/tmp/z.exr'); ch=f.channels(); z=np.asarray(ch['RGB'].pixels if 'RGB' in ch else ch['RGBA'].pixels)[...,0].astype(np.float32); print(z.shape,np.percentile(z,[0,5,25,50,75,95]))
z=np.minimum(z,900.); W,H=240,131; m=nd.minimum_filter(z,3); d=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST); n=10/z; n=nd.grey_dilation(n,(5,5)); n=cv2.resize(n,(W,H),interpolation=cv2.INTER_AREA); n=nd.gaussian_filter(n,2.2)
np.concatenate([d.ravel(),n.ravel()]).astype(np.float32).tofile('/home/claude/w2/media/depth.bin'); v=np.hstack([np.clip(10/d/.8,0,1),np.clip(n/.8,0,1)]); cv2.imwrite('/tmp/v.png',(cv2.resize(v,None,fx=3,fy=3)*255).astype(np.uint8)); print('hero',d[int(H*.36),int(W*.70)])
