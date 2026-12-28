# models: unwrap for ambient occlusion, export for the browser, pack for the Mac
import sys; from zones import *
import maq
RES=2048
def go(n,f):
    reset(); t=time.time(); s,r=f(); o=s.blender(n); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=2e-6); bm.to_mesh(o.data); bm.free(); me=o.data; a=me.attributes.new('oid','INT','FACE'); a.data.foreach_set('value',np.zeros(len(me.polygons),np.int32)); print(n,'faces',len(me.polygons))
    d=lm_unwrap(o,RES,L=50,pad=1); o.data.set_sharp_from_angle(angle=math.radians(50)); export(n,o); pack.dump(ROOT+f'/geo/{n}.npz',[o],dict(bake=n,res=RES,ao=1,keys=[],refs=[],light={})); print('MQ',n,'density',round(d),round(time.time()-t,1),'s')
import bmesh
for n,f in maq.ALL:
    if len(sys.argv)<2 or n in sys.argv[1:]: go(n,f)
