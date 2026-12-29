import os
"""float layers from the renderer: read, clean, mix"""
import OpenEXR,numpy as np,pyoidn
def layers(p):
    z=p[:-4]+'.npz'                       # a frame that was cut to size where it was made
    if os.path.exists(z): q=np.load(z); return {k:q[k].astype(np.float32) for k in q.files}
    d={}
    for q in OpenEXR.File(p).parts:
        n=q.name().split('.',1)[-1]; c=q.channels; k=list(c)
        a=c[k[0]].pixels if len(k)==1 else np.stack([c[x].pixels for x in sorted(k)],-1); d[n]=np.nan_to_num(a.astype(np.float32),posinf=6e4,neginf=0)
    return d
def clean(d,names=None,scale=None):
    """every light on its own, guided by the same surfaces"""
    al=np.clip(d['Denoising Albedo'],0,1); nr=np.clip(d['Denoising Normal'],-1,1); al=pyoidn.denoise(al,quality='high'); out={}
    for k in names or [k for k in d if k.startswith('Combined_')]:
        a=np.maximum(d[k][:,:,:3],0); out[k.replace('Combined_','')]=pyoidn.denoise(a.copy(),al.copy(),nr.copy(),hdr=True,quality='high')
    return out
