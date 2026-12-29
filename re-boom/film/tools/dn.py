# opens a render with its light groups one picture at a time, cleans every light by itself
import numpy as np,sys
import OpenImageIO as oiio
class Parts:
    def __init__(s,p):
        s.p=p;s.i=oiio.ImageInput.open(p);s.m={};k=0
        while s.i.seek_subimage(k,0):
            q=s.i.spec();n=q.channelnames[0].replace('ViewLayer.','');c=n.split('.')[-1];n=n[:-len(c)-1] if q.nchannels>1 else n
            s.m[n]=(k,q.nchannels);k+=1
    def keys(s): return list(s.m)
    def __contains__(s,k): return k in s.m
    def __getitem__(s,k): i,n=s.m[k];a=s.i.read_image(i,0,0,n,oiio.FLOAT);return np.asarray(a,np.float32) if n>1 else np.asarray(a,np.float32)[...,0] if np.asarray(a).ndim==3 else np.asarray(a,np.float32)
    def get(s,k,d=None): return s[k] if k in s else d
def parts(p): return Parts(p)
_d=None
def clean(c,alb,nor,mb=900):
    global _d
    import pyoidn as o
    if _d is None: _d=o.Device();_d.commit()
    c=np.ascontiguousarray(np.nan_to_num(c[...,:3]),np.float32);alb=np.ascontiguousarray(alb[...,:3],np.float32);nor=np.ascontiguousarray(nor[...,:3],np.float32);r=np.zeros_like(c);f=o.Filter(_d,'RT')
    f.set_image('color',c,o.OIDN_FORMAT_FLOAT3);f.set_image('albedo',alb,o.OIDN_FORMAT_FLOAT3);f.set_image('normal',nor,o.OIDN_FORMAT_FLOAT3);f.set_image('output',r,o.OIDN_FORMAT_FLOAT3);f.set_bool('hdr',True)
    try: f.set_int('maxMemoryMB',mb)
    except Exception as e: print('no limit',e)
    f.commit();f.execute();e=_d.get_error()
    if e: print('oidn',e)
    return r
if __name__=='__main__':
    d=parts(sys.argv[1])
    for k in d.keys(): v=d[k];print(k,v.shape,round(float(np.nan_to_num(np.minimum(v,1e4)).mean()),4))
