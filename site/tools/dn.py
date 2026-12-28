# lightmap denoiser: Intel Open Image Denoise (the library that ships with bpy), filter made for light maps
import ctypes as C, numpy as np, os, glob
D='/usr/local/lib/python3.13/dist-packages/bpy/lib/'
def _load():
    for p in sorted(glob.glob(D+'libtbb*.so*')): 
        try: C.CDLL(p,C.RTLD_GLOBAL)
        except Exception: pass
    for n in ('libOpenImageDenoise_core.so.2.5.0','libOpenImageDenoise.so.2'):
        L=C.CDLL(D+n,C.RTLD_GLOBAL)
    return L
_L=_load(); v=C.c_void_p
_L.oidnNewDevice.restype=v; _L.oidnNewDevice.argtypes=[C.c_int]; _L.oidnCommitDevice.argtypes=[v]; _L.oidnNewFilter.restype=v; _L.oidnNewFilter.argtypes=[v,C.c_char_p]
_L.oidnSetSharedFilterImage.argtypes=[v,C.c_char_p,v,C.c_int,C.c_size_t,C.c_size_t,C.c_size_t,C.c_size_t,C.c_size_t]; _L.oidnSetFilterBool.argtypes=[v,C.c_char_p,C.c_bool]; _L.oidnCommitFilter.argtypes=[v]; _L.oidnExecuteFilter.argtypes=[v]; _L.oidnGetDeviceError.argtypes=[v,C.POINTER(C.c_char_p)]; _L.oidnGetDeviceError.restype=C.c_int; _L.oidnReleaseFilter.argtypes=[v]
_dev=_L.oidnNewDevice(1); _L.oidnCommitDevice(_dev)
def err():
    m=C.c_char_p(); e=_L.oidnGetDeviceError(_dev,C.byref(m)); return e,(m.value or b'').decode()
def denoise(a,directional=False):
    a=np.ascontiguousarray(a.astype(np.float32)); o=np.empty_like(a); h,w,_=a.shape; f=_L.oidnNewFilter(_dev,b'RT')
    _L.oidnSetSharedFilterImage(f,b'color',a.ctypes.data,3,w,h,0,12,w*12); _L.oidnSetSharedFilterImage(f,b'output',o.ctypes.data,3,w,h,0,12,w*12); _L.oidnSetFilterBool(f,b'hdr',True); _L.oidnCommitFilter(f); _L.oidnExecuteFilter(f); e=err(); _L.oidnReleaseFilter(f)
    if e[0]: raise RuntimeError(e)
    return o
if __name__=='__main__':
    import time; x=np.random.rand(512,512,3).astype(np.float32)*.2+.4; t=time.time(); y=denoise(x); print(x.std(),y.std(),round(time.time()-t,2),'s')
