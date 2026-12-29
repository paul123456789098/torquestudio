# the small upscaling net (SRVGGNetCompact, 64 wide, 32 deep, x4) as an onnx graph, read without torch and without running anything stored in the file
import sys,zipfile,pickle,io,collections,numpy as np,onnx
from onnx import helper as H,numpy_helper as NH,TensorProto as T
class Stub:
    def __init__(s,n): s.n=n
    def __call__(s,*a): raise RuntimeError('refused '+s.n)
def load(p):
    z=zipfile.ZipFile(p); root=z.namelist()[0].split('/')[0]
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if (m,n)==('collections','OrderedDict'): return collections.OrderedDict
            if (m,n)==('torch._utils','_rebuild_tensor_v2'): return lambda st,off,size,stride,*r: np.lib.stride_tricks.as_strided(st[off:],size,[k*4 for k in stride]).copy()
            if m=='torch' and n in('FloatStorage','HalfStorage'): return n
            raise pickle.UnpicklingError(m+'.'+n)
        def persistent_load(s,pid): _,kind,key,_,n=pid; return np.frombuffer(z.read(f'{root}/data/{key}'),'<f4' if kind=='FloatStorage' else '<f2').astype(np.float32)
    return U(io.BytesIO(z.read(root+'/data.pkl'))).load()
a,b=(load(p) for p in sys.argv[1:3]); k=float(sys.argv[3]); g=lambda d: d.get('params',d.get('params_ema',d)); a,b=g(a),g(b); W={n:a[n]*k+b[n]*(1-k) for n in a}; idx=sorted({int(n.split('.')[1]) for n in W}); print(len(idx),{n:v.shape for n,v in list(W.items())[:4]})
nodes=[];ini=[];x='x'
for i in idx:
    w=W[f'body.{i}.weight']
    if w.ndim==4: ini+=[NH.from_array(w,f'w{i}'),NH.from_array(W[f'body.{i}.bias'],f'b{i}')]; nodes.append(H.make_node('Conv',[x,f'w{i}',f'b{i}'],[f'h{i}'],kernel_shape=[3,3],pads=[1,1,1,1])); 
    else: ini.append(NH.from_array(w.reshape(-1,1,1),f'w{i}')); nodes.append(H.make_node('PRelu',[x,f'w{i}'],[f'h{i}']))
    x=f'h{i}'
ini.append(NH.from_array(np.array([1,1,4,4],np.float32),'sc')); nodes+=[H.make_node('DepthToSpace',[x],['up'],blocksize=4,mode='CRD'),H.make_node('Resize',['x','','sc'],['near'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'),H.make_node('Add',['up','near'],['y'])]
m=H.make_model(H.make_graph(nodes,'sr',[H.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[H.make_tensor_value_info('y',T.FLOAT,[1,3,None,None])],ini),opset_imports=[H.make_opsetid('',17)]); m.ir_version=9; onnx.checker.check_model(m); onnx.save(m,sys.argv[4]); print('ok')
