import sys, math, numpy as np; sys.path.insert(0, '/home/claude/film/bl')
import bpy, stage, house, kit, mats, time
A = dict(a.split('=') for a in sys.argv[1:] if '=' in a); v = A.get('v', 'front'); W = int(A.get('w', 560)); spp = int(A.get('spp', 24))
s = stage.reset(False); t = time.time(); house.build(); house.foundation() if A.get('f', '1') == '1' else None; print('built', round(time.time() - t, 1), 'polys', sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'))
gm = bpy.data.meshes.new('gr'); gm.from_pydata([(-300, -300, house.GZ), (300, -300, house.GZ), (300, 300, house.GZ), (-300, 300, house.GZ)], [], [(0, 1, 2, 3)]); gm.materials.append(mats.flat('soil', (.16, .12, .06))); g = bpy.data.objects.new('gr', gm); s.collection.objects.link(g)
V = {'front': ((-14, -24, 1.0), (0, 0, 3.9), 45, (5, 66 + 0)), 'close': ((-3.4, -11.5, 1.2), (1.2, -3.7, 2.3), 40, (6, 118)), 'top': ((0, -2, 34), (0, 0, 5), 50, (28, 110)), 'under': ((1.5, -3, -9), (0, 0, 0), 28, (5, 66)), 'handle': ((-6, -11, 12), (0.2, 0, 9.4), 70, (8, 118)), 'gable': ((16, -15, 1.4), (1.5, 0, 4.4), 45, (5, 100))}[v]
if v == 'under': g.location.z = -14
stage.sky(V[3][0], V[3][1], .22 if v != 'top' else .16, 3.2); stage.camera(V[0], V[1], V[2]); stage.settings(W, round(W * 827 / 1512) if v != 'top' else W, spp); s.view_settings.exposure = float(A.get('ev', 0)); stage.shoot(A.get('o', '/tmp/h_%s.png' % v))
