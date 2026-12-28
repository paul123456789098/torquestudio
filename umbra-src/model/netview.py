import sys; sys.path.insert(0,'.')
from readexr import load
import numpy as np
from PIL import Image
L='ViewLayer.Combined.ViewLayer.Combined'
D={k:load('net/'+k) for k in sys.argv[1].split(',')}
def tm(x): return (np.clip(x,0,1)**(1/2.2)*255).astype(np.uint8)
o=[]
for k,d in D.items():
    c=d[L]; a=c[...,3:4]; print(k,'max',c[...,:3].max(),'mean',c[...,:3].mean(),'cover',a.mean()); o.append(tm(np.tile(c[...,:3]/np.percentile(c[...,:3],99.5),(2,2,1))[:c.shape[0]*3//2,:c.shape[1]*3//2]))
d=D[list(D)[0]]; n=np.stack([d['ViewLayer.Normal.ViewLayer.Normal.'+x] for x in 'XYZ'],-1); a=d[L][...,3:4]; pass; o.append(((n*.5+.5)*a*255).clip(0,255).astype(np.uint8)[...,:3])
s=700; W=Image.new('RGB',(s*2,s*((len(o)+1)//2)))
for i,x in enumerate(o): W.paste(Image.fromarray(x).resize((s,s),Image.LANCZOS),(i%2*s,i//2*s))
W.save('/home/claude/umbra/out/sec.jpg',quality=90)
