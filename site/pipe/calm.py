# the live places of the night with the lens wide open as well: sharp is what the picture is about, the stand behind it is only light and colour
# python3 calm.py L J F
import sys; WHICH=sys.argv[1:]; sys.argv=sys.argv[:1]
from do_plates import *; import lens
def cam(p,l,mm):
    p=np.array(p,float); d=p-np.array(l,float); z=d/np.linalg.norm(d); x=np.array([-z[1],z[0],0]); x/=np.linalg.norm(x); y=np.cross(z,x); return p,np.stack([x,y,z]),18/mm
def world(c,m,near,far):
    H,W=m.shape; p,Q,t=c; X=((np.arange(W)+.5)/W*2-1)*t; Y=(1-(np.arange(H)+.5)/H*2)*t*H/W; X,Y=np.meshgrid(X,Y); D=np.stack([X,Y,-np.ones_like(X)],-1); D/=np.linalg.norm(D,axis=-1,keepdims=True); D=D@Q; d=(near+(far-near)*m)[...,None]; return (p+D*d).astype('f'),d[...,0].astype('f')
def soft(x,r): return lens.wide(x.astype('f'),(r*x.shape[1]/r.shape[1]).astype('f') if x.shape[:2]==r.shape else cv2.resize(r,(x.shape[1],x.shape[0]),interpolation=cv2.INTER_LINEAR)*x.shape[1]/r.shape[1],None)
def smooth(r,s=5): return cv2.GaussianBlur(cv2.medianBlur(r.astype('f'),5),(0,0),s)
if 'L' in WHICH:
    D='/home/claude/work/film/full/l'; m=mist(D); P,d=world(cam((1.4,33.05,.40),(12.5,36.6,.80),27),m,.5,200); W=m.shape[1]; b=P[...,1]-35.6; sky=m>.995
    r=np.where(sky,.016,np.where(b>.25,.016*np.clip(b/d*2.6,0,1),.0075*np.clip((-b-.3)/d*1.3,0,1)))*W; r=np.where(b>.25,r,smooth(r)); r=np.where(np.abs(b)<.25,0,r).astype('f'); print('L',W,'far',np.percentile(r,[10,50,90,99]).round(1))
    for n,q in (('amb',84),('led',86)): PL.put(soft(lay(D,n),r),OUT+f'l_{n}.webp',None,q)
if 'J' in WHICH:
    D='/home/claude/work/film/full/j'; m=mist(D); P,d=world(cam((74,-27,2.2),(147.5,-9.8,37.4),46),m,5,260); W=m.shape[1]; sky=m>.995; r=np.where(sky,.004,.011*np.clip((120-P[...,0])/40,0,1)*(P[...,2]<27))*W; r=np.where(sky,r,smooth(r)).astype('f'); print('J',W,np.percentile(r,[10,50,90,99]).round(1))
    for n,q in (('amb',86),('led',84)): PL.put(soft(lay(D,n),r),OUT+f'j_{n}.webp',None,q)
if 'F' in WHICH:
    D='/mnt/user-data/uploads/claude-blend/out/re_tx/film/F'; m=mist(D); P,d=world(cam((0,-83,41.),(0,16,5.5),23),m,20,320); W=m.shape[1]; sky=m>.995; r=np.where(sky,.0016,.0060*np.clip((P[...,2]-1.0)/7,0,1))*W; r=np.where(sky,r,smooth(r,4)).astype('f'); print('F',W,np.percentile(r,[10,50,90,99]).round(1)); w=W; k=w/3024
    PL.put(soft(lay(D,'flat'),r),OUT+'f_flat.webp',None,84)
    for n,wd in(('m0',2074),('m2',2074),('m1',1300),('m3',1300)): x=soft(lay(D,n),r); PL.put(bloomed(x,k) if n in('m0','m2') else x,OUT+f'f_{n}.webp',wd,84)
    a=soft(lay(D,'amb'),r); h=a.shape[0]; y0=int(.094*h); far=(m>.995)[...,None]; sk=a[int(.05*h):int(.085*h)].mean((0,1)); yy=np.arange(h)[:,None,None]; hz=np.exp(-np.maximum(yy-y0,0)/(.030*h))*(yy>=y0-1); up=np.exp(-np.maximum(y0-yy,0)/(.05*h))*(yy<y0)
    a=a+far*(hz*sk*np.array([1.05,.95,.90],'f')*1.0+up*sk*np.array([.55,.36,.22],'f')*.9+hz*sk*np.array([.55,.36,.22],'f')*.9); PL.put(a.astype('f'),OUT+'f_amb.webp',2592,84)
