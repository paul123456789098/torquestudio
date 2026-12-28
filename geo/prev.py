import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
from blkit import *
names = sys.argv[1].split(','); out = sys.argv[2]; views = sys.argv[3].split(','); W, H = 760, 480
for nm in names:
    sc = reset(); world((1, 1, 1), .35); g = simple_mats(); fold = 0.
    root, obs = load(f'/home/claude/work/geo/npz/{nm}.npz', g)
    area('k', (-3, -4, 5), (3, 1.2), 260); area('r', (4, 1, 2.5), (.6, 3), 160); area('t', (0, 1.5, 4), (5, .5), 150); area('f', (0, -6, .4), (5, 2), 60)
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -.302)); bpy.context.object.data.materials.append(principled('fl', (.42, .43, .45), 0, .5))
    cycles(int(os.environ.get('SPP', 20)), W, H, gpu=False, bounces=6); sc.cycles.transparent_max_bounces = 12
    V = dict(front=((0, -7.2, .25), (0, 0, -.02), 105), q=((-3.6, -5.6, 2.2), (0, .45, -.05), 85), back=((2.6, 4.6, 2.0), (0, .35, -.02), 70), hinge=((-.05, 2.6, 1.3), (-.68, .38, .06), 95), side=((-6.2, -1.0, .6), (0, .8, -.05), 80), top=((0, .6, 7), (0, .7, 0), 85), nose=((-.9, -3.0, .6), (-.1, 0, -.08), 90))
    for v in views:
        for o in list(bpy.data.objects):
            if o.type == 'CAMERA': bpy.data.objects.remove(o)
        camera(*V[v]); sc.render.filepath = f'{out}/{nm}_{v}.png'; bpy.ops.render.render(write_still=True)
