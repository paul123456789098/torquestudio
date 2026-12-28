# web packing: images -> avif/webp , 16 bit planes -> predictor + deflate
import numpy as np, io, zlib, cv2, sys
from PIL import Image
P='/home/claude/w/pk/'
def deflate(b): c=zlib.compressobj(9,zlib.DEFLATED,-15,9,zlib.Z_DEFAULT_STRATEGY); return c.compress(b)+c.flush()
def u16(a,lo,hi): return np.clip(np.round((a-lo)/(hi-lo)*65535),0,65535).astype(np.uint16)
def plane16(q):
    """left/up average-free paeth-lite predictor (up+left-upleft), split bytes"""
    q=q.astype(np.int32); p=np.zeros_like(q); p[1:,1:]=q[1:,:-1]+q[:-1,1:]-q[:-1,:-1]; p[0,1:]=q[0,:-1]; p[1:,0]=q[:-1,0]; r=((q-p)&0xffff); r=((r<<1)^np.where(r&0x8000,0x1ffff,0))&0xffff; return (r&255).astype(np.uint8).tobytes()+(r>>8).astype(np.uint8).tobytes()
def save(n,b): open(P+n,'wb').write(b); print(n,len(b)//1024,'KB'); return len(b)
def srgb(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-9),1/2.4)-.055)
def img(n,a,q=70,sub='4:2:0',fmt='AVIF'):
    im=Image.fromarray(a); b=io.BytesIO()
    if fmt=='AVIF': im.save(b,'AVIF',quality=q,subsampling=sub,speed=4)
    elif fmt=='WEBP': im.save(b,'WEBP',quality=q,method=6)
    else: im.save(b,'WEBP',lossless=True,quality=100,method=6,exact=True)
    return save(n,b.getvalue())
def rs(a,w,h=None): return cv2.resize(a.astype(np.float32),(w,h or w),interpolation=cv2.INTER_AREA)
