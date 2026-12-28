import sys, math; sys.path.insert(0, '/home/claude/film/bl')
import bpy, stage, tree, mats
s = stage.reset(False); b, l = tree.bark(), tree.leafmat()
for i, (n, x) in enumerate((('oak1', -14), ('oak2', 0), ('elm1', 12), ('poplar', 20), ('apple1', 26), ('bush1', 32), ('oak1bare', -30))): o = bpy.data.objects.new(n, tree.load(n, b, l)); o.location = (x, 0, 0); s.collection.objects.link(o)
me = bpy.data.meshes.new('g'); me.from_pydata([(-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)], [], [(0, 1, 2, 3)]); me.materials.append(mats.flat('soil', (.16, .13, .06))); s.collection.objects.link(bpy.data.objects.new('g', me))
stage.sky(14, 60, .2, 3.4); stage.camera((0, -60, 2.), (0, 0, 6.5), 28); stage.settings(1200, 340, 24); stage.shoot('/tmp/tree.png')
