import OpenEXR,numpy as np
def load(p):
    with OpenEXR.File(p) as f:
        ch=f.channels(); k=list(ch.keys())
        if 'RGB' in ch: return ch['RGB'].pixels.astype(np.float32)
        if 'RGBA' in ch: return ch['RGBA'].pixels.astype(np.float32)[...,:3]
        return np.stack([ch[c].pixels for c in ('R','G','B')],-1).astype(np.float32)
