import sys; sys.path.insert(0,'/home/claude/film')
from grade import *
from encode import light
# t/cmp.py reel.png real.exr out.jpg : interpolated against the real frame between
R=cv2.imread(sys.argv[1]); L=load(sys.argv[2]); L=L['RGB'] if 'RGB' in L else comb(L); h,w=R.shape[:2]; L=cv2.resize(L.astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); X=light(L); ov=1.03; M=np.float32([[ov,0,(1-ov)*w/2],[0,ov,(1-ov)*h/2]]); X=cv2.warpAffine(X,M,(w,h),flags=cv2.INTER_CUBIC); 
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r2=((xx/w-.5)**2+((yy/h-.5)*h/w)**2)*4; X=X*(1/(1+.3*r2)**2)[...,None]; y=X.mean(-1,keepdims=True); X=np.maximum(y+(X-y)*.95,0); P=film(X*.85); P=np.where(P<=.0031308,P*12.92,1.055*np.maximum(P,1e-6)**(1/2.4)-.055); lf=np.array([.012,.016,.022]); P=lf+P*(1-lf); I=(np.clip(P,0,1)*255).astype(np.uint8)[...,::-1]
d=np.abs(cv2.GaussianBlur(R,(0,0),1.2).astype(int)-cv2.GaussianBlur(I,(0,0),1.2)).astype(np.uint8); print('mean diff',d.mean(),'p99',np.percentile(d,99)); cv2.imwrite(sys.argv[3],np.vstack([np.hstack([R,I]),np.hstack([np.clip(d*4,0,255),np.abs(R.astype(int)-I).astype(np.uint8)*2])])[:, :],[1,88])
