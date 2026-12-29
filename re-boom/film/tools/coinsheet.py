# the tumbling coin as one sheet: colour on the left, coverage on the right
import sys,numpy as np;sys.path.insert(0,'/home/claude/work/film')
import OpenImageIO as oiio
from pack import enc,avif
N=36;C=6;f=[np.asarray(oiio.ImageInput.open(f'/home/claude/work/film/fin/coin_{k:02d}.exr').read_image(oiio.FLOAT),np.float32) for k in range(N)];S=f[0].shape[0];im=np.zeros((C*S,2*C*S,3),np.float32)
for k,x in enumerate(f): r,c=divmod(k,C);im[r*S:(r+1)*S,c*S:(c+1)*S]=enc(x[...,:3]);im[r*S:(r+1)*S,(C+c)*S:(C+c+1)*S]=np.clip(x[...,3:],0,1)
print(im.shape,round(avif(im,'/home/claude/work/film/web/dist/coin.avif',74,'4:4:4')/1024),'KB')
