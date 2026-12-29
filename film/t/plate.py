# can the glass be taken off the picture and moved by itself? python3.13 t/plate.py a b t
import sys,json,cv2,numpy as np; sys.path.insert(0,'/home/claude/film')
from encode import load; from flow import camera,unproj,proj
AS=16/9; W,H=1280,720; R='/home/claude/film/frames/final/dome/%03d'
def rgb(k):
    L=load(R%k+'.exr'); im=(L['RGB'] if 'RGB' in L else np.stack([L[c] for c in 'RGB'],-1)).astype(np.float32); return cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
def zb(k): z=np.load(R%k+'_b.npz')['z'].astype(np.float32); return cv2.resize(z,(W,H),interpolation=cv2.INTER_NEAREST)
cam=lambda k:camera(json.load(open(R%k+'.json')))
def remap(im,uv): return cv2.remap(im,(uv[...,0]*W-.5).astype(np.float32),((1-uv[...,1])*H-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
a,b,t=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); K=lambda k:json.load(open(R%k+'.json'))
P0=rgb(0); c0=cam(0); out=[]
def parts(k):
    I=rgb(k); P=unproj(cam(k),zb(k).astype(np.float64)); pl=remap(P0,proj(c0,P)); return I,pl
def show(x): x=np.clip(x*1.4,0,None); return (np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1]
A,pa=parts(a); B,pb=parts(b)
D=A-pa; print('diff where no glass (left third)',np.abs(D[:, :300]).mean(),'overall',np.abs(D).mean())
cv2.imwrite('look/pl_a.jpg',np.vstack([np.hstack([show(A),show(pa)]),np.hstack([show(np.maximum(D,0)),show(np.maximum(-D,0))])])[::1,::1],[1,88])
