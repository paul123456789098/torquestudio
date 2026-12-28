import sys; sys.path.insert(0,'/home/claude/work/bl')
from goods import *; import numpy as np
def fin(o,infl):
    me=o.data; me.update(); n=[v.normal.copy() for v in me.vertices]
    for v,k in zip(me.vertices,n): v.co+=k*infl
    return o
reset(); out=[]
for i in (0,1):
    z=np.load(f'pouch{i}.npz'); v,f,nn,uv=z['v'],z['f'],z['n'],z['uv']; faces=[];k=0
    for c in nn: faces.append(tuple(int(q) for q in f[k:k+c])); k+=c
    o=mesh_obj(f'pouch{i}',[tuple(map(float,p)) for p in v],faces); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',uv.astype(np.float32).ravel())
    # keep the front half only
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[q for q in bm.faces if q.calc_center_median().y>.02],context='FACES'); bm.to_mesh(o.data); bm.free()
    sel(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=.10; bpy.ops.object.modifier_apply(modifier='d'); fin(o,.012); out.append(o)
w,h,d=1.22/2+.014,1.72,.23+.014
V=[(-w,-d,-.004),(w,-d,-.004),(w,-d,h+.012),(-w,-d,h+.012),(-w,d,-.004),(w,d,-.004),(w,d,h+.012),(-w,d,h+.012)]
c=mesh_obj('carton',V,[(0,1,2,3),(1,5,6,2),(4,0,3,7),(3,2,6,7)],[(-.01,-.002),(1.01,-.002),(1.01,1.006),(-.01,1.006)]+[(0,0)]*12,smooth=False); out.append(c)
W,L,T=.77/2+.010,1.66/2+.012,.115+.004
def buv(a,b,k): return (a,.0778+b*.9222) if k=='t' else ((a,.00556+b*.06111) if k=='e' else (.5,.0025))
V=[(-W,-L,-.002),(W,-L,-.002),(W,-L,T),(-W,-L,T),(-W,L,-.002),(W,L,-.002),(W,L,T),(-W,L,T)]
b=mesh_obj('bar',V,[(0,1,2,3),(3,2,6,7),(1,5,6,2),(4,0,3,7)],[buv(-.012,-.02,'e'),buv(1.012,-.02,'e'),buv(1.012,1.03,'e'),buv(-.012,1.03,'e')]+[buv(-.012,-.007,'t'),buv(1.012,-.007,'t'),buv(1.012,1.007,'t'),buv(-.012,1.007,'t')]+[(.5,.0025)]*8,smooth=False); out.append(b)
for o in out: print('N',o.name,len(o.data.polygons))
for x in bpy.context.selected_objects: x.select_set(False)
for o in out: o.select_set(True)
bpy.ops.export_scene.gltf(filepath='/home/claude/work/dev/assets/goods.glb',export_format='GLB',use_selection=True,export_yup=True,export_apply=True,export_materials='NONE',export_normals=False,export_texcoords=True,export_animations=False)
