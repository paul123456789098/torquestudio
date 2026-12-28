# bakes -> small pictures for the page
import sys, os, numpy as np, cv2; sys.path.insert(0,'/home/claude/work')
from exr import rd
from PIL import Image
B=sys.argv[1]; O='/home/claude/work/assets/'; tot=0
def sv(a,n,q):
    global tot
    rng=np.random.default_rng(3); a=np.clip(a*255+(rng.random(a.shape[:2])-.5)[...,None]*(.8 if a.ndim==3 else 0) if a.ndim==3 else a*255+(rng.random(a.shape)-.5)*.8,0,255).round().astype('uint8'); Image.fromarray(a).save(O+n+'.webp',quality=q,method=6); s=os.path.getsize(O+n+'.webp'); tot+=s; print(n,a.shape,s)
for k in ('nulla','kastel','vitrine','grava','parapet','subject','empty'):
    p=f'{B}/tray_{k}.exr'
    if os.path.exists(p): e=rd(p).mean(2)/.28; e=cv2.resize(e,(1536,1180),interpolation=cv2.INTER_AREA) if e.shape[1]>1536 else e; sv(np.sqrt(np.clip(e/3,0,1)),'tray_'+k,88)
p=f'{B}/belt.exr'
if os.path.exists(p): e=rd(p).mean(2)/.0135; e=cv2.resize(e,(768,768),interpolation=cv2.INTER_AREA); sv(np.sqrt(np.clip(e/3,0,1)),'belt',86)
def clean(a, m, s):
    w=cv2.GaussianBlur(m,(0,0),s)+1e-4; return cv2.GaussianBlur(a*m,(0,0),s)/w
for k in ('nulla','kastel','vitrine','grava','parapet','subject'):
    if not os.path.exists(f'{B}/{k}_ao0.npy'): continue
    a,b,e=[np.load(f'{B}/{k}_{x}.npy')[...,0].astype('f4') for x in ('ao0','ao1','edge')]; W=1536 if k=='nulla' else 1024
    # empty texels take the value of their neighbours, so that filtering never pulls black in
    m=((a>0)|(e>0)).astype('f4'); f=lambda x: np.where(m>0,x,clean(x,m,6)); a,b,e=f(a),f(b),f(e); a=cv2.GaussianBlur(a,(0,0),.7*a.shape[0]/1024); b=cv2.GaussianBlur(b,(0,0),.9*a.shape[0]/1024)
    ed=np.clip((1-e-.10)/.55,0,1)**.8; s=np.dstack([np.clip(a,0,1)**.5,np.clip(b,0,1)**.5,ed]); s=cv2.resize(s,(W,W),interpolation=cv2.INTER_AREA); sv(s,'map_'+k,84)
print('total',tot)
