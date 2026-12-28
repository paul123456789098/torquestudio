import sys; sys.path.insert(0,'/home/claude/work/bl')
from pouch import *
import numpy as np, time
for i,(press,shr,fr,seed) in enumerate(((3.4,-.022,50,1),(2.6,-.030,50,2))):
    t=time.time(); reset(); o=build(150,214,fr,press,shr,seed); crimp(o); me=o.data
    v=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)
    # rest exactly on the shelf
    v[:,2]-=v[:,2].min(); lt=[l for p in me.polygons for l in p.vertices]; ls=[len(p.vertices) for p in me.polygons]; uv=np.zeros(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv)
    np.savez_compressed(f'pouch{i}.npz',v=v,f=np.array(lt,np.int32),n=np.array(ls,np.int32),uv=uv.reshape(-1,2)); print(i,time.time()-t,v.min(0),v.max(0))
