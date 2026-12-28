# The same frame as in the browser, path traced: python3 cmp.py scene.json out.png [x0 y0 x1 y1 spp]   (crop in fractions, from the top left)
import sys, os, json, base64; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, bpy, math
from mathutils import Matrix, Vector
from dm import NT, reset, link, lin
S = json.load(open(sys.argv[1])); out = sys.argv[2]; X0, Y0, X1, Y1 = (float(v) for v in (sys.argv[3:7] or (0, 0, 1, 1))); SPP = int(sys.argv[7]) if len(sys.argv) > 7 else 128
SET = '/home/claude/work/set1/'; K = .01  # design units -> blender units
s = reset(SPP); s.render.threads_mode = 'AUTO'; s.cycles.use_denoising = True; s.cycles.max_bounces = 6; s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'; RAW = os.environ.get('RAW')
if RAW: s.view_settings.view_transform = 'Raw'; s.render.image_settings.color_depth = '16'
fl = lambda v: np.frombuffer(base64.b64decode(v[0]), np.float32).reshape(-1, v[1])
P3 = lambda p: (p[0]*K, -p[2]*K, p[1]*K)  # y up -> z up
FIX = Matrix(((K, 0, 0, 0), (0, 0, -K, 0), (0, K, 0, 0), (0, 0, 0, 1)))
def img(n, k, cs):
    f = f'{SET}{n}_{k}.png'
    if not os.path.exists(f): return None
    i = bpy.data.images.load(f); i.colorspace_settings.name = cs; return i
LOOK = {'handle': (.55, .1), 'bobber': (.5, .05), 'house': (.12, .2), 'acorn': (.18, .14), 'badge': (.35, .08), 'slider': (.55, .1)}; SH = {'umbrella': .25, 'pennant': .55, 'bootie': .5}
def mat(n, col):
    t = NT(n); b = t.n('BsdfPrincipled'); t.put(t.out.inputs[0], b.outputs[0])
    if col: t.put(b.inputs['Base Color'], t.attr('Col')); b.inputs['Roughness'].default_value = .88; b.inputs['Sheen Weight'].default_value = .5; return t.mt
    for k, cs in (('c', 'sRGB'), ('o', 'Non-Color'), ('n', 'Non-Color')):
        i = img(n, k, cs)
        if not i: continue
        x = t.n('TexImage', image=i, interpolation='Cubic')
        if k == 'c': t.put(b.inputs['Base Color'], x.outputs[0])
        elif k == 'o': q = t.n('SeparateColor'); t.put(q.inputs[0], x.outputs[0]); t.put(b.inputs['Roughness'], q.outputs[1]); t.put(b.inputs['Metallic'], q.outputs[2])
        else: q = t.n('NormalMap'); t.put(q.inputs['Color'], x.outputs[0]); t.put(b.inputs['Normal'], q.outputs[0])
    if n in LOOK: b.inputs['Coat Weight'].default_value, b.inputs['Coat Roughness'].default_value = LOOK[n]
    if n in SH: b.inputs['Sheen Weight'].default_value = SH[n]
    return t.mt
ME = {}
for n, g in S['geo'].items():
    p = fl(g['p'])[:, :3]; I = np.frombuffer(base64.b64decode(g['i']), np.uint32).reshape(-1, 3); m = bpy.data.meshes.new(n); m.vertices.add(len(p)); m.vertices.foreach_set('co', p.ravel()); m.loops.add(I.size); m.loops.foreach_set('vertex_index', I.ravel().astype(np.int32)); m.polygons.add(len(I)); m.polygons.foreach_set('loop_start', np.arange(0, I.size, 3, dtype=np.int32)); m.polygons.foreach_set('loop_total', np.full(len(I), 3, np.int32)); m.update(calc_edges=True)
    if g['uv'] and not g['col']: u = fl(g['uv'])[I.ravel(), :2].copy(); m.uv_layers.new(name='UVMap'); m.uv_layers[0].data.foreach_set('uv', u.ravel())
    if g['col']: c = fl(g['col']); a = m.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); cc = np.ones((len(p), 4), np.float32); cc[:, :3] = c[:, :3]**2.2*(.42+.58*c[:, 3:4]); a.data.foreach_set('color', cc.ravel())
    m.polygons.foreach_set('use_smooth', np.ones(len(I), bool)); nn = fl(g['n'])[:, :3]; m.normals_split_custom_set_from_vertices((nn/np.linalg.norm(nn, axis=1, keepdims=True)).tolist()); m.materials.append(mat(n, g['col'])); ME[n] = m
