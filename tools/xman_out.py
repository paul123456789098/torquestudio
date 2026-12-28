# final x-ray of the man as transmittance on white, 2880 wide, glasses and zip drawn as vectors at that size
import re
src=open('/home/claude/work/xman.py').read()
src=src[:src.index("cv2.imwrite('prev/xman.png'")]
exec(src)
from PIL import Image
K=2880/W; big=lambda x,i=cv2.INTER_CUBIC: cv2.resize(x,(2880,1616),interpolation=i)
# redraw the thin things sharper: layers were drawn 4x and 8x
def up(L):
    r=np.zeros((H*2,W*2),'f4'); return r
G2=big(G); M2=np.clip(big(M),0,2); O2=big(O); Z2=np.clip(big(Z),0,3); d2=np.clip(big(d,cv2.INTER_LANCZOS4),0,3)
t=np.exp(-(d2[...,None]*kO+(G2*.55)[...,None]*kG+((M2*1.45+Z2*1.25)[...,None])*kB+O2[...,None]*kO)); rgb=(t*255).clip(0,255).astype('uint8')
Image.fromarray(rgb).save('/home/claude/work/media/xman.webp',quality=86,method=6); Image.fromarray(rgb[330:720,960:1920]).resize((1440,585)).save('/home/claude/work/prev/mm.jpg',quality=90)
Image.fromarray(rgb[1000:1616,1100:1780]).save('/home/claude/work/prev/mm2.jpg',quality=90)
import os; print(os.path.getsize('/home/claude/work/media/xman.webp'))
for i,n in ((0,'eyes'),(120,'still')):
    c=cv2.imread(f'/home/claude/work/hero_o/c{i:03d}.png')[:,:,::-1]; al=cv2.imread(f'/home/claude/work/hero_o/a{i:03d}.png',0); Image.fromarray(np.dstack([c,al])).save(f'/home/claude/work/media/{n}.webp',quality=90,method=6,alpha_quality=95,exact=True); print(n,os.path.getsize(f'/home/claude/work/media/{n}.webp'))
