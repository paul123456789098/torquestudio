# the field before harvest, from a low mast. two plates of the same view: standing and cut
import sys, os, math, time, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, stage, field, plants, props, tree, mats as M
A = dict(a.split('=') for a in (globals().get('ARGS') or sys.argv[1:]) if '=' in a); W = int(A.get('w', 640)); spp = int(A.get('spp', 12)); what = A.get('what', 'up'); out = A.get('o', '/tmp/s4' + what)
SUN = (-58., 12.); CZ = 8.6; LENS = 30.
s = stage.reset(None if A.get('gpu') else False); C = s.collection; g = np.random.default_rng(3); t0 = time.time()
cam = stage.camera((0, 0, CZ), (0, 40, CZ - 40 * math.tan(math.radians(3.6))), LENS); hf = 2 * math.atan(18 / LENS)
land = lambda x, y: .8 * math.sin(x * .011 + .4) * math.sin(y * .009 + 1.) * min(1, max(0, (y - 60) / 120)) + max(0, y - 160) ** 1.4 * .0035
def grid(mat, x0, x1, y0, y1, n, z=0.):
    X, Y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, n)); Z = np.array([land(a, b) + z for a, b in zip(X.ravel(), Y.ravel())]); i, j = np.meshgrid(np.arange(n - 1), np.arange(n - 1), indexing='ij'); i, j = i.ravel(), j.ravel(); me = bpy.data.meshes.new('g'); me.from_pydata(np.stack([X.ravel(), Y.ravel(), Z], 1).tolist(), [], np.stack([i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j], 1).tolist()); me.materials.append(mat); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); o = bpy.data.objects.new('g', me); C.objects.link(o)
