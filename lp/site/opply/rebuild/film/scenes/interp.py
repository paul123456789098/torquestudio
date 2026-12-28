import sys,os,glob,cv2,numpy as np; sys.path.insert(0,'/home/claude/work/film'); from comp import *
O='/home/claude/work/film/out/anv/'
def g(n):
    a,al=loada(O+f'{n:04d}.exr'); h,w=al.shape; q=a+back(h,w)*(1-al)[...,None]; return film(q,ev=.35,vig=0)
d=cv2.DISOpticalFlow_create(1); d.setFinestScale(1); d.setVariationalRefinementIterations(6)
def mid(a,b):
    A=(np.clip(a.mean(-1),0,1)**.8*255).astype(np.uint8); B=(np.clip(b.mean(-1),0,1)**.8*255).astype(np.uint8); f=d.calc(A,B,None); r=d.calc(B,A,None); m=(f-r)*.5; m=cv2.resize(cv2.resize(m,(120,66),interpolation=cv2.INTER_AREA),(A.shape[1],A.shape[0])); H,W=A.shape; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); R=lambda i,s:cv2.remap(i,xx+m[...,0]*s,yy+m[...,1]*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return .5*(R(a,-.5)+R(b,.5)),float(np.abs(m).max()/W)
out=[]
for k in list(range(9,54,4)): 
    if os.path.exists(O+f'{k:04d}.exr'): m,s=mid(g(k-1),g(k+1)); e=float(np.sqrt(((m-g(k))**2).mean())); out.append(('gap2',k,round(20*np.log10(1/e),1),round(s,3)))
for k in list(range(40,206,6)): m,s=mid(g(k-2),g(k+2)); e=float(np.sqrt(((m-g(k))**2).mean())); out.append(('gap4',k,round(20*np.log10(1/e),1),round(s,3)))
for o in out: print(*o)
m,_=mid(g(16),g(18)); m2,_=mid(g(64),g(68)); m3,_=mid(g(108),g(112)); cv2.imwrite('/home/claude/work/shots/v.jpg',(np.vstack([np.hstack([m,g(17)]),np.hstack([m2,g(66)]),np.hstack([m3,g(110)])])[...,::-1]*255).astype(np.uint8))
