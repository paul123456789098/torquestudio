import OpenEXR,numpy as np,cv2,post
from PIL import Image
for i in (0,1):
    f=OpenEXR.File(f'exr/test/bar{i}.exr'); c=f.channels(); k=[k for k in c if 'RGBA' in k][0]; a=np.asarray(c[k].pixels).astype(np.float32); A=np.clip(a[...,3:],0,1); x=a[...,:3]+(1-A)*.22; y=post.film(post.lens(x,1.9,vig=0,ca=0,veil=0,bloom=.05),con=1.36); y=post.grain(y,.012,size=1.0)
    # what is almost empty takes the colour of its neighbour
    m=(A[...,0]>.98).astype(np.uint8); lab=cv2.distanceTransformWithLabels(1-m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)[1]; ys,xs=np.nonzero(m); idx=np.zeros(lab.max()+1,int); idx[lab[ys,xs]]=np.arange(len(ys)); near=y[ys[idx[lab]],xs[idx[lab]]]; y=np.where(A>.98,y,near)
    im=Image.fromarray((np.clip(np.dstack([y,A]),0,1)*255+.5).astype(np.uint8),'RGBA'); im.save(f'../assets/bar{i}.webp',quality=86,method=6,alpha_quality=92); import os; print(im.size,os.path.getsize(f'../assets/bar{i}.webp'))
