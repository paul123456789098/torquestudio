# value noise in four channels: R,G one octave of 32 cells, B,A four octaves from 8 cells. Replaces the per-pixel hashing
import numpy as np, cv2
N=512; rng=np.random.default_rng(4)
def oct(c):
    g=rng.random((c,c)); y,x=np.mgrid[0:N,0:N]/N*c; i=np.floor(x).astype(int); j=np.floor(y).astype(int); u=x-i; v=y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); a=g[j%c,i%c];b=g[j%c,(i+1)%c];d=g[(j+1)%c,i%c];e=g[(j+1)%c,(i+1)%c]; return (a*(1-u)+b*u)*(1-v)+(d*(1-u)+e*u)*v
def fbm(): return sum(oct(8*2**k)*.5**(k+1) for k in range(4))
o=np.stack([oct(32),oct(32),fbm(),fbm()],-1); im=(np.clip(o,0,1)*255+.5).astype(np.uint8); cv2.imwrite('web/data/tex/noise.png',im[...,[2,1,0,3]]); import os; print(os.path.getsize('web/data/tex/noise.png')//1024,'KB',o.mean((0,1)))
