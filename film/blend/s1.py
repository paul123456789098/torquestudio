# dawn: the house in the wheat, the sun right behind it
import sys, os, math, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, stage, field, house, tree, mats
A = dict(a.split('=') for a in (globals().get('ARGS') or sys.argv[1:]) if '=' in a); W = int(A.get('w', 640)); spp = int(A.get('spp', 24)); what = A.get('what', 'all'); out = A.get('o', '/tmp/s1'); ASP = 827 / 1512
HX, HY, YAW = 8.2, 43., math.radians(float(A.get('yaw', -27))); SUN = (float(A.get('az', 7.2)), float(A.get('el', 5.2)))
def land(x, y): # a rise under the house, a slow roll everywhere else
    d2 = ((x - HX) / 26) ** 2 + ((y - HY - 2) / 24) ** 2; return 1.55 * math.exp(-d2 * 1.1) + .35 * math.sin(x * .031 + 1.) * math.sin(y * .024) + max(0, (y - 90)) * .0045 - .25 * math.exp(-(x * x + (y - 6) ** 2) / 90)
def ground(col, mat, r=520, n=260):
    u = np.linspace(-1, 1, n); u = np.sign(u) * np.abs(u) ** 2.2 * r; X, Y = np.meshgrid(u, u + 40); Z = np.array([land(x, y) for x, y in zip(X.ravel(), Y.ravel())]); V = np.stack([X.ravel(), Y.ravel(), Z], 1); i, j = np.meshgrid(np.arange(n - 1), np.arange(n - 1), indexing='ij'); i, j = i.ravel(), j.ravel(); F = np.stack([i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j], 1); me = bpy.data.meshes.new('ground'); me.from_pydata(V.tolist(), [], F.tolist()); me.materials.append(mat); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); o = bpy.data.objects.new('ground', me); col.objects.link(o); return o
def hills(col, seed=4): # low ridges with woods, far away
    g = np.random.default_rng(seed); m = mats.flat('far', (.050, .058, .030)); m2 = mats.flat('stubble', (.34, .26, .12)); obs = []
    for k, (r, h, w, mt) in enumerate([(620, 9, 1., m2), (1100, 26, 1., m), (2100, 62, 1., m), (3900, 150, 1., m)]):
        a = np.radians(np.linspace(-62, 72, 520)); y = np.zeros_like(a)
        for q in range(1, 9): y += math.pow(q, -1.15) * np.sin(a * q * 4.1 + g.uniform(0, 6.3)) * g.uniform(.5, 1)
        y = h * (.55 + .28 * y); rough = np.convolve(g.normal(0, 1, len(a)), np.ones(3) / 3, 'same') * (1.6 if mt is m else 0) * (1 + r / 1500); V = [(math.sin(t) * r, math.cos(t) * r, -30) for t in a] + [(math.sin(t) * r, math.cos(t) * r, z + q + 2) for t, z, q in zip(a, y, rough)] + [(math.sin(t) * r * 1.4, math.cos(t) * r * 1.4, z * 1.2) for t, z in zip(a, y)]; n = len(a); F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(n + i, n + i + 1, 2 * n + i + 1, 2 * n + i) for i in range(n - 1)]; me = bpy.data.meshes.new('hill%d' % k); me.from_pydata(V, [], F); me.materials.append(mt); o = bpy.data.objects.new(me.name, me); col.objects.link(o); obs.append(o)
    return obs
def woods(col, seed=6):
    g = np.random.default_rng(seed); b, l = tree.bark(), tree.leafmat(); T = [tree.load(n, b, l) for n in ('oak2', 'elm1', 'elm2', 'poplar', 'bush1')]; pts = []
    def row(x0, y0, x1, y1, n, kinds, sp=3.): [pts.append((x0 + (x1 - x0) * t + g.normal(0, sp), y0 + (y1 - y0) * t + g.normal(0, sp), kinds[g.integers(len(kinds))], g.uniform(.75, 1.3))) for t in g.random(n)]
    row(-190, 300, -40, 330, 46, (0, 1, 2, 4), 9); row(60, 250, 230, 300, 44, (0, 1, 2, 4), 8); row(-120, 170, -86, 190, 7, (0, 1), 3); [pts.append((-33 + i * 7.2 + g.normal(0, .5), 215 + i * 5 + g.normal(0, 1), 3, g.uniform(.8, 1.05))) for i in range(9)]; pts.append((34, 88, 0, 1.15)); pts.append((-41, 118, 1, 1.0)); pts.append((27, 60, 4, 1.)); 
    for i, (x, y, k, s) in enumerate(pts): o = bpy.data.objects.new('wood', T[k]); o.location = (x, y, land(x, y) - .2); o.rotation_euler = (0, 0, g.uniform(0, 6.3)); o.scale = (s, s, s * g.uniform(.9, 1.1)); col.objects.link(o)