FAR = 330.
if what in ('up', 'cut'):
    grid(plants.soil('sl', (.10, .07, .036), (.27, .195, .10), .3), -420, 420, 0, 520, 200)
    if what == 'up': mat = field.wheat(); n = field.lay((0, 0, 0), hf, land, mat, C, near=2., mid=62., far=FAR, hgt=.92, wind=.4, dens=(240, 260, 130)); print('tiles', n)
    else:
        sb = field.wheat('stub', trans=.2); T = [plants.blades('sb%d' % i, 1., 700, sb, 160 + i, h=.12, w=.006, lean=.2, bend=.2) for i in range(6)]; T2 = [plants.blades('lt%d' % i, 1., 380, sb, 190 + i, h=.26, w=.006, lean=1.42, bend=.1) for i in range(6)]; th = math.tan(hf / 2) * 1.12
        for y in np.arange(12, 120, 1.):
            for x in np.arange(-y * th - 2, y * th + 2, 1.):
                for TT, zz in ((T, 0), (T2, .05)): o = bpy.data.objects.new('c', TT[g.integers(6)]); o.location = (x + .5, y + .5, land(x, y) + zz); o.rotation_euler = (0, 0, g.integers(4) * math.pi / 2); C.objects.link(o)
        T3 = [plants.blades('st%d' % i, 6., 26, sb, 230 + i, h=.16, w=.05, lean=.8, bend=.3) for i in range(4)]
        for y in np.arange(118, FAR, 6.):
            for x in np.arange(-y * th - 6, y * th + 6, 6.): o = bpy.data.objects.new('c', T3[g.integers(4)]); o.location = (x + 3, y + 3, land(x, y)); C.objects.link(o)
        # straw left in long rows, one for every pass
        sw = field.wheat('straws', (.46, .345, .165), trans=.25, mul=.92); T4 = [plants.pile('wr%d' % i, 1.04, 1500, sw, 300 + i) for i in range(8)]; T5 = [plants.pile('wq%d' % i, 6.1, 1500, sw, 320 + i, w=.5, th=.026, l=.5) for i in range(5)]
        for x in np.arange(-150, 151, 3.):
            for y in np.arange(10, 90, 1.):
                if abs(x) < y * th + 3: o = bpy.data.objects.new('r', T4[g.integers(8)]); o.location = (x + .10 * math.sin(y * .5 + x), y, land(x, y)); z = g.uniform(.6, 1.35); o.scale = (g.uniform(.85, 1.2), g.choice((-1, 1)), z); C.objects.link(o)
            for y in np.arange(93, FAR, 6.):
                if abs(x) < y * th + 6: o = bpy.data.objects.new('r', T5[g.integers(5)]); o.location = (x + .10 * math.sin(y * .5 + x), y, land(x, y)); o.scale = (1, g.choice((-1, 1)), g.uniform(.7, 1.3)); C.objects.link(o)
    bk, lf = tree.bark(), tree.leafmat(); TT = [tree.load(n, bk, lf) for n in ('oak2', 'elm1', 'elm2', 'bush1', 'poplar')]
    g = np.random.default_rng(77)
    for i in range(170):
        x = g.uniform(-330, 330); y = 372 + 26 * math.sin(x * .02) + g.normal(0, 7); k = g.choice(5, p=(.3, .25, .25, .15, .05)); sc = g.uniform(.8, 1.5); o = bpy.data.objects.new('w', TT[k]); o.location = (x, y, land(x, 370) - .5); o.rotation_euler = (0, 0, g.uniform(0, 6.3)); o.scale = (sc,) * 3; C.objects.link(o)
    me = bpy.data.meshes.new('beh'); z = land(0, 372); me.from_pydata([(-900, FAR - 2, land(0, FAR) + .55), (900, FAR - 2, land(0, FAR) + .55), (900, 900, z + 9), (-900, 900, z + 9)], [], [(0, 1, 2, 3)]); me.materials.append(M.flat('behind', (.150, .135, .058))); C.objects.link(bpy.data.objects.new('beh', me)); m = M.flat('far', (.055, .064, .032))
    for r, h in ((900, 24), (1900, 60), (3600, 120)):
        a = np.radians(np.linspace(-50, 50, 400)); y = sum(math.pow(q, -1.1) * np.sin(a * q * 5. + g.uniform(0, 6.3)) for q in range(1, 9)); y = h * (.6 + .3 * y) + np.convolve(g.normal(0, 1, 400), np.ones(3) / 3, 'same') * 1.6; V = [(math.sin(t) * r, math.cos(t) * r, -30) for t in a] + [(math.sin(t) * r, math.cos(t) * r, z + 6) for t, z in zip(a, y)]; me = bpy.data.meshes.new('h'); me.from_pydata(V, [], [(i, i + 1, 401 + i, 400 + i) for i in range(399)]); me.materials.append(m); C.objects.link(bpy.data.objects.new('h', me))
if what == 'wall': # the standing edge, seen from the side: a strip to repeat
    mat = field.wheat(); T = [field.tile('w%d' % i, 1., 300, 0, mat, 20 + i, hgt=.92, lean=.10, wind=.4) for i in range(6)]
    for x in np.arange(-5, 5, 1.):
        for y in np.arange(0, 3, 1.): o = bpy.data.objects.new('t', T[g.integers(6)]); o.location = (x + .5, y + .5, 0); o.rotation_euler = (0, 0, g.integers(4) * math.pi / 2); C.objects.link(o)
    grid(plants.soil('sl', (.10, .07, .036), (.27, .195, .10), .3), -9, 9, -4, 9, 20); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 8.; from mathutils import Matrix; cam.matrix_world = Matrix.Translation((0, -20, .56)) @ Matrix.Rotation(math.pi / 2, 4, 'X')
sun, d = stage.sky(SUN[1], SUN[0] if what != 'wall' else 200., .20, 5.0, (1., .66, .36), size=.6); stage.group('sun', [sun]); bpy.context.view_layer.lightgroups.add(name='sky'); s.world.lightgroup = 'sky'
stage.settings(W, round(W * 827 / 1512) if what != 'wall' else round(W * 1.12 / 8.), spp, bounces=5, transparent=True); print('set', round(time.time() - t0, 1), flush=True); stage.multi(out); stage.note(out, sun=SUN)
