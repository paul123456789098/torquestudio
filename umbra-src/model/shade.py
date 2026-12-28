import numpy as np, sys
from PIL import Image
from readexr import load
def look(k,tile=2):
    d=load(k); g=lambda n:next(a for m,a in d.items() if n in m)
    al=g('Combined')[...,3]; z=g('Position.Z'); N=np.stack([next(a for m,a in d.items() if m.endswith('Normal.'+c)) for c in 'XYZ'],-1); ao=g('Ambient Occlusion')[...,0]
    N=np.tile(N,(tile,tile,1)); ao=np.tile(ao,(tile,tile)); al=np.tile(al,(tile,tile)); L=np.array([-.55,.5,.67]); L/=np.linalg.norm(L); h=L+np.array([0,0,1]); h/=np.linalg.norm(h)
    dif=np.clip((N*L).sum(-1),0,1); sp=np.clip((N*h).sum(-1),0,1)**24; c=(.10+.9*dif)*ao[...]*.8+.18*sp*ao; c=np.where(al>.5,c,.02); im=np.clip(c,0,1)**(1/2.2); print(k,'z',np.percentile(z[al[:z.shape[0],:z.shape[1]]>.5],[1,99]).round(2),'holes %.2f'%(1-al.mean())); return Image.fromarray((im*255).astype(np.uint8))
a=[look(k).resize((660,660),Image.LANCZOS) for k in ['mesh','knit','lace']]; s=Image.new('L',(1980,660)); [s.paste(x,(i*660,0)) for i,x in enumerate(a)]; s.save('/home/claude/umbra/out/cloth.jpg',quality=90)
