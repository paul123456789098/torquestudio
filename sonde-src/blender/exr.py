import OpenEXR,numpy as np
def load(p):
    out={}
    for part in OpenEXR.File(p).parts:
        for k,ch in part.channels.items(): out[k]=ch.pixels
    return out
def rgb(o,key):
    for k,v in o.items():
        if key in k and v.ndim==3: return np.nan_to_num(v[...,:3].astype(np.float32))
    raise KeyError(key)
