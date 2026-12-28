import sys, os; sys.path.insert(0, '.')
import bpy, numpy as np
from blkit import *
from rest import settle, folded
from frames import ALL
sc=reset(); world((1,1,1),.05); g0=simple_mats()
def g(k):
    if k=='pp':
        if 'pp' not in bpy.data.materials: principled('pp',(.30,.31,.33),0,.42)
        return bpy.data.materials['pp']
    return g0(k)
for i,nm in enumerate(('nulla','kastel','vitrine')):
    x=(i-1)*3.6
    r,_=load('npz/tray.npz',g); r.location=(x,0,0)
    d=ALL[nm](); R,lo,a=settle(d); root,obs=load(f'npz/{nm}.npz',g,fold=1.)
    # R acts in frame coordinates (y up); convert to Blender axes
    C=np.array([[1,0,0],[0,0,-1],[0,1,0.]]); M=C@R@C.T; m=Matrix(M.tolist()).to_4x4(); m.translation=Vector((x,0,(-lo+2.6)*S)); root.matrix_world=Matrix.Translation(Vector((x,0,(-lo+2.6)*S)))@Matrix.Rotation(math.radians((-9,6,-4)[i]),4,'Z')@Matrix(M.tolist()).to_4x4()
bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(principled('belt',(.012,.012,.013),0,.6))
for y in (-3.2,3.2): area('tube%g'%y,(0,y,10),(60,.38),2600,target=(0,y,0))
area('soft',(0,0,14),(60,8),900)
cycles(28,1512,827,gpu=False); sc.cycles.transparent_max_bounces=12
c=camera((0,-.001,13),(0,0,0),lens=62); c.rotation_euler=(0,0,0); c.location=(0,0,13)
sc.render.filepath='/home/claude/work/prev/belt.png'; bpy.ops.render.render(write_still=True)
