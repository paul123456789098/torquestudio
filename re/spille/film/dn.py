# denoise every light group of a raw render, one after another: dn.py path_without_ext group,group,...
import sys,ctypes as C,numpy as np,OpenEXR,glob,time
L=C.CDLL(glob.glob('/usr/local/lib/python3.13/dist-packages/bpy/lib/libOpenImageDenoise.so.2')[0])
for n,r,a in (('oidnNewDevice',C.c_void_p,[C.c_int]),('oidnCommitDevice',None,[C.c_void_p]),('oidnNewFilter',C.c_void_p,[C.c_void_p,C.c_char_p]),('oidnSetSharedFilterImage',None,[C.c_void_p,C.c_char_p,C.c_void_p,C.c_int]+[C.c_size_t]*5),('oidnSetFilterBool',None,[C.c_void_p,C.c_char_p,C.c_bool]),('oidnSetFilterInt',None,[C.c_void_p,C.c_char_p,C.c_int]),('oidnCommitFilter',None,[C.c_void_p]),('oidnExecuteFilter',None,[C.c_void_p]),('oidnReleaseFilter',None,[C.c_void_p]),('oidnGetDeviceError',C.c_int,[C.c_void_p,C.POINTER(C.c_char_p)])): f=getattr(L,n); f.restype=r; f.argtypes=a
dev=L.oidnNewDevice(1); L.oidnCommitDevice(dev)
def run(col,alb=None,nrm=None,hdr=True,name=b'color',clean=False):
    h,w=col.shape[:2]; out=np.zeros((h,w,3),np.float32); f=L.oidnNewFilter(dev,b'RT'); I=lambda n,a: L.oidnSetSharedFilterImage(f,n,a.ctypes.data,3,w,h,0,0,0); I(name,col); I(b'output',out)
    if alb is not None: I(b'albedo',alb); I(b'normal',nrm); L.oidnSetFilterBool(f,b'cleanAux',clean)
    if name==b'color': L.oidnSetFilterBool(f,b'hdr',hdr)
    L.oidnSetFilterInt(f,b'maxMemoryMB',1500); L.oidnCommitFilter(f); L.oidnExecuteFilter(f); e=C.c_char_p(); 
    if L.oidnGetDeviceError(dev,C.byref(e)): print('OIDN',e.value)
    L.oidnReleaseFilter(f); return out
p,G=sys.argv[1],sys.argv[2].split(','); t=time.time(); F=OpenEXR.File(p+'_raw.exr'); ch={}
for q in F.parts:
    for k,v in q.channels.items(): ch[(q.name()+'.' if len(F.parts)>1 else '')+k]=v
def g(n):
    ks=[k for k in ch if n in k]; a=[]
    for k in ks:
        x=ch[k].pixels
        if x.ndim==3: return np.ascontiguousarray(x[...,:3].astype(np.float32))
    for c in 'RGB': 
        m=[k for k in ks if k.endswith('.'+c)] or [k for k in ks if k.endswith('.'+dict(R='X',G='Y',B='Z')[c])]; a.append(ch[m[0]].pixels.astype(np.float32))
    return np.ascontiguousarray(np.stack(a,2))
alb=run(g('Denoising Albedo'),name=b'albedo'); nrm=run(g('Denoising Normal'),name=b'normal'); parts=[]
def hdr(): return {'compression':OpenEXR.DWAA_COMPRESSION,'type':OpenEXR.scanlineimage}
for n in G: o=run(g('Combined_'+n),alb,nrm,clean=True); parts.append(OpenEXR.Part(hdr(),{'RGB':o.astype(np.float16)},n))
z=[k for k in ch if 'Depth' in k and 'Denois' not in k][0]; d=ch[z].pixels; d=d[...,0] if d.ndim==3 else d; parts.append(OpenEXR.Part({'compression':OpenEXR.ZIP_COMPRESSION,'type':OpenEXR.scanlineimage},{'depth.V':d.astype(np.float32)},'depth')); OpenEXR.File(parts).write(p+'.exr'); print('DN',p.split('/')[-1],alb.shape,round(time.time()-t,1),'s')