for t in S['things']:
    o = link(bpy.data.objects.new(t['name'], ME[t['name']])); e = t['m']; o.matrix_world = FIX @ Matrix([[e[i+j*4] for j in range(4)] for i in range(4)])
def rod(pts, r, col, rough, coat, name, radii=None):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r*K; c.bevel_resolution = 6; c.use_fill_caps = True; sp = c.splines.new('POLY'); sp.points.add(len(pts)-1)
    for i, q in enumerate(pts): sp.points[i].co = (*P3(q), 1); sp.points[i].radius = radii[i] if radii else 1
    sp.use_smooth = True; t = NT(name); b = t.n('BsdfPrincipled'); b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .16; t.put(t.out.inputs[0], b.outputs[0]); c.materials.append(t.mt); return link(bpy.data.objects.new(name, c))
for c in S['cords']:
    a, b = np.array(c['a']), np.array(c['b']); P = []
    for i in range(33): t = i/32; q = a+(b-a)*t; q[1] = max(q[1]-c['sag']*4*t*(1-t), c['fl']+c['r']); P.append(q)
    rod(P, c['r'], c['c'], .72, 0, 'cord')
for c in S['arms']:
    a, b, U = np.array(c['a']), np.array(c['b']), np.array(c['u']); d = b-a; L = np.linalg.norm(d); dx = d/L; up = U-dx*U.dot(dx); up /= np.linalg.norm(up); P, R = [], []
    for i in range(73):
        u = i/72; k = 1-u/max(c['s'], .02) if u < c['s'] else (u-c['s'])/max(1-c['s'], .02); P.append(a+d*u+up*c['h']*(1-k*k)*c['arch']); R.append(.74+.26*math.sin(math.pi*u)**.5 if 0 < u < 1 else .74)
    rod(P, c['r'], c['c'], .42, .7, 'arm', R)
    for e, sg in ((a, -1), (b, 1)):
        side = np.cross(dx, up); Q = [e+dx*(math.cos(w)*4.6+sg*5.2)+up*(math.sin(w)*4.6-1.2) for w in np.linspace(0, 2*math.pi, 33)]; rod(Q, 1.75, c['c'], .42, .7, 'eye')
W, H, D = S['cam']['W'], S['cam']['H'], S['cam']['z']; cy = S['cam']['y']
t = NT('wall'); b = t.n('BsdfPrincipled'); b.inputs['Base Color'].default_value = (*lin('F8F6F2'), 1); b.inputs['Roughness'].default_value = .95; b.inputs['Specular IOR Level'].default_value = .1; bm = t.n('Bump'); bm.inputs['Strength'].default_value = .10; bm.inputs['Distance'].default_value = .02; t.put(bm.inputs['Height'], t.noise(t.obj(), .9, 9., .62)); t.put(b.inputs['Normal'], bm.outputs[0]); t.put(t.out.inputs[0], b.outputs[0])
m = bpy.data.meshes.new('wall'); m.from_pydata([P3(q) for q in ((-3000, 2500, 0), (3000, 2500, 0), (3000, -3500, 0), (-3000, -3500, 0))], [], [(3, 2, 1, 0)]); m.materials.append(t.mt); link(bpy.data.objects.new('wall', m))
if 'board' in S:
    X, Dp, Hh, R = 1700, 330, 38, 11; pr = [(0, 0)]+[(Dp-R+math.sin(a)*R, -R+math.cos(a)*R) for a in np.linspace(0, math.pi/2, 14)]+[(Dp-R+math.cos(a)*R, -Hh+R-math.sin(a)*R) for a in np.linspace(0, math.pi/2, 14)]+[(0, -Hh)]; ls = [0]
    for i in range(1, len(pr)): ls.append(ls[-1]+math.hypot(pr[i][0]-pr[i-1][0], pr[i][1]-pr[i-1][1]))
    V = [P3((x, S['board']['y']+q[1], q[0])) for x in (-X, X) for q in pr]; n = len(pr); m = bpy.data.meshes.new('board'); m.from_pydata(V, [], [(i, n+i, n+i+1, i+1) for i in range(n-1)]); u = m.uv_layers.new(name='UVMap')
    for pl in m.polygons:
        for li, vi in zip(pl.loop_indices, pl.vertices): u.data[li].uv = ((X*(1 if vi >= n else -1)+850)/1700, 1-min(ls[vi % n], 373)/375)
        pl.use_smooth = True
    t = NT('board'); b = t.n('BsdfPrincipled'); from PIL import Image
    for k, cs in (('c', 'sRGB'), ('o', 'Non-Color'), ('n', 'Non-Color')):
        f = f'/tmp/table_{k}.png'; Image.open(f'/home/claude/re-domain/site/assets/obj/table_{k}.avif').convert('RGB').save(f); i = bpy.data.images.load(f); i.colorspace_settings.name = cs; x = t.n('TexImage', image=i, extension='MIRROR', interpolation='Cubic')
        if k == 'c': t.put(b.inputs['Base Color'], x.outputs[0])
        elif k == 'o': q = t.n('SeparateColor'); t.put(q.inputs[0], x.outputs[0]); t.put(b.inputs['Roughness'], q.outputs[1])
        else: q = t.n('NormalMap'); t.put(q.inputs['Color'], x.outputs[0]); t.put(b.inputs['Normal'], q.outputs[0])
    t.put(t.out.inputs[0], b.outputs[0]); m.materials.append(t.mt); link(bpy.data.objects.new('board', m))
