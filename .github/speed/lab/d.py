import sys,numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int);b=np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(int)
d=np.abs(a-b);m=d.max(2);n=m.size
ys,xs=np.where(m>2)
print('max',m.max(),'mean %.4f'%d.mean(),' '.join('>%d: %.4f%%'%(t,(m>t).sum()/n*100) for t in(0,1,2,4,8)),'box>2',(xs.min(),ys.min(),xs.max(),ys.max()) if len(xs) else None)
if len(sys.argv)>3: Image.fromarray(np.clip(d*int(sys.argv[4]) if len(sys.argv)>4 else d*20,0,255).astype('uint8')).save(sys.argv[3])
