# the names on the wall are cast in blue glass: the open face of the glass in every letter. python3.13 glassin.py
import numpy as np, cv2, json
from scipy import ndimage as nd
from PIL import Image,ImageDraw,ImageFont
from noise import fbm
import wall2 as w2
Q=np.load('data/wall2.npz'); z=Q['z']; h,w=z.shape; W,H=float(Q['W']),float(Q['H']); px=W/(w-1); SS=4; U=w2.U
f=ImageFont.truetype('/home/claude/film/HG.ttf',int(round(w2.FS*U/px*SS))); f.set_variation_by_axes([w2.WG]); im=Image.new('L',(w*SS,h*SS)); d=ImageDraw.Draw(im); asc=f.getmetrics()[0]; em=w2.FS*U/px*SS; y=w2.Y0+.70*w2.FS
for it in w2.S:
    for j,s in enumerate(it):
        if j: y+=w2.IN
        x=(w2.X0-.045*w2.FS)*U/px*SS; yb=y*U/px*SS
        for k,c in enumerate(s): d.text((x,yb-asc),c,font=f,fill=255); x+=f.getlength(s[:k+1])-f.getlength(s[:k])+w2.LS*em
    y+=w2.PITCH
m=np.asarray(im); del im
# distance to the outline, inside plus, outside minus, in centimetres
a=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5); b=cv2.distanceTransform((m<=127).astype(np.uint8),cv2.DIST_L2,5); sd=(a-b)*px/SS; sd=cv2.resize(sd,(w,h),interpolation=cv2.INTER_AREA); sd=nd.gaussian_filter(sd,.6)
print('grid',w,h,'cell',px,'inside',(sd>0).mean(),'half stroke',np.percentile(sd[sd>0],99.5))
np.savez_compressed('data/inlay.npz',sd=np.clip(sd*4000,-32000,32000).round().astype(np.int16)); import os; print(os.path.getsize('data/inlay.npz')//1024,'KB')
# the same wall with steeper and deeper letters, so that the glass in them is dark blue almost to the edge
import inspect
src=inspect.getsource(w2.build); assert 'np.minimum(ins*1.7,.30)' in src; ns=dict(vars(w2)); ns['HR']=112.; exec(src.replace('np.minimum(ins*1.7,.30)','np.minimum(ins*3.4,.34)'),ns); z3,pos,_=ns['build'](w2.WR*w2.U/w); print(z3.shape,z3.min(),pos[0])
z3=z3[:h,:w] if z3.shape!=(h,w) else z3; np.savez_compressed('data/wall3.npz',z=z3.astype(np.float16),W=W,H=H); print(os.path.getsize('data/wall3.npz')//1024,'KB')
