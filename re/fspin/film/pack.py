"""layers of light -> small grey pictures for the page + one json"""
import sys,os,json,numpy as np,cv2,pickle,time
from PIL import Image
from plates import *
OUT='/home/claude/work/cine/assets/'
WC=dict(K=(1.,.93,.84),B=(.90,.95,1.),S=(.95,.97,1.),**{f'D{i}':(.93,.965,1.) for i in range(8)}); RED=(1.,.022,.010)
def cleaned(p,names=None):
    c=p+'.pkl'
    if os.path.exists(c) and os.path.getmtime(c)>os.path.getmtime(p): return pickle.load(open(c,'rb'))
    t=time.time(); d=layers(p); L=clean(d,names); L['_z']=d.get('Depth'); pickle.dump(L,open(c,'wb')); print('cleaned',p,round(time.time()-t,1)); return L
def enc(a,name,q=80,top=99.95,cap=14.,mn=1e-3):
    s=float(min(cap,max(mn,np.percentile(a,top)))); e=np.clip(a/s,0,1)**(1/2.2)*255; r=np.random.default_rng(3).uniform(-.5,.5,a.shape); u=np.clip(e+r*.6+.5,0,255).astype(np.uint8); Image.fromarray(u).convert('RGB').save(OUT+name+'.avif',quality=q,speed=3,subsampling='4:2:0'); return round(s,5),os.path.getsize(OUT+name+'.avif')
def split(L,groups):
    """white lights share one picture of colour; what is left of each is grey"""
    wh=[g for g in groups if g in WC]; A={g:np.maximum(L[g],0)/np.array(WC[g],np.float32) for g in wh}; T=None
    if wh:
        s=sum(a/(np.percentile(a.max(2),98)+1e-4) for a in A.values()); s=cv2.GaussianBlur(s,(0,0),.8); m=s.max(2,keepdims=True); T=(s+.02)/(m+.02)
    V={}
    for g in groups: V[g]=np.maximum(L[g][:,:,0],0) if g not in WC else (A[g]*T).sum(2)/(T*T).sum(2)
    return V,T
def disp(z,w=480):
    """1/z, near things a little fat, soft"""
    z=np.where((z<=0)|(z>60),60,z); h=int(round(z.shape[0]*w/z.shape[1])); i=cv2.resize((1/z).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA); i=cv2.dilate(i,np.ones((3,3))); return cv2.GaussianBlur(i,(0,0),1.6)
