import OpenEXR, numpy as np
def rd(p):
    with OpenEXR.File(p) as f:
        ch=f.channels(); k=list(ch.keys())
        if 'RGB' in ch: return ch['RGB'].pixels.astype('f4')
        if 'RGBA' in ch: return ch['RGBA'].pixels[...,:3].astype('f4')
        return np.stack([ch[c].pixels for c in 'RGB'],-1).astype('f4')
def tm(a,e=1.): return (np.clip((a*e)/(1+a*e*.55)*1.2,0,1)**(1/2.2)*255).astype('uint8')
