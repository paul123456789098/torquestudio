"""read Cycles multilayer files: {layer: float32 array, top row first}"""
import numpy as np
def layers(path):
    import OpenEXR; D={}
    for p in OpenEXR.File(path).parts:
        for k,c in p.channels.items():
            x=np.asarray(c.pixels,np.float32); n=k.replace('ViewLayer.',''); D[n.replace('Combined_','')]=x[...,:3] if x.ndim==3 else x
    if 'Vector.X' in D: D['Vector']=np.stack([D.pop('Vector.'+k) for k in 'XYZW'],2)
    return D
