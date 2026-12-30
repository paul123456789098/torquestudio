# unwrapped (angle x profile) colour maps of the wooden parts, for the Cycles reference; the page computes the same mapping in the shader
import numpy as np, cv2, math
from wheelgeo import *
import os, sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tools')); import originals; originals.need('wood_alb')
sheet=cv2.imread('../tex/wood_alb.png').astype(np.float32); N=sheet.shape[0]; K=N/320.0
def samp(X,Y): return cv2.remap(sheet,np.mod(X*K,N).astype(np.float32),np.mod(Y*K,N).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
P=profiles()
def prof(p,h):
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); s=(np.arange(h)+.5)/h*L[-1]
    return np.interp(s,L,p[:,0]),np.interp(s,L,p[:,1]),s
def seg(th,off): 
    q=(th+off)/(TAU/8); k=np.floor(q).astype(int); a=(q-k-.5)*TAU/8; return k%8,a
def out(name,col,mask):
    cv2.imwrite(name+'_c.png',np.clip(col,0,255).astype(np.uint8)[::-1]); cv2.imwrite(name+'_m.png',(np.clip(mask,0,1)*255).astype(np.uint8)[::-1])
W=8192; th=(np.arange(W)+.5)/W*TAU
BLK=np.array([14,12,12],np.float32); BR=np.array([92,160,214],np.float32)
def comp(c,m,col): return c*(1-m[...,None])+col*m[...,None]
def line(d,w,aa): return np.clip((w/2-np.abs(d))/aa+.5,0,1)
for name,H in (('cone',1024),('apron',512),('rimwood',768)):
    r,z,s=prof(P[name],H); R=r[:,None]*np.ones((1,W)); S=s[:,None]*np.ones((1,W)); T=np.ones((H,1))*th[None,:]
    if name=='cone':
        k,a=seg(T,TAU/16); sg=np.where(k%2==0,1,-1); pr=k//2; X=R*np.cos(a)+40+pr*83; Y=sg*R*np.sin(a)+60+pr*71
        bl=line(R*np.sin(np.abs(a)-TAU/16),1.9,.12); br=np.zeros_like(bl)
    elif name=='apron':
        k,a=seg(T,0); sg=np.where(k%2==0,1,-1); pr=k//2; X=sg*R*np.sin(a)+150+pr*67; Y=R*np.cos(a)-250+pr*78
        bl=line(R*np.sin(np.abs(a)-TAU/16),1.9,.1); br=np.zeros_like(bl)
    else:
        k,a=seg(T,TAU/16); sg=np.where(k%2==0,1,-1); pr=k//2; X=sg*a*380+160+pr*91; Y=S+20+pr*83
        bl=line(R*np.sin(np.abs(a)-TAU/16),1.4,.1); top=(z[:,None]>145)*np.ones((1,W)); br=np.maximum(line(R-391.0,1.1,.1),line(R-366.0,1.1,.1))*top; bl*=1-br
    c=samp(X,Y); c=comp(c,bl,BLK); c=comp(c,br,BR); out(name,c,br); print(name,c.shape,s[-1])
