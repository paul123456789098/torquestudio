import sys, math, numpy as np; sys.path.insert(0, '/home/claude/film/bl')
import bpy, stage, field, mats, time
A = dict(a.split('=') for a in sys.argv[1:] if '=' in a); W = int(A.get('w', 640)); spp = int(A.get('spp', 24)); s = stage.reset(False); t = time.time(); land = lambda x, y: 0.
mat = field.wheat(); n = field.lay((0, 0, 0), math.radians(50), land, mat, s.collection, far=120); print('tiles', n, round(time.time() - t, 1))
me = bpy.data.meshes.new('g'); me.from_pydata([(-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)], [], [(0, 1, 2, 3)]); me.materials.append(mats.flat('soil', (.13, .09, .045))); s.collection.objects.link(bpy.data.objects.new('g', me))
stage.sky(4.5, float(A.get('az', 18)), .22, 3.4); stage.camera((0, 0, float(A.get('z', 1.25))), (0, 20, float(A.get('tz', 1.1))), float(A.get('l', 40)), fstop=float(A.get('fs', 2.0)), focus=float(A.get('fd', 9))); stage.settings(W, round(W * 827 / 1512), spp); s.view_settings.exposure = float(A.get('ev', 0)); stage.shoot('/tmp/f_%s.png' % A.get('n', 'a'))
