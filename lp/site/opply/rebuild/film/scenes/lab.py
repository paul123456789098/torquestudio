# print a label on a frame the way the page does: every pixel looks for the paper cylinder
import numpy as np,cv2,json
R,Z0,Z1=.4122,.105,.675
def dec(x): return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def enc(x): x=np.clip(x,0,1); return np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055)
def uv(m,h,w):
    """angle and height on the paper for every pixel, nan where there is none"""
    M=np.linalg.inv(np.array(m,float).reshape(4,4)); x=(np.arange(w)+.5)/w*2-1; y=1-(np.arange(h)+.5)/h*2; X,Y=np.meshgrid(x,y); a=np.stack([X,Y,-np.ones_like(X),np.ones_like(X)],-1)@M.T; b=np.stack([X,Y,np.ones_like(X),np.ones_like(X)],-1)@M.T; o=a[...,:3]/a[...,3:]; e=b[...,:3]/b[...,3:]; d=e-o; A=d[...,0]**2+d[...,1]**2; B=o[...,0]*d[...,0]+o[...,1]*d[...,1]; C=o[...,0]**2+o[...,1]**2-R*R; D=B*B-A*C; t=(-B-np.sqrt(np.maximum(D,0)))/A; p=o+d*t[...,None]; ok=(D>0)&(p[...,2]>Z0)&(p[...,2]<Z1)&(t>0); th=np.arctan2(p[...,0],-p[...,1]); return ok,th,(p[...,2]-Z0)/(Z1-Z0)
def stamp(img,m,tex,turn=0.,blur=0.):
    h,w=img.shape[:2]; ok,th,v=uv(m,h,w); u=(.254+(th+turn)/(2*np.pi))%1; T=tex.astype(np.float32)/255; H,W=T.shape[:2]; s=cv2.remap(cv2.GaussianBlur(T,(0,0),1.1),(u*W).astype(np.float32),((1-v)*H).astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); k=np.where(ok[...,None],dec(s),1).astype(np.float32); k=cv2.GaussianBlur(k,(0,0),max(.6,blur)); return (enc(dec(img)*k)).astype(np.float32)
