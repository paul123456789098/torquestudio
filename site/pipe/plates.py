# light layers of the still scenes -> pictures for the browser. scene light is kept on a logarithmic scale
import sys,os,json,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film as F
A=.004; M=15.; K=np.log2(M/A+1)
def enc(x): return np.log2(np.clip(x,0,M)/A+1)/K
def dec(y): return (2**(y*K)-1)*A
def put(x,out,w=None,q=86,seed=0):
    h0,w0=x.shape[:2]
    if w and w<w0: x=cv2.resize(x,(w,int(round(h0*w/w0))),interpolation=cv2.INTER_AREA)
    b=F.u8(enc(x),seed); cv2.imwrite(out,b[:,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,q]); print(os.path.basename(out),b.shape[1],b.shape[0],round(os.path.getsize(out)/1e3),'KB',flush=True)
def depth(m,near,far,out,w,n0,skyfill=False):
    from pack import depth8
    h=int(round(m.shape[0]*w/m.shape[1])); b=depth8(m,near,far,w,h,n0); cv2.imwrite(out,b,[cv2.IMWRITE_WEBP_QUALITY,101]); print(os.path.basename(out),w,h,round(os.path.getsize(out)/1e3),'KB',flush=True)