def place(obs, p, yaw, tilt=(0, 0)): # the house as one thing
    e = bpy.data.objects.new('hold', None); bpy.context.scene.collection.objects.link(e)
    for o in obs.values(): o.parent = e
    e.location = p; e.rotation_euler = (tilt[0], tilt[1], yaw); return e
s = stage.reset(None if A.get('gpu') else False); C = s.collection; t = time.time()
cam = stage.camera((0, 0, land(0, 0) + float(A.get('z', 1.34))), (0, 40, land(0, 0) + float(A.get('tz', 5.9))), float(A.get('l', 35.8)), fstop=float(A.get('fs', 2.2)), focus=float(A.get('fd', 38)))
hf = 2 * math.atan(18 / cam.data.lens); gz = land(HX, HY)
if what in ('all', 'land', 'front', 'back'):
    CUT = HY - 8.6; gr = ground(C, mats.flat('soil', (.20, .145, .065))); side = (lambda x, y: True) if what in ('all', 'land') else (lambda x, y: y < CUT) if what == 'front' else (lambda x, y: y >= CUT)
    if what != 'front': hills(C); woods(C)
    else: import bmesh; bm = bmesh.new(); bm.from_mesh(gr.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, CUT, 0), plane_no=(0, 1, 0), clear_outer=True); bm.to_mesh(gr.data); bm.free()
    if what == 'back': import bmesh; bm = bmesh.new(); bm.from_mesh(gr.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, CUT, 0), plane_no=(0, 1, 0), clear_inner=True); bm.to_mesh(gr.data); bm.free()
    yard = lambda x, y: 1. if math.hypot(x - HX, y - HY) > 8.4 + .8 * math.sin(math.atan2(y - HY, x - HX) * 5) and side(x, y) else 0.
    mat = field.wheat(); n = field.lay((0, 0, 0), hf, land, mat, C, near=6., mid=30., far=330., keep=yard, hgt=.92, wind=math.radians(20), dens=(240, 200, 130)); f = house.foundation(); f.hide_render = what == 'front'; f.location = (HX, HY, gz + .78); f.rotation_euler = (0, 0, YAW)
    grass = field.wheat('lawn', (.20, .19, .07), (.24, .21, .08), (.3, .27, .12), (.16, .17, .06), .45); g = np.random.default_rng(3); T = [field.tile('lw%d' % i, 2., 420, 1, grass, 900 + i, hgt=.34, lean=.35, ears=.25, var=.3) for i in range(3)]
    for x in np.arange(-10, 11, 2.):
        for y in np.arange(-10, 11, 2.):
            if math.hypot(x, y) < 10.6 and side(HX + x, HY + y): o = bpy.data.objects.new('lw', T[g.integers(3)]); X, Y = HX + x, HY + y; o.location = (X, Y, land(X, Y) - .02); o.rotation_euler = (0, 0, g.integers(4) * math.pi / 2); C.objects.link(o)
    print('tiles', n)
if what == 'near': # ears right in front of the lens, thrown out of focus
    g = np.random.default_rng(int(A.get('seed', 5))); mat = field.wheat(); T = [field.tile('n%d' % i, .10, 420, 0, mat, 700 + i, hgt=1.16, lean=.16, wind=math.radians(20), var=.10, droop=1.1) for i in range(9)]; th = math.tan(hf / 2)
    for i in range(int(A.get('n', 46))):
        y = g.uniform(.75, 3.4); e = g.random() ** 1.6; x = (1 if g.random() < .5 else -1) * (1.06 - e * .62) * th * y; o = bpy.data.objects.new('n', T[g.integers(9)]); z = land(x, y); o.location = (x, y, z + g.uniform(-.10, .10) - .10 * (1 - abs(x) / (th * y))); o.rotation_euler = (g.normal(0, .05), g.normal(0, .05), g.integers(4) * math.pi / 2); C.objects.link(o)
