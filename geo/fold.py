import sys, os; sys.path.insert(0, '.')
import bpy
from blkit import *
import numpy as np
names='nulla,kastel,vitrine,grava,parapet,subject'.split(',')
sc=reset(); world((1,1,1),.4); g=simple_mats()
for i,nm in enumerate(names):
    root,obs=load(f'npz/{nm}.npz',g,fold=1.); root.rotation_euler=(math.radians(-90),0,0); root.location=((i%3-1)*2.0,(.65 if i<3 else -.65),0)
    bpy.context.view_layer.update()
    # lowest point -> table
    lo=min((o.matrix_world@Vector(c)).z for o in obs for c in o.bound_box); hi=max((o.matrix_world@Vector(c)).z for o in obs for c in o.bound_box); root.location.z-=lo; print(nm,'height',round((hi-lo)*100,1))
bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.data.materials.append(principled('fl',(.35,.36,.38),0,.5))
area('k',(-2,2,5),(6,.5),420); area('r',(2,-2,5),(6,.5),320); area('b',(0,4,3),(6,1),120)
cycles(24,1500,760,gpu=False); sc.cycles.transparent_max_bounces=12
camera((0,0,16),(0,0,0),lens=95); sc.render.filepath='/home/claude/work/prev/fold.png'; bpy.ops.render.render(write_still=True)
for o in list(bpy.data.objects):
    if o.type=='CAMERA': bpy.data.objects.remove(o)
camera((0,-14,3.6),(0,0,.1),lens=95); sc.render.filepath='/home/claude/work/prev/fold2.png'; bpy.ops.render.render(write_still=True)
