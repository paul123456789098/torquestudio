# Open Image Denoise through its C interface, for light passes that Blender leaves noisy
import ctypes as C, numpy as np, glob
_L=C.CDLL(glob.glob('/usr/local/lib/python3.13/dist-packages/bpy/lib/libOpenImageDenoise.so.2')[0]); P=C.c_void_p
for n,r,a in(('oidnNewDevice',P,[C.c_int]),('oidnCommitDevice',None,[P]),('oidnNewFilter',P,[P,C.c_char_p]),('oidnSetSharedFilterImage',None,[P,C.c_char_p,P,C.c_int]+[C.c_size_t]*5),('oidnSetFilterBool',None,[P,C.c_char_p,C.c_bool]),('oidnSetFilterInt',None,[P,C.c_char_p,C.c_int]),('oidnCommitFilter',None,[P]),('oidnExecuteFilter',None,[P]),('oidnReleaseFilter',None,[P]),('oidnGetDeviceError',C.c_int,[P,C.POINTER(C.c_char_p)])): f=getattr(_L,n); f.restype=r; f.argtypes=a
_D=_L.oidnNewDevice(1); _L.oidnCommitDevice(_D)
def _run(imgs,hdr=False,clean=False):
    f=_L.oidnNewFilter(_D,b'RT'); k=[]; h,w=imgs['color' if 'color' in imgs else 'albedo' if 'albedo' in imgs else 'normal'].shape[:2]
    for n,a in imgs.items(): a=np.ascontiguousarray(a,np.float32); k.append(a); _L.oidnSetSharedFilterImage(f,n.encode(),a.ctypes.data,3,w,h,0,12,w*12)
    o=np.zeros((h,w,3),np.float32); _L.oidnSetSharedFilterImage(f,b'output',o.ctypes.data,3,w,h,0,12,w*12); hdr and _L.oidnSetFilterBool(f,b'hdr',True); clean and _L.oidnSetFilterBool(f,b'cleanAux',True); _L.oidnCommitFilter(f); _L.oidnExecuteFilter(f); e=C.c_char_p(); c=_L.oidnGetDeviceError(_D,C.byref(e)); _L.oidnReleaseFilter(f)
    if c: raise RuntimeError(e.value)
    return o
def denoise(c,alb=None,nrm=None):
    if alb is None: return _run({'color':c},True)
    a=_run({'albedo':alb}); n=_run({'normal':nrm}); return _run({'color':c,'albedo':a,'normal':n},True,True)
def all_passes(cs,alb,nrm): a=_run({'albedo':alb}); n=_run({'normal':nrm}); return {k:_run({'color':c,'albedo':a,'normal':n},True,True) for k,c in cs.items()}