obs = {}
PATH = [(0., (8.2, 43., 0.), (-27, 0, 0)), (.30, (8., 42., 5.6), (-24, -4, 3)), (.5, (7., 33., 8.), (-20, -9, 4)), (.66, (5., 23., 9.5), (-14, -10, 3)), (.8, (3., 13.5, 9.5), (-8, -8, 1)), (.9, (1.438, 6.594, 8.425), (-3.875, -4., .438)), (1., (0., 0., 7.), (0, 0, 0))]
if what == 'holo': # the house alone from where the lens will see it
    from mathutils import Matrix, Vector
    k = A['k']; obs = house.build(lamps=1.); hc = Vector((0, -.8, 4.2))
    if k == 'under': pos, (yaw, pit, rol) = Vector((0, 0, 9.)), (0, 0, 0)
    else: u, pos, (yaw, pit, rol) = [q for q in PATH if abs(q[0] - float(k)) < .001][0]; pos = Vector(pos) + Vector((0, 0, gz + .78 if abs(u) < .99 else gz + .78))
    h = place(obs, pos, math.radians(yaw), (math.radians(pit), math.radians(rol))); bpy.context.view_layer.update(); M_ = h.matrix_world.copy(); eye = cam.matrix_world.translation.copy(); pts = [M_ @ Vector((x, y, z)) for x in (-5.5, 5.5) for y in (-7.2, 4.4) for z in (-1.3, 11.1)]
    if k == 'under': cam.data.type = 'ORTHO'; cam.data.ortho_scale = 12.6; cam.matrix_world = Matrix.Translation((0, -1.2, -21)) @ Matrix.Rotation(math.pi, 4, 'X'); w_, h_ = W, round(W * 12.2 / 12.6); cam.data.dof.use_dof = False
    else:
        c = M_ @ hc; cam.matrix_world = Matrix.Translation(eye) @ (c - eye).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); inv = cam.matrix_world.inverted(); q = [inv @ p for p in pts]; ax = max(abs(p.x / p.z) for p in q); ay = max(abs(p.y / p.z) for p in q); cam.data.lens = 18 / (ax * 1.02); w_, h_ = W, round(W * ay / ax); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'HORIZONTAL'
    bpy.context.view_layer.update(); HOLO = (w_, h_, [list(r) for r in (M_.inverted() @ cam.matrix_world)], cam.data.type, cam.data.ortho_scale)
if what in ('all', 'house'):
    obs = house.build(lamps=float(A.get('lamps', 1.))); h = place(obs, (HX, HY, gz + .78 + float(A.get('lift', 0))), YAW, (math.radians(float(A.get('pitch', 0))), math.radians(float(A.get('roll', 0)))))
sun, d = stage.sky(SUN[1], SUN[0], .20, 5.2, (1., .56, .27), size=.6)
stage.group('sun', [sun]); bpy.context.view_layer.lightgroups.add(name='sky'); s.world.lightgroup = 'sky'
if what in ('house', 'holo'): # bounce from the field and a big silk on the camera side, as a crew would do
    me = bpy.data.meshes.new('bounce'); r = 200; me.from_pydata([(HX - r, HY - r, gz - .3), (HX + r, HY - r, gz - .3), (HX + r, HY + r, gz - .3), (HX - r, HY + r, gz - .3)], [], [(0, 1, 2, 3)]); me.materials.append(mats.flat('straw', (.42, .30, .13))); q = bpy.data.objects.new('bounce', me); q.visible_camera = False; q.visible_shadow = False; C.objects.link(q)
    l = bpy.data.lights.new('fill', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = 34, 16; l.energy = 9000; l.color = (.80, .92, 1.); o = bpy.data.objects.new('fill', l); o.location = (HX - 30, HY - 44, gz + 17); o.rotation_euler = (o.location - __import__('mathutils').Vector((HX, HY, gz + 5))).to_track_quat('Z', 'Y').to_euler(); o.visible_glossy = False; C.objects.link(o); stage.group('fill', [o])
if what == 'matte': # the outline the sun sees
    obs = house.build(lit=False); h = place(obs, (0, 0, 0), YAW); c = bpy.data.cameras.new('m'); c.type = 'ORTHO'; c.ortho_scale = 20.; c.clip_end = 500; o = bpy.data.objects.new('m', c); o.matrix_world = __import__('mathutils').Matrix.Translation(d * 100 + __import__('mathutils').Vector((0, 0, 5.2))) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); C.objects.link(o); s.camera = o; stage.settings(512, 512, 16, bounces=1, denoise=False, transparent=True); s.world = None; stage.shoot(out + '.png'); R = o.matrix_world.to_3x3(); __import__('json').dump(dict(U=list(R.col[0]), V=list(R.col[1]), c=[0, 0, 5.2], size=20.), open(out + '.json', 'w')); raise SystemExit
if obs: stage.group('lamp', [o for k, o in obs.items() if o.type == 'LIGHT' or k == 'lamp'])
stage.settings(W, round(W * ASP), spp, bounces=5, transparent=True); bd = A.get('crop')
if what == 'holo': s.render.resolution_x, s.render.resolution_y = HOLO[:2]
if bd: r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = [float(q) for q in bd.split(',')]
print('set', round(time.time() - t, 1), flush=True)
s.view_settings.exposure = 0
if A.get('z'): stage.dist(out + '_z')
else: stage.multi(out)
stage.note(out, sun=SUN, house=[HX, HY, gz + .78, YAW], **(dict(obj=HOLO[2], kind=HOLO[3], ortho=HOLO[4]) if what == 'holo' else {}))
