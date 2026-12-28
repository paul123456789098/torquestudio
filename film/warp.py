# how good is the in-between: the shader's arithmetic, done here
import numpy as np,cv2,sys
def samp(a,x,y): return cv2.remap(a,x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def mid(A,B,f,g,zA,zB,al,FW=1920.):
    """A,B pictures h,w,3 float; f,g flows (small) in pixels of 1920; al share of B"""
    h,w=A.shape[:2]; k=w/FW; F=cv2.resize(f,(w,h),interpolation=cv2.INTER_LINEAR)*k; G=cv2.resize(g,(w,h),interpolation=cv2.INTER_LINEAR)*k; ZA=cv2.resize(zA,(w,h)); ZB=cv2.resize(zB,(w,h)); yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    ax,ay=xx.copy(),yy.copy(); bx,by=xx.copy(),yy.copy()
    for _ in range(4): fa=samp(F,ax,ay); gb=samp(G,bx,by); ax,ay=xx-al*fa[...,0],yy-al*fa[...,1]; bx,by=xx-(1-al)*gb[...,0],yy-(1-al)*gb[...,1]
    fa=samp(F,ax,ay); gb=samp(G,bx,by); ra=np.hypot(ax+al*fa[...,0]-xx,ay+al*fa[...,1]-yy)/k; rb=np.hypot(bx+(1-al)*gb[...,0]-xx,by+(1-al)*gb[...,1]-yy)/k; d=np.hypot(ax+fa[...,0]-bx,ay+fa[...,1]-by)/k
    za,zb=samp(ZA,ax,ay),samp(ZB,bx,by); near=lambda z:1-np.clip(np.log(np.maximum(z,8.)/8.)/np.log(8),0,1); n=np.clip((near(za)-near(zb))*22,-6,6); df=np.clip((d-2.5)/4.5,0,1); df=df*df*(3-2*df)
    wa=(1-al)*np.exp(-ra**2*.35)*(1-df+df/(1+np.exp(-n)))+1e-4*(1-al); wb=al*np.exp(-rb**2*.35)*(1-df+df/(1+np.exp(n)))+1e-4*al; s=wa+wb; return (samp(A,ax,ay)*(wa/s)[...,None]+samp(B,bx,by)*(wb/s)[...,None])
