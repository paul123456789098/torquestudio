import cv2,numpy as np,os,sys
from PIL import Image
SRC=sys.argv[1] if len(sys.argv)>1 else '/home/claude/work/mac/out/re_undergrove/'; o='/home/claude/torquestudio/re/undergrove/assets/'
r=lambda n:cv2.imread(SRC+n+'.png',cv2.IMREAD_UNCHANGED)[:,:,:3][:,:,::-1].astype(np.float32)/65535
srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-9),1/2.4)-.055)
def save(a,n,wh,q):
    if a.shape[1]!=wh[0]: a=cv2.resize(a,wh,interpolation=cv2.INTER_AREA)
    if a.ndim==2: a=a[...,None].repeat(3,-1)
    Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(o+n,'WEBP',quality=q,method=6); print(n,wh,q,os.path.getsize(o+n)//1024,'KB')
which=sys.argv[2].split(',') if len(sys.argv)>2 else ['skin','face','hgt']
if 'skin' in which:
    a,n,s=r('skin_alb'),r('skin_nrm'),r('skin_sky')/.32; W=min(a.shape[1],3072); Hh=int(round(W*a.shape[0]/a.shape[1])); save(srgb(a),'skin_a.webp',(W,Hh),80)
    W2=min(W,2560); save(np.stack([n[...,0],n[...,1],np.sqrt(np.clip(s[...,0],0,1))],-1),'skin_n.webp',(W2,int(round(W2*1.2))),82)
    h=np.load(SRC+'skin_H0.npy') if os.path.exists(SRC+'skin_H0.npy') else np.load('/home/claude/work/mac/out/re_undergrove/skin_H0.npy'); h=cv2.GaussianBlur(h.astype(np.float32),(0,0),2.2)[::-1]; print('skin H',h.min(),h.max()); np.save('/home/claude/work/geo/skinH.npy',h); lo,hi=-1.0,1.4; save((h-lo)/(hi-lo),'skin_h.webp',(320,384),90)
if 'face' in which:
    a,n,s=r('face_alb'),r('face_nrm'),r('face_sky')/.32; W=min(a.shape[1],1536); save(srgb(a),'face_a.webp',(W,W),84); save(np.stack([n[...,0],n[...,1],np.sqrt(np.clip(s[...,0],0,1))],-1),'face_n.webp',(W,W),86)
if 'hgt' in which:
    h=cv2.imread('/mnt/user-data/uploads/claude-blend/out/re_undergrove/soil_hgt.png',cv2.IMREAD_UNCHANGED)[:,:,0].astype(np.float32)/65535; h=cv2.GaussianBlur(cv2.resize(h,(768,768),interpolation=cv2.INTER_AREA),(0,0),1.1); print('soil h',h.min(),h.max(),h.mean()); save((h-.25)/.6,'soil_h.webp',(512,512),88)