# light: the same sun, and the same room as emitting boxes
SUN = Vector((-.56, .52, .645)).normalized(); l = bpy.data.lights.new('sun', 'SUN'); l.angle = math.radians(2.4); E = .47/SUN.z*math.pi; l.energy = E*float(os.environ.get('SUNK', 1)); l.color = (1, .435/.47, .375/.47); o = link(bpy.data.objects.new('sun', l)); o.rotation_euler = Vector(P3(SUN)).to_track_quat('Z', 'Y').to_euler()
RK = 420.  # room units -> design units
def box(c, i, x, y, z, a, h, d, inside=False):
    t = NT('em'); e = t.n('Emission'); L = lin(c); e.inputs[0].default_value = tuple(L[k]*TINT[k] for k in range(3))+(1,); e.inputs[1].default_value = i*AMB; t.put(t.out.inputs[0], e.outputs[0]); m = bpy.data.meshes.new('b'); q = [(sx, sy, sz) for sx in (-.5, .5) for sy in (-.5, .5) for sz in (-.5, .5)]; m.from_pydata([P3(((x+p[0]*a)*RK, (y+p[1]*h)*RK+cy, (z+p[2]*d)*RK)) for p in q], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); m.materials.append(t.mt); o = link(bpy.data.objects.new('b', m)); o.visible_camera = False; o.visible_shadow = False; return o
AMB = float(os.environ.get('AMB', 1.0)); TINT = [float(v) for v in os.environ.get('TINT', '1,1,1').split(',')]; box('cfc8bc', .5, 0, 0, 4, 20, 12, 24)
for z in (1.6, 4.6, 7.6): box('fff1dc', 13, -9.8, 1.6, z, .1, 7, 2.5); box('6b6256', .5, -9.7, 1.6, z, .12, .22, 2.6)
box('dfeaff', 2.4, 1, 5.9, 6, 9, .1, 6); box('6a4d33', .42, 0, -5.9, 4, 20, .1, 24); box('16262c', .35, 9.8, -.5, 6, .1, 8, 9); box('2a2622', .3, 2, -1, 15.6, 9, 8, .2); box('fff6ea', 2.2, -4, 1.5, 15.7, 3, 6, .2)
c = bpy.data.cameras.new('cam'); c.sensor_fit = 'VERTICAL'; c.sensor_height = 24; c.lens = 12/math.tan(math.radians(S['cam']['fov'])/2); c.clip_end = 1e4; o = link(bpy.data.objects.new('cam', c)); o.matrix_world = Matrix.Translation(P3((0, cy, D))) @ Matrix.Rotation(math.pi/2, 4, 'X'); s.camera = o
sc = float(os.environ.get('SC', 1)); s.render.resolution_x = int(W*sc); s.render.resolution_y = int(H*sc); s.render.use_border = s.render.use_crop_to_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = X0, X1, 1-Y1, 1-Y0
s.render.filepath = out; s.render.image_settings.file_format = 'PNG'; import time; q = time.time(); bpy.ops.render.render(write_still=True); print('rendered', round(time.time()-q, 1), 's')
