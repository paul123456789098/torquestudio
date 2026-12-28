# map of the upper in (u,v): r = welded film (signed mm), g = dark heel (signed mm), b = padded collar, a stays 1
import numpy as np
from wrap import *
from PIL import Image
NU,NV=2048,768
def skin_at(side,x,s):
    """point of the skin above feather x at arc length s from the foam (s<0: measured from the edge)"""
    j=60; X=K.P[:,j,0]; Y=K.P[:,j,1]; m=np.where((np.sign(Y)==side)&(X<292))[0]; m=m[np.argsort(X[m])]; u=np.interp(x,X[m],K.u[m]); L=np.interp(u,np.r_[K.u,1],np.r_[K.len,K.len[0]]); e=np.where(np.asarray(s)<0,-np.asarray(s,float),L-np.asarray(s,float)); v=K.v_at(np.asarray(u,float),e); return K.samp(K.P,u,v),u,v
def path3(side,pts,n=240):
    p=np.array(pts,float); q,_,_=skin_at(side,p[:,0],p[:,1]); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; cs=CubicSpline(l,p); w=cs(np.linspace(0,l[-1],n)); return skin_at(side,w[:,0],w[:,1])[0]
def zones():
    u=(np.arange(NU)+.5)/NU; v=(np.arange(NV)+.5)/NV; U_,V_=np.meshgrid(u,v,indexing='ij'); P=K.samp(K.P,U_.ravel(),V_.ravel()); S=K.samp(K.S,U_.ravel(),V_.ravel()); L=np.interp(U_.ravel(),np.r_[K.u,1],np.r_[K.len,K.len[0]]); E=L-S; x,y,z=P.T
    big=[]
    for sd in (-1,1):
        pts=[(134.0,57),(126.5,44),(121.5,31),(121.0,19.5),(128,11.2),(144,8.6),(163,9.2),(177,13.6),(186,24.5),(192,37),(200.5,50)]
        if sd>0: pts=[(a+2,b*1.02) for a,b in pts]
        big.append(path3(sd,pts))
    d,_=cKDTree(np.concatenate(big)).query(P); band=6.6-d
    xb=PchipInterpolator([44,52,58,63,69,75,81,87,93,99,105,112,122],[100,96,89.5,83.5,78.8,77.0,79.0,85.5,95.5,104.5,109.2,109.0,104])(np.clip(z,44,122)); navy=(xb-x)*.86; navy=np.where((z>118)&(x<80),8.0,navy); navy=np.where(x>112,-30,navy); navy=np.where((z>112)&(x<62),np.maximum(navy,12),navy)
    edge=4.2-np.abs(navy+4.2)
    eye=np.where(x>112,14.5*sstep(110,124,x)-E,-9.); eye=np.where(x<112,-9,eye)
    rand=8.6-S; toe=(8.6+17.5*sstep(236,290,x)+2.2*np.sin(y*.075+.5)*sstep(240,280,x))-S
    vamp=np.where(x>206,5.6-np.abs(np.hypot((x-206)*.72,y*1.0)-(47-.02*y)),-9.)*1.0            # a rib across the flex line
    f=band
    for d2,k in ((edge,5.),(eye,6.),(rand,4.),(toe,5.),): f=smax(f,d2,k)
    f=np.where(navy>9,np.maximum(rand,-9)*0-9,f)
    pad=sstep(120,104,x)*sstep(27+3*np.sin(x*.06),19,E)
    R=lambda a:a.reshape(NU,NV)
    return R(np.clip(f,-8,8)),R(np.clip(navy,-8,8)),R(pad),R(x),R(y),R(z)
if __name__=='__main__':
    f,n,p,x,y,z=zones(); im=np.stack([f/16+.5,n/16+.5,p],-1).transpose(1,0,2); I=Image.fromarray((np.clip(im,0,1)*255+.5).astype(np.uint8)); I.save('/home/claude/umbra/tex/zone.png'); I.save('/home/claude/umbra/tex/zone.webp',lossless=True,method=6)
    import os; print(I.size,os.path.getsize('/home/claude/umbra/tex/zone.webp')//1024,'KB')
