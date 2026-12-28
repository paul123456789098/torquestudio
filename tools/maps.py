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
    if os.path.exists(p): e=rd(p)/.28; e=cv2.resize(e,(1536,1180),interpolation=cv2.INTER_AREA) if e.shape[1]>1536 else e; sv(np.sqrt(np.clip(e/3,0,1)),'tray_'+k,88)
p=f'{B}/belt.exr'
if os.path.exists(p): e=rd(p).mean(2)/.0135; e=cv2.resize(e,(768,768),interpolation=cv2.INTER_AREA); sv(np.sqrt(np.clip(e/3,0,1)),'belt',86)
BIG=('rim','arm','front','cheek','bridge','brow','top')
def inside(k, n):
    # texels that lie wholly inside their own island: borders may carry a neighbour's shade
    d=np.load(f'/home/claude/work/raw/{k}_atlas.npz'); r=np.zeros((n,n),bool); big=[]
    for i in range(len(d['names'])):
        uv=d[f'uv{i}']; f=d[f'f{i}']
        if np.ptp(uv,axis=0).max()<1e-6: continue
        lo=np.maximum((uv.min(0)*n).astype(int)-3,0); hi=np.minimum((uv.max(0)*n).astype(int)+4,n); q=np.zeros((hi[1]-lo[1],hi[0]-lo[0]),'uint8')
        for t in ((uv[f]*n-lo-.5)*16).round().astype('int32'): cv2.fillConvexPoly(q,t,1,shift=4)
        w=cv2.erode(q,np.ones((3,3),'uint8'),iterations=2); w=w if w.sum()>.3*q.sum() else cv2.erode(q,np.ones((3,3),'uint8')); w=w if w.sum()>.15*q.sum() else q; r[lo[1]:hi[1],lo[0]:hi[0]]|=w>0
        if str(d['names'][i]).startswith(BIG) and q.sum()>4000: big.append((lo,hi,w>0,q>0))
    return r, big
def clean(a, m, s):
    w=cv2.GaussianBlur(m,(0,0),s)+1e-4; return cv2.GaussianBlur(a*m,(0,0),s)/w
for k in ('nulla','kastel','vitrine','grava','parapet','subject'):
    if not os.path.exists(f'{B}/{k}_ao0.npy'): continue
    a,b,e=[np.load(f'{B}/{k}_{x}.npy')[...,0].astype('f4') for x in ('ao0','ao1','edge')]; W=1536 if k=='nulla' else 1024
    # empty texels take the value of their neighbours, so that filtering never pulls black in
    m,big=inside(k,a.shape[0]); from scipy.ndimage import distance_transform_edt as DT; ix=DT(~m,return_distances=False,return_indices=True); src=(a,b,e); a,b,e=[x[ix[0],ix[1]] for x in src]
    # a large visible part keeps its own shade for a few texels past its border
    pad=max(3,round(6*a.shape[0]/2048)); N=a.shape[0]
    for lo,hi,w,q in big:
        L=np.maximum(lo-pad,0); H=np.minimum(hi+pad,N); W0=np.zeros((H[1]-L[1],H[0]-L[0]),bool); y,x=lo[1]-L[1],lo[0]-L[0]; W0[y:y+w.shape[0],x:x+w.shape[1]]=w; dist,jx=DT(~W0,return_indices=True); z=(dist<=pad+2)&~W0
        for A,S in zip((a,b,e),src): v=S[L[1]:H[1],L[0]:H[0]]; A[L[1]:H[1],L[0]:H[0]][z]=v[jx[0],jx[1]][z]
    a=cv2.GaussianBlur(a,(0,0),.7*a.shape[0]/1024); b=cv2.GaussianBlur(b,(0,0),.9*a.shape[0]/1024)
    ed=np.clip((1-e-.10)/.55,0,1)**.8; s=np.dstack([np.clip(a,0,1)**.5,np.clip(b,0,1)**.5,ed]); s=cv2.resize(s,(W,W),interpolation=cv2.INTER_AREA); sv(s,'map_'+k,84)
print('total',tot)
