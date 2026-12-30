# the two smooth maps every material leans on, kept as what they are made of: the random corners of the noise (32 32 8 16 32 64 cells) and the grain of the veneer as a 256 x 256 cubic spline.
# tex.js turns them back into 512 x 512 pictures on the graphics chip. Needs web/data/tex/warp.png from warp.py
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import numpy as np, cv2, zlib, scipy.ndimage as nd
rng=np.random.default_rng(4); L=[rng.random((c,c)) for c in (32,32,8,16,32,64)]
im=cv2.imread(ROOT+'/tex/warp.png'); w=(im[...,2].astype(float)*256+im[...,1])/65535*32-16; n=256; c=(np.arange(n)+.5)*2-.5; yy,xx=np.meshgrid(c,c,indexing='ij'); f=nd.map_coordinates(w,[yy,xx],order=3,mode='grid-wrap'); p=nd.spline_filter(f,order=3,mode='grid-wrap')
q=np.round((p+16)/32*65535).astype(np.int64); d=q.copy(); d[1:,1:]=q[1:,1:]-q[1:,:-1]-q[:-1,1:]+q[:-1,:-1]; d[0,1:]=q[0,1:]-q[0,:-1]; d[1:,0]=q[1:,0]-q[:-1,0]; z=np.where(d<0,-2*d-1,2*d).astype(np.uint16).ravel()
noise=np.concatenate([np.round(l*65535).astype(np.uint16).ravel() for l in L]); raw=(z&255).astype(np.uint8).tobytes()+(z>>8).astype(np.uint8).tobytes()+(noise&255).astype(np.uint8).tobytes()+(noise>>8).astype(np.uint8).tobytes()
o=zlib.compressobj(9,zlib.DEFLATED,-15); b=o.compress(raw)+o.flush(); open(ROOT+'/web/data/tex/maps.bin','wb').write(b); print(len(b)//1024,'KB, was',(371684+529671)//1024)
