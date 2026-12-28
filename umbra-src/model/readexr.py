import OpenEXR, numpy as np
def load(k):
    f=OpenEXR.File(f'/home/claude/umbra/tex/{k}.exr'); d={}
    for p in f.parts:
        for n,c in p.channels.items(): d[(p.name()+'.' if callable(getattr(p,'name',None)) and p.name() else '')+n]=c.pixels
    return d
if __name__=='__main__':
    import sys
    from PIL import Image
    ims=[]
    for k in ['mesh','knit','lace']:
        d=load(k); print(k,{n:a.shape for n,a in d.items()})
